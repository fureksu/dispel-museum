#!/usr/bin/env python3
"""Game scans / Spanish (ZetaGames): scans of the Spanish (ZetaGames "Titanium") box.

Usage: python3 scripts/import-game-spanish.py [SOURCE_DIR]   (default: ~/Desktop/ESP)
The source files have generic names ("dispel_esp - Copy - Copy.jpg"), so they are mapped by name to a readable
slug and title below. Files are copied unchanged to gallery/game/dispel-spanish-version/; thumbnails are written.
Safe to re-run.
"""
import json, shutil, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Desktop' / 'ESP'
OUT = ROOT / 'gallery' / 'game' / 'dispel-spanish-version'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'
CAT, GROUP, SLUG = 'game', 'Spanish (ZetaGames)', 'spanish'

# source file -> (slug, titles); in display order
FILES = [
    ('dispel_esp.jpg', 'full-cover',
     {'pl': 'Pełna okładka (tył, grzbiet, przód)', 'en': 'Full cover (back, spine, front)', 'ko': '전체 커버 (뒷면, 책등, 앞면)'}),
    ('dispel_esp - Copy.jpg', 'front-spine',
     {'pl': 'Przód okładki z grzbietem', 'en': 'Front cover with spine', 'ko': '앞면 커버와 책등'}),
    ('dispel_esp - Copy - Copy.jpg', 'front',
     {'pl': 'Przód okładki', 'en': 'Front cover', 'ko': '앞면 커버'}),
    ('dispel_esp - Copy (2).jpg', 'back',
     {'pl': 'Tył okładki', 'en': 'Back cover', 'ko': '뒷면 커버'}),
]

def main():
    shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
    THUMBS.mkdir(parents=True, exist_ok=True)
    for old in THUMBS.glob(f'{CAT}-{SLUG}-*.webp'):
        old.unlink()
    items = []
    for name, slug, title in FILES:
        src = SRC / name
        if not src.exists():
            print('missing:', name); continue
        dst = OUT / f'{slug}.jpg'
        shutil.copy2(src, dst)
        thumb = THUMBS / f'{CAT}-{SLUG}-{slug}.webp'
        with Image.open(dst) as im:
            im.thumbnail((280, 280)); im.convert('RGB').save(thumb, 'WEBP', quality=75)
        items.append({'id': f'{CAT}-{SLUG}-{slug}', 'category': CAT, 'group': GROUP, 'title': title,
                      'image': dst.relative_to(ROOT).as_posix(), 'thumb': thumb.relative_to(ROOT).as_posix()})
    data = json.loads(JSON.read_text(encoding='utf-8'))
    data['items'] = [i for i in data['items'] if not (i['category'] == CAT and i.get('group') == GROUP)] + items
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} images: {[i["title"]["en"] for i in items]}')

main()
