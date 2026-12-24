#!/usr/bin/env python3
"""Game scans / Korea - Colosseum: photos of the Korean "Dispel Colosseum" (Multi Play Edition, E2 Soft / Abalon).

Usage: python3 scripts/import-game-korea-colosseum.py [SOURCE_DIR]   (default: ~/Desktop/colosseum)
The source files are camera photos (IMG_3794..3797.jpg), mapped by name to a readable slug and title below.
Files are copied unchanged to gallery/game/korea-colosseum/; thumbnails are written. Safe to re-run.
"""
import json, shutil, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Desktop' / 'colosseum'
OUT = ROOT / 'gallery' / 'game' / 'korea-colosseum'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'
CAT, GROUP, SLUG = 'game', 'Korea - Colosseum', 'korea-colosseum'

# source file -> (slug, titles); in display order
FILES = [
    ('IMG_3794.jpg', 'front',
     {'pl': 'Przód pudełka (zdjęcie)', 'en': 'Front of the case (photo)', 'ko': '케이스 앞면 (사진)'}),
    ('IMG_3795.jpg', 'back',
     {'pl': 'Tył pudełka (zdjęcie)', 'en': 'Back of the case (photo)', 'ko': '케이스 뒷면 (사진)'}),
    ('IMG_3796.jpg', 'disc',
     {'pl': 'Płyta (zdjęcie)', 'en': 'Disc (photo)', 'ko': '디스크 (사진)'}),
    ('IMG_3797.jpg', 'install-leaflet',
     {'pl': 'Ulotka z instrukcją instalacji (zdjęcie)', 'en': 'Installation instructions leaflet (photo)',
      'ko': '설치/실행 방법 안내서 (사진)'}),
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
            im.thumbnail((280, 280)); im.convert('RGB').save(thumb, 'WEBP', quality=78)
        items.append({'id': f'{CAT}-{SLUG}-{slug}', 'category': CAT, 'group': GROUP, 'title': title,
                      'image': dst.relative_to(ROOT).as_posix(), 'thumb': thumb.relative_to(ROOT).as_posix()})
    data = json.loads(JSON.read_text(encoding='utf-8'))
    data['items'] = [i for i in data['items'] if not (i['category'] == CAT and i.get('group') == GROUP)] + items
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} images: {[i["title"]["en"] for i in items]}')

main()
