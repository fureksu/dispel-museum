#!/usr/bin/env python3
"""Pre-release screenshots / ag.ru.

Usage: python3 scripts/import-prerelease-agru.py [SOURCE_DIR]   (default: ~/Desktop/pre release pics ag.ru)
Copies the images to gallery/prerelease/ag-ru/ (original file names kept), writes thumbnails and rebuilds the
folder's items. Adds the "Pre-release screenshots" category if missing (and keeps its name up to date). Safe to re-run.
"""
import json, re, shutil, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Desktop' / 'pre release pics ag.ru'
OUT = ROOT / 'gallery' / 'prerelease' / 'ag-ru'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'
CAT, GROUP = 'prerelease', 'ag.ru'
CATEGORY = {'id': CAT, 'name': {'pl': 'Screeny przedpremierowe', 'en': 'Pre-release screenshots', 'ko': '출시 전 스크린샷'}}

def main():
    files = sorted(p for p in SRC.iterdir() if p.suffix.lower() in ('.jpg', '.jpeg', '.png', '.gif'))
    shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
    THUMBS.mkdir(parents=True, exist_ok=True)
    for old in THUMBS.glob(f'{CAT}-agru-*.webp'):
        old.unlink()
    items = []
    for n, p in enumerate(files, 1):
        stem = re.sub(r'[^a-z0-9]+', '-', p.stem.lower()).strip('-')
        dst = OUT / f'{stem}{p.suffix.lower()}'
        shutil.copy2(p, dst)
        thumb = THUMBS / f'{CAT}-agru-{stem}.webp'
        with Image.open(dst) as im:
            im.thumbnail((280, 280)); im.convert('RGB').save(thumb, 'WEBP', quality=75)
        items.append({'id': f'{CAT}-agru-{stem}', 'category': CAT, 'group': GROUP,
                      'title': {'pl': f'Obraz {n}', 'en': f'Picture {n}', 'ko': f'이미지 {n}'},
                      'sources': ['ag.ru'], 'image': dst.relative_to(ROOT).as_posix(),
                      'thumb': thumb.relative_to(ROOT).as_posix()})
    data = json.loads(JSON.read_text(encoding='utf-8'))
    existing = next((c for c in data['categories'] if c['id'] == CAT), None)
    if existing:
        existing['name'] = CATEGORY['name']
    else:
        ids = [c['id'] for c in data['categories']]
        data['categories'].insert(ids.index('website') if 'website' in ids else len(ids), CATEGORY)
    data['items'] = [i for i in data['items'] if not (i['category'] == CAT and i.get('group') == GROUP)] + items
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} images')

main()
