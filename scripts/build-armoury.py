#!/usr/bin/env python3
"""Build the Zbrojownia section of blog.html from the archived fan-site pages, plus a "where to find it" column.

Names are copied from archives/prv/*.html, pictures come from the game (scripts/import-item-icons.py). Stats are read from weaponItem.db: the fan site copied the
in-game descriptions, which leave out some bonuses and get a few wrong. -v prints every value that differs from it.
Locations come from the game files: chests (ExtraInGame/*.ref), monster drops (MonsterInGame/*.ref), shops (STORE.DB).
Quest rewards are listed by hand in QUESTS, checked against the getitem() calls in Ref/Event*.scr.
Original game only: sources that exist just in files changed by the 2022-23 fan patch (2.03), with no 2001 copy
or 2001 walkthrough to confirm them, are left out (UNCONFIRMED_*).
Writes between the armoury:start / armoury:end markers. Run: python3 scripts/build-armoury.py /path/to/Dispel
"""
import collections, functools, glob, html, importlib.util, math, os, re, struct, sys
from pathlib import Path

from PIL import Image
from quest_items import ITEMS as QUEST_ITEMS

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'archives/prv'
GAME = Path(sys.argv[1])
DATE = '2026-12-23'

# page, heading, weaponItem.db index of each row
PAGES = [
    ('helmy', 'Hełmy', [24, 25, 26, 27, 28, 29]),
    ('togi', 'Togi', [15, 17, 16, 18, 19, 84]),
    ('zbroje', 'Zbroje', [2, 0, 1, 4, 3, 5, 23, 20, 21, 22, 82, 81]),
    ('dodatki', 'Dodatki do zbroi', [9, 10, 80, 32, 30, 31, 35, 33, 34, 38, 36, 37]),
    ('spodnie', 'Spodnie', [7, 6, 8]),
    ('buty', 'Buty', [12, 11, 14, 13]),
    ('tarcze', 'Tarcze', [46, 47, 48, 49, 50, 51]),
    ('laski', 'Laski', [73, 74, 75, 76, 77, 78, 79, 85, 86]),
    ('miecze', 'Broń krawędziowa', [39, 42, 40, 41, 44, 45, 43]),
    ('topory', 'Broń obuchowa', [52, 53, 54, 55, 56, 57, 58]),
    ('dzidy', 'Broń drzewcowa', [59, 62, 63, 64, 61, 65, 60]),
    ('luki', 'Łuki', [66, 67, 72, 83, 71, 68, 69, 70]),
]
QUESTS = {
    16: 'Shereg, Ayal: Raff, za zabicie Draków w kopalni',
    18: 'Shereg, Pnewma: Marios, za list Orgela z Youli',
    22: 'Aesh, Watykan: Stain, za 5 Klejnotów Światła',
    49: 'Aesh, północny obóz straży: Nicolss, za Wilczy Kieł',
    57: 'Shereg, na płn.-wsch. od Ilem: Esra, po walce z hienami',
    60: 'Shereg, Pnewma: Huma, za Kartę Światła Tarota (500 szt. złota u Garona w Youli)',
    62: 'Aesh, Varagel: Mudin, za jego plecak',
    69: 'Shereg, Lawa: Garia, za Zaginione serce',
    72: 'Shereg, zamek w Youli: Horus, za błoto z Tamu',
    78: 'Shereg, Youla: Sham, za Liść Shatry',
    79: 'Shereg, Ayal: Geld, za Rękę Ożywieńca',
    81: 'Shereg, Kokav: Bubun, za Łuskę Smoka',
    82: 'Shereg, Kokav: Bubun, za Łuskę Czerwonego Smoka',
    86: 'Yam, Sima: Gelma, za jego kostur (laska 8), Rybę Pirapi i 100 szt. złota',
}
UNCONFIRMED_CHESTS = {('dun', 5), ('dun', 19)}   # Extdun05.ref, Extdun19.ref: only the 2022 versions are known
UNCONFIRMED_QUESTS = {31}   # Emblemat Czarnego Lwa from Dupan in Yale: event0614.scr is known only in its 2023 version
# column: int16 offset from byte 232 of a weaponItem.db record; labels as in the game's own item descriptions
STATS = {'ATK': 12, 'OBR': 13, 'PZ': 4, 'PM': 5, 'SIŁ': 6, 'ZW': 7, 'MĄD': 8, 'TF': 9, 'UNK': 10, 'TRF': 11, 'MAG': 14}
NEEDS = {'SIŁ': 18, 'ZW': 20, 'MĄD': 22}
STARTER = {2, 7, 12, 39}   # what a new character wears and holds
BLOG = {1: 'goblinow', 2: 'bandytow', 3: 'grobowiec-1', 4: 'grobowiec-2', 5: 'nhomow', 6: 'halrom-1', 7: 'halrom-2', 8: 'bialy-smok', 9: 'yeti', 10: 'drakow', 11: 'wilka',
        12: 'mainamaia', 13: 'minotaura', 14: 'kasajacego-robaka', 15: 'kosciejow', 16: 'czerwony-smok', 17: 'balrok-1', 18: 'balrok-2', 19: 'rozcow', 20: 'pieczeci-1',
        21: 'pieczeci-2', 22: 'pieczeci-3', 23: 'harass-1', 24: 'harass-2', 25: 'harass-3'}
