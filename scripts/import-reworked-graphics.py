#!/usr/bin/env python3
"""Reworked graphics: the game's menu and window pictures with the lettering removed.

Usage: python3 scripts/import-reworked-graphics.py [TEXTLESS_PROJECT]   (default: ~/Projects/dispel-textless)
Reads the finished .spr files in TEXTLESS_PROJECT/output with its own tools/spr.py, writes PNG files to
gallery/reworked/ and thumbnails, and replaces the "reworked" category in assets/gallery.json. Safe to re-run.
"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'Projects' / 'dispel-textless'
sys.dont_write_bytecode = True
sys.path.insert(0, str(SRC / 'tools'))
import spr

OUT = ROOT / 'gallery' / 'reworked'
THUMBS = ROOT / 'gallery' / 'thumbs'
JSON = ROOT / 'assets' / 'gallery.json'
CAT = 'reworked'
NAME = {'pl': 'Przerobione grafiki', 'en': 'Reworked graphics', 'ko': '수정한 그래픽'}
TEXT = {
    'pl': 'Grafiki menu i okien gry z usuniętymi napisami. Podstawą jest koreańska wersja 1.42; miejsca po literach wypełniono wzorem kamienia z gry, sąsiednimi fragmentami obrazu i fragmentami z innych wersji językowych, a część przycisków i ozdób odtworzono. To przeróbki, a nie oryginalne pliki gry.',
    'en': "Menu and window graphics of the game with the lettering removed. They are based on the Korean version 1.42; the places left by the letters were filled with the game's own stone pattern, neighbouring parts of the picture and parts of other language versions, and some buttons and ornaments were redrawn. These are modified pictures, not original game files.",
    'ko': '글자를 지운 게임 메뉴와 창 그래픽입니다. 한국어판 1.42를 바탕으로 했으며, 글자가 있던 자리는 게임의 돌무늬, 그림의 주변 부분, 다른 언어판의 일부로 채웠고 일부 버튼과 장식은 다시 그렸습니다. 원본 게임 파일이 아니라 수정한 그림입니다.',
}
TILE = 'Stone tile'
TILE_TEXT = {
    'pl': 'To nie jest plik z gry, lecz rekonstrukcja. Okna gry używają jednego powtarzającego się wzoru kamienia (ok. 322 × 287 pikseli). Odtworzono go, nakładając na siebie kamienne fragmenty wielu ekranów z wersji koreańskiej, polskiej i rosyjskiej. Odzyskano około 92% wzoru; gładkie szare miejsca to brakujące 8%, zasłonięte we wszystkich użytych oknach. Obraz pokazuje sam rysunek kamienia w szarości, bez kolorów i jasności z gry.',
    'en': 'This is a reconstruction, not a file from the game. The game windows use one repeating stone pattern (about 322 × 287 pixels). It was rebuilt by overlaying the stone areas of many screens from the Korean, Polish and Russian versions. About 92% of the pattern was recovered; the flat grey spots are the missing 8%, covered in every window used. The picture shows only the stone detail in grey, without the colours and brightness of the game.',
    'ko': '게임 파일이 아니라 복원한 그림입니다. 게임의 창은 반복되는 하나의 돌무늬(약 322 × 287픽셀)를 사용합니다. 한국어판, 폴란드어판, 러시아어판 여러 화면의 돌 부분을 겹쳐서 복원했습니다. 무늬의 약 92%를 되살렸으며, 평평한 회색 부분은 사용한 모든 창에서 가려져 있던 나머지 8%입니다. 게임의 색과 밝기 없이 돌의 세부 무늬만 회색으로 보여 줍니다.',
}
C, M, W, B = 'Character creation', 'Main menu and multiplayer', 'Game windows', 'Buttons'
# (group, file, frame, Polish, English, Korean); pictures that differ only in invisible details are listed once
FILES = [
    (C, 'inter/menu/name.spr', 0, 'Imię', 'Name', '이름'),
    (C, 'inter/menu/class.spr', 0, 'Klasa', 'Class', '직업'),
    (C, 'inter/menu/attrib.spr', 0, 'Atrybuty', 'Attributes', '능력치'),
    (C, 'inter/menu/skill.spr', 0, 'Umiejętności', 'Skills', '기술'),
    (C, 'inter/menu/appear.spr', 0, 'Wygląd', 'Appearance', '외모'),
    (M, 'menu/background.spr', 0, 'Okno menu (4 przyciski)', 'Menu window (4 buttons)', '메뉴 창 (버튼 4개)'),
    (M, 'menu/background.spr', 1, 'Okno menu (6 przycisków)', 'Menu window (6 buttons)', '메뉴 창 (버튼 6개)'),
    (M, 'menu/mback.spr', 0, 'Ekran gry wieloosobowej', 'Multiplayer screen', '멀티플레이 화면'),
    (M, 'menu/selectcharbg.spr', 0, 'Wybór postaci', 'Character selection', '캐릭터 선택'),
    (M, 'menu/selectgamebg.spr', 0, 'Wybór gry', 'Game selection', '게임 선택'),
    (M, 'menu/creategamebg.spr', 0, 'Tworzenie gry', 'Game creation', '게임 만들기'),
    (W, 'inter/interface.spr', 0, 'Dolny pasek gry', 'Bottom bar', '하단 바'),
    (W, 'inter/inventory.spr', 0, 'Ekwipunek - strona 1', 'Inventory - page 1', '소지품 - 1쪽'),
    (W, 'inter/inventory2.spr', 0, 'Ekwipunek - strona 2', 'Inventory - page 2', '소지품 - 2쪽'),
    (W, 'inter/inventory3.spr', 0, 'Ekwipunek - strona 3', 'Inventory - page 3', '소지품 - 3쪽'),
    (W, 'inter/subwindow/ch_attrib1.spr', 0, 'Statystyki postaci - strona 1', 'Character statistics - page 1', '캐릭터 정보 - 1쪽'),
    (W, 'inter/subwindow/ch_attrib2.spr', 0, 'Statystyki postaci - strona 2', 'Character statistics - page 2', '캐릭터 정보 - 2쪽'),
    (W, 'inter/subwindow/ch_attrib3.spr', 0, 'Statystyki postaci - strona 3', 'Character statistics - page 3', '캐릭터 정보 - 3쪽'),
    *[(W, f'inter/subwindow/editweapon{n}.spr', 0, f'Ulepszanie - zakładka {n}', f'Upgrading - tab {n}', f'강화 - 탭 {n}') for n in range(1, 6)],
    (W, 'inter/subwindow/editweapon.spr', 0, 'Ulepszanie - starsze okno, nieużywane', 'Upgrading - older window, unused', '강화 - 사용되지 않는 이전 창'),
    (W, 'inter/subwindow/weapadd.spr', 0, 'Ulepszanie - panel boczny', 'Upgrading - side panel', '강화 - 옆 패널'),
    (W, 'inter/subwindow/storeweap1.spr', 0, 'Sklep z bronią', 'Weapon shop', '무기 상점'),
    (W, 'inter/subwindow/storeitem1.spr', 0, 'Sklep z przedmiotami', 'Item shop', '아이템 상점'),
    (W, 'inter/subwindow/storemagic1.spr', 0, 'Sklep z magią', 'Magic shop', '마법 상점'),
    (W, 'inter/subwindow/storeinn1.spr', 0, 'Karczma', 'Inn', '여관'),
    (W, 'inter/subwindow/goldwindow.spr', 0, 'Okno złota', 'Gold window', '금화 창'),
    *[(B, 'menu/menubutton.spr', n, f'Przycisk menu {n + 1}', f'Menu button {n + 1}', f'메뉴 버튼 {n + 1}') for n in range(8)],
    *[(B, 'inter/menu/class.spr', n, f'Przycisk klasy {n}', f'Class button {n}', f'직업 버튼 {n}') for n in range(1, 9)],
    *[(B, 'inter/menu/skill.spr', n, f'Przycisk umiejętności {n}', f'Skill button {n}', f'기술 버튼 {n}') for n in range(1, 11)],
    (B, 'inter/button/inter-b-menu-on.spr', 0, 'Przycisk menu na dolnym pasku', 'Menu button of the bottom bar', '하단 바의 메뉴 버튼'),
    (B, 'main/button/donebtn.spr', 0, 'Owalny przycisk', 'Oval button', '타원형 버튼'),
    (B, 'menu/multibtn.spr', 0, 'Okrągły przycisk', 'Round button', '원형 버튼'),
    *[(B, 'menu/mbutton.spr', n, f'Przycisk gry wieloosobowej {n + 1}', f'Multiplayer button {n + 1}', f'멀티플레이 버튼 {n + 1}') for n in range(3)],
]

def main():
    index = {p.relative_to(SRC / 'output').as_posix().lower(): p for p in (SRC / 'output').rglob('*') if p.is_file()}
    shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
    for old in THUMBS.glob(f'{CAT}-*.webp'):
        old.unlink()
    items, seen = [], {}
    for group, key, n, pl, en, ko in FILES:
        frames = spr.read(str(index[key]))[1]
        px = frames[n].px; rgb = spr.rgb(px, spr.is555(frames)).astype(np.uint8)
        if px.tobytes() in seen:
            print('same picture:', en, '=', seen[px.tobytes()]); continue
        seen[px.tobytes()] = en
        slug = key.split('/')[-1][:-4] + (f'-{n}' if n or key == 'menu/background.spr' else '')
        alpha = np.where(px == 0, 0, 255).astype(np.uint8)
        im = Image.fromarray(np.dstack([rgb, alpha]) if 'interface' in key else rgb)   # the rest is shown on black, its darkest pixels are black too
        im.save(OUT / f'{slug}.png', optimize=True)
        im.thumbnail((280, 280)); im.save(THUMBS / f'{CAT}-{slug}.webp', 'WEBP', quality=82)
        items.append({'id': f'{CAT}-{slug}', 'category': CAT, 'group': group, 'title': {'pl': pl, 'en': en, 'ko': ko},
                      'image': f'gallery/reworked/{slug}.png', 'thumb': f'gallery/thumbs/{CAT}-{slug}.webp', 'pixelated': True, 'fit': True})
    t = np.load(SRC / 'stone.npz')['tile']          # stone detail around 0; 0 = never seen
    im = Image.fromarray(np.clip(110 + t * 38, 0, 255).astype(np.uint8)); im.save(OUT / 'stone-tile.png', optimize=True)
    im.thumbnail((280, 280)); im.save(THUMBS / f'{CAT}-stone-tile.webp', 'WEBP', quality=82)
    items.append({'id': f'{CAT}-stone-tile', 'category': CAT, 'group': TILE,
                  'title': {'pl': 'Wzór kamienia (rekonstrukcja)', 'en': 'Stone tile (reconstruction)', 'ko': '돌무늬 타일 (복원)'},
                  'image': 'gallery/reworked/stone-tile.png', 'thumb': f'gallery/thumbs/{CAT}-stone-tile.webp', 'pixelated': True, 'fit': True})
    assert len({i['id'] for i in items}) == len(items)
    data = json.loads(JSON.read_text(encoding='utf-8'))
    data['categories'] = [c for c in data['categories'] if c['id'] != CAT] + [{'id': CAT, 'name': NAME, 'separator': True}]
    data['items'] = [i for i in data['items'] if i['category'] != CAT] + items
    data['descriptions'][CAT] = {'text': TEXT}
    data['descriptions'][f'{CAT}:{TILE}'] = {'text': TILE_TEXT}
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(len(items), 'pictures')

main()
