#!/usr/bin/env python3
"""Game output / Colosseum Maps: the five Dispel Colosseum (multiplayer) maps.

Usage: python3 scripts/import-output-colosseum-maps.py [SOURCE_DIR]   (default: ~/Desktop/colosseum maps)
Names come from imagelist.png, a screenshot of the "Dispel Multiplay" Game Create screen whose MAP LIST shows, in
order: Scattered Shelter, Abandoned Realm, Underworld Retreat, Frozen Labyrinth, Crimson Ashes. The map images
are numbered in the same order (Quest1, QS2 ... QS5); the snowy QS4 = Frozen Labyrinth confirms it.
Files are copied unchanged to gallery/output/colosseum-maps/; thumbnails are written. Safe to re-run.
"""
import json, shutil, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Desktop' / 'colosseum maps'
OUT = ROOT / 'gallery' / 'output' / 'colosseum-maps'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'
CAT, GROUP, SLUG = 'output', 'Colosseum Maps', 'colosseum-maps'

# source file -> map name (as in the game's map list), in list order
FILES = [
    ('Quest1.jpg', 'Scattered Shelter'),
    ('QS2.png', 'Abandoned Realm'),
    ('QS3.png', 'Underworld Retreat'),
    ('QS4.png', 'Frozen Labyrinth'),
    ('QS5.png', 'Crimson Ashes'),
]

def main():
    shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
    THUMBS.mkdir(parents=True, exist_ok=True)
    for old in THUMBS.glob(f'{CAT}-{SLUG}-*.webp'):
        old.unlink()
    items = []
    for name, title in FILES:
        src = SRC / name
        if not src.exists():
            print('missing:', name); continue
        slug = title.lower().replace(' ', '-')
        dst = OUT / f'{slug}{src.suffix.lower()}'
        shutil.copy2(src, dst)
        thumb = THUMBS / f'{CAT}-{SLUG}-{slug}.webp'
        with Image.open(dst) as im:
            im.thumbnail((280, 280)); im.convert('RGB').save(thumb, 'WEBP', quality=78)
        items.append({'id': f'{CAT}-{SLUG}-{slug}', 'category': CAT, 'group': GROUP, 'title': title,
                      'image': dst.relative_to(ROOT).as_posix(), 'thumb': thumb.relative_to(ROOT).as_posix()})
    data = json.loads(JSON.read_text(encoding='utf-8'))
    data['items'] = [i for i in data['items'] if not (i['category'] == CAT and i.get('group') == GROUP)] + items
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} maps: {[i["title"] for i in items]}')

main()
