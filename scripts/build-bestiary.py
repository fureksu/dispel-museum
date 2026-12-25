#!/usr/bin/env python3
"""Build the Bestiariusz section of blog.html: every monster of Monster.ini with its idle and walking animations, stats, spells and reward; bosses also with their loot and place.

Stats and spell slots come from MonsterInGame/Monster.db (record = Monster.ini id - 1), places from MonsterInGame/mon*.ref.
A monster no mon*.ref file places is marked "Niedostępne w grze"; other places are given only for bosses and PLACED.
The fan patch does not touch these files. The game rolls min + rand % (max - min), so the top value of a range never comes up.
Pictures: scripts/import-monster-animations.py. Writes between bestiary:start / bestiary:end.
Run after build-maps.py: python3 scripts/build-bestiary.py /path/to/Dispel [-v]
"""
import collections, html, importlib.util, json, struct, sys
from pathlib import Path

from PIL import Image

spec = importlib.util.spec_from_file_location('spells', Path(__file__).with_name('build-spells.py'))
magic = importlib.util.module_from_spec(spec); spec.loader.exec_module(magic)
arm = magic.arm

# one list, in this order; the class is our own, except that Nieumarły follows the undead flag in Monster.db
CLASSES = [
    ('Zwierzę', [17, 36, 26, 21, 8, 22, 25, 23, 24, 35]), ('Potwór', [2, 1, 3]), ('Człowiek', [14, 13]),
    ('Nieumarły', [6, 5, 7, 10]), ('Potwór', [12, 15, 4, 16, 11, 18, 9]), ('Człowiek', [19, 20]),
    ('Potwór, boss', [27]), ('Człowiek, boss', [28]), ('Nieumarły, boss', [34]), ('Potwór, boss', [33, 31, 29, 30]), ('Człowiek, boss', [32]),
]
# column: position of the highest value in the record; the lowest follows it
COLUMNS = {'PZ': 0, 'PM': 2, 'ATK': 9, 'OBR': 11}
UNDEAD = 15
PD, GOLD = 18, 20   # same order; the game drops gold from every second monster on average
LOOT_FILES = {0: ('weaponItem', 284), 1: ('HealItem', 252), 2: ('EditItem', 268), 3: ('MiscItem', 256), 4: ('EventItem', 240)}   # item number = 256 * category + index
SPELL_SLOTS = slice(24, 27)
CUT = {15, 16, 30}   # Drake, Gargulec, Czerwony smok: the game file cuts a wing off in the usual view (3), so they start sideways (2)
PLACED = {19, 20}   # Mroczny ksiądz, Mroczny rycerz: they stand in one place only, so it is given as for bosses
FINAL = 'Dwór papieski'   # monfinal.ref; name from AllMap.ini
SPELLS = {record: (name, key) for key, _, spells in magic.SCHOOLS for name, record, _ in spells}


FRAMES = json.loads((arm.ROOT / 'assets/monsters/frames.json').read_text())   # size and place of the moving pictures


def span(high, low):
    top = high - 1 if high > low else low
    return '-' if top <= 0 else str(low) if top == low else f'{low}-{top}'


def places():
    out = collections.defaultdict(list)
    for kind, k in [('map', k) for k in arm.REGION] + [('dun', k) for k in arm.BLOG] + [('final', 0)]:
        b = arm.read('MonsterInGame/mon' + {'map': f'map{k}', 'dun': f'dun{k:02d}', 'final': 'final'}[kind] + '.ref')
        for j in range(struct.unpack_from('<i', b)[0]):
            r = struct.unpack_from('<14i', b, 4 + 56 * j); out[r[1]].append((kind, k, r[2], r[3], r[9:13]))
    return out


def where(spots, titles):
    link = lambda k: f'<a href="#{arm.BLOG[k]}">{html.escape(titles[arm.BLOG[k]])}</a>'
    names = {'dun': lambda k, x, y: link(k), 'final': lambda *_: FINAL, 'map': lambda k, x, y: html.escape(arm.outside(k, x, y))}
    return '<br>'.join(dict.fromkeys(names[kind](k, x, y) for kind, k, x, y, _ in spots))


