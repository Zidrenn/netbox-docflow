"""Native NetBox navigation for DocFlow."""

from netbox.plugins import PluginMenu, PluginMenuItem


menu = PluginMenu(
    label="DocFlow",
    groups=(
        (
            "General",
            (
                PluginMenuItem(
                    link="plugins:netbox_docflow:home",
                    link_text="Overview",
                    auth_required=True,
                ),
            ),
        ),
    ),
    icon_class="mdi mdi-file-document-outline",
)