REGION = {1: 'Aesh', 2: 'Shereg', 3: 'Yam'}
# Towns from shop signs and people; "od" takes these forms. Other places are named only when the chest is close by.
TOWNS = {
    1: {'Lehem': (208, 426), 'Jaken': (200, 305), 'Komae': (82, 305), 'Fetae': (215, 155), 'Varagel': (320, 105), 'Jeya': (338, 318)},
    2: {'Youla': (70, 295), 'Ilem': (180, 415), 'Pnewma': (200, 338), 'Ayal': (155, 203), 'Kokav': (315, 350), 'Lawa': (315, 215)},
    3: {'Yale': (298, 72), 'Kohale': (190, 155), 'Harl': (152, 279), 'Nahashi': (285, 243), 'Hala': (410, 248), 'Sima': (415, 193), 'Tamu': (300, 362)},
}
PLACES = {
    1: {'przy wejściu do Lochu Goblinów': (271, 409), 'przy wejściu do Lochu Bandytów': (127, 393), 'przy wejściu do Lochu Nhomów': (275, 138), 'przy wejściu do Lochu Pieczęci': (292, 301)},
    2: {'przy wejściu do Lochu Halroma': (242, 209), 'przy wejściu do Lochu Białego Smoka': (310, 175), 'przy wejściu do Lochu Yeti': (147, 307), 'przy wejściu do Lochu Draków': (164, 169),
        'przy wejściu do Lochu Wilka': (314, 285), 'przy wejściu do Lochu Mainamaia': (203, 463)},
    3: {'przy wejściu do Lochu Minotaura': (91, 235), 'przy wejściu do Lochu Kąsajacego Robaka': (337, 282), 'przy wejściu do Lochu Kościejów': (287, 211), 'przy wejściu do Lochu Czerwonego Smoka': (394, 135),
        'przy wejściu do Lochu Balroka': (209, 325), 'przy wejściu do Lochu Rożców Spuki': (333, 158), 'Labirynt Ciemności': (223, 287)},
}
GENITIVE = {'Youla': 'Youli', 'Pnewma': 'Pnewmy', 'Lawa': 'Lawy', 'Hala': 'Hali', 'Sima': 'Simy'}
LOCATIVE = {'Youla': 'Youli', 'Pnewma': 'Pnewmie', 'Lawa': 'Lawie', 'Hala': 'Hali', 'Sima': 'Simie'}
dec = lambda b: b.split(b'\0', 1)[0].decode('cp1250', 'replace').strip()


def read(path):
    folder, name = os.path.split(path)
    # some files exist twice, differing only in case; the lower-case one is the one Ref/Map.ini names
    return min((f for f in (GAME / folder).iterdir() if f.name.lower() == name.lower()), key=lambda f: (f.name != name, f.name != name.lower(), f.name)).read_bytes()


