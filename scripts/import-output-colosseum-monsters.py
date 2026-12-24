#!/usr/bin/env python3
"""Game output / Colosseum Monsters: animated GIFs of three Dispel Colosseum (multiplayer) monsters.

Usage: python3 scripts/import-output-colosseum-monsters.py [SOURCE_DIR]   (default: ~/Desktop/New Folder)
Source files: cyclops.13.gif, lizardman.8.gif, specter.8.gif. They are byte-identical to the Abalon Studio
"multi" animations cy_s.gif, lzm_s.gif and spe_s.gif (archives/abalonet/dispel/img/animation/multi/).
GIFs are copied unchanged to gallery/output/colosseum-monsters/ and used as their own (animated) thumbnails.
Safe to re-run.
"""
import json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Desktop' / 'New Folder'
OUT = ROOT / 'gallery' / 'output' / 'colosseum-monsters'
JSON = ROOT / 'assets' / 'gallery.json'
CAT, GROUP = 'output', 'Colosseum Monsters'

def main():
    files = sorted(p for p in SRC.iterdir() if p.suffix.lower() == '.gif')
    shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
    items = []
    for p in files:
        name = p.stem.split('.')[0]  # "cyclops.13" -> "cyclops"
        slug = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
        dst = OUT / f'{slug}.gif'
        shutil.copy2(p, dst)
        rel = dst.relative_to(ROOT).as_posix()
        items.append({'id': f'{CAT}-colosseum-monster-{slug}', 'category': CAT, 'group': GROUP,
                      'title': name.capitalize(), 'image': rel, 'thumb': rel, 'pixelated': True})
    data = json.loads(JSON.read_text(encoding='utf-8'))
    data['items'] = [i for i in data['items'] if not (i['category'] == CAT and i.get('group') == GROUP)] + items
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} GIFs: {[i["title"] for i in items]}')

main()
