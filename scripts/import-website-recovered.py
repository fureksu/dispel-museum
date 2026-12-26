#!/usr/bin/env python3
"""Website contents / pictures recovered from the Internet Archive in December 2026.

Usage: python3 scripts/import-website-recovered.py [SOURCE_DIR]
SOURCE_DIR (default: ~/Documents/ChatGPT/Dispel Recovered) holds the downloaded files.
Pictures that are back on their archived pages are used in place; the others are copied unchanged to
gallery/website/recovered/. Wayback address of every file: docs/research/recovered-pictures.md. Safe to re-run.
"""
import json, shutil, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Documents' / 'ChatGPT' / 'Dispel Recovered'
OUT = ROOT / 'gallery' / 'website' / 'recovered'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'
PREFIX = 'recovered-'
E2, TT, AB, RU = 'E2 Soft', 'T-TIME', 'Abalon Studio', 'Russobit-M'
def L(pl, en, ko): return {'pl': pl, 'en': en, 'ko': ko}
def shot(n): return L(f'Zrzut ekranu {n}, pełny rozmiar', f'Screenshot {n}, full size', f'스크린샷 {n}, 원본 크기')

# (id, source site, group, title, file in SOURCE_DIR, or path in archives/)
ITEMS = [
    *[(f'e2-screenshot-{n}', E2, 'E2 Soft/Screenshots', shot(n), f'archives/english/steel/game{n}-b.gif') for n in (2, 3, 5)],
    ('e2-knight', E2, 'E2 Soft/Characters', L('Rycerz', 'Knight', '기사'), 'archives/e2/char/kisa-b01.jpg'),
    ('e2-box', E2, 'E2 Soft/Box', L('Pudełko, wydanie koreańskie', 'Box, Korean release', '한국어판 패키지'), 'e2soft-images-dispel2.jpg'),
    ('e2-box-shop', E2, 'E2 Soft/Box', L('Pudełko, sklep E2 Soft', 'Box, E2 Soft shop', '패키지, E2 Soft 쇼핑몰'), 'e2soft-shop-dispel2.jpg'),
    ('e2-design', E2, 'E2 Soft/Site graphics', L('Projekt strony angielskiej (plik Photoshopa)', 'Design of the English site (Photoshop file)', '영문 사이트 디자인 (포토샵 파일)'), 'e2soft-english-dispel-psd.png'),
    ('e2-logo-homepage', E2, 'E2 Soft/Site graphics', L('Baner „Strona domowa Dispel”', 'Banner "Dispel homepage"', '배너 "디스펠 홈페이지"'), 'e2soft-right-dispel.gif'),
    ('e2-logo', E2, 'E2 Soft/Site graphics', L('Baner Dispel', 'Dispel banner', '디스펠 배너'), 'e2soft-left-dispel.gif'),
    ('e2-icon', E2, 'E2 Soft/Site graphics', L('Ikona gry', 'Game icon', '게임 아이콘'), 'e2soft-con1-dispel.gif'),
    ('e2-title-2', E2, 'E2 Soft/Site graphics', L('Nagłówek', 'Heading', '제목'), 'e2soft-con3-dispelt.gif'),
    ('ttime-box', TT, 'T-TIME Dispel/Box', L('Pudełko, wydanie tajwańskie', 'Box, Taiwanese release', '대만판 패키지'), 'ttime-big-dispel.gif'),
    ('ttime-box-purple', TT, 'T-TIME Dispel/Box', L('Pudełko, fioletowe tło', 'Box, purple background', '패키지 (보라색 배경)'), 'ttime-rpg-dispel.jpg'),
    ('ttime-box-news', TT, 'T-TIME Dispel/Box', L('Pudełko, strona z wiadomościami', 'Box, news page', '패키지 (뉴스 페이지)'), 'ttime-news-release-dispelbox.jpg'),
    ('ttime-box-small', TT, 'T-TIME Dispel/Box', L('Pudełko, miniatura', 'Box, small picture', '패키지 (작은 그림)'), 'ttime-small-dispel.gif'),
    ('ttime-logo', TT, 'T-TIME Dispel/Logos', L('Logo 1', 'Logo 1', '로고 1'), 'ttime-hotgame-dis.jpg'),
    ('ttime-logo-2', TT, 'T-TIME Dispel/Logos', L('Logo 2', 'Logo 2', '로고 2'), 'ttime-hotgame-dis.gif'),
    ('russobit-box', RU, 'Russobit-M/Box', L('Pudełko, wydanie rosyjskie', 'Box, Russian release', '러시아판 패키지'), 'russobit-box.jpg'),
    *[(f'russobit-screenshot-{n}', RU, 'Russobit-M/Screenshots', L(f'{pl} (miniatura)', f'{en} (small picture)', f'{ko} (작은 그림)'), f'russobit-screenshot-{n}.gif') for n, (pl, en, ko) in enumerate([
        ('Menu główne', 'Main menu', '메인 메뉴'), ('Ekwipunek', 'Equipment', '장비 창'), ('Rozmowa z królem', 'Talk with the king', '왕과의 대화'),
        ('Wnętrze budynku', 'Inside a building', '건물 내부'), ('Brama miasta', 'City gate', '도시 성문'), ('Walka', 'Fight', '전투'),
        ('Mapa świata', 'World map', '월드맵'), ('Panel boczny', 'Side panel', '사이드 패널'), ('Okno z tekstem', 'Text box', '텍스트 창'), ('Rozmowa w budynku', 'Talk indoors', '실내 대화')], 1)],
    ('abalon-game-school', AB, 'Abalon Studio/Link banners', L('Baner szkoły tworzenia gier', 'Game school banner', '게임스쿨 배너'), 'abalonet-link-kgca.gif'),
]

def main():
    shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
    THUMBS.mkdir(parents=True, exist_ok=True)
    for old in THUMBS.glob(f'{PREFIX}*.webp'):
        old.unlink()
    items = []
    for id_, site, group, title, name in ITEMS:
        if name.startswith('archives/'):
            img = ROOT / name
        else:
            img = OUT / name; shutil.copy2(SRC / name, img)
        thumb = THUMBS / f'{PREFIX}{id_}.webp'
        with Image.open(img) as im:
            small = max(im.size) <= 100
            im = im.convert('RGBA'); im.thumbnail((280, 280)); im.save(thumb, 'WEBP', quality=80)
        items.append({'id': PREFIX + id_, 'category': 'website', 'group': group, 'title': title,
                      'sources': [site, 'Wayback Machine'],
                      'image': img.relative_to(ROOT).as_posix(), 'thumb': thumb.relative_to(ROOT).as_posix(),
                      **({'alsoIn': [{'category': 'prerelease', 'group': 'E2 Soft'}]} if group == 'E2 Soft/Screenshots' else {}),
                      **({'pixelated': True} if small else {})})
    data = json.loads(JSON.read_text(encoding='utf-8'))
    old = [n for n, i in enumerate(data['items']) if i['id'].startswith(PREFIX)]
    keep = [i for i in data['items'] if not i['id'].startswith(PREFIX)]
    at = old[0] if old else max(n for n, i in enumerate(keep) if i['category'] == 'website') + 1
    data['items'] = keep[:at] + items + keep[at:]
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(items)} images')

main()
