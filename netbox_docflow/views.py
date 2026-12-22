"""Views for NetBox DocFlow."""

import logging

from django import forms
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import connection, transaction, IntegrityError
from django.core.exceptions import PermissionDenied, ValidationError
from core.signals import clear_events
from utilities.exceptions import AbortRequest, PermissionsViolation
from django.core.serializers.json import DjangoJSONEncoder
from ipam.models import Prefix
from django.views.generic import TemplateView
from django.utils.translation import gettext as _
from django.utils.crypto import salted_hmac
from django.db.models import Model, QuerySet
from netaddr import IPNetwork, IPAddress

from .forms import NetworkDocumentationPreviewForm
from .creation import CreationValidationError, save_validated_prefix
from .formatting import format_vlan_id_ranges
from .review import issue_review_token, review_digest, review_token_status


logger = logging.getLogger(__name__)


def visible_validation_fields(form, section):
    """Identify fields actually rendered by the workflow."""
    if section == "prefix":
        names = {
            "prefix", "status", "role", "description",
            "is_pool", "mark_utilized", "tags", "vrf",
            "scope_type", "scope", "tenant_group", "tenant",
            "vlan_group", "create_group", "vlan_vid",
            "create_vlan", "comments", "changelog_message",
        }
        names.update(form.custom_fields)
    else:
        excluded = (
            {"scope_type", "scope"} if section == "group"
            else {"group", "site"}
        )
        names = set(form.fields) - excluded

    return {
        name for name in names
        if name in form.fields
        and not form.fields[name].widget.is_hidden
    }


def has_invalid_object_selection(form):
    """Detect invalid selections using permission-restricted native fields."""
    for current in (form, form.group_form, form.vlan_form):
        if current is None or not current._errors:
            continue
        for name in current._errors:
            field = current.fields.get(name)
            if field is not None and hasattr(field, "queryset"):
                return True
    return False


def has_restricted_duplicate(form, user):
    """Protect native duplicate errors without changing native validation."""
    candidate = form.instance

    if not candidate.prefix or "prefix" not in form.errors:
        return False

    duplicates = candidate.get_duplicates()

    visible_ids = Prefix.objects.restrict(user, "view").values("pk")

    return duplicates.exclude(pk__in=visible_ids).exists()


def validation_feedback(source, target):
    """Prepare presentation-only errors without exposing restricted data."""
    fallback = False
    invalid_context = False
    inline_errors = False

    for section, original, display in (
        ("prefix", source, target),
        ("group", source.group_form, target.group_form),
        ("vlan", source.vlan_form, target.vlan_form),
    ):
        if original is None:
            continue

        errors = original._errors
        if not errors:
            continue

        if display is None:
            invalid_context = True
            continue

        visible = visible_validation_fields(display, section)

        display._errors = forms.utils.ErrorDict()
        display.cleaned_data = {}

        for name, entries in errors.as_data().items():
            if name == "__all__":
                fallback = True
                continue

            if name not in visible:
                invalid_context = True
                continue

            field = display.fields[name]

            for error in entries:
                if hasattr(field, "queryset"):
                    message = _("Select a valid and permitted value.")
                elif section == "prefix" and name == "prefix":
                    message = _("Review the value entered for this field.")
                else:
                    message = error

                display.add_error(name, message)

            field.widget.attrs["aria-invalid"] = "true"
            classes = field.widget.attrs.get("class", "").split()
            if "is-invalid" not in classes:
                classes.append("is-invalid")
            field.widget.attrs["class"] = " ".join(classes)

            inline_errors = True

    return {
        "validation_fallback": fallback or (
            not inline_errors and not invalid_context
        ),
        "invalid_form_context": invalid_context,
    }


