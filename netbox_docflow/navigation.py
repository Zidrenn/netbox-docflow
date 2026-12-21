"""Native NetBox navigation for DocFlow."""

from django.utils.translation import gettext_lazy as _

from netbox.plugins import PluginMenu, PluginMenuItem


menu = PluginMenu(
    label="DocFlow",
    groups=(
        (
            _("General"),
            (
                PluginMenuItem(
                    link="plugins:netbox_docflow:home",
                    link_text=_("Overview"),
                    auth_required=True,
                ),
            ),
        ),
        (
            _("Documentation"),
            (
                PluginMenuItem(
                    link="plugins:netbox_docflow:network_documentation",
                    link_text=_("Network Documentation"),
                    permissions=["ipam.add_prefix"],
                    auth_required=True,
                ),
            ),
        ),
    ),
    icon_class="mdi mdi-file-document-outline",
)
