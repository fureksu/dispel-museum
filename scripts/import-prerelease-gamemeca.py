#!/usr/bin/env python3
"""Online Review / GameMeca / Colosseum.

(The script keeps its old name; GameMeca used to live under Pre-release screenshots and was moved to its own
category "Online Review".)

Usage: python3 scripts/import-prerelease-gamemeca.py [SOURCE_DIR]   (default: ~/Desktop/gamemeca)
Five small (120x90) screenshots from the Korean site GameMeca. They are copied unchanged to
gallery/review/gamemeca-colosseum/ and used as their own thumbnails (the viewer shows them pixelated).
Adds the "Online Review" category (just above "Game output") if missing, and removes the old
Pre-release screenshots / GameMeca items and files. Safe to re-run.
"""
import json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Desktop' / 'gamemeca'
OUT = ROOT / 'gallery' / 'review' / 'gamemeca-colosseum'
OLD_OUT = ROOT / 'gallery' / 'prerelease' / 'gamemeca-colosseum'
JSON = ROOT / 'assets' / 'gallery.json'
CAT, GROUP = 'review', 'GameMeca/Colosseum'
CATEGORY = {'id': CAT, 'name': {'pl': 'Recenzje online', 'en': 'Online Review', 'ko': '온라인 리뷰'}}

def main():
    files = sorted(p for p in SRC.iterdir() if p.suffix.lower() in ('.jpg', '.jpeg', '.png', '.gif'))
    shutil.rmtree(OUT, ignore_errors=True); shutil.rmtree(OLD_OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    items = []
    for n, p in enumerate(files, 1):
        stem = re.sub(r'[^a-z0-9]+', '-', p.stem.lower()).strip('-')
        dst = OUT / f'{stem}{p.suffix.lower()}'
        shutil.copy2(p, dst)
        rel = dst.relative_to(ROOT).as_posix()
        items.append({'id': f'{CAT}-gamemeca-{stem}', 'category': CAT, 'group': GROUP,
                      'title': {'pl': f'Screen {n}', 'en': f'Screenshot {n}', 'ko': f'스크린샷 {n}'},
                      'sources': ['GameMeca'], 'image': rel, 'thumb': rel, 'pixelated': True})
    data = json.loads(JSON.read_text(encoding='utf-8'))
    if not any(c['id'] == CAT for c in data['categories']):
        ids = [c['id'] for c in data['categories']]
        data['categories'].insert(ids.index('output') if 'output' in ids else len(ids), CATEGORY)
    data['items'] = [i for i in data['items']
                     if not (i['category'] == 'prerelease' and (i.get('group') or '').startswith('GameMeca'))
                     and not (i['category'] == CAT and i.get('group') == GROUP)] + items
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} images')

main()
