#!/usr/bin/env python3
"""Production artwork / Artist: MongPic.

Usage: python3 scripts/import-artwork-mongpic.py [SOURCE_DIR]   (default: ~/Desktop/MongPic/wszystkie)
Copies the images to gallery/artwork/mongpic/, writes thumbnails and rebuilds the folder's items. Safe to re-run.
"""
import json, re, shutil, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Desktop' / 'MongPic' / 'wszystkie'
OUT = ROOT / 'gallery' / 'artwork' / 'mongpic'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'
CAT, GROUP, SLUG = 'artwork', 'Artist: MongPic', 'mongpic'

def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

def main():
    files = sorted((p for p in SRC.iterdir() if p.suffix.lower() in ('.jpg', '.jpeg', '.png', '.gif')),
                   key=lambda p: (p.stem.lower().startswith('untitled'), p.name.lower()))
    shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
    THUMBS.mkdir(parents=True, exist_ok=True)
    for old in THUMBS.glob(f'{CAT}-{SLUG}-*.webp'):
        old.unlink()
    items = []
    for p in files:
        s = slug(p.stem)
        dst = OUT / f'{s}{p.suffix.lower()}'
        shutil.copy2(p, dst)
        thumb = THUMBS / f'{CAT}-{SLUG}-{s}.webp'
        with Image.open(dst) as im:
            im.thumbnail((280, 280)); im.convert('RGB').save(thumb, 'WEBP', quality=75)
        items.append({'id': f'{CAT}-{SLUG}-{s}', 'category': CAT, 'group': GROUP, 'title': p.stem,
                      'image': dst.relative_to(ROOT).as_posix(), 'thumb': thumb.relative_to(ROOT).as_posix()})
    data = json.loads(JSON.read_text(encoding='utf-8'))
    ours = [n for n, i in enumerate(data['items']) if i['category'] == CAT and i.get('group') == GROUP]
    at = ours[0] if ours else len(data['items'])      # the folder keeps its place in the gallery
    rest = [i for n, i in enumerate(data['items']) if n not in ours]
    data['items'] = rest[:at] + items + rest[at:]
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} images: {[i["title"] for i in items]}')

main()
