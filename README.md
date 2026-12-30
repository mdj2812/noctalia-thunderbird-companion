# Noctalia Thunderbird Companion

Thunderbird MailExtension used by the
[Noctalia Thunderbird Companion plugin](https://github.com/noctalia-dev/community-plugins/tree/main/thunderbird-companion).
It publishes unread-message metadata to Noctalia through a local native-messaging
host and handles a small set of message actions.

This repository owns the MailExtension, native host, releases, and automatic
update channel. The Noctalia plugin bundles the source and builds its own XPI
without a remote update URL.

## Data exchanged

The extension sends only the information needed by the Noctalia widget and
panel:

- unread count;
- sender, subject, date, account, and folder metadata;
- the message ID and a session-specific key for Move to Trash;
- the running extension version; and
- action results for display, mark-read, archive, trash, reply, compose, and refresh.

Move to Trash requires both the 0.2.0 host and extension. Send the unread
row's `id` and `trashKey` with `op` set to `trash` and `expiresAt` set to
15 seconds after the click in Unix milliseconds. The extension checks the
message again before moving it to the same account's only Trash folder.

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

The release XPI uses Thunderbird's self-hosted WebExtension update mechanism:

- update manifest:
  <https://mdj2812.github.io/noctalia-thunderbird-companion/updates.json>
- versioned packages:
  [GitHub Releases](https://github.com/mdj2812/noctalia-thunderbird-companion/releases)

Each update entry includes the SHA-256 digest of its release asset. Thunderbird
updates only the MailExtension. For the bundled version, use **Update companion**
in Noctalia to update the native host, then install the new XPI in Add-ons.

## Release

1. Update `version` in `extension/manifest.json`.
2. Commit the extension and native-host changes.
3. Create and push a matching `vX.Y.Z` tag.
4. Sync the bundled extension and native host in the Noctalia plugin.
   Omit `update_url` and match `bridge-version.json` to the extension version.

The release workflow publishes the XPI, native host, and a machine-readable
release manifest to GitHub Releases, then deploys the generated `updates.json`
to GitHub Pages.

## License

MIT
