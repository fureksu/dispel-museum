#!/usr/bin/env python3
"""Build the dungeon maps on blog.html from the source images in archives/prv/mapy/.

Corridors and walls are read from the source pixels; rooms are found from a point inside them.
Markers and names are listed here by hand; `notes` are for editors and are not published.
`game` names the game level whose MonsterInGame/mondunNN.ref and extdunNN.ref gave monsters, items and gates missing from the source image. Rules: docs/blog-map-style-guide.md
Writes blog-maps-data.js and the posts between the maps:start / maps:end markers in blog.html.
Run: python3 scripts/build-maps.py   (needs Pillow)
"""
import html, json, sys
from pathlib import Path
from PIL import Image, ImageFile

ImageFile.LOAD_TRUNCATED_IMAGES = True
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'archives/prv/mapy'
DATE = '2026-12-23'
CREDIT = {'Kuczy': '<a href="viewer.html?site=prv&amp;page=mapy.html">Kuczy</a>'}   # the maps page of the archived fan site
WIDTH, MARGIN, GRID, MAXH = 640, 24, 4, 640
BOSSES = {'BA', 'CS', 'DE', 'HB', 'KG', 'KK', 'MI'}


def M(key, x, y, dx=0, dy=0, n=None, small=0, rot=0):
    """Marker at a source point; dx, dy move it in finished-map units; rot turns an entrance triangle (0 = up)."""
    return dict(key=key, x=x, y=y, dx=dx, dy=dy, n=n, small=small, rot=rot, c=0)


def C(key, x, y, dx=0, dy=0, n=None, small=0):
    """Marker in the middle of the room that contains the source point."""
    return dict(M(key, x, y, dx, dy, n, small), c=1)


def U(key, x, y, n=None, small=0, rot=0):
    """Marker at a finished-map position (640 units wide), for things read from the game files."""
    return dict(M(key, x, y, 0, 0, n, small, rot), c=2)


def m(id, title, region, file, author, rooms, marks, intro='', cut=(), add=(), ends=(), poly=(), items=(), labels=None, notes=(), tol=1, sy=None, lines=None, half=0, pad=MARGIN, pillars=(), game='', links=()):
    return locals()