def outside(region, x, y):
    """Words for a surface position. On screen right = x+y, down = y-x (checked against the signposts)."""
    near = lambda table: min((math.dist(p, (x, y)), n, p) for n, p in table[region].items())
    d, name, _ = near(PLACES)
    if d <= 18: return f'{REGION[region]}, {name}'
    d, name, p = near(TOWNS)
    if d <= 25: return f'{REGION[region]}, w {LOCATIVE.get(name, name)}'
    dx, dy = x - p[0], y - p[1]
    side = ['wsch.', 'płd.-wsch.', 'płd.', 'płd.-zach.', 'zach.', 'płn.-zach.', 'płn.', 'płn.-wsch.'][round(math.atan2(dy - dx, dx + dy) / (math.pi / 4)) % 8]
    return f'{REGION[region]}, na {side} od {GENITIVE.get(name, name)}'


MONSTERS = {int(p[0]): p[1].strip() for p in (l.split(',') for l in (GAME / 'Monster.ini').read_text(encoding='cp1250').splitlines()) if p[0].strip().isdigit()}


def sources(category=0, shop_kind=1):
    """Chests, monster drops and shops of every item in one category (0 weaponItem.db, 3 MiscItem.db); shops number categories from 1."""
    low = category * 256
    out = collections.defaultdict(lambda: dict(chests=[], drops=[], shops=set(), skipped=False))
    # shop number of each shopkeeper, and the town they stand in
    town = {}
    for region in REGION:
        b = read(f'NpcInGame/npcmap{region}.ref')
        for j in range(struct.unpack_from('<i', b)[0]):
            r = b[4 + 672 * j:][:672]; v = struct.unpack_from('<36i', r, 528)
            if 'sklepu' in dec(r[268:528]): town[v[34]] = (region, min(TOWNS[region], key=lambda t: math.dist(TOWNS[region][t], (v[7], v[11]))))
    b = read('CharacterInGame/STORE.DB')
    for i in range(struct.unpack_from('<i', b)[0]):
        for j in range(15):
            kind, item = struct.unpack_from('<hh', b, 4 + i * 948 + 38 + 4 * j)
            if kind == 0: break
            if kind == shop_kind: out[item]['shops'].add(town[i])
    levels = [('map', k) for k in REGION] + [('dun', k) for k in BLOG]
    for kind, k in levels:
        tag = f'{kind}{k:02d}' if kind == 'dun' else f'{kind}{k}'
        b = read(f'ExtraInGame/Ext{tag}.ref')
        for j in range(struct.unpack_from('<i', b)[0]):
            r = b[4 + 184 * j:][:184]; x, y = struct.unpack_from('<ii', r, 36)
            if r[35]: continue
            for s in range(3):
                item, n = struct.unpack_from('<ii', r, 84 + 8 * s)
                if n <= 0 or not low <= item < low + 256: continue
                item -= low
                if (kind, k) in UNCONFIRMED_CHESTS: out[item]['skipped'] = True
                else: out[item]['chests'].append((kind, k, x, y, struct.unpack_from('<i', r, 52)[0]))
        b = read(f'MonsterInGame/mon{tag}.ref')
        for j in range(struct.unpack_from('<i', b)[0]):
            r = struct.unpack_from('<14i', b, 4 + 56 * j)
            for item in r[9:12]:
                if low <= item < low + 256: out[item - low]['drops'].append((kind, k, r[1], r[2], r[3]))
    return out


def stats(values):
    """All stats of one item, as shown in the table."""
    out = {k: f'{values[i]:+d}{"%" if k in ("UNK", "TRF") else ""}' for k, i in STATS.items() if values[i]}
    return out | {'WYT': str(values[15]), 'REQ': ', '.join(f'{k} {values[i]}' for k, i in NEEDS.items() if values[i])}


def rows(page):
    t = (SRC / f'{page}.html').read_text(encoding='utf-8'); t = re.sub(r'(?is)<script.*?</script>', '', t[t.index('Wygląd') - 200:])
    text = lambda c: re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', c))).strip()
    head, out = None, []
    for r in re.findall(r'(?is)<tr.*?</tr>', t):
        cells = [c for c in re.findall(r'(?is)<td.*?(?=<td|</tr>)', r)]
        words = [text(c) for c in cells]
        if 'Nazwa' in words: head = [w for w in words if w]
        img = re.search(r'src="(zbrojownia/[^"]+)"', r)
        if img and len(cells) > 4: out.append((img[1], words[1:]))
    return head, out


