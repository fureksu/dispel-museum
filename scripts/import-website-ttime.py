#!/usr/bin/env python3
"""Website contents / T-TIME Dispel: images that the restored T-TIME page (archives/ttime/english.html) links to.

  Screenshots  the full-size D<number>.jpg images (D8, D10, D11, D13)
               D12.jpg is linked too, but only to the Internet Archive: not recovered locally, so skipped.
  Wallpapers   the .bmp downloads (d-01/d-02 in 1024 and 800 variants)

Images are referenced in place; thumbnails are written to gallery/thumbs/. Safe to re-run.
"""
import json, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'archives' / 'ttime'
JSON = ROOT / 'assets' / 'gallery.json'
THUMBS = ROOT / 'gallery' / 'thumbs'
CAT = 'website'
CATEGORY = {'id': CAT, 'name': {'pl': 'Zawartość stron', 'en': 'Website contents', 'ko': '웹사이트 콘텐츠'}}
SECTIONS = [
    ('T-TIME Dispel/Screenshots', r'href="(D\d+\.jpg)"', lambda n: int(re.findall(r'\d+', n)[0])),
    ('T-TIME Dispel/Wallpapers', r'href="(d-\d+\(\d+\)\.bmp)"', lambda n: tuple(map(int, re.findall(r'\d+', n)))),
]

# Folders whose items are also listed (linked) in another folder: group -> extra placement.
# The T-TIME screenshots were published before the release, so they also appear under Pre-release screenshots.
ALSO_IN = {'T-TIME Dispel/Screenshots': {'category': 'prerelease', 'group': 'T-TIME'}}

def slug(stem):
    return re.sub(r'[^a-z0-9]+', '-', stem.lower()).strip('-')

def main():
    html = (SRC / 'english.html').read_text(encoding='utf-8', errors='replace')
    THUMBS.mkdir(parents=True, exist_ok=True)
    for old in THUMBS.glob('website-ttime-*.webp'):
        old.unlink()
    data = json.loads(JSON.read_text(encoding='utf-8'))
    if not any(c['id'] == CAT for c in data['categories']):
        data['categories'].append(CATEGORY)
    groups = {g for g, _, _ in SECTIONS}
    data['items'] = [i for i in data['items'] if not (i['category'] == CAT and i['group'] in groups)]
    for group, pattern, order in SECTIONS:
        names = sorted(set(re.findall(pattern, html)), key=order)
        done = []
        for n in names:
            p = SRC / n
            if not p.exists():
                print('missing:', n); continue
            thumb = THUMBS / f'website-ttime-{slug(p.stem)}.webp'
            with Image.open(p) as im:
                im.thumbnail((280, 280)); im.convert('RGB').save(thumb, 'WEBP', quality=75)
            item = {'id': f'ttime-{slug(p.stem)}', 'category': CAT, 'group': group, 'title': p.stem,
                    'sources': ['T-TIME'], 'image': p.relative_to(ROOT).as_posix(),
                    'thumb': thumb.relative_to(ROOT).as_posix()}
            also = ALSO_IN.get(group)
            if also and any(c['id'] == also['category'] for c in data['categories']):
                item['alsoIn'] = [also]
            data['items'].append(item)
            done.append(p.stem)
        print(f'{group}: {done}')
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

main()
