# NetBox DocFlow

**Network documentation made simpler.**

NetBox DocFlow is an open-source plugin designed to simplify, centralize, and automate network documentation workflows within NetBox.

## Project status

Early development. This repository is currently establishing the project foundation. No installable release is available yet.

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

The minimal Python package (development metadata version 0.1.0) has been built and installed in editable mode on a native NetBox 4.4.9 test instance using Python 3.12.16. This is package-level evidence only, not a supported compatibility range or a functional plugin release. PluginConfig and activation are not implemented yet.

### Development installation (native test instance only)

Use a dedicated Git checkout outside NetBox core, for example `/opt/netbox-plugins/netbox-docflow`. With administrator authorization, synchronize the approved development revision, verify that the checkout is clean and that the NetBox service account can read the source, then install into the NetBox virtual environment:

```bash
sudo /opt/netbox/venv/bin/python -m pip install --no-deps -e /opt/netbox-plugins/netbox-docflow
```

This changes the NetBox Python environment, not its configuration or database. Build dependencies may be downloaded into an isolated build environment. The current package has no direct runtime dependencies. Verify the installed package, service-account import, dependency consistency and application health:

```bash
sudo /opt/netbox/venv/bin/python -m pip show netbox-docflow
sudo -u netbox /opt/netbox/venv/bin/python -I -c "import netbox_docflow; print(netbox_docflow.__file__)"
sudo /opt/netbox/venv/bin/python -m pip check
sudo systemctl is-active netbox netbox-rq
```

Service names, account, paths and administrative privileges are examples from the validated native setup; verify them locally. Confirm browser navigation. For subsequent approved code revisions, check the branch and clean working tree before running `sudo git -C /opt/netbox-plugins/netbox-docflow pull --ff-only` in a root-managed checkout. Verify the resulting revision. Editable installation uses the checkout directly; metadata or dependency changes may require reinstallation, and functional changes may require service reloads, migrations or static-file collection, only when authorized. To roll back this package-only installation, use `sudo /opt/netbox/venv/bin/python -m pip uninstall netbox-docflow`. Do not activate this foundation package in NetBox yet.

See [DEC-010](docs/project/decisions.md) and the [execution record](docs/execution/python-package-structure.md) for scope and evidence. Native wheel validation and production installation guidance remain deferred to release preparation.

## Contributing

The project is in its foundation phase. See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines and [AGENTS.md](AGENTS.md) for AI-assisted contributions.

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