def where(item, src, titles, starter=STARTER, quests=QUESTS, shops='Sklepy z bronią'):
    s, parts = src[item], []
    e = html.escape
    if item in starter: parts.append('Na początku gry')
    if item in quests: parts.append('Zadanie - ' + e(quests[item]))
    link = lambda k: f'<a href="#{BLOG[k]}">{e(titles[BLOG[k]])}</a>'
    parts += list(dict.fromkeys(f'{e(MONSTERS[who])} - ' + (link(k) if kind == 'dun' else e(outside(k, x, y))) for kind, k, who, x, y in s['drops']))
    # locked chests have no key of their own; a lockpick opens them
    count = collections.Counter(('Skrzynia zamknięta (wytrych) - ' if lock else 'Skrzynia - ') + (link(k) if kind == 'dun' else e(outside(k, x, y))) for kind, k, x, y, lock in sorted(s['chests']))
    parts += [t + (f' ×{n}' if n > 1 else '') for t, n in count.items()]
    if s['shops']: parts.append(f'{shops} - ' + '; '.join(f'{REGION[k]}: ' + ', '.join(t for t in TOWNS[k] if (k, t) in s['shops']) for k in REGION if any(k == q for q, _ in s['shops'])))
    return '<ul>' + ''.join(f'<li>{p}</li>' for p in parts) + '</ul>' if parts else 'Nie ustalono' if s['skipped'] or item in UNCONFIRMED_QUESTS else 'Niedostępne w grze'


def picture(key):
    file = f'assets/items/{key}.png'
    with Image.open(ROOT / file) as im: w, h = im.size
    return f'<img src="{file}" width="{w}" height="{h}" loading="lazy" alt="">'


@functools.cache
def sprite_names():
    spec = importlib.util.spec_from_file_location('icons', Path(__file__).with_name('import-item-icons.py'))
    icons = importlib.util.module_from_spec(spec); spec.loader.exec_module(icons)
    return [icons.sprites(kind) for kind in range(3)]


def sprite(*keys):
    """File names of the pictures, in light grey at the bottom of the name's cell. On hover: with the folder, and for equipment also the interface and ground picture."""
    kinds = sprite_names(); names = [kinds[1][k] for k in keys]
    full = [kinds[n][k] for k in keys for n in ((1, 0, 2) if k[0] == 'w' else (1,))]
    return f'<code class="sprite" title="{html.escape(", ".join(full))}">' + '<br>'.join(html.escape(n.split(chr(92))[-1]) for n in names) + '</code>'


def quest_table(titles):
    def cell(text):
        lines = [re.sub(r'\{(\d+)\}', lambda m: f'<a href="#{BLOG[int(m[1])]}">{html.escape(titles[BLOG[int(m[1])]])}</a>', html.escape(t)) for t in text.split('|')]
        return '<br>'.join(lines)
    out = '<h3 id="zbrojownia-zadania">Przedmioty z zadań</h3>\n<p class="en-only" lang="en">The English names of quest items come from the names of their picture files, e.g. ev_ipendant.spr is Ice Pendant. Where a file name says too little, we completed it. <a href="https://github.com/fureksu/dispel-museum/blob/master/docs/research/english-names.md#quest-items">Full list</a>.</p>\n<div class="arm-frame" tabindex="0" role="region" aria-label="Przedmioty z zadań"><table class="arm quest"><thead><tr><th scope="col">Wygląd</th><th scope="col">Nazwa</th><th scope="col">Do czego służy</th><th scope="col">Gdzie znaleźć</th></tr></thead>\n'
    for group, items in QUEST_ITEMS:
        out += f'<tbody><tr><th class="group" colspan="4" scope="rowgroup">{group}</th></tr>\n'
        out += ''.join(f'<tr><td class="pic">{"".join(picture(f"e{i:02d}") for i in ids)}</td><th scope="row">{html.escape(n)}{sprite(*(f"e{i:02d}" for i in ids))}</th><td>{cell(b)}</td><td>{cell(a)}</td></tr>\n' for ids, n, a, b in items) + '</tbody>\n'
    return out + '</table></div>\n'


def map_titles(s):
    return {i: re.sub(r' \((?!Harass).*', '', html.unescape(t)) for i, t in re.findall(r'<section class="post" id="([^"]+)"><h2>([^<]+)</h2>', s)}


