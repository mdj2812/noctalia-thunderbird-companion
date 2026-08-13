# Noctalia Thunderbird Companion

Thunderbird MailExtension used by the
[Noctalia Thunderbird Companion plugin](https://github.com/noctalia-dev/community-plugins/tree/main/thunderbird-companion).
It publishes unread-message metadata to Noctalia through a local native-messaging
host and handles a small set of message actions.

This repository owns the extension's release and automatic-update channel. The
Noctalia plugin bundles matching extension source for its guided first-time
setup and installs the native host.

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
`dist/noctalia-thunderbird-companion.xpi`.

## Automatic updates

The extension uses Thunderbird's self-hosted WebExtension update mechanism:

- update manifest:
  <https://mdj2812.github.io/noctalia-thunderbird-companion/updates.json>
- versioned packages:
  [GitHub Releases](https://github.com/mdj2812/noctalia-thunderbird-companion/releases)

Each update entry includes the SHA-256 digest of its release asset. The update
channel updates only the MailExtension; the native host continues to be updated
with the Noctalia plugin.

## Release

1. Update `version` in `extension/manifest.json`.
2. Commit the matching extension source to this repository and the Noctalia
   community plugin.
3. Create and push a matching `vX.Y.Z` tag.

The release workflow builds the XPI, publishes it to GitHub Releases, and
deploys the generated `updates.json` to GitHub Pages.

## License

MIT
