"""Download Merkury Smart catalog images + model SKUs from the Shopify store."""

from __future__ import annotations

import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRODUCTS_URL = "https://www.merkurysmart.com/collections/all/products.json?limit=250"
OUT_DIR = ROOT / "docs" / "products"


def pick_image(prod: dict) -> str | None:
    """Prefer the storefront listing image (Shopify position 1 / featured)."""
    images = prod.get("images") or []
    if not images:
        return None

    featured = prod.get("image") or {}
    if featured.get("src"):
        return featured["src"]

    by_pos = sorted(images, key=lambda im: im.get("position") or 99)
    return by_pos[0].get("src")


def fetch_products() -> list[dict]:
    req = urllib.request.Request(PRODUCTS_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data.get("products") or []


def main() -> None:
    products = fetch_products()
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # Clear previous downloads so stale wrong picks do not linger.
    for old in OUT_DIR.glob("*"):
        if old.name == "manifest.json":
            continue
        if old.is_file():
            old.unlink()

    rows: list[dict] = []
    for prod in products:
        skus: list[str] = []
        for v in prod.get("variants") or []:
            sku = (v.get("sku") or "").strip()
            if sku and sku not in skus:
                skus.append(sku)
        if not skus:
            handle = prod.get("handle") or ""
            m = re.search(r"(mi[c]?-[a-z0-9-]+)", handle, re.I)
            if m:
                skus = [m.group(1).upper()]

        img = pick_image(prod)
        rows.append(
            {
                "title": prod.get("title"),
                "handle": prod.get("handle"),
                "type": prod.get("product_type") or "",
                "skus": skus,
                "image_url": img,
                "url": f"https://www.merkurysmart.com/products/{prod.get('handle')}",
            }
        )

    manifest: list[dict] = []
    for row in rows:
        sku0 = row["skus"][0] if row["skus"] else row["handle"]
        safe = re.sub(r"[^A-Za-z0-9._-]+", "-", sku0)
        url = row["image_url"]
        if not url:
            print(f"SKIP (no image): {row['title']}")
            continue
        path_part = url.split("?", 1)[0]
        ext = Path(path_part).suffix.lower() or ".jpg"
        if ext not in {".jpg", ".jpeg", ".png", ".webp", ".gif"}:
            ext = ".jpg"
        fname = f"{safe}{ext}"
        dest = OUT_DIR / fname
        print(f"DL {row['title'][:42]:42} <- {path_part.rsplit('/', 1)[-1][:50]}")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            dest.write_bytes(resp.read())
        row["local"] = f"docs/products/{fname}"
        manifest.append(row)

    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"DONE {len(manifest)} products")


if __name__ == "__main__":
    main()