def creation_failure_feedback(exc, identifiers):
    """Build safe user-facing feedback after transactional rollback."""
    feedback = {
        "level": "danger",
        "title": _("Creation failed"),
        "detail": _("The operation could not be completed. No objects were created."),
        "reason": _("An unexpected error prevented the operation from completing."),
        "guidance": _("Try again. If the problem persists, contact your NetBox administrator."),
    }

    if isinstance(exc, (PermissionDenied, PermissionsViolation)):
        feedback.update({
            "reason": _("You do not have the required permissions to complete this operation."),
            "guidance": _("Review your permissions or contact your NetBox administrator."),
        })
    elif isinstance(exc, CreationValidationError):
        details = {
            "prefix": (
                _("Prefix"),
                _("The prefix failed validation."),
                _("Review the prefix details and try again."),
            ),
            "vlan": (
                _("VLAN"),
                _("The VLAN failed validation."),
                _("Review the VLAN details and try again."),
            ),
            "vlan_group": (
                _("VLAN Group"),
                _("The VLAN Group failed validation."),
                _("Review the VLAN Group details and try again."),
            ),
        }
        if exc.object_type in details:
            label, reason, guidance = details[exc.object_type]
            feedback.update({
                "object_type": label,
                "identifier": identifiers.get(exc.object_type),
                "reason": reason,
                "guidance": guidance,
            })

    return feedback


def review_value(value):
    """Normalize validated values without using translated display labels."""
    if isinstance(value, Model):
        return {
            "model": value._meta.label_lower,
            "pk": str(value.pk),
            "revision": value.__dict__.get("last_updated"),
            "attributes": {
                name: value.__dict__[name]
                for name in ("name", "slug", "vid", "app_label", "model", "status")
                if name in value.__dict__
            },
        }
    if isinstance(value, QuerySet):
        return sorted((review_value(item) for item in value), key=lambda item: (item["model"], item["pk"]))
    if isinstance(value, (list, tuple)):
        return [review_value(item) for item in value]
    if isinstance(value, dict):
        return {key: review_value(item) for key, item in value.items()}
    if isinstance(value, (IPNetwork, IPAddress)):
        return str(value)
    if all(hasattr(value, attr) for attr in ("lower", "upper", "bounds", "isempty")):
        return {"lower": value.lower, "upper": value.upper, "bounds": value.bounds, "empty": value.isempty}
    return value


def review_form_values(form):
    """Include only validated, visible fields, keyed by native field names."""
    if form is None:
        return None
    return {
        name: review_value(form.cleaned_data[name])
        for name, field in form.fields.items()
        if not field.widget.is_hidden and name in form.cleaned_data
    }


def visible_related_object(model, pk, user):
    """Resolve related objects only through native view permissions."""
    if model is None or pk is None:
        return None

    manager = model.objects
    if not hasattr(manager, "restrict"):
        return None

    return manager.restrict(user, "view").filter(pk=pk).first()


def duplicate_prefix_details(prefixes, user, include_vrf=False):
    """Prepare permission-filtered display rows and review identities."""
    rows = []
    identities = []
    contexts = set()

    for prefix in prefixes.order_by("pk"):
        contexts.add(
            prefix.vrf_id if include_vrf
            else (prefix.scope_type_id, prefix.scope_id)
        )
        scope = None
        vrf = None

        if prefix.scope_type_id and prefix.scope_id:
            scope = visible_related_object(
                prefix.scope_type.model_class(),
                prefix.scope_id,
                user,
            )

        if include_vrf and prefix.vrf_id:
            vrf = visible_related_object(
                Prefix._meta.get_field("vrf").remote_field.model,
                prefix.vrf_id,
                user,
            )

        rows.append({
            "prefix": str(prefix.prefix),
            "url": prefix.get_absolute_url(),
            "scope": str(scope) if scope is not None else "\u2014",
            "vrf": (
                str(vrf) if vrf is not None
                else _("Global") if prefix.vrf_id is None
                else "\u2014"
            ),
        })

        identities.append({
            "prefix": review_value(prefix),
            "scope": review_value(scope),
            "vrf": review_value(vrf),
            "scope_label": str(scope) if scope is not None else None,
            "vrf_label": str(vrf) if vrf is not None else None,
        })

    return rows, identities, len(contexts)


