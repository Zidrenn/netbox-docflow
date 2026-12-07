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

Installation instructions and supported NetBox and Python versions will be published once they have been validated.

## Contributing

The project is in its foundation phase. See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines and [AGENTS.md](AGENTS.md) for AI-assisted contributions.

## Project documentation

- [Roadmap](ROADMAP.md)
- [Changelog](CHANGELOG.md)
- [Security policy](SECURITY.md)

## Project governance

See [Project Control](docs/project/project-control.md), [Working Protocol](docs/project/working-protocol.md) and [Project Management](docs/project/project-management.md) for coordination and contribution workflow.

## License

Distributed under the [MIT License](LICENSE).

## Disclaimer

NetBox DocFlow is an independent community project and is not an official NetBox Labs product.
