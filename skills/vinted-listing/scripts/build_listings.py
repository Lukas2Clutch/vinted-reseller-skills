"""Build one listing folder per item from a JSON description.

Usage:  python build_listings.py <items.json> --work <work folder> --out <listings folder>

Photo numbers in the JSON are the numbers from the overview sheets (#1 = <work>/inbox/0001.jpg).
Everything is checked first; if anything is wrong nothing is built. Existing folders are never overwritten.
Format: see example_items.json.
"""
import argparse
import json
import sys
from pathlib import Path
import shutil

REQUIRED = ["folder", "photos", "title", "sentence", "hashtags", "brand", "item", "size", "colour", "condition",
            "material", "vinted_brand", "price"]
BAD_CHARS = '<>:"/\\|?*'


def listing_text(it):
    info = it.get("labels", {})
    L = lambda key, default: info.get(key, default)  # noqa: E731 – translated labels for the description
    check = it.get("check") or ["–"]
    check_txt = "\n".join(f"{i}. {c}" for i, c in enumerate(check, 1))
    desc = (
        f"{it['sentence']}\n\n{it['hashtags']}\n\n"
        f"{L('product_information', 'Product information')}:\n"
        f"{L('brand', 'Brand')}: {it['brand']}\n{L('item', 'Item')}: {it['item']}\n{L('size', 'Size')}: {it['size']}\n"
        f"{L('colour', 'Colour')}: {it['colour']}\n{L('condition', 'Condition')}: {it['condition']}\n"
        f"{L('material', 'Material')}: {it['material']}\n\n{L('closing', 'Feel free to ask')}"
    )
    return (
        f"TITLE\n{it['title']}\n\n"
        f"DESCRIPTION\n{desc}\n\n"
        f"VINTED FIELDS\nCategory: {it.get('category', 'Men > Jeans > closest subcategory')}\n"
        f"Brand: {it['vinted_brand']}\nSize: {it['size']}\nCondition: {it['condition']}\n"
        f"Colour: {it.get('vinted_colour', it['colour'])}\nPrice: {it['price']}\n\n"
        f"PURCHASE\n{it.get('purchase', '–')}\n\n"
        f"CHECK\n{check_txt}\n"
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--work", required=True, help="work folder from contact_sheet.py (contains inbox/)")
    ap.add_argument("--out", required=True, help="where the listing folders are created")
    args = ap.parse_args()

    photos = sorted((Path(args.work) / "inbox").glob("*.jpg"))
    out = Path(args.out)
    items = json.loads(Path(args.spec).read_text(encoding="utf-8"))

    errors = []
    names = [it.get("folder", "") for it in items]
    for it in items:
        name = it.get("folder", "?")
        missing = [k for k in REQUIRED if k not in it]
        if missing:
            errors.append(f"{name}: missing fields {missing}")
        if any(ch in name for ch in BAD_CHARS):
            errors.append(f"{name}: folder name contains one of {BAD_CHARS}")
        if names.count(name) > 1:
            errors.append(f"{name}: folder name used twice")
        if (out / name).exists():
            errors.append(f"{name}: folder already exists")
        for nr, _role in it.get("photos", []):
            if not 1 <= nr <= len(photos):
                errors.append(f"{name}: photo #{nr} does not exist (inbox has {len(photos)})")
    if errors:
        print("NOTHING BUILT:\n- " + "\n- ".join(dict.fromkeys(errors)))
        sys.exit(1)

    for it in items:
        target = out / it["folder"]
        target.mkdir(parents=True)
        for i, (nr, role) in enumerate(it["photos"], 1):
            shutil.copy2(photos[nr - 1], target / f"{i:02d}_{role}.jpg")
        (target / "Listing.txt").write_text(listing_text(it), encoding="utf-8")
        print(f"{target}: {len(it['photos'])} photos")

    used = [nr for it in items for nr, _ in it["photos"]]
    print(f"{len(photos)} photos in inbox, not used:", [f"#{i}" for i in range(1, len(photos) + 1) if i not in used])
    twice = sorted({n for n in used if used.count(n) > 1})
    if twice:
        print("Used more than once:", [f"#{n}" for n in twice])


if __name__ == "__main__":
    main()