def loot(spots):
    """What a boss leaves; every boss stands in one place. With more than one item the last field must say that all of them drop, not one at random."""
    (*_, (*ids, every)), = spots
    ids = [i for i in ids if i != -1]
    assert len(ids) < 2 or every == 1
    names = []
    for i in ids:
        file, size = LOOT_FILES[i // 256]
        name = arm.dec(arm.read(f'CharacterInGame/{file}.db')[4 + size * (i % 256):][:30]); names.append(name[:1].upper() + name[1:])
    return [html.escape(n) + (f' ×{c}' if c > 1 else '') for n, c in collections.Counter(names).items()]


def picture(i, name):
    """The monster from its default side; blog-bestiary.js turns it."""
    side = 2 if i in CUT else 3
    file = f'assets/monsters/m{i:02d}-{side}'
    with Image.open(arm.ROOT / f'{file}.png') as im: w, h = im.size
    return f'<span class="turn" data-side="{side}" data-name="{html.escape(name)}" data-frames="{html.escape(json.dumps(FRAMES[str(i)], separators=(",", ":")))}"><img src="{file}.png" width="{w}" height="{h}" loading="lazy" draggable="false" alt=""></span>'


def main():
    page = arm.ROOT / 'blog.html'; s = page.read_text(encoding='utf-8')
    titles, spots, db, e = arm.map_titles(s), places(), arm.read('MonsterInGame/Monster.db'), html.escape
    known = {i for i in arm.MONSTERS if i}
    assert sorted(i for _, ids in CLASSES for i in ids) == sorted(known), 'every monster exactly once'
    assert set(spots) <= known
    heads = [('Wygląd', 'look'), ('Nazwa', 'who'), ('Rodzaj', 'kind'), *((c, 'num') for c in COLUMNS), ('Czary', 'cast'), ('Nagroda', 'prize'), ('Gdzie znaleźć', '')]
    body = '<div class="arm-frame" tabindex="0" role="region" aria-label="Bestiariusz"><table class="arm beasts"><thead><tr>' + ''.join(f'<th scope="col" class="{c}">{h}</th>' if c else f'<th scope="col">{h}</th>' for h, c in heads) + '</tr></thead><tbody>\n'
    for kind, ids in CLASSES:
        for i in ids:
            r = struct.unpack_from('<34i', db, 160 * (i - 1) + 24)
            assert bool(r[UNDEAD]) == kind.startswith('Nieumarły'), i
            name = arm.MONSTERS[i][0].upper() + arm.MONSTERS[i][1:]
            spells = '<br>'.join(f'<a href="#czary-{SPELLS[n][1]}"><span class="name-pl">{e(SPELLS[n][0])}</span><span class="name-en" lang="en">{e(magic.ENGLISH[n])}</span></a>' for n in r[SPELL_SLOTS] if n > 0) or '-'
            nums = [span(r[at], r[at + 1]) for at in COLUMNS.values()]
            place = 'Niedostępne w grze' if not spots[i] else where(spots[i], titles) if kind.endswith('boss') or i in PLACED else '-'
            gold = span(r[GOLD], r[GOLD + 1])
            prize = '<br>'.join([f'PD {span(r[PD], r[PD + 1])}'] + ([f'Złoto {gold}'] if gold != '-' else []) + (loot(spots[i]) if kind.endswith('boss') else []))
            if '-v' in sys.argv: print(i, name, kind, *nums, html.unescape(arm.re.sub('<[^>]+>', ' ', spells + ' | ' + prize + ' | ' + place)))
            body += f'<tr><td class="pic">{picture(i, name)}</td><th scope="row">{e(name)}</th><td>{kind}</td>' + ''.join(f'<td class="n">{n}</td>' for n in nums) + f'<td>{spells}</td><td>{prize}</td><td class="where">{place}</td></tr>\n'
    body += '</tbody></table></div>\n'
    out = f'''<section class="post armoury" id="bestiariusz"><h2>Bestiariusz</h2>
<p class="post-meta">{arm.DATE}</p>
<p>Gra losuje współczynniki każdego potwora z podanego zakresu. Złoto wypada średnio z co drugiego potwora. Wskaż wiersz, aby zobaczyć potwora w ruchu. Przeciągnij potwora w bok, aby go obrócić, albo kliknij, aby zobaczyć, jak ginie. Kolejne kliknięcie go ożywia.</p>
<p class="en-only" lang="en">The English monster names come from the game's picture files, e.g. Claw-Goblin.spr. <a href="https://github.com/fureksu/dispel-museum/blob/master/docs/research/english-names.md#monsters">Full list</a>.</p>
<button type="button" id="beast-motion" class="motion" role="switch" aria-checked="true">Animacje <span class="motion-rocker" aria-hidden="true"></span></button>
{body}<p>Źródło: pliki gry (Monster.db, Monster.ini, monmap1-3.ref, mondun01-25.ref, monfinal.ref, AllMap.ini, weaponItem.db, EditItem.db, EventItem.db; animacje: MonsterInGame/*.spr)</p>
</section>'''
    a, z = '<!-- bestiary:start -->', '<!-- bestiary:end -->'
    page.write_text(s[:s.index(a) + len(a)] + '\n' + out + '\n' + s[s.index(z):], encoding='utf-8')
    print(len(known), 'monsters')


if __name__ == '__main__': main()
