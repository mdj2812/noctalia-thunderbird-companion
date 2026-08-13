#!/usr/bin/env python3
"""Build a deterministic Thunderbird companion XPI."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parent.parent
EXTENSION_DIR = ROOT / "extension"
DEFAULT_OUTPUT = ROOT / "dist" / "noctalia-thunderbird-companion.xpi"
EXPECTED_ID = "thunderbird-companion@mdj2812.github.io"
EXPECTED_UPDATE_URL = (
    "https://mdj2812.github.io/noctalia-thunderbird-companion/updates.json"
)


def validate_manifest() -> None:
    manifest = json.loads((EXTENSION_DIR / "manifest.json").read_text(encoding="utf-8"))
    gecko = manifest.get("browser_specific_settings", {}).get("gecko", {})
    if gecko.get("id") != EXPECTED_ID:
        raise SystemExit(f"Unexpected extension ID: {gecko.get('id')!r}")
    if gecko.get("update_url") != EXPECTED_UPDATE_URL:
        raise SystemExit(f"Unexpected update URL: {gecko.get('update_url')!r}")
    if not manifest.get("version"):
        raise SystemExit("Extension manifest has no version")


def build(destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(destination, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for source in sorted(path for path in EXTENSION_DIR.rglob("*") if path.is_file()):
            relative = source.relative_to(EXTENSION_DIR).as_posix()
            info = ZipInfo(relative, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, source.read_bytes(), compress_type=ZIP_DEFLATED)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    validate_manifest()
    build(args.output.resolve())
    print(args.output.resolve())


if __name__ == "__main__":
    main()