def main():
    page = ROOT / 'blog.html'; s = page.read_text(encoding='utf-8')
    titles = map_titles(s)
    b = read('CharacterInGame/weaponItem.db'); n = struct.unpack_from('<i', b)[0]
    names = {i: dec(b[4 + 284 * i:][:30]) for i in range(n)}
    stat = {i: stats(struct.unpack_from('<26h', b, 4 + 284 * i + 232)) for i in range(n)}
    src, used, body = sources(), [], ''
    for name, title, items in PAGES:
        head, data = rows(name); assert len(data) == len(items), (name, len(data), len(items))
        used += items
        cols = [c for c in [*STATS, 'WYT', 'REQ'] if any(stat[i].get(c) for i in items)]
        body += f'<h3 id="zbrojownia-{name}">{title}</h3>\n<div class="arm-frame" tabindex="0" role="region" aria-label="{title}"><table class="arm"><thead><tr>' + ''.join(f'<th scope="col">{html.escape(h)}</th>' for h in ['Wygląd', 'Nazwa', *cols]) + '<th scope="col">Gdzie znaleźć</th></tr></thead><tbody>\n'
        for item, (img, words) in zip(items, data):
            label = re.sub(r'^Laska(\d)$', r'Laska \1', words[0])
            if '-v' in sys.argv: print(f'{label} = {names[item]}: ' + html.unescape(re.sub('<[^>]+>', ' ', where(item, src, titles).replace('</li>', ' |'))))
            if '-v' in sys.argv:
                old = {k: v for k, v in zip(head[2:], words[1:]) if v != 'X'}; new = {k: v for k, v in stat[item].items() if v}
                diff = [f'{k} {old.get(k, "-")} -> {new.get(k, "-")}' for k in dict.fromkeys([*old, *new]) if old.get(k) != new.get(k)]
                if diff: print('   STATS ' + label + ': ' + '; '.join(diff))
            body += f'<tr><td class="pic">{picture(f"w{item:02d}")}</td><th scope="row">{html.escape(label)}{sprite(f"w{item:02d}")}</th>'
            body += ''.join(f'<td class="n">{stat[item].get(c) or "-"}</td>' for c in cols) + f'<td class="where">{where(item, src, titles)}</td></tr>\n'
        body += '</tbody></table></div>\n'
    assert sorted(used) == list(range(n)), 'every item exactly once'
    toc = '<ul class="arm-toc">' + ''.join(f'<li><a href="#zbrojownia-{p}">{t}</a></li>' for p, t in [(p, t) for p, t, _ in PAGES] + [('zadania', 'Przedmioty z zadań')]) + '</ul>'
    out = f'''<section class="post armoury" id="zbrojownia"><h2>Zbrojownia</h2>
<p class="post-meta">{DATE}</p>
<p>Współczynniki broni, zbroi i pozostałego ekwipunku odnoszą się tylko do poziomu podstawowego.</p>
<p class="en-only" lang="en">The English names of weapons and equipment come from the Korean names in weaponItem.db of the 2001 patch (Patch565). Most are English words written in Korean letters, e.g. 롱소드 is Long Sword. We translated the rest, and three are guesses: Bulova, Danahi Staff and Sabnak Wood. <a href="https://github.com/fureksu/dispel-museum/blob/master/docs/research/english-names.md#weapons-and-equipment">Full list</a>.</p>
{toc}
{body}{quest_table(titles)}<p>Źródło: pliki gry (weaponItem.db, EventItem.db, STORE.DB, Monster.ini, npcmap1-3.ref, extmap1-3.ref, extdun01-25.ref, monmap1-3.ref, mondun01-25.ref, Event*.scr, Dlg*.dlg, Dispel.exe; obrazki: item_clothes/*.spr, item_consumption/*.spr)</p>
</section>'''
    a, z = '<!-- armoury:start -->', '<!-- armoury:end -->'
    page.write_text(s[:s.index(a) + len(a)] + '\n' + out + '\n' + s[s.index(z):], encoding='utf-8')
    print(len(used), 'items,', sum(len(i) for _, i in QUEST_ITEMS), 'quest rows')


if __name__ == '__main__': main()