class HomeView(LoginRequiredMixin, TemplateView):
    """Display the authenticated provisional DocFlow page."""

    template_name = "netbox_docflow/home.html"


class NetworkDocumentationView(LoginRequiredMixin, PermissionRequiredMixin, TemplateView):
    """Preview and create Prefix objects using native NetBox forms."""

    permission_required = "ipam.add_prefix"
    template_name = "netbox_docflow/network_documentation.html"
    http_method_names = ["get", "post", "head", "options"]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = NetworkDocumentationPreviewForm(user=self.request.user)
        return context

    def post(self, request, *args, **kwargs):
        submitted = request.POST
        refresh = submitted.get("_refresh_vlan")
        if refresh in ("scope_type", "scope", "vlan_group", "create_vlan", "create_group"):
            if request.headers.get("HX-Target") != "docflow_vlan_fields":
                raise PermissionDenied(_("Invalid field refresh."))
            submitted = submitted.copy()
            for key in ("_preview", "_confirm_preview", "_create_prefix", "_review_token", "_acknowledge_warnings", "vlan_vid"):
                submitted.pop(key, None)
            if refresh in ("scope_type", "scope", "vlan_group", "create_group"):
                if refresh != "create_group":
                    submitted.pop("create_group", None)
                for key in list(submitted):
                    if key.startswith("new_group-"):
                        submitted.pop(key, None)
                submitted.pop("create_vlan", None)
                for key in list(submitted):
                    if key.startswith("new_vlan-"):
                        submitted.pop(key, None)
            if refresh in ("scope_type", "scope", "create_group"):
                submitted.pop("vlan_group", None)
            if refresh == "scope_type":
                submitted.pop("scope", None)
            return render(request, "netbox_docflow/network_documentation_refresh.html", {
                "form": NetworkDocumentationPreviewForm(user=request.user, submitted=submitted),
                "refresh_scope": refresh == "scope_type",
            })
        creating = "_create_prefix" in request.POST
        if creating and request.headers.get("HX-Target"):
            raise PermissionDenied(_("Creation requires a full form submission."))
        confirming = creating or "_confirm_preview" in request.POST
        checking = confirming or "_preview" in request.POST
        context = {
            "form": NetworkDocumentationPreviewForm(
                user=request.user, submitted=request.POST, validate=checking
            ),
            "checked": checking,
        }
        if checking:
            # Preview validates input without persisting objects.
            # Native object-level creation permissions are enforced
            # during transactional persistence.
            form = context["form"]
            # PostgreSQL read-only transaction prevents accidental database
            # writes during native model validation on the default connection.
            if connection.vendor != "postgresql" or connection.in_atomic_block:
                logger.warning(
                    "DocFlow validation unavailable: vendor=%s, atomic=%s",
                    connection.vendor,
                    connection.in_atomic_block,
                )
                context["preview_unavailable"] = True
                # Do not render a bound form whose errors trigger validation.
                context["form"] = NetworkDocumentationPreviewForm(
                    user=request.user, submitted=request.POST
                )
            else:
                with transaction.atomic():
                    with connection.cursor() as cursor:
                        if not creating:
                            cursor.execute("SET TRANSACTION READ ONLY")
                    valid = form.is_valid()
                    if valid:
                        candidate = form.instance
                        visible = Prefix.objects.restrict(request.user, "view")
                        exact = visible.filter(prefix=str(candidate.prefix))
                        same_vrf = exact.filter(vrf_id=candidate.vrf_id)
                        same_scope = same_vrf.filter(
                            scope_type_id=candidate.scope_type_id,
                            scope_id=candidate.scope_id,
                        )
                        warnings = []
                        information = []
                        warning_codes = []
                        information_codes = []
                        if same_scope.exists():
                            warning_codes.append("duplicate_same_scope")
                            warnings.append(
                                _("This prefix already exists in the same VRF and scope.")
                            )
                        duplicate_details = {}

                        different_scope = same_vrf.exclude(
                            scope_type_id=candidate.scope_type_id,
                            scope_id=candidate.scope_id,
                        )
                        scope_rows, scope_identities, scope_count = duplicate_prefix_details(
                            different_scope, request.user
                        )

                        if scope_rows:
                            warning_codes.append("duplicate_different_scope")

                            warnings.append(
                                _("This prefix already exists in the same VRF under a different scope.")
                                if scope_count == 1
                                else _("This prefix already exists in the same VRF under different scopes.")
                            )

                            context["duplicate_scope_rows"] = scope_rows
                            duplicate_details["different_scope"] = scope_identities

                        other_vrf = exact.exclude(vrf_id=candidate.vrf_id)
                        vrf_rows, vrf_identities, vrf_count = duplicate_prefix_details(
                            other_vrf, request.user, include_vrf=True
                        )

                        if vrf_rows:
                            information_codes.append("duplicate_other_vrf")

                            information.append(
                                _("This prefix also exists in another VRF.")
                                if vrf_count == 1
                                else _("This prefix also exists in other VRFs.")
                            )

                            context["duplicate_vrf_rows"] = vrf_rows
                            duplicate_details["other_vrf"] = vrf_identities

                        context["prefix_warnings"] = warnings
                        context["prefix_information"] = information
                        context["preview_valid"] = True
                        context["canonical_prefix"] = str(candidate.prefix)
                        # Snapshot of validated core values, not an execution token.
                        # Use cleaned, permission-filtered selections, never raw POST.
                        cleaned = form.cleaned_data
                        scope = cleaned.get("scope")
                        scope_type = cleaned.get("scope_type")
                        tags = cleaned.get("tags")
                        confirmation_rows = [
                            (_("Prefix"), str(candidate.prefix)),
                            (_("Status"), candidate.get_status_display()),
                            (_("VRF"), str(cleaned["vrf"]) if cleaned.get("vrf") else _("Global")),
                            (_("Scope type"), str(scope_type) if scope_type else None),
                            (_("Scope"), str(scope) if scope else None),
                            (_("VLAN Group"), str(cleaned["vlan_group"]) if cleaned.get("vlan_group") else None),
                            (_("VLAN (reuse)"), str(candidate.vlan) if candidate.vlan_id else None),
                            (_("Role"), str(cleaned["role"]) if cleaned.get("role") else None),
                            (_("Tenant group"), str(cleaned["tenant_group"]) if cleaned.get("tenant_group") else None),
                            (_("Tenant"), str(cleaned["tenant"]) if cleaned.get("tenant") else None),
                            (_("Description"), cleaned.get("description") or "—"),
                            (_("Is a pool"), _("Yes") if cleaned.get("is_pool") else _("No")),
                            (_("Mark utilized"), _("Yes") if cleaned.get("mark_utilized") else _("No")),
                            (_("Tags"), ", ".join(str(tag) for tag in tags) if tags is not None else "—"),
                            (_("Comments"), cleaned.get("comments") or "—"),
                            (_("Changelog message"), cleaned.get("changelog_message") or "—"),
                        ]
                        row_keys = ["prefix", "status", "vrf", "scope_type", "scope", "vlan_group", "vlan", "role", "tenant_group", "tenant", "description", "is_pool", "mark_utilized", "tags", "comments", "changelog_message"]
                        custom_field_values = {}

                        def capture_custom_field(form, name, value):
                            if name not in form.custom_fields:
                                return
                            field = form.fields[name]
                            custom_field_values[len(confirmation_rows)] = {
                                "field": field.model,
                                "value": value,
                            }

                        custom_start = len(confirmation_rows)
                        # Summarize only visible form custom fields, never hidden
                        # instance values or raw submitted data.
                        for name in form.custom_fields:
                            field = form.fields.get(name)
                            if field is None or field.widget.is_hidden or name not in cleaned:
                                continue
                            value = cleaned[name]
                            capture_custom_field(form, name, value)
                            if hasattr(value, "all"):
                                value = ", ".join(str(item) for item in value)
                            row_keys.append(name)
                            confirmation_rows.append(
                                (str(field.label), "—" if value is None or value == "" else str(value))
                            )

                        custom_end = len(confirmation_rows)
                        group_start = custom_end
                        group_display_values = {}

                        if form.group_form is not None:
                            row_keys.append("_action")
                            confirmation_rows.append((_("VLAN Group action"), _("Create new VLAN Group")))
                            for name, field in form.group_form.fields.items():
                                if name in ("scope_type", "scope") or field.widget.is_hidden or not field.label or name not in form.group_form.cleaned_data:
                                    continue
                                value = form.group_form.cleaned_data[name]
                                capture_custom_field(form.group_form, name, value)
                                if name == "vid_ranges":
                                    group_display_values[
                                        len(confirmation_rows) - group_start
                                    ] = format_vlan_id_ranges(
                                        form.group_form.instance.vid_ranges
                                    )
                                if hasattr(value, "all"):
                                    value = ", ".join(str(item) for item in value)
                                row_keys.append(name)
                                confirmation_rows.append((str(field.label), str(value) if value is not None else "—"))
                        group_end = len(confirmation_rows)
                        vlan_start = group_end

                        if form.vlan_form is not None:
                            row_keys.append("_action")
                            confirmation_rows.append((_("VLAN action"), _("Create new VLAN")))
                            for name, field in form.vlan_form.fields.items():
                                if name in ("group", "site") or field.widget.is_hidden or not field.label or name not in form.vlan_form.cleaned_data:
                                    continue
                                value = form.vlan_form.cleaned_data[name]
                                capture_custom_field(form.vlan_form, name, value)
                                if hasattr(value, "all"):
                                    value = ", ".join(str(item) for item in value)
                                row_keys.append(name)
                                confirmation_rows.append((str(field.label), "—" if value is None or value == "" else str(value)))

                        vlan_end = len(confirmation_rows)

                        context["confirmation_rows"] = confirmation_rows
                        rows = context["confirmation_rows"]

                        context["confirmation_sections"] = [
                            {
                                "key": "prefix",
                                "title": _("Prefix"),
                                "icon": "mdi-ip-network-outline",
                                "rows": [rows[i] for i in (0, 1, 7, 10, 11, 12, 13)],
                                "row_keys": [row_keys[i] for i in (0, 1, 7, 10, 11, 12, 13)],
                            },
                            {
                                "key": "network_context",
                                "title": _("Network Context"),
                                "icon": "mdi-lan",
                                "rows": rows[2:5],
                                "row_keys": row_keys[2:5],
                            },
                            {
                                "key": "tenancy",
                                "title": _("Tenancy"),
                                "icon": "mdi-domain",
                                "rows": rows[8:10],
                                "row_keys": row_keys[8:10],
                            },
                            {
                                "key": "vlan_assignment",
                                "title": _("VLAN Assignment"),
                                "icon": "mdi-layers-outline",
                                "rows": rows[5:7],
                                "row_keys": row_keys[5:7],
                            },
                        ]

                        for key, title, icon, start, end in (
                            ("new_vlan_group", _("New VLAN Group"), "mdi-folder-plus-outline", group_start, group_end),
                            ("new_vlan", _("New VLAN"), "mdi-layers-plus", vlan_start, vlan_end),
                            ("custom_fields", _("Custom Fields"), "mdi-form-textbox", custom_start, custom_end),
                        ):
                            if start < end:
                                context["confirmation_sections"].append({
                                    "key": key,
                                    "title": title,
                                    "icon": icon,
                                    "rows": rows[start:end],
                                    "row_keys": row_keys[start:end],
                                    "custom_field_values": {
                                        index - start: custom_field_values[index]
                                        for index in range(start, end)
                                        if index in custom_field_values
                                    },
                                    "display_values": group_display_values if key == "new_vlan_group" else {},
                                })

                        context["confirmation_sections"].append({
                            "key": "additional_information",
                            "title": _("Additional Information"),
                            "icon": "mdi-information-outline",
                            "rows": rows[14:16],
                            "row_keys": row_keys[14:16],
                        })

                        context["objects_to_create"] = []

                        if form.group_form is not None:
                            context["objects_to_create"].append((
                                "vlan_group",
                                _("VLAN Group"),
                                str(form.group_form.cleaned_data.get("name") or ""),
                            ))

                        if form.vlan_form is not None:
                            context["objects_to_create"].append((
                                "vlan",
                                _("VLAN"),
                                str(form.vlan_form.cleaned_data.get("name") or ""),
                            ))

                        context["objects_to_create"].append((
                            "prefix",
                            _("Prefix"),
                            str(candidate.prefix),
                        ))

                        # Presentation-only refinements.
                        for section in context["confirmation_sections"]:
                            key = section["key"]
                            custom_values = section.pop("custom_field_values", {})
                            display_rows = []
                            rendered_rows = []

                            for index, (label, value) in enumerate(section["rows"]):
                                field_key = section["row_keys"][index]
                                value = section.get("display_values", {}).get(index, value)
                                if key == "new_vlan_group":
                                    if field_key == "_action":
                                        continue

                                elif key == "new_vlan":
                                    if field_key == "_action":
                                        continue

                                if key in ("new_vlan_group", "new_vlan"):
                                    if not label:
                                        continue

                                if key == "prefix" and field_key == "role":
                                    if cleaned.get("role") is None:
                                        value = "\u2014"

                                if key == "vlan_assignment" and field_key == "vlan":
                                    label = _("VLAN")

                                if key == "vlan_assignment":
                                    if field_key == "vlan_group" and form.group_form is not None:
                                        value = _("%(name)s (new)") % {"name": form.group_form.cleaned_data["name"]}

                                    if field_key == "vlan" and form.vlan_form is not None:
                                        vlan_data = form.vlan_form.cleaned_data
                                        value = _("%(vid)s — %(name)s (new)") % {"vid": vlan_data["vid"], "name": vlan_data["name"]}

                                if key == "new_vlan" and field_key == "status":
                                    value = form.vlan_form.instance.get_status_display()

                                if (
                                    value is None
                                    or value == ""
                                ):
                                    value = "\u2014"

                                display_rows.append((label, value))
                                rendered_rows.append({
                                    "label": label,
                                    "value": value,
                                    "custom": custom_values.get(index),
                                })

                            section["rows"] = display_rows
                            section["display_rows"] = rendered_rows

                        # Bind the review to submitted inputs and validated state.
                        # The signed token contains only a digest, not form data.
                        controls = {"csrfmiddlewaretoken", "_preview", "_confirm_preview",
                                    "_review_token", "_acknowledge_warnings", "_create_prefix"}
                        inputs = sorted((key, values) for key, values in request.POST.lists()
                                        if key not in controls)
                        snapshot = {
                            "user": str(request.user.pk),
                            "session": request.session.session_key,
                            "inputs": inputs,
                            "validated": review_form_values(form),
                            "new_group_validated": review_form_values(form.group_form),
                            "new_vlan_validated": review_form_values(form.vlan_form),
                            "prefix": str(candidate.prefix),
                            "status": candidate.status,
                            "group_ranges": review_value(form.group_form.instance.vid_ranges) if form.group_form is not None else None,
                            "custom": candidate.custom_field_data,
                            "vlan_id": candidate.vlan_id,
                            "new_group_custom": form.group_form.instance.custom_field_data if form.group_form is not None else None,
                            "new_group_fields": sorted(form.group_form.fields) if form.group_form is not None else [],
                            "new_vlan_custom": form.vlan_form.instance.custom_field_data if form.vlan_form is not None else None,
                            "new_vlan_fields": sorted(form.vlan_form.fields) if form.vlan_form is not None else [],
                            "warnings": warning_codes,
                            "information": information_codes,
                            "duplicate_details": duplicate_details,
                            "fields": sorted(form.fields),
                        }
                        digest = review_digest(snapshot, encoder=DjangoJSONEncoder)
                        owner = salted_hmac(
                            "netbox_docflow.review_owner",
                            review_digest({
                                "user": snapshot["user"],
                                "session": snapshot["session"],
                            }),
                            algorithm="sha256",
                        ).hexdigest()
                        if confirming:
                            review_status, _review = review_token_status(
                                request.POST.get("_review_token", ""),
                                digest,
                                owner=owner,
                            )
                            if review_status != "valid":
                                feedback = {
                                    "expired": (
                                        _("Confirmation expired"),
                                        _("The confirmation has expired after 60 minutes."),
                                    ),
                                    "changed": (
                                        _("Data changed"),
                                        _("Relevant data has changed since your last review."),
                                    ),
                                    "invalid": (
                                        _("Confirmation no longer valid"),
                                        _("The previous confirmation is no longer valid."),
                                    ),
                                }
                                title, detail = feedback[review_status]
                                context["confirmation_feedback"] = {
                                    "level": "warning",
                                    "title": title,
                                    "detail": detail,
                                    "outcome": _("No objects have been created."),
                                    "guidance": _("The summary has been refreshed. Review it before continuing."),
                                }
                            else:
                                # Keep the original operation identity and expiry.
                                # This is NOT a consumed execution receipt.
                                if warning_codes and request.POST.getlist("_acknowledge_warnings") != ["1"]:
                                    context["acknowledgement_error"] = _(
                                        "Review and acknowledge the warnings below before creating the objects."
                                    )
                                else:
                                    if creating:
                                        identifiers = {
                                            "prefix": str(candidate.prefix),
                                            "vlan": (
                                                str(form.vlan_form.cleaned_data["vid"])
                                                if form.vlan_form is not None else None
                                            ),
                                            "vlan_group": (
                                                str(form.group_form.cleaned_data["name"])
                                                if form.group_form is not None else None
                                            ),
                                        }
                                        try:
                                            obj = save_validated_prefix(form, request.user)
                                        except (ValidationError, IntegrityError, PermissionDenied, AbortRequest, PermissionsViolation) as exc:
                                            clear_events.send(sender=self)
                                            context["confirmation_feedback"] = creation_failure_feedback(
                                                exc, identifiers
                                            )
                                            # Database rollback does not restore Python model instances.
                                            # Rebuild the edit form without reusing mutated instances.
                                            context["form"] = NetworkDocumentationPreviewForm(
                                                user=request.user,
                                                submitted=request.POST,
                                            )
                                        else:
                                            messages.success(request, _("Prefix created: %(prefix)s") % {"prefix": str(obj.prefix)})
                                            return redirect(obj.get_absolute_url())
                                    else:
                                        context["confirmation_checked"] = True
                                context["review_token"] = request.POST["_review_token"]
                        if "review_token" not in context:
                            context["review_token"] = issue_review_token(digest, owner=owner)
                    if not valid:
                        if (
                            has_invalid_object_selection(form)
                            or has_restricted_duplicate(form, request.user)
                        ):
                            context["form"] = NetworkDocumentationPreviewForm(
                                user=request.user, submitted=request.POST
                            )
                            context.update(validation_feedback(
                                form,
                                context["form"],
                            ))
                        else:
                            context["form"] = form
                            context["native_validation_errors"] = True
        if request.headers.get("HX-Target") == "form_fields":
            return render(request, "netbox_docflow/network_documentation_fields.html", context)
        return render(request, self.template_name, context)
