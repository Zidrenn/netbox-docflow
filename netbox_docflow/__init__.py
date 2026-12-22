
"""NetBox DocFlow plugin configuration."""

from django.utils.translation import gettext_lazy as _

from importlib.metadata import version

from netbox.plugins import PluginConfig


class NetBoxDocFlowConfig(PluginConfig):
    name = "netbox_docflow"
    verbose_name = "NetBox DocFlow"
    description = _("Network documentation workflows for NetBox.")
    version = version("netbox-docflow")
    base_url = "docflow"

    min_version = "4.4.9"
    max_version = "4.7.7"

    required_settings = []
    default_settings = {}


config = NetBoxDocFlowConfig
