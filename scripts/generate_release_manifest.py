#!/usr/bin/env python3
"""Generate the pinned bridge release manifest consumed by Noctalia."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
EXTENSION_MANIFEST = ROOT / "extension" / "manifest.json"
DEFAULT_REPOSITORY = "mdj2812/noctalia-thunderbird-companion"
HOST_NAME = "dev.noctalia.thunderbird_companion"
VERSION_PATTERN = re.compile(r"^\d+(?:\.\d+){2,3}$")
HASH_PATTERN = re.compile(r"^[0-9a-f]{64}$")


def checked_hash(value: str, label: str) -> str:
    if not HASH_PATTERN.fullmatch(value):
        raise SystemExit(f"{label} must be 64 lowercase hexadecimal characters")
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", required=True)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--xpi-sha256", required=True)
    parser.add_argument("--host-sha256", required=True)
    parser.add_argument("--repository", default=DEFAULT_REPOSITORY)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    if not VERSION_PATTERN.fullmatch(args.version):
        raise SystemExit("Version must use Thunderbird's numeric dotted format")
    if args.tag != f"v{args.version}":
        raise SystemExit(f"Tag must be v{args.version}")

    manifest = json.loads(EXTENSION_MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("version") != args.version:
        raise SystemExit("Tag version does not match extension/manifest.json")

    base_url = f"https://github.com/{args.repository}/releases/download/{args.tag}"
    xpi_name = f"noctalia-thunderbird-companion-{args.tag}.xpi"
    host_name = f"noctalia-thunderbird-native-host-{args.tag}.py"
    payload = {
        "schemaVersion": 1,
        "version": args.version,
        "bridgeProtocol": 1,
        "extension": {
            "id": manifest["browser_specific_settings"]["gecko"]["id"],
            "asset": {
                "url": f"{base_url}/{xpi_name}",
                "sha256": checked_hash(args.xpi_sha256, "XPI SHA-256"),
            },
        },
        "nativeHost": {
            "name": HOST_NAME,
            "asset": {
                "url": f"{base_url}/{host_name}",
                "sha256": checked_hash(args.host_sha256, "native-host SHA-256"),
            },
        },
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
