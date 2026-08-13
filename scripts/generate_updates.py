#!/usr/bin/env python3
"""Generate Thunderbird's self-hosted WebExtension update manifest."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "extension" / "manifest.json"
DEFAULT_REPOSITORY = "mdj2812/noctalia-thunderbird-companion"
VERSION_PATTERN = re.compile(r"^\d+(?:\.\d+){2,3}$")
HASH_PATTERN = re.compile(r"^[0-9a-f]{64}$")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", required=True)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--repository", default=DEFAULT_REPOSITORY)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if not VERSION_PATTERN.fullmatch(args.version):
        raise SystemExit("Version must use Thunderbird's numeric dotted format")
    if args.tag != f"v{args.version}":
        raise SystemExit(f"Tag must be v{args.version}")
    if not HASH_PATTERN.fullmatch(args.sha256):
        raise SystemExit("SHA-256 must be 64 lowercase hexadecimal characters")

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if manifest.get("version") != args.version:
        raise SystemExit("Tag version does not match extension/manifest.json")

    gecko = manifest["browser_specific_settings"]["gecko"]
    compatibility = {"strict_min_version": gecko["strict_min_version"]}
    if gecko.get("strict_max_version"):
        compatibility["strict_max_version"] = gecko["strict_max_version"]

    asset_name = f"noctalia-thunderbird-companion-{args.tag}.xpi"
    update = {
        "addons": {
            gecko["id"]: {
                "updates": [
                    {
                        "version": args.version,
                        "update_link": (
                            f"https://github.com/{args.repository}/releases/download/"
                            f"{args.tag}/{asset_name}"
                        ),
                        "update_hash": f"sha256:{args.sha256}",
                        "applications": {"gecko": compatibility},
                    }
                ]
            }
        }
    }
    encoded = json.dumps(update, indent=2) + "\n"

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
