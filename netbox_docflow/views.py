"""Views for NetBox DocFlow."""

from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.shortcuts import render
from django.views.generic import TemplateView

from .forms import NetworkDocumentationPreviewForm
from .validation import strict_cidr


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
        context = {
            "form": NetworkDocumentationPreviewForm(user=request.user, submitted=request.POST),
            "checked": "_check_cidr" in request.POST,
        }
        if context["checked"]:
            try:
                context["canonical_prefix"] = strict_cidr(request.POST.get("prefix", ""))
            except ValueError as exc:
                context["cidr_error"] = str(exc)
        if request.headers.get("HX-Target") == "form_fields":
            return render(request, "netbox_docflow/network_documentation_fields.html", context)
        return render(request, self.template_name, context)
