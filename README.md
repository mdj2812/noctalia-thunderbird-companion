# Noctalia Thunderbird Companion

Thunderbird MailExtension used by the
[Noctalia Thunderbird Companion plugin](https://github.com/noctalia-dev/community-plugins/tree/main/thunderbird-companion).
It publishes unread-message metadata to Noctalia through a local native-messaging
host and handles a small set of message actions.

This repository owns the MailExtension, native host, releases, and automatic
update channel. The Noctalia plugin pins a compatible release manifest and
downloads both artifacts during its guided first-time setup.

## Data exchanged

The extension sends only the information needed by the Noctalia widget and
panel:

- unread count;
- sender, subject, date, account, and folder metadata;
- Thunderbird's session-scoped message identifier; and
- action results for display, mark-read, archive, compose, and refresh commands.

It does not export message bodies, attachments, account passwords, or mail
server credentials. Communication stays on the local machine through
Thunderbird native messaging.

## Requirements

- Thunderbird 128 or newer
- The native host installed by the Noctalia community plugin

## Build

```sh
python3 scripts/build_xpi.py
```

The deterministic package is written to
`dist/noctalia-thunderbird-companion.xpi`. The native host is the standalone
`native-host/host.py` script.

## Automatic updates

The extension uses Thunderbird's self-hosted WebExtension update mechanism:

- update manifest:
  <https://mdj2812.github.io/noctalia-thunderbird-companion/updates.json>
- versioned packages:
  [GitHub Releases](https://github.com/mdj2812/noctalia-thunderbird-companion/releases)

Each update entry includes the SHA-256 digest of its release asset. Thunderbird
updates only the MailExtension. Native-host updates are installed when the
Noctalia plugin advances its pinned compatible bridge release.

## Release

1. Update `version` in `extension/manifest.json`.
2. Commit the extension and native-host changes.
3. Create and push a matching `vX.Y.Z` tag.
4. Update the Noctalia plugin's `bridge-release.json` with the new release
   manifest URL and SHA-256 digest.

The release workflow publishes the XPI, native host, and a machine-readable
release manifest to GitHub Releases, then deploys the generated `updates.json`
to GitHub Pages.

## License

MIT
