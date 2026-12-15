"""Views for NetBox DocFlow."""

from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.shortcuts import render
from django.db import connection, transaction
from django.core.exceptions import PermissionDenied
from django.core import signing
from django.core.serializers.json import DjangoJSONEncoder
from ipam.models import Prefix
from django.views.generic import TemplateView

from .forms import NetworkDocumentationPreviewForm
from .review import matches_review, new_review_id, review_digest


class HomeView(LoginRequiredMixin, TemplateView):
    """Display the authenticated provisional DocFlow page."""

    template_name = "netbox_docflow/home.html"


class NetworkDocumentationView(LoginRequiredMixin, PermissionRequiredMixin, TemplateView):
    """Display native fields and check CIDR syntax without saving."""

    permission_required = "ipam.add_prefix"
    template_name = "netbox_docflow/network_documentation.html"
    http_method_names = ["get", "post", "head", "options"]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = NetworkDocumentationPreviewForm(user=self.request.user)
        return context

    def post(self, request, *args, **kwargs):
        confirming = "_confirm_preview" in request.POST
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
                                "A prefix with the same CIDR, VRF and scope already exists. "
                                "Explicit acknowledgement will be required before creation."
                            )
                        if same_vrf.exclude(
                            scope_type_id=candidate.scope_type_id,
                            scope_id=candidate.scope_id,
                        ).exists():
                            warnings.append(
                                "This prefix already exists in the same VRF in a different scope. "
                                "Explicit acknowledgement will be required before creation."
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

                        # Bind the review to submitted inputs and validated state.
                        # The signed token contains only a digest, not form data.
                        controls = {"csrfmiddlewaretoken", "_preview", "_confirm_preview",
                                    "_review_token", "_acknowledge_warnings"}
                        inputs = sorted((key, values) for key, values in request.POST.lists()
                                        if key not in controls)
                        snapshot = {
                            "user": str(request.user.pk),
                            "session": request.session.session_key,
                            "inputs": inputs,
                            "rows": context["confirmation_rows"],
                            "custom": candidate.custom_field_data,
                            "warnings": warnings,
                            "information": information,
                            "fields": sorted(form.fields),
                        }
                        digest = review_digest(snapshot, encoder=DjangoJSONEncoder)
                        salt = "netbox_docflow.prefix_review.v2"
                        review = {"id": new_review_id(), "digest": digest}
                        if confirming:
                            try:
                                previous = signing.loads(
                                    request.POST.get("_review_token", ""),
                                    salt=salt, max_age=900
                                )
                            except signing.BadSignature:
                                previous = None
                            if not matches_review(previous, digest):
                                context["confirmation_error"] = (
                                    "Preview expired or data changed. Review the refreshed preview and confirm again."
                                )
                            else:
                                # Keep the original operation identity and expiry.
                                # This is NOT a consumed execution receipt.
                                review = previous
                                if warnings and request.POST.getlist("_acknowledge_warnings") != ["1"]:
                                    context["confirmation_error"] = "Acknowledge the warnings before confirming."
                                else:
                                    context["confirmation_checked"] = True
                                context["review_token"] = request.POST["_review_token"]
                        if "review_token" not in context:
                            context["review_token"] = signing.dumps(review, salt=salt)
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
