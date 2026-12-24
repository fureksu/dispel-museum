#!/usr/bin/env python3
"""Website contents / Abalon Studio / Headers: header images of the Abalon Studio Dispel site
(archives/abalonet/files/): dispel_frame.gif, colosseum_img.gif, multi.jpg.

Images are referenced in place (also used as their own thumbnails). Safe to re-run.
"""
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'archives' / 'abalonet' / 'files'
JSON = ROOT / 'assets' / 'gallery.json'
CAT, GROUP = 'website', 'Abalon Studio/Headers'
FILES = ['dispel_frame.gif', 'colosseum_img.gif', 'multi.jpg']
CATEGORY = {'id': CAT, 'name': {'pl': 'Zawartość stron', 'en': 'Website contents', 'ko': '웹사이트 콘텐츠'}}

def main():
    items = []
    for n in FILES:
        p = SRC / n
        if not p.exists():
            print('missing:', n); continue
        rel = p.relative_to(ROOT).as_posix()
        with Image.open(p) as im:
            small = im.width < 300
        items.append({'id': f'abalon-header-{p.stem.lower().replace("_", "-")}', 'category': CAT, 'group': GROUP,
                      'title': p.stem, 'sources': ['Abalon Studio'], 'image': rel, 'thumb': rel,
                      **({'pixelated': True} if small else {})})
    data = json.loads(JSON.read_text(encoding='utf-8'))
    if not any(c['id'] == CAT for c in data['categories']):
        data['categories'].append(CATEGORY)
    data['items'] = [i for i in data['items'] if not (i['category'] == CAT and i['group'] == GROUP)] + items
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} images: {[i["title"] for i in items]}')

main()
