"""Views for NetBox DocFlow."""

from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import TemplateView

from .forms import NetworkDocumentationPreviewForm


class HomeView(LoginRequiredMixin, TemplateView):
    """Display the authenticated provisional DocFlow page."""

    template_name = "netbox_docflow/home.html"


class NetworkDocumentationView(LoginRequiredMixin, PermissionRequiredMixin, TemplateView):
    """Display an authorized, non-writing interface preview."""

    permission_required = "ipam.add_prefix"
    template_name = "netbox_docflow/network_documentation.html"
    http_method_names = ["get", "head", "options"]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = NetworkDocumentationPreviewForm()
        return context
