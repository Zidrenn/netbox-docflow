# NetBox DocFlow

**Network documentation made simpler.**

NetBox DocFlow is an open-source plugin designed to simplify, centralize, and automate network documentation workflows within NetBox.

## Project status

Early development. The basic native plugin structure and provisional navigation are established within recorded validation limits. Product discovery is underway; no functional IPAM workflow or installable release is available yet.

## Vision

Provide a unified workspace for network documentation workflows, reducing repetitive tasks while preserving the flexibility and integrity of NetBox's native data models.

## Planned features

- Guided IPAM workflows for creating prefixes, VLANs, and VLAN groups.
- Multi-scope prefix documentation and interconnection workflows.
- Integration with native NetBox fields and custom fields.
- Dry-run previews and explicit confirmation before writing data.
- Permission-aware validation and transactional operations.
- Configurable naming conventions and organization-specific policies.

These features are planned, not guarantees of currently available functionality.

## Design principles

- Native NetBox integration.
- Modular and extensible architecture.
- Configurable behavior rather than organization-specific assumptions.
- Respect for permissions, validation, and data integrity.
- Clear documentation and tested compatibility.

## Installation and compatibility

The initial target is a native NetBox installation. Docker support and package distribution are planned for later stages.

The development package (unreleased version 0.1.0) has been installed in editable mode and activated on a native NetBox 4.4.9 test instance using Python 3.12.16. The native system check passed, both services were active after restart, and DocFlow appeared as local and active in the installed plugins interface. Compatibility evidence is limited to this tested combination; no production readiness or broader support is claimed. Native DocFlow navigation (General → Overview) and a provisional informational page have been validated on the same test combination. The page requires authentication, including direct URL access; an existing non-administrative user confirmed access. The definitive landing page and documentation workflows remain unimplemented.

### Development installation (native test instance only)

Use a dedicated Git checkout outside NetBox core, for example `/opt/netbox-plugins/netbox-docflow`. With administrator authorization, synchronize the approved development revision, verify that the checkout is clean and that the NetBox service account can read the source, then install into the NetBox virtual environment:

```bash
sudo /opt/netbox/venv/bin/python -m pip install --no-deps -e /opt/netbox-plugins/netbox-docflow
```

This changes the NetBox Python environment, not its configuration or database. Build dependencies may be downloaded into an isolated build environment. The current package has no direct runtime dependencies. Verify the installed package, dependency consistency and application health:

```bash
sudo /opt/netbox/venv/bin/python -m pip show netbox-docflow
sudo /opt/netbox/venv/bin/python -m pip check
sudo systemctl is-active netbox netbox-rq
```

Service names, account, paths and administrative privileges are examples from the validated native setup; verify them locally. Confirm browser navigation. For subsequent approved code revisions, check the branch and clean working tree before running `sudo git -C /opt/netbox-plugins/netbox-docflow pull --ff-only` in a root-managed checkout. Verify the resulting revision. Editable installation uses the checkout directly; metadata or dependency changes may require reinstallation, and functional changes may require service reloads, migrations or static-file collection, only when authorized. Before activation, back up the effective NetBox configuration with its permissions and attributes intact. Add `netbox_docflow` to the existing `PLUGINS` list without removing other plugins. No plugin-specific settings are required. Run the native system check as the service account before restarting services:

```bash
sudo -u netbox /opt/netbox/venv/bin/python /opt/netbox/netbox/manage.py check
```

If the check passes and a brief interruption is authorized, restart `netbox` and `netbox-rq`, verify both are active, and confirm DocFlow is listed as local and active in the installed plugins interface. No models, migrations or custom static assets are introduced by the navigation change. For an update of an already active editable installation with unchanged metadata and dependencies, preserve the previous clean revision, synchronize the authorized revision, run the system check, restart authorized services and verify Overview and login behavior. Roll back by restoring the previous checkout and rechecking/restarting services; configuration restoration is unnecessary when configuration was unchanged. For rollback of initial activation, restore the previous configuration, verify the system check, restart affected services as authorized, and verify health. Restore the previous clean checkout if needed. Uninstall only after disabling the plugin and verifying the configuration, if removal is required.

See [DEC-010](docs/project/decisions.md) and the [package foundation record](docs/execution/python-package-structure.md), [PluginConfig execution record](docs/execution/plugin-configuration.md), and [Navigation Menu execution record](docs/execution/navigation-menu.md) for scope and evidence. Native wheel validation and production installation guidance remain deferred to release preparation.

## Contributing

The project is in product discovery following basic plugin structure validation. See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines and [AGENTS.md](AGENTS.md) for AI-assisted contributions.

## Project documentation

- [Roadmap](ROADMAP.md)
- [Changelog](CHANGELOG.md)
- [Security policy](SECURITY.md)

## Project governance

See [Governance documentation](docs/README.md) for Project Control, approved policies, execution records, risks and the recovered approved Global Execution Plan.

## License

Distributed under the [MIT License](LICENSE).

## Disclaimer

NetBox DocFlow is an independent community project and is not an official NetBox Labs product.

## Current product direction

IPAM is the sole current functional focus. The founding workflow is coordinated documentation of ordinary networks and multi-destination interconnections, including native prefixes, VLANs and VLAN Groups. The maintainer's first-public-release direction is a useful, mature IPAM product; detailed scope, version and roadmap revision remain pending approval. See [Product Vision](docs/project/product-vision.md). No compatibility beyond tested evidence or functional implementation is claimed.


## Initial functional increment (2026-12-14)

The approved initial portfolio comprises Network Documentation and Interconnection Documentation only. Prioritize a working testable increment before expanding IPAM; subsequently explore native-first Validation & Restrictions and progressively alternate documentation and restriction capabilities. This is product direction, not implemented functionality or a public release commitment. See [functional discovery](docs/execution/historical-prototype-functional-discovery.md).

## First implementation plan (2026-12-14)

Network Documentation is the first planned working feature: native interface, prefix-only path, then optional VLAN and VLAN Group integration with native permissions and atomic writes. Plugin-specific permission grants are deferred; native authorization and data integrity remain mandatory. See [approved plan](docs/execution/technical-feasibility-development-planning.md). No functional IPAM workflow is implemented, no release available and no implementation authorization implied by this documentary approval.