K, F = 'Kuczy', 'Fureksu'
MAPS = [
    # ---------------- AESH ----------------
    m('goblinow', 'Loch Goblinów (Jaskinia Goblinów)', 'Aesh', 'mapa7.gif', K,
      [(90, 85), (120, 85), (155, 85), (70, 130), (135, 130), (180, 150), (235, 150), (135, 165), (135, 215), (170, 215)],
      [M('in', 48, 111, -16, 0, rot=90), M('out', 126, 55, 0, -14), C('KG', 120, 85, 0, -12), C('GB', 120, 85, -13, 14, small=1), C('PG', 120, 85, 13, 14, small=1),
       C('GB', 90, 85, -13, 0, small=1), C('PG', 90, 85, 13, 0, small=1),
       C('GB', 155, 85, 0, -9, small=1), C('PG', 155, 85, 0, 9, small=1),
       C('GB', 70, 130, -13, 0, small=1), C('PG', 70, 130, 13, 0, small=1),
       C('GB', 135, 130, -13, 0, small=1), C('PG', 135, 130, 13, 0, small=1),
       C('GB', 135, 165, -13, 0, small=1), C('PG', 135, 165, 13, 0, small=1),
       C('GB', 180, 150, -13, 0, small=1), C('PG', 180, 150, 13, 0, small=1),
       C('GB', 235, 150, -13, 0, small=1), C('PG', 235, 150, 13, 0, small=1),
       C('GB', 135, 215, -13, 0, small=1), C('PG', 135, 215, 13, 0, small=1),
       C('GB', 170, 215, -13, 0, small=1), C('PG', 170, 215, 13, 0, small=1),
       M('GB', 56, 111, 0, -14),
       M('NI', 74, 111, 0, 14),
       M('NI', 102, 111, 0, -14),
       M('GB', 110, 146, -41, 0, small=1), M('PG', 110, 146, -15, 0, small=1),
       M('GB', 110, 183, -41, 0, small=1), M('PG', 110, 183, -15, 0, small=1),
       M('NI', 134, 191, 0, -14),
       M('GB', 155, 191, -12, 14, small=1), M('PG', 155, 191, 12, 14, small=1),
       M('GB', 207, 184, 15, 0, small=1), M('PG', 207, 184, 41, 0, small=1),
       M('GB', 207, 170, -41, 0, small=1), M('PG', 207, 170, -15, 0, small=1),
       M('NI', 207, 146, 14, 0),
       M('GB', 184, 122, -10, -12, small=1), M('PG', 184, 122, 16, -12, small=1),
       M('GB', 171, 117, -41, 0, small=1), M('PG', 171, 117, -15, 0, small=1),
       M('GB', 145, 111, -13, -12, small=1), M('PG', 145, 111, 13, -12, small=1)], cut=[(0, 0, 305, 34), (0, 160, 100, 210)],
      ends=[(126, 55, 'h'), (48, 111, 'v'), (92, 157, 'v')], tol=2, labels={'in': 'Wejście'}, game='dun01',
      notes=['Kwadrat nad salą (180, 150) to u Kuczego korytarze, nie sala: w pliku dun01.map sali tam nie ma.']),
    m('bandytow', 'Loch Bandytów (Jaskinia Bandytów)', 'Aesh', 'mapa8.gif', K,
      [(85, 70), (40, 95), (130, 55), (130, 100), (180, 100), (210, 60), (205, 85), (258, 100), (200, 140), (258, 140)],
      [C('in', 40, 95), C('HB', 210, 60, 0, -14), C('BN', 210, 60, 0, 16), M('gate', 228, 121),
       C('BN', 85, 70), C('BN', 130, 55), C('BN', 130, 100), C('BN', 180, 100), C('BN', 205, 85), C('BN', 258, 100), C('BN', 200, 140), C('BN', 258, 140, -13, 0, small=1), C('item', 258, 140, 13, 0, n=1),
       M('BN', 110, 79, 0, -14), M('BN', 170, 86, -16, 0), M('BN', 228, 103, -16, 0)], cut=[(0, 0, 288, 34), (30, 112, 116, 172), (116, 114, 140, 172)],
      add=[(228, 108, 228, 132)], game='dun02',
      items=['Klejnot Światła 4'],
      labels={'gate': 'Drzwi (klucz bandytów)'}),
    m('grobowiec-1', '1 poziom Grobowca Ostatniego Papieża', 'Aesh', 'mapa10a.gif', K,
      [(234, 80), (210, 130), (240, 130), (250, 155), (130, 190), (175, 220), (295, 200), (205, 260), (255, 235)],
      [M('in', 76, 173, 2, -16), C('down', 250, 155), C('SZ', 130, 190), C('SZ', 175, 220), C('SZ', 205, 260), C('SZ', 255, 235), C('SZ', 295, 200), C('SZ', 234, 80), C('SZ', 210, 130), C('SZ', 240, 130),
       M('SZ', 92, 180, 16, 0), M('SZ', 249, 114, 16, 0), M('SZ', 264, 155, 16, 0), M('NI', 222, 219, 0, -14), M('NI', 242, 268, 0, -14), M('NI', 288, 238, 0, -14)], cut=[(0, 0, 421, 58), (45, 95, 180, 145)],
      ends=[(76, 173, 'v'), (249, 204, 'v')], game='dun03'),
    m('grobowiec-2', '2 poziom Grobowca Ostatniego Papieża', 'Aesh', 'mapa10b.gif', K,
      [(100, 140), (160, 130), (184, 130), (210, 130), (250, 130), (210, 60), (230, 180), (190, 200), (300, 200), (255, 240)],
      [C('up', 250, 130), M('gate', 149, 138, n='v'), M('gate', 172.5, 138, n='v'), M('gate', 197, 138, n='v'),
       M('item', 217, 55, n=1), M('item', 299, 213, n=1), M('item', 255, 257, n=1), C('item', 100, 140, 0, -14, n=2),
       C('SZ', 100, 140, 0, 14), C('SZ', 210, 60, 0, 14), C('SZ', 300, 200, 0, -14), C('SZ', 230, 180), C('ZO', 190, 200), C('ZO', 255, 240, -14, -14), C('KO', 255, 240, 14, -14),
       C('SZ', 160, 130, small=1), C('SZ', 184, 130, small=1), C('SZ', 210, 130, small=1), M('SZ', 225, 105, 0, -13), M('SZ', 256, 95, 16, 0),
       M('ZO', 299, 143, 16, 0), M('ZO', 299, 166, 16, 0), M('ZO', 256, 179, 16, 0), M('ZO', 256, 208, 16, 0)],
      cut=[(0, 0, 433, 40), (330, 38, 433, 70), (38, 156, 74, 222), (74, 200, 165, 222), (55, 222, 230, 270)],
      ends=[(285, 166, 'v')], game='dun04', items=['Klucz', 'Grobowiec'], labels={'up': 'Wejście na 1 poziom', 'gate': 'Bramy od lewej: Tworzenia, Ochotników, Zniszczenia - każda ma swój klucz'},
      notes=['Kuczy zaznaczył w Grobowcu 16 niebieskich punktów bez opisu - tu pominięte.']),
    m('nhomow', 'Loch Nhomów (Jaskinia Nhom)', 'Aesh', 'mapa6.gif', K,
      [(95, 55), (118, 55), (155, 75), (40, 90), (40, 110), (95, 110), (60, 145), (120, 130), (95, 160), (165, 115), (200, 130), (115, 180), (185, 180), (160, 200)],
      [C('in', 160, 200), C('item', 155, 75, 0, -10, n=1), C('BR', 155, 75, 0, 11), C('BR', 95, 55), C('BR', 118, 55), C('BR', 40, 90), C('BR', 40, 110), C('item', 95, 110, 0, -12, n=2), C('BR', 95, 110, 0, 12), C('BR', 60, 145), C('BR', 120, 130), C('BR', 95, 160), C('BR', 165, 115), C('BR', 200, 130), C('BR', 115, 180), C('BR', 185, 180),
       M('BR', 138, 152, 0, -14), M('BR', 68, 106, 16, 0), M('NI', 103, 144, 14, 0), M('NI', 146, 92, 14, 0)], cut=[(0, 0, 279, 34), (0, 192, 110, 228)],
      add=[(146, 99, 127, 119), (174, 137, 159, 152)], items=['Plecak Mhudina', 'Medal Ziemi'], game='dun05'),
    m('pieczeci-1', '1 poziom Lochu Pieczęci', 'Aesh', 'mapa12a-screenshot.png', K,
      [(181, 65), (141, 70), (181, 100), (218, 103), (181, 135), (133, 117), (91, 107), (210, 147), (246, 140), (250, 159), (289, 161), (293, 196), (149, 182), (195, 197), (99, 179)],
      [M('down', 181, 55, 0, -13), C('KO', 181, 65, -11, -11, small=1), C('RO', 181, 65, 11, -11, small=1), C('item', 181, 65, -12, 10, n=2), C('item', 181, 65, 12, 10, n=2),
       C('GO', 141, 70), C('tp', 181, 100, n=5), C('BR', 218, 103), C('KO', 181, 135, -11, -7, small=1), C('BR', 181, 135, 11, 8, small=1), C('RO', 133, 117, 0, -12, small=1), C('item', 133, 117, 0, 7, n=3),
       C('KO', 91, 107, -12, -29, small=1), C('RO', 91, 107, 12, -29, small=1), C('tp', 91, 107, n=2), C('RO', 210, 147), C('BR', 250, 159),
       C('BR', 293, 196, -13, -14, small=1), C('KO', 293, 196, 13, -14, small=1), C('tp', 293, 196, 0, 12, n=1), C('BR', 149, 182),
       M('tp', 116, 174, n=3), M('tp', 82, 183, n=4), M('in', 234, 219, 14, 0), M('item', 105, 107, 0, -22, n=1), M('item', 194, 153, -12, 0, n=1),
       U('KO', 330, 393, small=1), U('item', 330, 409, n=4), U('BR', 88, 217)],
      cut=[(0, 0, 358, 42), (60, 200, 175, 354), (60, 85, 82, 104), (80, 86, 101, 97), (183, 150, 192, 166), (0, 340, 358, 354), (176, 42, 186, 54)],
      add=[(105, 91, 110, 91), (99, 107, 105, 107), (110, 107, 116, 107), (105, 122, 110, 122), (125, 148, 132, 148)],
      ends=[(105, 91, 'v'), (105, 107, 'v'), (116, 107, 'v'), (105, 122, 'v'), (132, 148, 'v'), (194, 153, 'v'), (234, 219, 'v')], tol=2,
      items=['Przejście oznaczone przez Kuczego cyfrą 1', 'Kamienna statuetka (zardzewiały sierp) - obie otwierają filary przy zejściu', 'Klejnot Światła 1', 'Dwie dźwignie - otwierają krąg filarów w tej sali'], labels={'down': 'Zejście na 2 poziom'},
      notes=['Czerwone punkty w górnej sali nie mają opisu na tej mapie; na mapie 2 poziomu Kuczy oznacza tak ołtarze.'],
      game='dun20',
      links=['Teleporty jednokierunkowe: 1 → 2, 2 → 3, 4 → 5']),
    m('pieczeci-2', '2 poziom Lochu Pieczęci', 'Aesh', 'mapa12b.gif', K,
      [(163, 86), (196, 86), (241, 85), (197, 148), (185, 188), (210, 209), (241, 148), (241, 178), (291, 87), (293, 133), (277, 209)],
      [M('altar', 160, 74, n=1), M('tp', 207, 77, n=3), M('tp', 184, 94, n=2), C('altar', 241, 85, -7, 0, n=2),
       M('gate', 182, 53, n='v'), M('gate', 222, 120, n='v'), M('tp', 197.5, 120, n=1), C('BR', 197, 148),
       C('BR', 185, 188, 0, -14), C('SZ', 185, 188, 0, 14), M('in', 190, 216, -18, -8), C('tp', 210, 209, n=4), C('tp', 241, 148, -12, -11, n=5), C('SZ', 241, 148, 12, -11, small=1),
       C('KO', 241, 148, -12, 12, small=1), C('KU', 241, 148, 12, 12, small=1), C('KU', 241, 178), C('GO', 291, 87), M('down', 291, 79, 0, -14), C('BR', 293, 133), C('tp', 277, 209, n=6),
       U('KO', 152, 56), U('KO', 321, 56), U('KO', 152, 260), U('KO', 344, 260), U('KO', 449, 372), U('BR', 506, 422)],
      cut=[(0, 0, 365, 45), (0, 104, 151, 289), (151, 106, 170, 289), (176, 205, 188, 218), (282, 60, 298, 79)], add=[(172, 120, 239, 120)], ends=[(190, 216, 'h')],
      labels={'altar1': 'Ołtarz (zardzewiały miecz)', 'altar2': 'Ołtarz (tu wbić miecz)', 'gate': 'Brama', 'in': 'Wejście na 1 poziom', 'down': 'Zejście na 3 poziom'},
      notes=['Kreski w poprzek korytarza nie mają opisu u Kuczego; autor strony potwierdził, że to bramy.', 'Kościej przy teleporcie 1 jest u Kuczego zielony, bez wyjaśnienia.'],
      game='dun21',
      links=['Teleporty: 1 ↔ 2, 3 ↔ 4, 5 ↔ 6', 'Teleport 1 działa dopiero po użyciu ołtarza 2']),
    m('pieczeci-3', '3 poziom Lochu Pieczęci', 'Aesh', 'mapa12c.gif', K,
      [(123, 57), (196, 57), (62, 90), (130, 96), (229, 76), (270, 76), (310, 93), (271, 110), (156, 125), (190, 142), (277, 150), (306, 150), (325, 172), (373, 154)],
      [C('BR', 123, 57), C('BE', 196, 57, -20, 0), C('item', 196, 57, 12, 0, n=1), C('item', 62, 90, -11, -8, n=1), C('GO', 62, 90, 8, 12), C('item', 130, 96, n=1),
       M('item', 108, 101, 0, -14, n=1), C('item', 229, 76, 6, -9, n=1), C('BR', 229, 76, -5, 12, small=1), C('GA', 270, 76, -13, -9, small=1), C('BR', 270, 76, 13, -9, small=1), C('KO', 270, 76, 0, 11, small=1),
       C('item', 310, 93, n=1), C('BR', 271, 110, -12, 0, small=1), C('GA', 271, 110, 12, 0, small=1), C('GA', 156, 125), C('tp', 190, 142, n=1), M('in', 189, 206, -16, -8),
       C('BR', 277, 150, 0, -16, small=1), C('GA', 277, 150, 0, 0, small=1), C('KO', 277, 150, 0, 16, small=1), C('tp', 306, 150, 0, -12, n=3), C('GO', 306, 150, 0, 12), C('BE', 325, 172),
       M('tp', 252, 180, -11, 0, n=2), C('item', 373, 154, 0, -14, n=2), C('altar', 373, 154, -11, 10), C('altar', 373, 154, 11, 10), M('tp', 375, 197, 0, 13, n=4)],
      cut=[(0, 0, 429, 40), (0, 134, 128, 238), (334, 45, 429, 126), (165, 147, 212, 180)],
      ends=[(108, 101, 'h'), (189, 206, 'h'), (252, 180, 'v'), (375, 197, 'h')], sy=2.75, items=['Oczy', 'Serce Harassa'],
      labels={'altar': 'Ołtarz Nieba (lewy, Klejnot Nieba) i Ołtarz Ziemi (prawy, Klejnot Ziemi)', 'in': 'Wejście na 2 poziom'},
      notes=['Mapa jest rozciągnięta w pionie, żeby zmieścić oznaczenia.'],
      game='dun22',
      links=['Teleporty: 1 ↔ 2, 3 ↔ 4', 'Oba ołtarze → 1 poziom Lochu Pieczęci (Harass)']),
    m('harass-1', '1 poziom Lochu Pieczęci (Harass)', 'Aesh', 'lochu_pieczeci_harass_poziom1.png', F,
      [(150, 500), (242, 700), (910, 580), (1229, 970), (482, 1072), (720, 1120)],
      [C('tp', 150, 500), M('SZ', 150, 360, 22, 0), M('ZO', 260, 164, 0, 18), M('SZ', 340, 164, 0, 18), M('SZ', 444, 420, -22, 0), M('ZO', 580, 420, 0, 18), M('SZ', 708, 832, 22, -16),
       C('ZO', 910, 580), C('SZ', 1229, 970), C('SZ', 242, 700), C('SZ', 482, 1072), M('SZ', 732, 1080), M('KO', 703, 1166), M('out', 498, 1352, rot=270)],
      cut=[(0, 0, 1360, 110), (0, 1440, 1360, 1680), (450, 1335, 519, 1370)], add=[(202, 624, 202, 640)], tol=4,
      notes=['To inny poziom niż „1 poziom Lochu Pieczęci” na mapie Kuczego.'],
      links=['Teleport: tu trafia się z 3 poziomu Lochu Pieczęci'],
      game='dun23'),
    m('harass-2', '2 poziom Lochu Pieczęci (Harass)', 'Aesh', 'lochu_pieczeci_harass_poziom2.png', F,
      [(170, 500), (740, 440), (560, 640), (390, 860), (1055, 815)],
      [M('SZ', 200, 170, -18, 0), M('ZO', 480, 242, -18, 6), M('GA', 480, 398, 20, 0), C('SZ', 740, 440), C('SZ', 170, 500, -16, 0), C('ZO', 170, 500, 16, 0), M('KO', 587, 604), M('SZ', 532, 666), M('GA', 424, 832), M('out', 356, 866, rot=180),
       M('SZ', 578, 888, 18, 0), M('KO', 578, 1010, 18, 0), M('KO', 1083, 760), M('SZ', 1005, 824), M('ZO', 1088, 855), M('KO', 866, 932, 18, 0), M('ZO', 790, 1094, 0, -12), M('SZ', 760, 1240, 18, 0), M('in', 530, 1270, -14, 0, rot=90)],
      cut=[(0, 0, 1360, 110), (0, 1440, 1360, 1680), (460, 1250, 525, 1290), (330, 835, 380, 890)], add=[(200, 250, 220, 250)], ends=[(724, 158, 'h'), (533, 1143, 'v')], tol=4, labels={'in': 'Wejście'},
      game='dun24'),
    m('harass-3', '3 poziom Lochu Pieczęci (Harass)', 'Aesh', 'lochu_pieczeci_harass_poziom3.png', F,
      [(684, 350), (250, 790), (1130, 790), (690, 1220)],
      [C('SZ', 684, 350), M('tp', 104, 776), M('DE', 192, 776), M('GA', 304, 776), M('ZO', 1050, 790), M('KO', 1170, 790), M('KO', 693, 1160, 18, 0), M('SZ', 693, 1160, -18, 0), M('GA', 698, 1280), M('in', 640, 644, -14, 0, rot=90),
       U('item', 320, 62, n=1), U('item', 500, 284, n=1), U('item', 529, 352, n=1), U('item', 112, 268, n=2), U('gate', 218, 316, n='v')],
      cut=[(0, 0, 1360, 160), (0, 1440, 1360, 1680), (570, 625, 634, 665)], tol=5, labels={'in': 'Wejście', 'gate': 'Brama Posłańca (klucz posłańca)'},
      items=['Klucz posłańca', 'Korona posłańca'],
      links=['Teleport → 3 poziom Lochu Pieczęci (potrzebna korona posłańca)'],
      game='dun25'),
    # ---------------- SHEREG ----------------
    m('halrom-1', '1 poziom Lochu Halroma (Sanktuarium Harloma)', 'Shereg', 'lochu_halroma_poziom1A.png', F,
      [(560, 200), (790, 350), (990, 450), (170, 540), (320, 720), (526, 848), (732, 908), (580, 990), (1394, 940), (750, 1196), (1070, 1186)],
      [M('BE', 515, 204), M('YE', 605, 204), M('BE', 757, 366), M('HI', 822, 340), M('BE', 951, 380), M('YE', 1010, 526), M('HI', 710, 483), M('tp', 820, 674, n=6), M('tp', 180, 540, n=1), M('in', 96, 540, -16, 0, rot=90),
       M('down', 361, 482, 0, -14), M('HI', 300, 676), M('tp', 380, 644), M('tp', 256, 800, n=2), M('YE', 535, 652), M('tp', 596, 652, n=3), M('lever', 585, 736, n='B'), C('lever', 526, 848, n='A'), C('lever', 580, 990, n='C'),
       C('lever', 732, 908, n='D'), C('lever', 1394, 940, n='E'), M('HI', 892, 1002, 0, -14), M('HI', 1152, 1058, 20, 0), C('tp', 750, 1196, n=4), C('tp', 1070, 1186, n=5)],
      cut=[(0, 0, 1480, 110), (0, 1390, 1480, 1760), (30, 520, 92, 560), (345, 425, 378, 479), (1340, 905, 1430, 975)],
      poly=[(660, 452, 860, 452, 860, 712, 779, 712, 779, 512, 660, 512), (500, 612, 628, 612, 628, 692, 647, 692, 647, 780, 523, 780, 523, 692, 500, 692)], add=[(1130, 1186, 1152, 1186)], tol=4, sy=0.56, pad=40,
      notes=['Kreski przy portalach pokazują położenie dźwigni (wyjaśnienie autora strony).', 'Mapa jest rozciągnięta w pionie, żeby zmieścić oznaczenia.'],
      labels={'down': 'Zejście na 2 poziom'},
      links=['Teleporty: 1 ↔ 2, 3 ↔ 4, 5 ↔ 6', 'Portal z dźwigniami: jedna przesunięta → jedna z czterech sal, wszystkie → sala najdalej po prawej'],
      game='dun06'),
    m('halrom-2', '2 poziom Lochu Halroma (Sanktuarium Harloma)', 'Shereg', 'lochu_halroma_poziom2.png', F,
      [(606, 280), (368, 366), (619, 500), (934, 451), (314, 522), (120, 608), (935, 676), (1176, 666), (268, 778), (790, 857), (1053, 807), (1215, 781), (398, 878), (574, 928), (968, 922), (1068, 1016), (678, 1112), (822, 1088)],
      [C('tp', 606, 280, n='C'), C('tp', 368, 366, n='B'), M('tp', 619, 426, n='α'), M('YE', 619, 560), C('tp', 934, 451, n='Z'), C('out', 314, 522), C('tp', 120, 608, n='D'), C('BE', 935, 676), C('tp', 1176, 666, n=4),
       C('tp', 268, 778, n='Ω'), M('YE', 740, 857), M('tp', 830, 857, n='X'), C('tp', 1053, 807, n=2), M('DR', 1165, 781), M('tp', 1245, 781, n=3), C('tp', 398, 878, n='A'), C('DR', 574, 928), C('BE', 968, 922),
       C('tp', 1068, 1016, -14, 0, n=1), C('HI', 1068, 1016, 11, 0), C('HI', 678, 1112), C('YE', 822, 1088), M('in', 690, 1252, 0, 14)],
      cut=[(0, 0, 1360, 110), (0, 1260, 1360, 1680)], add=[(482, 314, 482, 334), (890, 902, 910, 902), (736, 1112, 764, 1112), (1111, 807, 1127, 807), (426, 334, 482, 334)], tol=3, sy=0.59, labels={'in': 'Wejście', 'out': 'Wyjście na powierzchnię'},
      notes=['Mapa jest rozciągnięta w pionie, żeby zmieścić oznaczenia.'],
      links=['Teleporty: 1 ↔ 2, 3 ↔ 4, A ↔ B, C ↔ D, X ↔ Z, α ↔ Ω'],
      game='dun07'),
    m('bialy-smok', 'Loch Białego Smoka', 'Shereg', 'loch_bialego_smoka.png', F,
      [(288, 180), (565, 505), (295, 605), (400, 873), (754, 1038)],
      [M('gate', 418, 393), M('gate', 418, 460), M('HI', 418, 505, -20, 0), M('HI', 572, 700, 20, 0), M('HI', 572, 954, 20, 0), M('in', 572, 1216, 0, 14),
       C('item', 400, 873, n=1), U('HI', 372, 640)],
      lines=[(288, 224, 288, 337, 418, 337, 418, 708, 572, 708, 572, 1216), (418, 505, 527, 505), (334, 605, 418, 605), (440, 873, 572, 873), (572, 1038, 715, 1038),
             (246, 140, 330, 140, 330, 224, 246, 224, 246, 140), (527, 467, 604, 467, 604, 544, 527, 544, 527, 467), (256, 566, 334, 566, 334, 643, 256, 643, 256, 566),
             (362, 834, 440, 834, 440, 912, 362, 912, 362, 834), (715, 999, 793, 999, 793, 1077, 715, 1077, 715, 999)],
      labels={'gate': 'Drzwi (wyżej) i brama (niżej)'},
      items=['Łuska Białego Smoka'],
      game='dun08'),
    m('yeti', 'Loch Yeti (Jama Yeti)', 'Shereg', 'mapa3.gif', K,
      [(105, 60), (138, 60), (105, 95), (140, 100), (25, 125), (88, 125), (60, 155), (102, 170), (135, 140), (174, 150), (200, 150), (236, 175), (216, 200), (193, 210), (60, 195), (128, 230), (147, 262)],
      [C('in', 135, 140), M('gate', 148, 84), M('gate', 118, 149, n='v'), M('gate', 143, 180, n='v'), M('gate', 114, 220, n='v'), M('item', 12, 122, n=1), M('item', 24, 127, n=2), C('item', 200, 150, 0, -13, n=3), C('YE', 200, 150, 0, 13),
       C('YE', 138, 60), C('YE', 105, 95), C('YE', 140, 100), C('YE', 88, 125), C('YE', 60, 155), C('YE', 174, 150), C('YE', 216, 200, 0, -12), C('item', 216, 200, 0, 9, n=4), C('YE', 193, 210), C('YE', 60, 195), C('YE', 128, 230), C('YE', 147, 262, 0, -12), C('item', 147, 262, 0, 10, n=4),
       M('YE', 74, 82), M('YE', 36, 127)],
      cut=[(0, 0, 273, 38), (0, 230, 106, 328), (7, 117, 18, 129)], add=[(148, 80, 148, 89), (138, 180, 148, 180), (112, 149, 122, 149), (110, 220, 118, 220), (118, 217, 118, 236), (81, 86, 67, 100), (43, 137, 51, 137), (148, 176, 148, 188), (128, 89, 151, 89), (122, 132, 122, 158)],
      poly=[(67, 72, 81, 72, 81, 86, 67, 100)], ends=[(125, 204, 'v'), (201, 226, 'h'), (110, 252, 'v'), (118, 260, 'h')],
      items=['Diabelski OV', 'Diabelski Ogień', 'Zwłoki Savana', 'Lodowy Młot'], labels={'gate': 'Lodowa ściana (Lodowy Młot)'}, game='dun09'),
    m('drakow', 'Loch Draków (Opuszczona Kopalnia)', 'Shereg', 'mapa13.gif', K,
      [(110, 50), (85, 172), (190, 130), (190, 190), (225, 185), (202, 270), (157, 288)],
      [C('in', 157, 288), M('item', 45, 155, 0, -14, n=1), C('DR', 110, 50), C('DR', 85, 172), C('DR', 190, 130), C('DR', 225, 185), C('DR', 202, 270),
       M('DR', 62, 89), M('DR', 126, 89), M('DR', 126, 180), M('DR', 126, 236), M('DR', 165, 236), M('DR', 247, 236),
       M('DR', 162, 118, -22, 0), M('DR', 192, 162, 0, -14), M('DR', 173, 188, 0, 14)], cut=[(0, 0, 279, 32), (0, 205, 108, 238)],
      add=[(162, 116, 162, 121), (45, 155, 45, 161), (168, 183, 168, 188), (171, 137, 163, 144), (100, 156, 96, 162), (163, 144, 163, 152)],
      ends=[(162, 116, 'h'), (45, 155, 'h'), (170, 162, 'v'), (204, 162, 'v'), (168, 183, 'h'), (126, 262, 'v')], items=['Klejnot Światła 3'], game='dun10',
      poly=[(48, 76, 139, 76, 139, 223, 260, 223, 260, 249, 113, 249, 113, 102, 48, 102)],
      notes=['Na mapie Kuczego w tytule jest Aesh; loch leży w Shereg.']),
    m('wilka', 'Loch Wilka (Jaskinia Wilka)', 'Shereg', 'mapa4.gif', K,
      [(200, 50), (195, 110), (175, 140), (215, 140), (115, 155), (115, 195), (20, 190), (135, 240), (165, 240), (195, 200), (250, 195), (260, 235), (230, 255), (185, 285), (320, 225), (190, 330)],
      [C('altar', 200, 50, 0, -12), C('WI', 200, 50, 0, 14), C('altar', 20, 190, 0, -12), C('WI', 20, 190, 0, 14), C('altar', 320, 225, 0, -12), C('WI', 320, 225, 0, 14), C('altar', 190, 330), C('in', 195, 200), C('item', 115, 155, n=1),
       C('WI', 195, 110), C('WI', 115, 195), C('WI', 135, 240), C('WI', 185, 285), C('WI', 250, 195), M('WI', 147, 143, -16, 0), M('WI', 105, 122, 16, 0), M('WI', 106, 160, -16, 0),
       M('WI', 170, 239, 16, 0), M('WI', 262, 162, 0, -14), M('WI', 280, 230, 18, 0), M('WI', 245, 290, -16, 0)], cut=[(0, 0, 370, 34), (238, 78, 356, 130)],
      add=[(147, 70, 82, 135), (82, 135, 53, 165), (297, 247, 280, 265), (280, 265, 229, 316)], items=['Zwłoki Księciunia'], labels={'altar': 'Księżycowy Ołtarz'}, game='dun11'),
    m('mainamaia', 'Loch Mainamaia (Jaskinia Mainamaia)', 'Shereg', 'mapa5.gif', K,
      [(158, 50), (40, 133), (85, 125), (59, 170), (112, 132), (131, 154), (187, 135), (265, 193), (195, 210), (225, 210), (195, 242), (225, 242), (197, 280), (117, 243)],
      [C('in', 158, 50), C('WI', 40, 133), C('BE', 85, 125), C('WI', 59, 170), C('BE', 187, 135), M('pillar', 130, 135), M('pillar', 115, 171), M('pillar', 130, 171), M('pillar', 146, 171), M('tp', 143.5, 135),
       C('tp', 131, 154, 12, 0), C('item', 131, 154, -12, 0, n=2), C('item', 265, 193, n=1), C('GO', 225, 210), C('HI', 195, 242), C('GO', 197, 280), C('HI', 117, 243),
       U('item', 443, 418, n=3), U('GO', 478, 325), U('NI', 478, 350), U('NI', 170, 484), U('HI', 214, 197)],
      lines=[(141, 35, 176, 35, 176, 68, 141, 68, 141, 35), (30, 123, 49, 123, 49, 144, 30, 144, 30, 123), (75, 116, 96, 116, 96, 135, 75, 135, 75, 116), (47, 160, 71, 160, 71, 181, 47, 181, 47, 160),
             (107, 128, 154, 128, 154, 179, 107, 179, 107, 128), (121, 145, 141, 145, 141, 163, 121, 163, 121, 145), (180, 124, 194, 124, 194, 146, 180, 146, 180, 124), (254, 183, 276, 183, 276, 203, 254, 203, 254, 183),
             (186, 201, 203, 201, 203, 220, 186, 220, 186, 201), (217, 201, 233, 201, 233, 220, 217, 220, 217, 201), (186, 233, 203, 233, 203, 251, 186, 251, 186, 233), (216, 233, 233, 233, 233, 251, 216, 251, 216, 233),
             (186, 269, 209, 269, 209, 292, 186, 292, 186, 269), (106, 232, 129, 232, 129, 255, 106, 255, 106, 232),
             (141, 68, 118, 68, 101, 85, 101, 106), (49, 123, 49, 106, 135, 106, 135, 128), (75, 106, 75, 116), (30, 144, 30, 160, 47, 160), (71, 181, 71, 200, 86, 200, 86, 211, 98, 211, 98, 220, 137, 220, 137, 195, 120, 195, 120, 179),
             (107, 166, 86, 166, 86, 200), (129, 220, 129, 232), (176, 68, 176, 106, 194, 106, 194, 124), (194, 146, 211, 146, 211, 186), (154, 170, 194, 170, 194, 160, 211, 160), (211, 174, 254, 174, 254, 183),
             (186, 201, 186, 186, 233, 186, 233, 201), (186, 220, 186, 233), (186, 251, 186, 269), (233, 220, 233, 233)],
      items=['Lodowy Wisiorek', 'Lek Mądrości', 'Maska Maim'], labels={'pillar': 'Filar z Kości'}, notes=['Na mapie Kuczego tytuł brzmi „Jaskinia Mainamia”.'],
      game='dun12'),
    # ---------------- YAM ----------------
    m('minotaura', 'Loch Minotaura', 'Yam', 'maze_minotaura_PL.png', F, [(774, 650)],
      [M('in', 520, 286, 0, -14, rot=180), M('RO', 580, 286, 0, -14), M('OR', 208, 455, -18, 0), M('RO', 836, 400, 18, 0), C('MI', 774, 650), M('RO', 1062, 658, 18, 0), M('WI', 208, 735, -18, 0), M('OR', 594, 894, -20, 0),
       M('WI', 360, 1060, -18, 0), M('RO', 1184, 910, -18, 0), M('WI', 1025, 1030, 0, 16), M('WI', 1120, 1030, 0, 16), M('RO', 613, 1218),
       U('JE', 392, 298), U('WI', 470, 346)],
      cut=[(0, 0, 1360, 150), (500, 190, 540, 268), (0, 1330, 1360, 1600)], tol=4, half=1, labels={'in': 'Wejście'},
      game='dun13'),
    m('kasajacego-robaka', 'Loch Kąsajacego Robaka (Jama Kąsającego Robaka)', 'Yam', 'mapa1.gif', K, [(178, 50), (80, 102), (180, 160)],
      [M('in', 194, 294, -16, 0), C('RO', 178, 50, 0, 14), C('item', 178, 50, 0, -12, n=1), C('RO', 80, 102), C('RO', 180, 160), M('RO', 138, 90, -20, 0), M('RO', 150, 100, 19, 0), M('RO', 50, 134, 16, 0),
       M('RO', 119, 160, 0, 14), M('RO', 151, 146, -16, 0), M('RO', 227, 156, 0, -14), M('RO', 245, 270, 0, -14), M('RO', 169, 248, -16, 0)], cut=[(0, 0, 352, 33), (0, 195, 152, 245), (185, 288, 193, 299)],
      add=[(112, 49, 97, 64), (59, 119, 50, 128), (270, 256, 256, 270)], ends=[(138, 85, 'h'), (129, 123, 'v'), (160, 123, 'v'), (96, 140, 'h'), (221, 113, 'h'), (208, 312, 'h')], game='dun14',
      items=['Klejnot Ziemi']),
    m('kosciejow', 'Loch Kościejów', 'Yam', 'mapa11.gif', K,
      [(98, 55), (98, 85), (47, 125), (47, 157), (17, 157), (37, 187), (149, 125), (149, 160), (149, 190), (174, 183), (200, 183), (79, 207), (97, 207), (100, 222), (124, 240)],
      [C('KK', 98, 55, 0, -9), C('KO', 98, 55, -14, 15, small=1), C('SZ', 98, 55, 14, 15, small=1), C('SZ', 98, 85, -14, 0), C('KO', 98, 85, 14, 0), C('SZ', 47, 125), C('ZO', 47, 157), C('ZO', 149, 125, 0, -13), C('item', 149, 125, 0, 11, n=4), C('SZ', 149, 160), C('SZ', 149, 190, -12, -10), C('ZO', 149, 190, 12, 10),
       C('ZO', 174, 183), C('KO', 79, 207), C('ZO', 100, 222), C('SZ', 124, 240, 0, -13), C('item', 124, 240, 0, 11, n=2), M('altar', 87.3, 134), M('altar', 94.9, 134), M('altar', 102.5, 134), M('altar', 110.1, 134), M('in', 99, 160, 0, 13),
       C('SZ', 37, 187), C('item', 17, 157, n=1), U('item', 590, 446, n=3), U('gate', 292, 224), U('SZ', 288, 266), U('NI', 192, 320), U('NI', 550, 362)],
      cut=[(0, 0, 281, 28), (145, 215, 281, 306)], add=[(83, 125, 88, 125), (109, 125, 114, 125)], poly=[(88, 115, 109, 115, 109, 125, 114, 125, 114, 143, 83, 143, 83, 125, 88, 125)], labels={'altar': 'Ołtarz Cierpienia - od lewej na popioły 1, 2, 3, 4', 'gate': 'Brama Tronowa'},
      items=['Popioły lochu Kościejów 1', 'Popioły lochu Kościejów 2', 'Popioły lochu Kościejów 3', 'Popioły lochu Kościejów 4'],
      game='dun15'),
    m('czerwony-smok', 'Loch Czerwonego Smoka (Czerwony Smok)', 'Yam', 'mapa9.gif', K,
      [(100, 80), (65, 105), (130, 105), (20, 130), (75, 150), (92, 150), (60, 190), (125, 200), (197, 170), (235, 220), (123, 260), (160, 300)],
      [M('item', 87, 52, n=1), M('item', 111, 52, n=2), C('CS', 100, 80), C('GO', 65, 105), C('GO', 130, 105), C('BR', 20, 130), C('HI', 75, 150), C('RO', 60, 190), M('pillar', 119, 181), M('GA', 109, 203, small=1), M('GA', 109, 219, small=1),
       M('BR', 124.5, 204, small=1), M('item', 122.5, 215, n=3), C('RO', 197, 170), C('RO', 235, 220), M('in', 123.5, 274), C('HI', 160, 300),
       U('BR', 415, 388), U('BR', 432, 474)],
      cut=[(0, 0, 332, 36), (174, 60, 332, 152), (184, 232, 332, 339), (105, 198, 131, 224)], add=[(175, 212, 160, 227)], pillars=[(115, 199.5, 115, 209), (107, 209, 115, 209), (115, 213, 115, 222), (107, 213, 115, 213)], ends=[(160, 116, 'h')],
      items=['Łuska Czerwonego Smoka', 'Klejnot Nieba', 'Cztery dźwignie: dwie skrajne otwierają filary gargulców, dwie środkowe filar w korytarzu'], notes=['Kuczy wskazuje jedną dźwignię do przesunięcia, ale w pliku GIF nie widać wyraźnie którą.'],
      game='dun16'),
    m('balrok-1', '1 poziom Lochu Balroka', 'Yam', 'maze_barlog1_corrected_PL.png', F,
      [(260, 310), (445, 245), (615, 245), (771, 245), (135, 505), (490, 625), (1105, 540), (850, 718), (654, 798), (1235, 755), (557, 1113), (1210, 1070), (870, 1270)],
      [C('tp', 260, 310), C('BR', 445, 245, -13, 0), C('item', 445, 245, 13, 0, n=1), C('item', 615, 245, n=1), C('BR', 771, 245, -13, 0), C('item', 771, 245, 13, 0, n=1), C('BE', 135, 505), C('OR', 1105, 540, 0, -14), C('SZ', 1105, 540, 0, 14), M('SZ', 660, 435, -18, 0), M('WI', 660, 495, -18, 0), M('WI', 480, 570), M('SZ', 480, 682), M('SZ', 795, 672), M('WI', 900, 672), M('OR', 800, 762), M('BR', 900, 762),
       M('SZ', 626, 780, small=1), M('WI', 682, 816, small=1), C('BR', 1235, 755), M('WI', 1114, 790, -18, 0), M('SZ', 860, 990, 20, -14), C('SZ', 557, 1113, 0, -14), C('item', 557, 1113, 0, 11, n=2), C('SZ', 1210, 1070, 0, -14), C('item', 1210, 1070, -13, 11, n=3), C('item', 1210, 1070, 13, 11, n=4), M('in', 870, 1320, 0, 14),
       U('altar', 330, 488, n=1), U('altar', 484, 488, n=2), U('gate', 404, 376)],
      cut=[(0, 0, 1360, 150), (850, 1325, 890, 1420), (0, 1430, 1360, 1740)], tol=4, half=1, labels={'in': 'Wejście', 'altar1': 'Ołtarz Krwi', 'altar2': 'Ołtarz Mięsa', 'gate': 'Drzwi - otwierają je oba ołtarze'},
      items=['Ściana Bestii i klejnot gałki ocznej', 'Mięso', 'Krew', 'Klejnot Światła 2'],
      links=['Portal ↔ 2 poziom Lochu Balroka (po użyciu trzech ścian Bestii)'],
      game='dun17'),
    m('balrok-2', '2 poziom Lochu Balroka', 'Yam', 'lochu_balroka_poziom2.png', F,
      [(490, 190), (305, 375), (440, 370), (675, 354), (145, 488), (831, 484), (785, 650), (195, 776), (1025, 760), (385, 884), (1070, 938), (584, 1148), (770, 1110), (959, 1134), (785, 1370)],
      [C('BA', 490, 190), M('RO', 490, 600, -18, 0), M('ZO', 490, 700, -18, 0), C('ZO', 195, 776), C('RO', 1025, 760), M('ZO', 556, 950, 0, -12), M('OR', 616, 950, 0, -12), M('RO', 900, 950, 0, -12), C('RO', 1070, 938),
       C('OR', 584, 1148, -14, 0), C('RO', 584, 1148, 14, 0), C('ZO', 770, 1110), C('tp', 785, 1370),
       U('KU', 306, 58), C('KU', 145, 488), C('KU', 831, 484), C('JE', 305, 375), U('RO', 404, 334), U('gate', 260, 104)],
      cut=[(0, 0, 1220, 110), (0, 1440, 1220, 1680)], add=[(360, 376, 380, 376), (470, 870, 490, 870), (214, 662, 214, 695)], tol=4,
      labels={'gate': 'Ściana Bestii'},
      links=['Portal ↔ 1 poziom Lochu Balroka'],
      game='dun18'),
    m('rozcow', 'Loch Rożców Spuki (Sanktuarium Rożców Corzonów)', 'Yam', 'mapa2.gif', K,
      [(151, 51), (100, 68), (151, 80), (188, 106), (151, 130), (151, 157), (103, 114), (103, 141), (60, 138), (90, 172), (151, 196), (151, 229), (190, 250), (270, 185)],
      [C('item', 151, 51, n=1), U('WI', 250, 88), C('WI', 100, 68), C('HI', 151, 80), C('WI', 188, 106), C('ZO', 151, 130), C('ZO', 151, 157), C('SZ', 103, 114), C('SZ', 103, 141), C('NI', 151, 196), C('NI', 151, 229), C('ZO', 190, 250), C('HI', 270, 185), M('in', 255, 172, -16, 0),
       U('HI', 110, 188), U('NI', 230, 388), U('ZO', 490, 408)],
      cut=[(0, 0, 426, 32), (212, 40, 310, 130), (247, 166, 254, 177), (151, 51, 161, 61)], add=[(84, 143, 84, 182)], ends=[(174, 37, 'h'), (174, 255, 'h'), (255, 178, 'h')],
      items=['Klejnot Światła 5'],
      game='dun19'),
]


