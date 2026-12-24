#!/usr/bin/env python3
"""Import magazine scans into gallery/ and assets/gallery.json.

Usage: python3 scripts/import-scans.py [SOURCE_DIR]   (default: ~/Desktop/skany)

Filename rules:
  "1999 1 216.jpg"                 PC Powerzine, year 1999, month 1, page 216
  "2000 7 216 netpower.jpg"        Net Power
  "<name> - Copy.jpg"              extra image shown on the same page as <name>
  "Igromania_2001-09_048_0032.jpg" Igromania issue 48, 2001-09, page 32
  "Mega_Game_2001_09_(33)_0089.jpg" Mega Game issue 33, 2001-09, page 89

Safe to re-run: only the "magazines" category is rebuilt; other items are kept
(except the sample-* placeholders).
"""
import json, re, shutil, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Desktop' / 'skany'
OUT = ROOT / 'gallery' / 'magazines'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'
MAGS = {'pcp': 'PC Powerzine', 'netpower': 'Net Power', 'igromania': 'Igromania', 'megagame': 'Mega Game'}
ORDER = list(MAGS)

PATTERNS = [
    (re.compile(r'^(\d{4}) (\d{1,2}) (\d+) netpower( - Copy)?\.jpe?g$', re.I), 'netpower'),
    (re.compile(r'^(\d{4}) (\d{1,2}) (\d+)( - Copy)?\.jpe?g$', re.I), 'pcp'),
    (re.compile(r'^Igromania_(\d{4})-(\d{2})_(\d+)_(\d+)( - Copy)?\.jpe?g$', re.I), 'igromania'),
    (re.compile(r'^Mega_Game_(\d{4})_(\d{2})_\((\d+)\)_(\d+)( - Copy)?\.jpe?g$', re.I), 'megagame'),
]

def parse(name):
    for rx, mag in PATTERNS:
        m = rx.match(name)
        if not m:
            continue
        g = m.groups()
        if mag in ('pcp', 'netpower'):
            year, month, page, copy = int(g[0]), int(g[1]), int(g[2]), bool(g[3]); issue = None
        else:
            year, month, issue, page, copy = int(g[0]), int(g[1]), int(g[2]), int(g[3]), bool(g[4])
        return dict(mag=mag, year=year, month=month, issue=issue, page=page, copy=copy)
    return None

def issue_key(r):
    return f"{r['issue']}-{r['year']}-{r['month']:02d}" if r['issue'] else f"{r['year']}-{r['month']:02d}"

def group_label(r):
    ym = f"{r['year']}-{r['month']:02d}"
    return f"{MAGS[r['mag']]}/#{r['issue']} ({ym})" if r['issue'] else f"{MAGS[r['mag']]}/{ym}"

def main():
    files = sorted(p for p in SRC.iterdir() if p.is_file())
    pages, skipped = {}, []
    for p in files:
        r = parse(p.name)
        if not r:
            skipped.append(p.name); continue
        key = (r['mag'], r['year'], r['month'], r['issue'], r['page'])
        pages.setdefault(key, dict(r, files=[], extra=[]))
        (pages[key]['extra'] if r['copy'] else pages[key]['files']).append(p)
    orphans = [k for k, v in pages.items() if not v['files']]
    if orphans:
        print('WARNING: copy without original:', orphans)

    for m in MAGS:  # only this script's folders: other magazines keep theirs
        shutil.rmtree(OUT / m, ignore_errors=True)
    OUT.mkdir(parents=True, exist_ok=True)
    THUMBS.mkdir(parents=True, exist_ok=True)
    for mag in MAGS:  # only this script's thumbnails; other imports keep theirs
        for old in THUMBS.glob(f'{mag}-*.webp'):
            old.unlink()

    items = []
    for key in sorted(pages, key=lambda k: (ORDER.index(k[0]), k[1], k[2], k[4])):
        v = pages[key]
        if not v['files']:
            continue
        mag, year, month, issue, page = key
        slug = f"{mag}-{issue_key(v)}-{page}"
        folder = OUT / mag / issue_key(v)
        folder.mkdir(parents=True, exist_ok=True)
        images = []
        for n, src in enumerate(v['files'] + v['extra']):
            dst = folder / (f'{page}.jpg' if n == 0 else f'{page}-{n + 1}.jpg')
            shutil.copy2(src, dst)
            images.append(dst.relative_to(ROOT).as_posix())
        with Image.open(folder / f'{page}.jpg') as im:
            im.thumbnail((280, 280)); im.convert('RGB').save(THUMBS / f'{slug}.webp', 'WEBP', quality=75)
        items.append({
            'id': slug, 'category': 'magazines', 'group': group_label(v),
            'magazine': MAGS[mag], 'year': year, 'month': month,
            **({'issue': issue} if issue else {}), 'pageNo': page,
            'title': {'pl': f's. {page}', 'en': f'p. {page}', 'ko': f'{page}쪽'},
            'image': images[0], 'images': images,
            'thumb': f'gallery/thumbs/{slug}.webp',
        })

    data = json.loads(JSON.read_text(encoding='utf-8'))
    # rebuild only this script's magazines; other magazines (e.g. PC World Komputer) and categories are kept
    mine = set(MAGS.values())
    keep = [i for i in data['items'] if not (i['category'] == 'magazines' and i.get('magazine') in mine)
            and not i['id'].startswith('sample-')]
    data['items'] = keep + items
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} pages, {sum(len(i["images"]) for i in items)} images; skipped: {skipped or "none"}')

main()
