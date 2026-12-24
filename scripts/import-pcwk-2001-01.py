#!/usr/bin/env python3
"""Magazine scans / PC World Komputer / 2001-01 (issue 1/2001): the 19-page Dispel feature "Dispel - powrót bogów".

Usage: python3 scripts/import-pcwk-2001-01.py [SOURCE_DIR]   (default: ~/Downloads/ilovepdf_pages-to-jpg)
The source is a PDF exported to JPG: 19 files of ~4800x7100 px (12-20 MB each, 244 MB total), too big for the site.
Each page is downscaled to at most 3000 px on its long side (JPEG q82, progressive) and a 280 px thumbnail is written.
Source pages 1-18 are magazine pages 161-178 (the printed page number is visible on every scan). Page 19 is a
fold-out insert (the game's box insert, unfolded), not a magazine page, so it has no page number.
Safe to re-run; only this issue's items are rebuilt.
"""
import json, re, shutil, sys
from pathlib import Path
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Downloads' / 'ilovepdf_pages-to-jpg'
OUT = ROOT / 'gallery' / 'magazines' / 'pcwk' / '2001-01'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'
MAX_SIDE, FIRST_PAGE = 3000, 161
MAG, GROUP, YEAR, MONTH = 'PC World Komputer', 'PC World Komputer/2001-01', 2001, 1
INSERT_TITLE = {'pl': 'Wkładka z grą (rozkładówka)', 'en': 'Game insert (unfolded)', 'ko': '게임 삽입물 (펼친 면)'}

def main():
    files = sorted(SRC.glob('*_page-*.jpg'), key=lambda p: int(re.search(r'page-(\d+)', p.name).group(1)))
    shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
    THUMBS.mkdir(parents=True, exist_ok=True)
    for old in THUMBS.glob('pcwk-2001-01-*.webp'):
        old.unlink()
    items = []
    for idx, p in enumerate(files, 1):
        is_insert = idx == 19
        page = None if is_insert else FIRST_PAGE + idx - 1
        slug = 'insert' if is_insert else str(page)
        with Image.open(p) as im:
            im.draft('RGB', (MAX_SIDE, MAX_SIDE))
            im = im.convert('RGB')
            im.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
            dst = OUT / f'{slug}.jpg'
            im.save(dst, 'JPEG', quality=82, optimize=True, progressive=True)
            im.thumbnail((280, 280), Image.LANCZOS)
            thumb = THUMBS / f'pcwk-2001-01-{slug}.webp'
            im.save(thumb, 'WEBP', quality=75)
        items.append({
            'id': f'pcwk-2001-01-{slug}', 'category': 'magazines', 'group': GROUP,
            'magazine': MAG, 'year': YEAR, 'month': MONTH, 'issue': 1,
            **({'pageNo': page, 'title': {'pl': f's. {page}', 'en': f'p. {page}', 'ko': f'{page}쪽'}} if page
               else {'title': INSERT_TITLE}),
            'image': dst.relative_to(ROOT).as_posix(), 'thumb': thumb.relative_to(ROOT).as_posix(),
        })
        print(f'{p.name} -> {dst.name} ({dst.stat().st_size // 1024} KB)')
    data = json.loads(JSON.read_text(encoding='utf-8'))
    data['items'] = [i for i in data['items'] if not (i['category'] == 'magazines' and i.get('group') == GROUP)] + items
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} pages')

main()
