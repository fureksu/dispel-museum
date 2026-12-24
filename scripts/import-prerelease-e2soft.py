#!/usr/bin/env python3
"""Pre-release screenshots / E2 Soft.

Usage: python3 scripts/import-prerelease-e2soft.py [SOURCE_DIR]   (default: ~/Desktop/E2Soft)
The folder holds one image: a browser screenshot of the Internet Archive capture (17 Apr 2001) of E2 Soft's
Dispel screenshot page (e2soft.com/dispel/html/screenshot.htm), showing its thumbnails (one image missing).
Copies it unchanged to gallery/prerelease/e2soft/ and rebuilds the folder's items. Safe to re-run.
"""
import json, shutil, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Desktop' / 'E2Soft'
OUT = ROOT / 'gallery' / 'prerelease' / 'e2soft'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'
CAT, GROUP = 'prerelease', 'E2 Soft'
TITLE = {'pl': 'Strona ze screenami E2 Soft (zapis Wayback, 17 IV 2001)',
         'en': 'E2 Soft screenshot page (Wayback capture, 17 Apr 2001)',
         'ko': 'E2 Soft 스크린샷 페이지 (Wayback 보관본, 2001년 4월 17일)'}

def main():
    files = sorted(p for p in SRC.iterdir() if p.suffix.lower() in ('.png', '.jpg', '.jpeg', '.gif'))
    shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
    THUMBS.mkdir(parents=True, exist_ok=True)
    for old in THUMBS.glob(f'{CAT}-e2soft-*.webp'):
        old.unlink()
    items = []
    for n, p in enumerate(files, 1):
        slug = 'screenshot-page' if len(files) == 1 else f'screenshot-page-{n}'
        dst = OUT / f'{slug}{p.suffix.lower()}'
        shutil.copy2(p, dst)
        thumb = THUMBS / f'{CAT}-e2soft-{slug}.webp'
        with Image.open(dst) as im:
            im.thumbnail((280, 280)); im.convert('RGB').save(thumb, 'WEBP', quality=80)
        items.append({'id': f'{CAT}-e2soft-{slug}', 'category': CAT, 'group': GROUP, 'title': TITLE,
                      'sources': ['E2 Soft', 'Wayback Machine'],
                      'image': dst.relative_to(ROOT).as_posix(), 'thumb': thumb.relative_to(ROOT).as_posix()})
    data = json.loads(JSON.read_text(encoding='utf-8'))
    data['items'] = [i for i in data['items'] if not (i['category'] == CAT and i.get('group') == GROUP)] + items
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} image(s)')

main()
