"""Views for NetBox DocFlow."""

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

from .forms import NetworkDocumentationPreviewForm
from .creation import save_validated_prefix
from .review import issue_review_token, review_digest, verified_review_token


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
                raise PermissionDenied("Invalid field refresh.")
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
            raise PermissionDenied("Creation requires a full form submission.")
        confirming = creating or "_confirm_preview" in request.POST
        checking = confirming or "_preview" in request.POST
        context = {
            "form": NetworkDocumentationPreviewForm(
                user=request.user, submitted=request.POST, validate=checking
            ),
            "checked": checking,
        }
        if checking:
            # Until constrained creation can be evaluated without persistence,
            # fail closed. Native unrestricted grants remain eligible.
            request.user.get_all_permissions()
            constraints = getattr(request.user, "_object_perm_cache", {}).get(
                "ipam.add_prefix", ()
            )
            if not request.user.is_superuser and not any(
                constraint is None or constraint == {} for constraint in constraints
            ):
                raise PermissionDenied("Constrained creation preview is not yet supported.")

            form = context["form"]
            # PostgreSQL read-only transaction prevents accidental database
            # writes during native model validation on the default connection.
            if connection.vendor != "postgresql" or connection.in_atomic_block:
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
                        if same_scope.exists():
                            warnings.append(
                                "This prefix already exists in the same VRF and scope."
                            )
                        if same_vrf.exclude(
                            scope_type_id=candidate.scope_type_id,
                            scope_id=candidate.scope_id,
                        ).exists():
                            warnings.append(
                                "This prefix already exists in the same VRF but a different scope."
                            )
                        if exact.exclude(vrf_id=candidate.vrf_id).exists():
                            information.append("This prefix also exists in another VRF.")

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
                        context["confirmation_rows"] = [
                            ("Prefix", str(candidate.prefix)),
                            ("Status", candidate.get_status_display()),
                            ("VRF", str(cleaned["vrf"]) if cleaned.get("vrf") else "Global"),
                            ("Scope type", str(scope_type) if scope_type else "None"),
                            ("Scope", str(scope) if scope else "None"),
                            ("VLAN Group", str(cleaned["vlan_group"]) if cleaned.get("vlan_group") else "None"),
                            ("VLAN (reuse)", str(candidate.vlan) if candidate.vlan_id else "None"),
                            ("Role", str(cleaned["role"]) if cleaned.get("role") else "None"),
                            ("Tenant group", str(cleaned["tenant_group"]) if cleaned.get("tenant_group") else "None"),
                            ("Tenant", str(cleaned["tenant"]) if cleaned.get("tenant") else "None"),
                            ("Description", cleaned.get("description") or "—"),
                            ("Is a pool", "Yes" if cleaned.get("is_pool") else "No"),
                            ("Mark utilized", "Yes" if cleaned.get("mark_utilized") else "No"),
                            ("Tags", ", ".join(str(tag) for tag in tags) if tags is not None else "—"),
                            ("Comments", cleaned.get("comments") or "—"),
                            ("Changelog message", cleaned.get("changelog_message") or "—"),
                        ]
                        custom_start = len(context["confirmation_rows"])
                        # Summarize only visible form custom fields, never hidden
                        # instance values or raw submitted data.
                        for name in form.custom_fields:
                            field = form.fields.get(name)
                            if field is None or field.widget.is_hidden or name not in cleaned:
                                continue
                            value = cleaned[name]
                            if hasattr(value, "all"):
                                value = ", ".join(str(item) for item in value)
                            context["confirmation_rows"].append(
                                (str(field.label), "—" if value is None or value == "" else str(value))
                            )

                        custom_end = len(context["confirmation_rows"])
                        group_start = custom_end

                        if form.group_form is not None:
                            context["confirmation_rows"].append(("VLAN Group action", "Create new VLAN Group"))
                            for name, field in form.group_form.fields.items():
                                if name in ("scope_type", "scope") or field.widget.is_hidden or not field.label or name not in form.group_form.cleaned_data:
                                    continue
                                value = form.group_form.cleaned_data[name]
                                if hasattr(value, "all"):
                                    value = ", ".join(str(item) for item in value)
                                context["confirmation_rows"].append((f"VLAN Group — {field.label}", str(value) if value is not None else "—"))
                        group_end = len(context["confirmation_rows"])
                        vlan_start = group_end

                        if form.vlan_form is not None:
                            context["confirmation_rows"].append(("VLAN action", "Create new VLAN"))
                            for name, field in form.vlan_form.fields.items():
                                if name in ("group", "site") or field.widget.is_hidden or name not in form.vlan_form.cleaned_data:
                                    continue
                                value = form.vlan_form.cleaned_data[name]
                                if hasattr(value, "all"):
                                    value = ", ".join(str(item) for item in value)
                                context["confirmation_rows"].append((f"VLAN — {field.label}", "—" if value is None or value == "" else str(value)))

                        vlan_end = len(context["confirmation_rows"])
                        rows = context["confirmation_rows"]

                        context["confirmation_sections"] = [
                            {
                                "title": "Prefix",
                                "icon": "mdi-ip-network-outline",
                                "rows": [rows[i] for i in (0, 1, 7, 10, 11, 12, 13)],
                            },
                            {
                                "title": "Network Context",
                                "icon": "mdi-lan",
                                "rows": rows[2:5],
                            },
                            {
                                "title": "Tenancy",
                                "icon": "mdi-domain",
                                "rows": rows[8:10],
                            },
                            {
                                "title": "VLAN Assignment",
                                "icon": "mdi-layers-outline",
                                "rows": rows[5:7],
                            },
                        ]

                        for title, icon, start, end in (
                            ("New VLAN Group", "mdi-folder-plus-outline", group_start, group_end),
                            ("New VLAN", "mdi-layers-plus", vlan_start, vlan_end),
                            ("Custom Fields", "mdi-form-textbox", custom_start, custom_end),
                        ):
                            if start < end:
                                context["confirmation_sections"].append({
                                    "title": title,
                                    "icon": icon,
                                    "rows": rows[start:end],
                                })

                        context["confirmation_sections"].append({
                            "title": "Additional Information",
                            "icon": "mdi-information-outline",
                            "rows": rows[14:16],
                        })

                        context["objects_to_create"] = []

                        if form.group_form is not None:
                            context["objects_to_create"].append((
                                "VLAN Group",
                                str(form.group_form.cleaned_data.get("name") or ""),
                            ))

                        if form.vlan_form is not None:
                            context["objects_to_create"].append((
                                "VLAN",
                                str(form.vlan_form.cleaned_data.get("name") or ""),
                            ))

                        context["objects_to_create"].append((
                            "Prefix",
                            str(candidate.prefix),
                        ))

                        # Presentation-only refinements.
                        for section in context["confirmation_sections"]:
                            title = section["title"]
                            display_rows = []

                            for label, value in section["rows"]:
                                if title == "New VLAN Group":
                                    if label == "VLAN Group action":
                                        continue
                                    label = label.removeprefix("VLAN Group \u2014 ")

                                elif title == "New VLAN":
                                    if label == "VLAN action":
                                        continue
                                    label = label.removeprefix("VLAN \u2014 ")

                                if title in ("New VLAN Group", "New VLAN"):
                                    if not label or label == "None":
                                        continue

                                if title == "Prefix" and label == "Role":
                                    if cleaned.get("role") is None:
                                        value = "\u2014"

                                if label == "VLAN (reuse)":
                                    label = "VLAN"

                                if title == "VLAN Assignment":
                                    if label == "VLAN Group" and form.group_form is not None:
                                        value = f'{form.group_form.cleaned_data["name"]} (new)'

                                    if label == "VLAN" and form.vlan_form is not None:
                                        vlan_data = form.vlan_form.cleaned_data
                                        value = f'{vlan_data["vid"]} \u2014 {vlan_data["name"]} (new)'

                                if title == "New VLAN" and label == "Status":
                                    value = form.vlan_form.instance.get_status_display()

                                if title == "New VLAN Group" and label == "VLAN IDs":
                                    ranges = form.group_form.instance.vid_ranges
                                    if ranges is not None:
                                        formatted = []
                                        for interval in ranges:
                                            lower = interval.lower
                                            upper = interval.upper

                                            if lower is None or upper is None:
                                                formatted.append(str(interval))
                                                continue

                                            first = lower if interval.lower_inc else lower + 1
                                            last = upper if interval.upper_inc else upper - 1

                                            formatted.append(
                                                str(first) if first == last
                                                else f"{first}-{last}"
                                            )

                                        value = ", ".join(formatted)

                                if (
                                    value is None
                                    or value == ""
                                    or (
                                        value == "None"
                                        and title in (
                                            "Network Context",
                                            "Tenancy",
                                            "VLAN Assignment",
                                        )
                                    )
                                ):
                                    value = "\u2014"

                                display_rows.append((label, value))

                            section["rows"] = display_rows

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
                            "rows": context["confirmation_rows"],
                            "custom": candidate.custom_field_data,
                            "vlan_id": candidate.vlan_id,
                            "new_group_custom": form.group_form.instance.custom_field_data if form.group_form is not None else None,
                            "new_group_fields": sorted(form.group_form.fields) if form.group_form is not None else [],
                            "new_vlan_custom": form.vlan_form.instance.custom_field_data if form.vlan_form is not None else None,
                            "new_vlan_fields": sorted(form.vlan_form.fields) if form.vlan_form is not None else [],
                            "warnings": warnings,
                            "information": information,
                            "fields": sorted(form.fields),
                        }
                        digest = review_digest(snapshot, encoder=DjangoJSONEncoder)
                        if confirming:
                            previous = verified_review_token(request.POST.get("_review_token", ""), digest)
                            if previous is None:
                                context["confirmation_error"] = (
                                    "Preview expired or data changed. Review the refreshed preview and confirm again."
                                )
                            else:
                                # Keep the original operation identity and expiry.
                                # This is NOT a consumed execution receipt.
                                if warnings and request.POST.getlist("_acknowledge_warnings") != ["1"]:
                                    context["confirmation_error"] = "Acknowledge the warnings before confirming."
                                else:
                                    if creating:
                                        try:
                                            obj = save_validated_prefix(form, request.user)
                                        except (ValidationError, IntegrityError, PermissionDenied, AbortRequest, PermissionsViolation):
                                            clear_events.send(sender=self)
                                            context["confirmation_error"] = "Creation failed. No objects were saved by this operation. Review the current data and permissions."
                                        else:
                                            messages.success(request, "Prefix created: " + str(obj.prefix))
                                            return redirect(obj.get_absolute_url())
                                    else:
                                        context["confirmation_checked"] = True
                                context["review_token"] = request.POST["_review_token"]
                        if "review_token" not in context:
                            context["review_token"] = issue_review_token(digest)
                    # Native errors can include details about inaccessible
                    # existing objects. Only expose those errors to superusers.
                    if form.errors and not request.user.is_superuser:
                        context["restricted_error"] = True
                        context["form"] = NetworkDocumentationPreviewForm(
                            user=request.user, submitted=request.POST
                        )
        if request.headers.get("HX-Target") == "form_fields":
            return render(request, "netbox_docflow/network_documentation_fields.html", context)
        return render(request, self.template_name, context)
