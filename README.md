# trac-passkeyd

`trac-passkeyd` is a plugin for [Trac](https://trac.edgewall.org/) that integrates with passkeyd to provide passkey-based authentication.

The plugin intercepts Trac login links and initiates WebAuthn authentication directly from the current page. Authentication is handled by [passkeyd](https://github.com/seinolab/passkeyd), while session management remains under Trac's native authentication mechanism.

## Features

- Passkey-based authentication using WebAuthn
- Integration with [passkeyd](https://github.com/seinolab/passkeyd)
- Authentication directly from the current Trac page
- Native Trac session management
- Automatic JavaScript injection into unauthenticated pages
- Static resource deployment using the standard `trac-admin deploy` command
- RPM packaging for Fedora Linux

## Requirements

- Trac
- passkeyd
- A web browser supporting WebAuthn
- HTTPS

The web server must be configured to route Trac authentication requests to passkeyd.

## Installation

Install the RPM package:

```sh
sudo dnf install ./trac-passkeyd-*.noarch.rpm
```

Enable the plugin in `trac.ini`:

```ini
[components]
trac_passkeyd.* = enabled
```

If static resources are served directly by the web server, deploy them using:

```sh
trac-admin /path/to/trac/environment deploy /path/to/deploy
```

Restart the Trac service to apply the changes.

## How It Works

1. The plugin injects a JavaScript file into unauthenticated Trac pages.
2. When the user clicks a login link, the JavaScript intercepts the request.
3. The browser obtains a WebAuthn authentication challenge from passkeyd.
4. The user authenticates using a passkey.
5. The authentication assertion is submitted to passkeyd for verification.
6. Upon successful verification, passkeyd forwards the authenticated request to Trac with `REMOTE_USER` set.
7. Trac establishes its native authentication session and redirects the user back to the original page.

Credential registration, credential storage, and authentication verification are handled by passkeyd, not by this plugin.

## Building the RPM

The RPM package is built using Fedora's standard Python packaging macros.

```sh
sudo dnf builddep trac-passkeyd.spec
rpmbuild -ba trac-passkeyd.spec
```

The source archive must be placed in the RPM `SOURCES` directory before building.

## Versioning

This project follows the same versioning policy as [trac-systemd-fcgi](https://github.com/seinolab/trac-systemd-fcgi).

The package version corresponds to the compatible Trac version rather than an independent plugin version.

The RPM release number is incremented for plugin changes, bug fixes, and packaging updates targeting the same Trac version.

## Related Projects

- [Trac](https://trac.edgewall.org/) — Integrated SCM and project management system.
- [trac-systemd-fcgi](https://github.com/seinolab/trac-systemd-fcgi) — FastCGI wrapper and systemd units for socket-activated Trac instances.

## License

This project is licensed under the BSD 3-Clause License, consistent with the license used by Trac.

See [LICENSE](LICENSE) for details.