# ---------- reading lines from the source ----------
def runs(dark, w, h, least, horizontal):
    out = []
    for a in range(h if horizontal else w):
        start = None
        for b in range((w if horizontal else h) + 1):
            on = b < (w if horizontal else h) and (dark[a][b] if horizontal else dark[b][a])
            if on and start is None: start = b
            elif not on and start is not None:
                if b - start >= least: out.append((start, a, b - 1, a) if horizontal else (a, start, a, b - 1))
                start = None
    return out


def centre(lines, along, across):
    """Replace the pixel rows of one thick line with its middle row."""
    groups = []
    for s in sorted(lines, key=lambda s: (s[across], s[along])):
        for g in groups:
            t = g[-1]
            if s[across] - t[across] == 1 and min(s[along + 2], t[along + 2]) - max(s[along], t[along]) > .7 * max(s[along + 2] - s[along], t[along + 2] - t[along]):
                g.append(s); break
        else: groups.append([s])
    out = []
    for g in groups:
        s = list(g[len(g) // 2]); s[along] = min(q[along] for q in g); s[along + 2] = max(q[along + 2] for q in g); out.append(tuple(s))
    return out


def cluster(values, tol, thick=False):
    """Give nearly equal coordinates one value; `thick` follows the rows of a thick line."""
    table, group = {}, []
    for v in sorted(set(values)):
        if group and (v - group[-1] > 2 or v - group[0] > 9 if thick else v - group[0] > tol):
            for g in group: table[g] = (group[0] + group[-1]) / 2
            group = []
        group.append(v)
    for g in group: table[g] = (group[0] + group[-1]) / 2
    return table


def extract(d):
    if d['lines']:
        pairs = [((p[i], p[i + 1]), (p[i + 2], p[i + 3])) for p in d['lines'] for i in range(0, len(p) - 2, 2)]
        return [min(a, b) + max(a, b) for a, b in pairs]
    im = Image.open(SRC / d['file']).convert('RGBA')
    flat = Image.new('RGBA', im.size, 'white'); flat.alpha_composite(im); im = flat.convert('L')
    if d['half']: im = im.resize((im.width // 2, im.height // 2), Image.BOX)
    fur = d['author'] == F
    w, h = im.size; px = im.load(); limit = 130 if fur else 60
    dark = [[px[x, y] < limit for x in range(w)] for y in range(h)]
    for x0, y0, x1, y1 in d['cut']:
        for y in range(y0, min(y1, h)):
            for x in range(x0, min(x1, w)): dark[y][x] = False
    least = 30 if fur else 8
    hor, ver = runs(dark, w, h, least, True), runs(dark, w, h, least, False)
    if fur: hor, ver = centre(hor, 0, 1), centre(ver, 1, 0)
    segs = hor + ver
    # Drop letters and arrow shafts: short groups of strokes that touch nothing else.
    parent, near = list(range(len(segs))), 3 if fur else 1
    def find(i):
        while parent[i] != i: parent[i] = parent[parent[i]]; i = parent[i]
        return i
    for i, a in enumerate(segs):
        for j in range(i):
            b = segs[j]
            if a[0] <= b[2] + near and b[0] <= a[2] + near and a[1] <= b[3] + near and b[1] <= a[3] + near: parent[find(i)] = find(j)
    reach = {}
    for i, s in enumerate(segs):
        r = reach.setdefault(find(i), [1e9, 1e9, 0, 0]); r[:] = [min(r[0], s[0]), min(r[1], s[1]), max(r[2], s[2]), max(r[3], s[3])]
    big = lambda r: max(r[2] - r[0], r[3] - r[1]) >= (45 if fur else 12)
    return [s for i, s in enumerate(segs) if big(reach[find(i)])] + [tuple(a) for a in d['add']]


def build(d):
    segs = extract(d)
    for p in d['poly']:
        q = [(p[i], p[i + 1]) for i in range(0, len(p), 2)]
        segs += [min(a, b) + max(a, b) for a, b in zip(q, q[1:] + q[:1])]
    ends = []
    for x, y, o in d['ends']:
        tips = [q for s in segs if (s[1] == s[3]) == (o == 'v') for q in ((s[0], s[1]), (s[2], s[3])) if abs(q[0] - x) <= 4 and abs(q[1] - y) <= 4]
        x, y = min(tips, key=lambda q: abs(q[0] - x) + abs(q[1] - y)) if tips else (x, y)
        ends.append((x, y, o))
    pts = list(segs) + [(e[0], e[1], e[0], e[1]) for e in ends]
    thick = d['author'] == F and not d['lines']
    pol = [[(p[i], p[i + 1]) for i in range(0, len(p), 2)] for p in d['poly']]
    cx = cluster([v for s in pts for v in (s[0], s[2])] + [x for p in pol for x, _ in p], d['tol'], thick)
    cy = cluster([v for s in pts for v in (s[1], s[3])] + [y for p in pol for _, y in p], d['tol'], thick)
    segs = sorted({(cx[a], cy[b], cx[c], cy[e]) for a, b, c, e in segs if (cx[a], cy[b]) != (cx[c], cy[e])})
    x0, x1 = min(min(s[0], s[2]) for s in segs), max(max(s[0], s[2]) for s in segs)
    y0, y1 = min(min(s[1], s[3]) for s in segs), max(max(s[1], s[3]) for s in segs)
    sx = min((WIDTH - 2 * d['pad']) / (x1 - x0), MAXH / (y1 - y0), 3.5) if not d['sy'] else (WIDTH - 2 * d['pad']) / (x1 - x0)
    sy = d['sy'] or sx
    ox = (WIDTH - (x1 - x0) * sx) / 2
    fx = lambda x: ox + (x - x0) * sx
    fy = lambda y: 40 + (y - y0) * sy
    X = lambda x: round(fx(x) / GRID) * GRID
    Y = lambda y: round(fy(y) / GRID) * GRID
    lines = sorted({(X(a), Y(b), X(c), Y(e)) for a, b, c, e in segs if (X(a), Y(b)) != (X(c), Y(e))})
    # Join straight pieces that overlap or are one grid step apart.
    def join(items, along, across):
        out = []
        for s in sorted(items, key=lambda s: (s[across], s[along])):
            if out and out[-1][across] == s[across] and s[along] <= out[-1][along + 2] + GRID: out[-1][along + 2] = max(out[-1][along + 2], s[along + 2])
            else: out.append(list(s))
        return [tuple(s) for s in out]
    hor = join([s for s in lines if s[1] == s[3]], 0, 1); ver = join([s for s in lines if s[0] == s[2]], 1, 0)
    dia = [s for s in lines if s[0] != s[2] and s[1] != s[3]]
    height = Y(y1) + 40
    # Rooms: flood from the given point to the surrounding walls.
    wall = set()
    for a, b, c, _ in hor: wall.update((x, b) for x in range(a, c + 1))
    for a, b, _, e in ver: wall.update((a, y) for y in range(b, e + 1))
    rooms, problems = [], []
    for sxp, syp in d['rooms']:
        start = (round(fx(sxp)), round(fy(syp))); seen, todo = {start}, [start]
        while todo:
            x, y = todo.pop()
            for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if q not in seen and q not in wall and 0 <= q[0] < WIDTH and 0 <= q[1] < height: seen.add(q); todo.append(q)
        xs, ys = [p[0] for p in seen], [p[1] for p in seen]
        r = (min(xs) - 1, min(ys) - 1, max(xs) + 1, max(ys) + 1)
        if r[0] < 0 or r[2] >= WIDTH or r[1] < 0 or r[3] >= height: problems.append(f'room {sxp},{syp} is open'); continue
        full = (r[2] - r[0] - 1) * (r[3] - r[1] - 1)
        if len(seen) < full * .99 and not (d['id'], sxp) in {('mainamaia', 112), ('czerwony-smok', 125)}: problems.append(f'room {sxp},{syp} is not a rectangle {r}')
        rooms.append(r)
    marks, boxes = [], []
    for k in d['marks']:
        x, y = (k['x'], k['y']) if k['c'] == 2 else (fx(k['x']), fy(k['y']))
        if k['c'] == 1:
            inside = [r for r in rooms if r[0] < x < r[2] and r[1] < y < r[3]]
            if not inside: problems.append(f'no room for {k["key"]} {k["x"]},{k["y"]}')
            else:
                r = min(inside, key=lambda r: (r[2] - r[0]) * (r[3] - r[1])); x, y = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
        elif k['key'] == 'gate' and not k['c']: x, y = X(k['x']) if k['n'] != 'v' else x, y if k['n'] != 'v' else Y(k['y'])
        x, y = round(x + k['dx']), round(y + k['dy'])
        marks.append([k['key'], x, y, k['n'], k['small'], k['rot']])
        hw, hh = (18, 13) if k['key'] in BOSSES else ((10, 6) if k['small'] else (12, 7)) if k['key'].isupper() else (9, 9)
        if k['key'] not in ('gate', 'pillar'): boxes.append((k['key'], x - hw, y - hh, x + hw, y + hh))
    for i, a in enumerate(boxes):
        for b in boxes[:i]:
            if a[1] < b[3] and b[1] < a[3] and a[2] < b[4] and b[2] < a[4]: problems.append(f'{a[0]}@{a[1]},{a[2]} overlaps {b[0]}')
        for s in hor + ver:
            if a[1] < s[2] and s[0] < a[3] and a[2] < s[3] and s[1] < a[4]: problems.append(f'{a[0]}@{a[1]},{a[2]} touches line {s}')
        if a[1] < 2 or a[3] > WIDTH - 2 or a[2] < 2 or a[4] > height - 2: problems.append(f'{a[0]} outside canvas')
    ends = [[X(cx[x]), Y(cy[y]), o] for x, y, o in ends]
    # Walls made of pillars: small squares along each given source line.
    dots = []
    for a, b, c, e in d['pillars']:
        a, b, c, e = fx(a), fy(b), fx(c), fy(e); steps = max(1, round(max(abs(c - a), abs(e - b)) / 7))
        dots += [[round(a + (c - a) * i / steps, 1), round(b + (e - b) * i / steps, 1)] for i in range(steps + 1)]
    dots = [q for i, q in enumerate(dots) if q not in dots[:i]]
    path = ''.join(f'M{a} {b}L{c} {e}' for a, b, c, e in hor + ver + dia)
    path += ''.join(f'M{x - 6} {y}H{x + 6}' if o == 'h' else f'M{x} {y - 6}V{y + 6}' for x, y, o in ends)
    out = dict(title=d['title'], height=height, lines=path, rooms=[[r[0], r[1], r[2] - r[0], r[3] - r[1]] for r in rooms],
               polys=[' '.join(f'{X(cx[x])},{Y(cy[y])}' for x, y in p) for p in pol], marks=marks, items=list(d['items']), labels=d['labels'] or {}, links=list(d['links']), ends=bool(ends), pillars=dots)
    return out, problems


def post(d):
    im = Image.open(SRC / d['file']); e = html.escape
    return f'''<section class="post" id="{d['id']}"><h2>{e(d['title'])}</h2>
<p class="post-meta">{d['region']} · {DATE}</p>
<div class="map-box" data-map="{d['id']}"></div>
<p>Źródło: {CREDIT.get(d['author'], d['author'])}{f", pliki gry (mon{d['game']}.ref, ext{d['game']}.ref)" if d['game'] else ''}</p>
<details class="source"><summary>Pokaż mapę źródłową</summary><img src="archives/prv/mapy/{d['file']}" width="{im.width}" height="{im.height}" loading="lazy" alt="Mapa źródłowa: {e(d['title'])}"></details>
</section>'''


def main():
    data, bad = {}, 0
    for d in MAPS:
        data[d['id']], problems = build(d)
        for p in problems: print(d['id'] + ':', p); bad += 1
    rows = ',\n'.join(json.dumps(k) + ': ' + json.dumps(v, ensure_ascii=False, separators=(',', ':')) for k, v in data.items())
    (ROOT / 'blog-maps-data.js').write_text('// Generated by scripts/build-maps.py - do not edit by hand.\nwindow.DISPEL_MAPS = {\n' + rows + '\n};\n', encoding='utf-8')
    toc = '<nav class="map-toc" id="mapy" aria-label="Spis map"><h2>Mapy lochów</h2>' + ''.join(
        f'<h3>{r}</h3><ul>' + ''.join(f'<li><a href="#{d["id"]}">{html.escape(d["title"])}</a></li>' for d in MAPS if d['region'] == r) + '</ul>' for r in ('Aesh', 'Shereg', 'Yam')) + '</nav>'
    body = toc + '\n<hr class="post-sep">\n' + '\n<hr class="post-sep">\n'.join(post(d) for d in MAPS)
    page = ROOT / 'blog.html'; s = page.read_text(encoding='utf-8')
    a, b = '<!-- maps:start -->', '<!-- maps:end -->'
    page.write_text(s[:s.index(a) + len(a)] + '\n' + body + '\n' + s[s.index(b):], encoding='utf-8')
    print(len(MAPS), 'maps,', bad, 'warnings')


main()
