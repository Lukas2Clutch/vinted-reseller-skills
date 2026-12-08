"""Prepare raw phone photos and build overview / comparison sheets.

prepare:  python contact_sheet.py prepare --source <photo folder> --work <work folder> [--since YYYY-MM-DD]
          Copies JPG/PNG/HEIC photos (oldest first) into <work>/inbox as 0001.jpg, 0002.jpg …
          and builds overview sheets <work>/overview/sheet_01.jpg with 20 numbered tiles each.
          The source folder is never changed. HEIC needs:  pip install pillow pillow-heif

compare:  python contact_sheet.py compare --work <work folder> 1,6,7 10,13,15 "12,C:/path/to/photo.jpg"
          Each group becomes one image <work>/compare/compare_1.jpg … with the photos side by side.
          An entry is an inbox number or a path to an image.
"""
import argparse
import sys
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

try:
    from pillow_heif import register_heif_opener

    register_heif_opener()
    HEIC = True
except ImportError:
    HEIC = False

EXTS = {".jpg", ".jpeg", ".png", ".heic", ".heif"}
PER_SHEET = 20
COLS = 5
TILE = 320


def taken_at(path):
    """Capture time from EXIF if available, else file modification time."""
    try:
        with Image.open(path) as im:
            raw = im.getexif().get(36867) or im.getexif().get(306)
        if raw:
            return datetime.strptime(str(raw), "%Y:%m:%d %H:%M:%S")
    except Exception:
        pass
    return datetime.fromtimestamp(path.stat().st_mtime)


def prepare(args):
    src = Path(args.source)
    if not src.is_dir():
        sys.exit(f"Source folder not found: {src}")
    files = [p for p in src.iterdir() if p.suffix.lower() in EXTS]
    if not HEIC and any(p.suffix.lower() in {".heic", ".heif"} for p in files):
        sys.exit("HEIC photos found – install support first:  pip install pillow-heif")
    since = datetime.strptime(args.since, "%Y-%m-%d") if args.since else None
    photos = sorted(((taken_at(p), p) for p in files), key=lambda t: (t[0], t[1].name))
    if since:
        photos = [t for t in photos if t[0] >= since]
    if not photos:
        sys.exit("No photos found.")

    work = Path(args.work)
    inbox = work / "inbox"
    if inbox.exists() and any(inbox.iterdir()):
        sys.exit(f"{inbox} is not empty – use a new work folder (nothing is overwritten).")
    inbox.mkdir(parents=True, exist_ok=True)
    (work / "overview").mkdir(exist_ok=True)

    tiles = []
    for i, (when, p) in enumerate(photos, 1):
        with Image.open(p) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            im.thumbnail((2000, 2000))
            im.save(inbox / f"{i:04d}.jpg", quality=90)
            t = im.copy()
        t.thumbnail((TILE, TILE))
        tiles.append((i, when, t))

    for s in range(0, len(tiles), PER_SHEET):
        chunk = tiles[s:s + PER_SHEET]
        rows = (len(chunk) + COLS - 1) // COLS
        sheet = Image.new("RGB", (COLS * TILE, rows * (TILE + 28)), "white")
        draw = ImageDraw.Draw(sheet)
        for k, (i, when, t) in enumerate(chunk):
            x, y = (k % COLS) * TILE, (k // COLS) * (TILE + 28)
            sheet.paste(t, (x + (TILE - t.width) // 2, y))
            draw.text((x + 6, y + TILE + 6), f"#{i}  {when:%d.%m %H:%M:%S}", fill="black")
        out = work / "overview" / f"sheet_{s // PER_SHEET + 1:02d}.jpg"
        sheet.save(out, quality=85)
        print(out)
    print(f"{len(tiles)} photos copied to {inbox}")


def compare(args):
    work = Path(args.work)
    inbox = sorted((work / "inbox").glob("*.jpg"))
    out_dir = work / "compare"
    out_dir.mkdir(parents=True, exist_ok=True)
    w = args.width
    for g, group in enumerate(args.groups, 1):
        paths = []
        for e in group.split(","):
            e = e.strip()
            if e.isdigit():
                n = int(e)
                if not 1 <= n <= len(inbox):
                    sys.exit(f"Photo #{n} does not exist (inbox has {len(inbox)})")
                paths.append(inbox[n - 1])
            else:
                paths.append(Path(e))
        imgs = []
        for p in paths:
            with Image.open(p) as im:
                im = ImageOps.exif_transpose(im).convert("RGB")
                imgs.append(im.resize((w, int(im.height * w / im.width))))
        sheet = Image.new("RGB", (w * len(imgs), max(i.height for i in imgs)), "white")
        for k, im in enumerate(imgs):
            sheet.paste(im, (k * w, 0))
        out = out_dir / f"compare_{g}.jpg"
        sheet.save(out, quality=85)
        print(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("--source", required=True)
    p.add_argument("--work", required=True)
    p.add_argument("--since", help="only photos taken on/after YYYY-MM-DD")
    c = sub.add_parser("compare")
    c.add_argument("--work", required=True)
    c.add_argument("--width", type=int, default=700)
    c.add_argument("groups", nargs="+")
    args = ap.parse_args()
    prepare(args) if args.cmd == "prepare" else compare(args)


if __name__ == "__main__":
    main()
