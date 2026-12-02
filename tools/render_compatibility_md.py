"""Render README compatibility markdown from docs/products/manifest.json."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "products" / "manifest.json"
SECTION_PATH = ROOT / "docs" / "products" / "COMPATIBILITY.md"
README_PATH = ROOT / "README.md"

TYPE_ORDER = ["Power Outlet", "Lighting", "Indoor Camera", "Outdoor Camera"]

STATUS = {
    "Power Outlet": "On/off, Restart",
    "Lighting": "On/off, Restart (brightness read; dimming planned)",
    "Indoor Camera": "Discoverable if in the app; camera entities not implemented yet",
    "Outdoor Camera": "Discoverable if in the app; camera entities not implemented yet",
}


def render_section() -> str:
    rows = json.loads(MANIFEST.read_text(encoding="utf-8"))
    by_type: dict[str, list[dict]] = {}
    for row in rows:
        by_type.setdefault(row["type"] or "Other", []).append(row)

    lines: list[str] = []
    lines.append("## Compatibility")
    lines.append("")
    lines.append(
        "Catalog scraped from the official "
        "[Merkury Smart store](https://www.merkurysmart.com/collections/all) "
        "(Shopify product SKUs = model numbers). Images are the storefront "
        "main listing photos. Device support status below is for **this** "
        "Home Assistant integration -- not Merkury app feature parity."
    )
    lines.append("")
    lines.append(
        "Anything that appears in the Merkury Smart or Geeni app under the "
        "same Pepper OS account should still show up via "
        "`GET /account/devices/`, even if the model is not listed here yet."
    )
    lines.append("")

    for ptype in TYPE_ORDER + sorted(k for k in by_type if k not in TYPE_ORDER):
        items = by_type.get(ptype) or []
        if not items:
            continue
        lines.append(f"### {ptype}")
        lines.append("")
        lines.append(f"*{STATUS.get(ptype, 'Status TBD')}*")
        lines.append("")
        lines.append("| | Product | Model(s) |")
        lines.append("| --- | --- | --- |")
        for row in sorted(items, key=lambda r: (r["skus"][0] if r["skus"] else r["title"])):
            models = ", ".join(f"**`{s}`**" for s in row["skus"]) or "--"
            img = row.get("local") or ""
            alt = row["skus"][0] if row["skus"] else row["title"]
            thumb = f'<img src="{img}" width="72" alt="{alt}" />' if img else ""
            title = f'[{row["title"]}]({row["url"]})'
            lines.append(f"| {thumb} | {title} | {models} |")
        lines.append("")

    return "\n".join(lines) + "\n"


def patch_readme(section: str) -> None:
    readme = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        r"(?ms)^## (?:Compatibility|Supported device types)\n.*?(?=^## )"
    )
    match = pattern.search(readme)
    if match:
        readme = readme[: match.start()] + readme[match.end() :]

    # Prefer placing the catalog immediately after Tested hardware.
    insert_at = readme.find("## Install in Home Assistant")
    if insert_at < 0:
        insert_at = readme.find("## Technical notes")
    if insert_at < 0:
        raise SystemExit("Could not find insertion point for Compatibility section")

    readme = readme[:insert_at] + section + "\n" + readme[insert_at:]
    README_PATH.write_text(readme, encoding="utf-8", newline="\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-readme", action="store_true")
    args = parser.parse_args()

    section = render_section()
    SECTION_PATH.write_text(section, encoding="utf-8", newline="\n")
    if args.write_readme:
        patch_readme(section)
        print(f"Updated {README_PATH}")
    else:
        print(section, end="")


if __name__ == "__main__":
    main()
