#!/usr/bin/env python3
"""Reworked graphics: the game's menu and window pictures with the lettering removed.

Usage: python3 scripts/import-reworked-graphics.py [TEXTLESS_PROJECT]   (default: ~/Projects/dispel-textless)
Reads the finished .spr files in TEXTLESS_PROJECT/output with its own tools/spr.py, writes PNG files to
gallery/reworked/ and thumbnails, replaces the "reworked" category in assets/gallery.json and packs the .spr files into
files/dispel-textless-spr.zip (then run scripts/build-files.py). Safe to re-run.
"""
import json, shutil, sys, zipfile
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
    'pl': 'Grafiki menu i okien gry z usuniętymi napisami. Podstawą jest koreańska wersja 1.42; miejsca po literach wypełniono wzorem kamienia z gry, sąsiednimi fragmentami obrazu i fragmentami z innych wersji językowych, a część przycisków i ozdób odtworzono. Symbole na zakładkach dziennika pochodzą z wersji rosyjskiej. Brakujące ściany Labiryntu Ciemności dorysowano według mapy z gry. „Legowisko Białego Smoka ALT” to nowy rysunek: posąg sfinksa, który w grze stoi przy wejściu do legowiska. Na zakładkach dziennika ALT książkę narysowano od nowa, w stylu klucza i sztyletu. To przeróbki, a nie oryginalne pliki gry.',
    'en': "Menu and window graphics of the game with the lettering removed. They are based on the Korean version 1.42; the places left by the letters were filled with the game's own stone pattern, neighbouring parts of the picture and parts of other language versions, and some buttons and ornaments were redrawn. The symbols on the journal bookmarks come from the Russian version. The missing walls of the Maze of Darkness were drawn from the level map in the game. \"White dragon's lair ALT\" is a new drawing: the sphinx statue that stands at the entrance of the lair in the game. On the ALT journal bookmarks the book was drawn anew in the style of the key and the dagger. These are modified pictures, not original game files.",
    'ko': '글자를 지운 게임 메뉴와 창 그래픽입니다. 한국어판 1.42를 바탕으로 했으며, 글자가 있던 자리는 게임의 돌무늬, 그림의 주변 부분, 다른 언어판의 일부로 채웠고 일부 버튼과 장식은 다시 그렸습니다. 일지 책갈피의 기호는 러시아어판에서 가져왔습니다. 어둠의 미로에서 빠진 벽은 게임 속 맵을 보고 그려 넣었습니다. "White dragon\'s lair ALT"는 게임에서 화이트 드래곤의 던젼 입구에 있는 스핑크스 석상을 새로 그린 그림입니다. ALT 일지 책갈피의 책은 열쇠와 단검에 맞추어 새로 그렸습니다. 원본 게임 파일이 아니라 수정한 그림입니다.',
}
TILE = 'Stone tile'
TILE_TEXT = {
    'pl': 'To nie są pliki z gry, lecz rekonstrukcje. Okna gry używają jednego powtarzającego się wzoru kamienia (ok. 322 × 287 pikseli). Pierwszy obraz powstał przez nałożenie na siebie kamiennych fragmentów wielu ekranów z wersji koreańskiej, polskiej i rosyjskiej. Odzyskano około 92% wzoru; gładkie szare miejsca to brakujące 8%, zasłonięte we wszystkich użytych oknach. Drugi obraz, pełniejszy, łączy lewą część wzoru z prawą, widoczną tylko na dużych ekranach; użyto też wersji hiszpańskiej. Około 97% pochodzi z gry, a pozostałe 3% wypełniono sztucznie pasującą fakturą, więc wzór powtarza się bez widocznych przerw. Obrazy pokazują sam rysunek kamienia w szarości, bez kolorów i jasności z gry.',
    'en': 'These are reconstructions, not files from the game. The game windows use one repeating stone pattern (about 322 × 287 pixels). The first picture was made by overlaying the stone areas of many screens from the Korean, Polish and Russian versions. About 92% of the pattern was recovered; the flat grey spots are the missing 8%, covered in every window used. The second, more complete picture joins the left part of the pattern with the right part, which only the large screens show; the Spanish version was used as well. About 97% of it comes from the game and the other 3% was filled in artificially with matching texture, so the pattern repeats without visible gaps. The pictures show only the stone detail in grey, without the colours and brightness of the game.',
    'ko': '게임 파일이 아니라 복원한 그림입니다. 게임의 창은 반복되는 하나의 돌무늬(약 322 × 287픽셀)를 사용합니다. 첫 번째 그림은 한국어판, 폴란드어판, 러시아어판 여러 화면의 돌 부분을 겹쳐서 만들었습니다. 무늬의 약 92%를 되살렸으며, 평평한 회색 부분은 사용한 모든 창에서 가려져 있던 나머지 8%입니다. 더 완전한 두 번째 그림은 무늬의 왼쪽 부분과 큰 화면에서만 보이는 오른쪽 부분을 이은 것이며, 스페인어판도 사용했습니다. 약 97%는 게임에서 가져온 것이고 나머지 3%는 어울리는 질감으로 인위적으로 채워서, 무늬가 눈에 띄는 빈틈 없이 반복됩니다. 게임의 색과 밝기 없이 돌의 세부 무늬만 회색으로 보여 줍니다.',
}
C, M, W, B, J = 'Character creation', 'Main menu and multiplayer', 'Game windows', 'Buttons', 'Maps and journal'
Q = 'extraingame/quest.spr'
ALT = 'alt/' + Q          # TEXTLESS_PROJECT/output-alt: new drawings, not in the archive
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
    (J, Q, 0, "Mapa - Aesh (region)", "Map - Aesh (region)", "지도 - 에쉬 (지역)"),
    (J, Q, 1, "Mapa - Shereg (region)", "Map - Shereg (region)", "지도 - 쉐레그 (지역)"),
    (J, Q, 2, "Mapa - Yam (region)", "Map - Yam (region)", "지도 - 얌 (지역)"),
    # location pictures; titles as written on the Polish map and on the Korean one, which is in English
    (J, Q, 8, "Szczątki bogów", "Remains of gods", "Remains of gods"),
    (J, Q, 9, "Jaskinia gnomów", "Gnome's cave", "Gnome's cave"),
    (J, Q, 10, "Ogród światła", "Garden of light", "Garden of light"),
    (J, Q, 11, "Ołtarz Vary", "Vara's altar", "Vara's altar"),
    (J, Q, 12, "Loch pieczęci", "Dungeon of seals", "Dungeon of seals"),
    (J, Q, 13, "Jaskinia goblinów", "Goblins' cave", "Goblins' cave"),
    (J, Q, 14, "Jaskinia bandytów", "Bandits' cave", "Bandits' cave"),
    (J, Q, 31, "Legowisko Białego Smoka", "White dragon's lair", "White dragon's lair"),
    (J, ALT, 31, "Legowisko Białego Smoka ALT", "White dragon's lair ALT", "White dragon's lair ALT"),
    (J, Q, 32, "Mistyczne posągi", "Mystic statues", "Mystic statues"),
    (J, Q, 33, "Ołtarz Numy", "Numa's altar", "Numa's altar"),
    (J, Q, 34, "Opuszczona kopalnia", "Abandoned mine", "Abandoned mine"),
    (J, Q, 35, "Jaskinia Halroma", "Halom's cave", "Halom's cave"),
    (J, Q, 36, "Jaskinia wilków", "Wolve's cave", "Wolve's cave"),
    (J, Q, 37, "Jama Yeti", "Yeti's cave", "Yeti's cave"),
    (J, Q, 38, "Dom Yassa", "Yas's house", "Yas's house"),
    (J, Q, 39, "Opuszczone miasto", "Abandoned town", "Abandoned town"),
    (J, Q, 40, "Jaskinia Mainamaia", "Mainomai's cave", "Mainomai's cave"),
    (J, Q, 41, "Legowisko Czerwonego Smoka", "Reddragon's lair", "Reddragon's lair"),
    (J, Q, 42, "Sanktuarium Rożców", "Cones' sanctuary", "Cones' sanctuary"),
    (J, Q, 43, "Jama Kąsających Robaków", "Biteworm's cave", "Biteworm's cave"),
    (J, Q, 44, "Ołtarz Harassa", "Haras's altar", "Haras's altar"),
    (J, Q, 45, "Jama Minotaura", "Minotaur's cave", "Minotaur's cave"),
    (J, Q, 46, "Labirynt Ciemności", "Maze of darkness", "Maze of darkness"),
    (J, Q, 47, "Wzgórze Ziemi", "Hill of earth", "Hill of earth"),
    (J, Q, 19, 'Zakładki dziennika 1', 'Journal bookmarks 1', '일지 책갈피 1'),
    (J, Q, 20, 'Zakładki dziennika 2', 'Journal bookmarks 2', '일지 책갈피 2'),
    (J, Q, 21, 'Zakładki dziennika 3', 'Journal bookmarks 3', '일지 책갈피 3'),
    *[(J, ALT, 18 + n, f'Zakładki dziennika {n} ALT', f'Journal bookmarks {n} ALT', f'일지 책갈피 {n} ALT') for n in (1, 2, 3)],
]

