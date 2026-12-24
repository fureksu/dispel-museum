#!/usr/bin/env python3
"""Game scans / Russian (Russobit): scans of the Russian release ("Чернокнижник", Russobit-M, 2001).

Usage: python3 scripts/import-game-russian.py [SOURCE_DIR]   (default: ~/Desktop/RUS)
The source files have unhelpful names (dates, shop-listing slugs), so they are mapped by name to a readable slug and
title below. Files are copied unchanged to gallery/game/russian-russobit/; thumbnails are written. Safe to re-run.
"""
import json, shutil, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Desktop' / 'RUS'
OUT = ROOT / 'gallery' / 'game' / 'russian-russobit'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'
CAT, GROUP, SLUG = 'game', 'Russian (Russobit)', 'russian'

P = 'pc_cd_igra_chernoknizhnik_licenzija_russobit_otl_sostojanie'
# source file -> (slug, titles); in display order
FILES = [
    (f'{P}.jpg', 'front-cover',
     {'pl': 'Przód okładki', 'en': 'Front cover', 'ko': '앞면 커버'}),
    (f'{P}3.jpg', 'back-cover',
     {'pl': 'Tył okładki', 'en': 'Back cover', 'ko': '뒷면 커버'}),
    (f'{P}2.jpg', 'disc',
     {'pl': 'Płyta CD', 'en': 'Disc', 'ko': '디스크'}),
    ('2022-05-21-19-54-02-4434.jpg', 'booklet',
     {'pl': 'Książeczka (rozkładówka)', 'en': 'Booklet (inside spread)', 'ko': '설명서 (펼친 면)'}),
    ('2022-05-21-19-54-03-3078.jpg', 'inlay',
     {'pl': 'Wkładka (tray card)', 'en': 'Inlay (tray card)', 'ko': '인레이 (트레이 카드)'}),
    ('picture_14748_29.jpg', 'front-small',
     {'pl': 'Przód okładki (mała wersja)', 'en': 'Front cover (small version)', 'ko': '앞면 커버 (소형)'}),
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
            small = im.width < 400
            im.thumbnail((280, 280)); im.convert('RGB').save(thumb, 'WEBP', quality=78)
        items.append({'id': f'{CAT}-{SLUG}-{slug}', 'category': CAT, 'group': GROUP, 'title': title,
                      'image': dst.relative_to(ROOT).as_posix(), 'thumb': thumb.relative_to(ROOT).as_posix(),
                      **({'pixelated': True} if small else {})})
    data = json.loads(JSON.read_text(encoding='utf-8'))
    data['items'] = [i for i in data['items'] if not (i['category'] == CAT and i.get('group') == GROUP)] + items
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} images: {[i["title"]["en"] for i in items]}')

main()
