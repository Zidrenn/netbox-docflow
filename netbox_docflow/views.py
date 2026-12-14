"""Views for NetBox DocFlow."""

from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.shortcuts import render
from django.db import connection, transaction
from django.core.exceptions import PermissionDenied
from ipam.models import Prefix
from django.views.generic import TemplateView

from .forms import NetworkDocumentationPreviewForm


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
        checking = "_preview" in request.POST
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
                        duplicate = Prefix.objects.filter(
                            prefix=str(candidate.prefix),
                            vrf_id=candidate.vrf_id,
                            scope_type_id=candidate.scope_type_id,
                            scope_id=candidate.scope_id,
                        ).exists()
                        if duplicate:
                            form.add_error("prefix", "This prefix cannot be created in the selected context.")
                        else:
                            context["preview_valid"] = True
                            context["canonical_prefix"] = str(candidate.prefix)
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
