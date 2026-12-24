#!/usr/bin/env python3
"""Production artwork / Dispel Spanish CD.

Usage: python3 scripts/import-artwork-spanish-cd.py [SOURCE_DIR]   (default: ~/Desktop/dispel colloseum)
The source files are named .jpg but are really Windows BMPs, so every image is re-saved as a lossless PNG with
the right extension (gallery/artwork/dispel-spanish-cd/). Thumbnails are written too. Safe to re-run.
"""
import json, re, shutil, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Desktop' / 'dispel colloseum'
OUT = ROOT / 'gallery' / 'artwork' / 'dispel-spanish-cd'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'
CAT, GROUP, SLUG = 'artwork', 'Dispel Spanish CD', 'spanish-cd'

def main():
    files = sorted((p for p in SRC.iterdir() if p.suffix.lower() in ('.jpg', '.jpeg', '.png', '.gif', '.bmp')),
                   key=lambda p: p.name.lower())
    shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
    THUMBS.mkdir(parents=True, exist_ok=True)
    for old in THUMBS.glob(f'{CAT}-{SLUG}-*.webp'):
        old.unlink()
    items = []
    for p in files:
        s = re.sub(r'[^a-z0-9]+', '-', p.stem.lower()).strip('-')
        dst = OUT / f'{s}.png'
        with Image.open(p) as im:
            rgb = im.convert('RGB')
            rgb.save(dst, 'PNG', optimize=True)
            small = rgb.width < 400
            rgb.thumbnail((280, 280)); thumb = THUMBS / f'{CAT}-{SLUG}-{s}.webp'; rgb.save(thumb, 'WEBP', quality=80)
        items.append({'id': f'{CAT}-{SLUG}-{s}', 'category': CAT, 'group': GROUP, 'title': p.stem,
                      'image': dst.relative_to(ROOT).as_posix(), 'thumb': thumb.relative_to(ROOT).as_posix(),
                      **({'pixelated': True} if small else {})})
    data = json.loads(JSON.read_text(encoding='utf-8'))
    data['items'] = [i for i in data['items'] if not (i['category'] == CAT and i.get('group') == GROUP)] + items
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} images: {[i["title"] for i in items]}')

main()
