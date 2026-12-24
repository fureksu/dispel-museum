#!/usr/bin/env python3
"""Import the PC World Komputer promotional material (Promotional materials / PCWK / ...).

Usage: python3 scripts/import-promo-pcwk.py
Safe to re-run: only the items of these groups are rebuilt, and their descriptions rewritten.
"""
import json, re, shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home() / 'Desktop'
CAT = 'promo'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'

SLIDESHOW_PL = ('Prezentacja zawiera ponad 20 ujęć z gry, która w pełnej, polskojęzycznej wersji będzie dołączona '
                'do jubileuszowego wydania magazynu PC World Komputer. Po rozpakowaniu archiwum należy uruchomić plik sshow.exe.')
TRAILER_PL = ('Film jest prezentacją gry (RPG), która w pełnej, polskojęzycznej wersji będzie dostępna '
              'wraz z numerem jubileuszowym PC World Komputer. (3:07min)')

def trailer_title(p, n):
    m = re.search(r'_(\d)x$', p.stem)
    suffix = {'pl': f' – upscale {m.group(1)}×', 'en': f' – {m.group(1)}× upscale', 'ko': f' – {m.group(1)}× 업스케일'} if m else {'pl': '', 'en': '', 'ko': ''}
    return {'pl': f'Klatka {n}{suffix["pl"]}', 'en': f'Frame {n}{suffix["en"]}', 'ko': f'프레임 {n}{suffix["ko"]}'}

def slideshow_title(p, n):
    return {'pl': f'Ujęcie {p.stem}', 'en': f'Screenshot {p.stem}', 'ko': f'장면 {p.stem}'}

def natural(p):
    m = re.match(r'(\d+)', p.stem)
    return (int(m.group(1)) if m else 10**9, p.stem)

def trailer_order(p):  # original VLC captures first, in time order, then the upscales
    return (0 if p.name.startswith('vlcsnap') else 1, p.name)

GROUPS = [
    dict(group='PCWK/Slideshow', slug='pcwk-slideshow', src=HOME / 'Src', order=natural, title=slideshow_title,
         # the in-game screenshots of the slideshow (not the maps, logos and ads) are also linked into Pre-release screenshots
         also_in={'category': 'prerelease', 'group': 'PCWK'},
         also_stems={'2', '3', '4', '5', '6', '7', '8', '9', '90', '91', '92', '93', '94', '95', '96', '97', '98', '99'},
         pl=SLIDESHOW_PL,
         en='The presentation contains more than 20 screenshots from the game, whose full Polish-language version '
            'will be included with the anniversary issue of PC World Komputer magazine. After extracting the '
            'archive, run the sshow.exe file.',
         ko='이 프레젠테이션에는 게임 장면이 20장 넘게 담겨 있으며, 이 게임의 전체 폴란드어판은 PC World Komputer '
            '잡지 기념호에 수록될 예정입니다. 압축을 푼 뒤 sshow.exe 파일을 실행하세요.'),
    dict(group='PCWK/Zwiastun filmowy', slug='pcwk-trailer', src=HOME / 'pl trailer upscaled', order=trailer_order, title=trailer_title,
         pl=TRAILER_PL,
         en='The film is a presentation of the game (RPG), whose full Polish-language version will be available '
            'with the anniversary issue of PC World Komputer. (3:07 min)',
         ko='이 영상은 게임(RPG)을 소개하는 프레젠테이션이며, 이 게임의 전체 폴란드어판은 PC World Komputer '
            '기념호와 함께 제공될 예정입니다. (3분 7초)'),
]

def main():
    data = json.loads(JSON.read_text(encoding='utf-8'))
    groups = {g['group'] for g in GROUPS}
    data['items'] = [i for i in data['items'] if not (i['category'] == CAT and i.get('group') in groups)]
    THUMBS.mkdir(parents=True, exist_ok=True)
    for g in GROUPS:
        out = ROOT / 'gallery' / CAT / g['slug']
        shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True)
        for old in THUMBS.glob(f'{CAT}-{g["slug"]}-*.webp'):
            old.unlink()
        files = sorted((p for p in g['src'].iterdir() if p.suffix.lower() in ('.jpg', '.jpeg', '.png')), key=g['order'])
        for n, p in enumerate(files, 1):
            ident = re.sub(r'[^A-Za-z0-9]+', '-', p.stem).strip('-').lower()
            dst = out / f'{ident}{p.suffix.lower()}'
            shutil.copy2(p, dst)
            with Image.open(dst) as im:
                im.thumbnail((280, 280)); im.convert('RGB').save(THUMBS / f'{CAT}-{g["slug"]}-{ident}.webp', 'WEBP', quality=75)
            item = {
                'id': f'{CAT}-{g["slug"]}-{ident}', 'category': CAT, 'group': g['group'],
                'title': g['title'](p, n), 'image': dst.relative_to(ROOT).as_posix(),
                'thumb': f'gallery/thumbs/{CAT}-{g["slug"]}-{ident}.webp',
            }
            also = g.get('also_in')
            if also and p.stem in g.get('also_stems', ()) and any(c['id'] == also['category'] for c in data['categories']):
                item['alsoIn'] = [also]
            data['items'].append(item)
        data.setdefault('descriptions', {})[f'{CAT}:{g["group"]}'] = {
            'text': {'pl': g['pl'], 'en': g['en'], 'ko': g['ko']}, 'original': g['pl'], 'originalLang': 'pl'}
        print(f'{g["group"]}: {len(files)} images')
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

main()