def main():
    index = {p.relative_to(SRC / 'output').as_posix().lower(): p for p in (SRC / 'output').rglob('*') if p.is_file()}
    alt = {'alt/' + p.relative_to(SRC / 'output-alt').as_posix().lower(): p for p in (SRC / 'output-alt').rglob('*') if p.is_file()}
    shutil.rmtree(OUT, ignore_errors=True); OUT.mkdir(parents=True)
    for old in THUMBS.glob(f'{CAT}-*.webp'):
        old.unlink()
    items, seen = [], {}
    for group, key, n, pl, en, ko in FILES:
        frames = spr.read(str((index | alt)[key]))[1]
        px = frames[n].px; rgb = spr.rgb(px, spr.is555(frames)).astype(np.uint8)
        if px.tobytes() in seen:
            print('same picture:', en, '=', seen[px.tobytes()]); continue
        seen[px.tobytes()] = en
        slug = key.split('/')[-1][:-4] + (f'-{n}' if n or key in ('menu/background.spr', Q) else '')
        if key == ALT: slug += '-alt'
        alpha = np.where(px == 0, 0, 255).astype(np.uint8)
        im = Image.fromarray(np.dstack([rgb, alpha]) if 'interface' in key else rgb)   # the rest is shown on black, its darkest pixels are black too
        im.save(OUT / f'{slug}.png', optimize=True)
        im.thumbnail((280, 280)); im.save(THUMBS / f'{CAT}-{slug}.webp', 'WEBP', quality=82)
        items.append({'id': f'{CAT}-{slug}', 'category': CAT, 'group': group, 'title': {'pl': pl, 'en': en, 'ko': ko},
                      'image': f'gallery/reworked/{slug}.png', 'thumb': f'gallery/thumbs/{CAT}-{slug}.webp', 'pixelated': True, 'fit': True})
    t = np.load(SRC / 'stone.npz')['tile']          # stone detail around 0; 0 = never seen
    for slug, px, pl, en, ko in (
            ('stone-tile', np.clip(110 + t * 38, 0, 255).astype(np.uint8), 'Wzór kamienia (rekonstrukcja)', 'Stone tile (reconstruction)', '돌무늬 타일 (복원)'),
            ('stone-tile-joined', np.load(SRC / 'stone-joined.npz')['tile'], 'Wzór kamienia 2 (pełniejszy)', 'Stone tile 2 (more complete)', '돌무늬 타일 2 (더 완전한 복원)')):
        im = Image.fromarray(px); im.save(OUT / f'{slug}.png', optimize=True)
        im.thumbnail((280, 280)); im.save(THUMBS / f'{CAT}-{slug}.webp', 'WEBP', quality=82)
        items.append({'id': f'{CAT}-{slug}', 'category': CAT, 'group': TILE, 'title': {'pl': pl, 'en': en, 'ko': ko},
                      'image': f'gallery/reworked/{slug}.png', 'thumb': f'gallery/thumbs/{CAT}-{slug}.webp', 'pixelated': True, 'fit': True})
    assert len({i['id'] for i in items}) == len(items)
    data = json.loads(JSON.read_text(encoding='utf-8'))
    data['categories'] = [c for c in data['categories'] if c['id'] != CAT] + [{'id': CAT, 'name': NAME, 'separator': True}]
    data['items'] = [i for i in data['items'] if i['category'] != CAT] + items
    data['descriptions'][CAT] = {'text': TEXT}
    data['descriptions'][f'{CAT}:{TILE}'] = {'text': TILE_TEXT}
    JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(len(items), 'pictures')
    with zipfile.ZipFile(ROOT / 'files' / 'dispel-textless-spr.zip', 'w') as z:
        names = sorted((p for p in index.values() if p.suffix.lower() == '.spr'), key=lambda p: str(p).lower())
        for p in names:
            i = zipfile.ZipInfo(p.relative_to(SRC / 'output').as_posix(), (2026, 12, 26, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o644 << 16
            z.writestr(i, p.read_bytes(), compresslevel=9)
    print(len(names), 'files in the archive')

main()
