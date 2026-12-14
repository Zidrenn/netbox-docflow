"""URL configuration for NetBox DocFlow."""

from django.urls import path

from . import views


app_name = "netbox_docflow"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("network-documentation/", views.NetworkDocumentationView.as_view(), name="network_documentation"),
]
