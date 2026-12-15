
"""NetBox DocFlow plugin configuration."""

from importlib.metadata import version

from netbox.plugins import PluginConfig


class NetBoxDocFlowConfig(PluginConfig):
    name = "netbox_docflow"
    verbose_name = "NetBox DocFlow"
    description = "Network documentation workflows for NetBox."
    version = version("netbox-docflow")
    base_url = "docflow"

    min_version = "4.4.9"
    max_version = "4.4.9"

    required_settings = []
    default_settings = {"experimental_prefix_creation": False}


config = NetBoxDocFlowConfig
