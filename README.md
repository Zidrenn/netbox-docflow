# NetBox DocFlow

**Network documentation made simpler.**

NetBox DocFlow is an open-source plugin designed to simplify,
centralize, and automate network documentation workflows within NetBox.

## Project status

Under active development. The initial Network Documentation
functional baseline has been implemented and tested within
recorded validation limits.

Further UI/UX, performance, security, and execution integrity
improvements are required.

No public release is currently available.
Production use is not recommended.

## Functionality

### Network Documentation

- Guided IPv4 and IPv6 prefix creation.
- Native scopes, VRFs, attributes, and custom fields.
- Optional VLAN association.
- Non-destructive reuse of existing VLANs.
- Integrated VLAN and VLAN Group creation.
- Validation, preview, and explicit confirmation.
- Native NetBox permissions and transactional operations.

### Planned functionality

- Interconnection Documentation.
- Validation & Restrictions.
- Additional IPAM workflows.
- Configurable documentation conventions.

See the [Roadmap](ROADMAP.md) for future development direction.

## Design principles

- Native First, Custom When Necessary.
- Generic and installation-independent functionality.
- Simple and incremental development.
- Native permissions, validation, and data integrity.
- No modifications to NetBox core.

## Internationalization

DocFlow follows native NetBox language preferences and terminology.

All 16 languages available in the validated NetBox 4.4.9
reference environment are supported:

- Czech
- Danish
- German
- English
- Spanish
- French
- Italian
- Japanese
- Latvian
- Dutch
- Polish
- Portuguese (Brazil)
- Russian
- Turkish
- Ukrainian
- Chinese

Native translations are reused wherever available.
English is the source and fallback language.

No independent language configuration is required.

## Compatibility

| Component | Development target | Current reference |
|---|---|---|
| NetBox | 4.7.x | 4.7.7 |
| Python | 3.12-3.14 | 3.12.16 |
| Deployment | Native installation | Native test environment |

Development targets do not constitute verified public compatibility.
Full release validation remains outstanding.

Docker support is planned for v1.1.0.
NetBox 4.8 support is planned for v1.2.0.

## Development installation

For authorized non-production environments only.

Clone the repository outside the NetBox installation directory:

```bash
git clone https://github.com/Zidrenn/netbox-docflow.git
```

Install the plugin in the NetBox virtual environment:

```bash
sudo /opt/netbox/venv/bin/python -m pip install --no-deps -e ./netbox-docflow
```

Back up the NetBox configuration and add `netbox_docflow`
to the existing `PLUGINS` list without removing other plugins.

Run the native system check:

```bash
sudo -u netbox /opt/netbox/venv/bin/python /opt/netbox/netbox/manage.py check
```

If the system check passes, restart the NetBox services:

```bash
sudo systemctl restart netbox netbox-rq
sudo systemctl is-active netbox netbox-rq
```

Verify that DocFlow appears in the NetBox navigation menu.

Adapt paths, service names, and permissions to the local
environment. No additional plugin-specific configuration
is required.

See [Technical Architecture](docs/architecture.md) for
development and update requirements.

## Documentation

### Product

- [Product Vision](docs/product.md)
- [Network Documentation](docs/network-documentation.md)
- [Roadmap](ROADMAP.md)
- [Changelog](CHANGELOG.md)

### Development

- [Contributing](CONTRIBUTING.md)
- [Technical Architecture](docs/architecture.md)
- [CI/CD Strategy](docs/ci-cd.md)
- [Release Strategy](RELEASING.md)
- [Security Policy](SECURITY.md)

### Project management

- [Project Plan](docs/plan.md)
- [Project Workflow](docs/workflow.md)
- [Decision Register](docs/decisions.md)
- [AI Assistant Instructions](AGENTS.md)

## License

Distributed under the [MIT License](LICENSE).

## Disclaimer

NetBox DocFlow is an independent community project
and is not an official NetBox Labs product.