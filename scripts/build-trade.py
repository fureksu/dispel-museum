#!/usr/bin/env python3
"""Build the Handel i umiejętności section of blog.html: skills, teachers, haggling, travelling merchants, shops and inns,
and the sections Akcesoria (healing goods) and Ulepszenia (upgrade items), which stand before Czary.

Everything is read from the game files: shops and inns from CharacterInGame/STORE.DB (its stock and prices are the same in the
2000 copy), base prices from the item databases, teachers and merchants from the scripts of events 1251-1593 and the dialogs
that start them. None of these scripts was changed by the fan patch; the build stops if one is.
What a skill does and the haggling steps were read from Dispel.exe PL 1.41 (haggling: 0x44af4f). The game's own
descriptions of some upgrades give a wrong "Oporność"; the values here are the ones it uses.
Writes between goods:start / goods:end and trade:start / trade:end. Run after build-maps.py:
python3 scripts/build-trade.py /path/to/Dispel /path/to/2001-patch-files /path/to/fan-patch/_Data /path/to/CD-version [-v]
"""
import collections, html, importlib.util, math, re, struct, sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('commands', Path(__file__).with_name('build-commands.py'))
cmd = importlib.util.module_from_spec(spec); spec.loader.exec_module(cmd)
arm, magic, e = cmd.arm, cmd.magic, html.escape
DATE = '2026-12-24'

# skill number in the scripts, name, effect (n = skill level)
SKILLS = [
    (2, 'Targowanie się', 'Szansa na utargowanie ceny w sklepie. Im wyższy poziom, tym większa zniżka'),
    (3, 'Percepcja', 'Szansa na zauważenie pułapki, zanim zadziała'),
    (4, 'Rozbrajanie pułapek', 'Szansa na rozbrojenie zauważonej pułapki. Po nieudanej próbie pułapka działa'),
    (1, 'Włamywanie', 'Szansa na otwarcie zamka wytrychem. Po nieudanej próbie wytrych się łamie'),
    (0, 'Kieszonkowstwo', 'Szansa na kradzież wynosi od 11% na poziomie 0 do 86% na poziomie 100. Każda próba kosztuje 1 morale'),
]
HAGGLE = [('0-29', 4), ('30-44', 7), ('45-54', 10), ('55-64', 13), ('65-74', 16), ('75-84', 19), ('85-100', 21)]
GOODS = [(19, 'Ryba Pirapi'), (20, 'Szlamowy Rum'), (54, 'Lecznicze błoto'), (68, 'Śniegowy Kryształ'), (69, 'Przedmioty medyczne'), (37, 'Wieczny Śnieg')]   # names as in Przedmioty z zadań
EVENTS = range(1251, 1594)
STATS = ['PZ', 'PM', 'SIŁ', 'ZW', 'MĄD', 'TF', 'UNK', 'TRF', 'ATK', 'OBR', 'MAG']   # EditItem.db bonuses from byte 240, labels as in the character window
HEAL = {4: 'Leczy zatrucie', 5: 'Leczy paraliż', 6: 'Leczy polimorfię'}
EDIT = {11: 'Broń odbiera PZ', 12: 'Broń podpala', 14: 'Potrzebny do każdego ulepszenia'}
RARE = {4: [], 11: ['Tylko w sklepie'], 12: []}   # upgrade items whose places are listed
SKIP = {(4, 0)}   # "monety" in the Varagel magic shop: a leftover item with no use


def people(tags=('map1', 'map2', 'map3')):
    """Everyone on the surface: region, name, position, first dialog line and the events of the whole conversation."""
    for tag in tags:
        lines = {}
        for l in arm.read(f'NpcInGame/dlg{tag}.dlg').decode('cp1250', 'replace').splitlines():
            x = l.split(',')
            if x[0].strip().isdigit() and len(x) > 9: lines[int(x[0])] = [int(v or 0) for v in x[1:10]]
        b = arm.read(f'NpcInGame/npc{tag}.ref')
        for j in range(struct.unpack_from('<i', b)[0]):
            r = b[4 + 672 * j:][:672]; v = struct.unpack_from('<36i', r, 528)
            role, seen, todo, events = arm.dec(r[268:528]), set(), [v[34]], set()
            while todo:
                i = todo.pop()
                if i in seen or i not in lines: continue
                seen.add(i); _, other, _, _, _, a, c, d, event = lines[i]
                todo += [i for i in (other, a, c, d) if i]; events.add(event)
            yield int(tag[3]), arm.dec(r[8:268]).lstrip('. '), role, (v[7], v[11]), v[34], events


def scripts():
    now, old, fan = (cmd.files(folder / 'Ref') for folder in (cmd.GAME, cmd.ORIGINAL, cmd.FAN))
    for n in EVENTS:
        file = f'event{n:04d}.scr'
        if file not in now: continue
        assert file in old or file not in fan, f'event {n} is known only from the fan patch'
        yield n, cmd.text(old.get(file, now[file])).split('[ACT]')[-1]


def dealers():
    """Who teaches what and who trades in what. Each deal is a few scripts in a row; the dialog starts the first one."""
    starts = {}
    for region, name, role, at, _, events in people():
        if 'sklepu' in role: continue   # their dialogs run into the next merchant's
        for n in events & set(EVENTS): starts[n] = (region, name, at)
    teach, buy, sell, who = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list), None
    for n, source in scripts():
        who = starts.pop(n, who)
        change = {int(a): int(v) for a, v in re.findall(r'(?i)addskilltochar\(\s*\w+\s*,\s*(\d+)\s*,\s*(-?\d+)\s*\)', source)}
        gold, item = change.pop(14, 0), re.search(r'(?i)(get|delete)item\(\s*4\s*,\s*(\d+)', source)
        if not gold: continue
        if item: (buy if gold < 0 else sell)[int(item[2])].append((*who, abs(gold)))
        else:
            (skill, gain), = change.items()
            if gain == 0: skill = 3   # Renach: the script raises skill 7 (bows) by 0
            teach[skill].append((*who, -gold, gain, n >= 1571))
    return teach, buy, sell, starts


def shops():
    """Town, kind of shop, stock with prices; inns with the price of a night."""
    owner = {first: (region, at) for region, _, role, at, first, _ in people() if re.search('sklepu|gospody', role)}
    b, stock, inns = arm.read('CharacterInGame/STORE.DB'), collections.defaultdict(list), []
    old = (cmd.ORIGINAL / 'CharacterInGame/STORE.DB').read_bytes()
    base = {}
    for file, kind, size, _, _ in cmd.ITEMS[:4]:
        d = arm.read(f'CharacterInGame/{file}.db')
        for i in range(struct.unpack_from('<i', d)[0]): base[kind + 1, i] = struct.unpack_from('<i', d, 4 + size * i + 232)[0]
    for i in range(struct.unpack_from('<i', b)[0]):
        at = 4 + 948 * i; night, markup = struct.unpack_from('<ih', b, at + 32)
        assert b[at + 32:at + 38] == old[at + 32:at + 38]
        region, spot = owner[i]
        town = min(arm.TOWNS[region], key=lambda t: math.dist(arm.TOWNS[region][t], spot))
        if 'Sklep' not in arm.dec(b[at:at + 32]): inns.append((region, town, spot, night)); continue
        assert b[at + 38:at + 98] == old[at + 38:at + 98]
        for j in range(15):
            key = struct.unpack_from('<hh', b, at + 38 + 4 * j)
            if key[0] and key not in SKIP: stock[key].append((region, town, base[key] + base[key] * markup // 100))
    return {k: list(dict.fromkeys(v)) for k, v in stock.items()}, inns


def effects():
    out, cost = {}, {}
    d = arm.read('CharacterInGame/HealItem.db')
    for i in range(struct.unpack_from('<i', d)[0]):
        r = 4 + 252 * i + 232; hp, mp = struct.unpack_from('<hh', d, r + 8)
        out[2, i] = f'PZ +{hp}' if hp else f'PM +{mp}' if mp else 'Pełne PZ' if d[r + 12] else 'Pełne PM' if d[r + 13] else HEAL[i]
    d = arm.read('CharacterInGame/EditItem.db')
    for i in range(struct.unpack_from('<i', d)[0]):
        v = struct.unpack_from('<12h', d, 4 + 268 * i + 240)
        parts = [f'{s} {n:+d}' for s, n in zip(STATS, v) if n]
        if i in EDIT: parts.append(EDIT[i])
        if v[11] < 0: parts.append('Zmniejsza koszt')
        out[3, i], cost[i] = ', '.join(parts), str(v[11] or '-')
    return out, cost


def places(titles):
    """Monsters and chests that give the rare upgrade items, from the CD version."""
    out, folder = {i: list(v) for i, v in RARE.items()}, lambda name: {f.name.lower(): f for f in (Path(sys.argv[4]) / name).iterdir()}
    monsters, chests = folder('MonsterInGame'), folder('ExtraInGame')
    for boss in (True, False):
        for k, anchor in arm.BLOG.items():
            at = f'<a href="#{anchor}">{e(titles[anchor])}</a>'
            b = (monsters[f'mondun{k:02d}.ref'] if boss else chests[f'extdun{k:02d}.ref']).read_bytes()
            for j in range(struct.unpack_from('<i', b)[0]):
                if boss: r = struct.unpack_from('<14i', b, 4 + 56 * j); found = r[9:12]
                else: r = b[4 + 184 * j:][:184]; found = [struct.unpack_from('<i', r, 84 + 8 * s)[0] for s in range(3) if struct.unpack_from('<i', r, 88 + 8 * s)[0] > 0]
                for i in RARE:
                    if 0x200 + i in found: out[i].append(f'{e(arm.MONSTERS[r[1]]) if boss else "Skrzynia"} - {at}')
    return out


def table(label, head, body, css):
    return f'<div class="arm-frame" tabindex="0" role="region" aria-label="{label}"><table class="arm {css}"><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in head) + f'</tr></thead>\n{body}</table></div>\n'


def main():
    page = arm.ROOT / 'blog.html'; s = page.read_text(encoding='utf-8')
    teach, buy, sell, left = dealers(); stock, inns = shops(); (what, cost), item, rare = effects(), cmd.items(), places(arm.map_titles(s))
    assert sum(map(len, teach.values())) == 30 and not left.keys() - {1263}, left   # 1263: Beff in Yale, his event has no script
    lines = lambda x: '<ul>' + ''.join(f'<li>{t}</li>' for t in x) + '</ul>'
    row = lambda name, *cells: f'<tr><th scope="row">{name}</th>' + ''.join(f'<td>{c}</td>' for c in cells) + '</tr>\n'

    skills = '<tbody>\n' + ''.join(row(name, text) for _, name, text in SKILLS) + '</tbody>\n'
    teachers = ''
    for skill, name, _ in SKILLS:
        teachers += f'<tbody><tr><th class="group" colspan="5" scope="rowgroup">{name}</th></tr>\n'
        for region, who, at, price, gain, master in sorted(teach[skill], key=lambda t: (t[5], t[0], t[3])):
            teachers += row(e(who) + (' (mistrz)' if master else ''), e(arm.outside(region, *at)), f'+{gain}' if gain else 'Nic: błąd gry, złoto przepada', price, f'{price / gain:.0f}' if gain else '-')
            if '-v' in sys.argv: print(name, who, arm.outside(region, *at), price, gain, master)
        teachers += '</tbody>\n'
    haggle = '<tbody>\n' + ''.join(row(a, f'{b}%') for a, b in HAGGLE) + '</tbody>\n'

    goods = '<tbody>\n'
    for n, name in GOODS:
        side = lambda deals, best: lines((f'<b>{p}</b>' if p == best else str(p)) + f' - {e(arm.outside(r, *at))}: {e(who)}' for r, who, at, p in sorted(deals, key=lambda d: (d[0], d[3])))
        gain = []
        for region in (0, 1, 2, 3):
            b = min((d for d in buy[n] if region in (0, d[0])), key=lambda d: d[3], default=None)
            c = max((d for d in sell[n] if region in (0, d[0])), key=lambda d: d[3], default=None)
            if b and c and c[3] > b[3]: gain.append((region, c[3] - b[3], b, c))
        text = [f'{"Między krainami" if not r else arm.REGION[r]}: +{g} ({e(b[1])} → {e(c[1])})' for r, g, b, c in gain]
        if '-v' in sys.argv: print(name, len(buy[n]), len(sell[n]), text)
        goods += f'<tr><td class="pic">{arm.picture(f"e{n:02d}")}</td><th scope="row">{name}</th><td>{side(buy[n], min(d[3] for d in buy[n]))}</td><td>{side(sell[n], max(d[3] for d in sell[n]))}</td><td>{lines(text)}</td></tr>\n'
    goods += '</tbody>\n'

    def where(key):
        best, out = min(p for _, _, p in stock[key]), ''
        for region in arm.REGION:
            here = sorted((p, t) for r, t, p in stock[key] if r == region)
            out += '<td>' + ('<br>'.join(f'{t} ' + (f'<b>{p}</b>' if p == best else str(p)) for p, t in here) or '-') + '</td>'
        return out
    regions, used, weapons = list(arm.REGION.values()), set(), ''
    for page_name, title, ids in arm.PAGES:
        names = [re.sub(r'^Laska(\d)$', r'Laska \1', w[0]) for _, w in arm.rows(page_name)[1]]
        here = [(i, n) for i, n in zip(ids, names) if (1, i) in stock]
        if not here: continue
        weapons += f'<tbody><tr><th class="group" colspan="4" scope="rowgroup">{title}</th></tr>\n' + ''.join(f'<tr><th scope="row">{e(n)}</th>{where((1, i))}</tr>\n' for i, n in here) + '</tbody>\n'
        used |= {(1, i) for i, _ in here}
    look = lambda letter, i: f'<td class="pic">{arm.picture(f"{letter}{i:02d}")}</td>'
    here = sorted(k for k in stock if k[0] == 2); used |= set(here) | {k for k in stock if k[0] == 3}
    healing = '<tbody>\n' + ''.join(f'<tr>{look("h", k[1])}<th scope="row">{e(item[1, k[1]])}{arm.sprite(f"h{k[1]:02d}")}</th><td>{what[k]}</td>{where(k)}</tr>\n' for k in here) + '</tbody>\n'
    upgrades = '<tbody>\n' + ''.join(f'<tr>{look("u", i)}<th scope="row">{e(item[2, i])}{arm.sprite(f"u{i:02d}")}</th><td>{what[3, i]}</td><td class="n">{cost[i]}</td>{where((3, i)) if (3, i) in stock else "<td>-</td>" * 3}<td class="where">{lines(rare[i]) if i in rare else ""}</td></tr>\n' for i in sorted(cost)) + '</tbody>\n'
    spells, n = '', magic.FIRST
    for _, title, school in magic.SCHOOLS:
        body = ''
        for name, record, _ in school:
            if (4, n) in stock:
                body += f'<tr><th scope="row"><span class="name-pl">{e(name)}</span><span class="name-en" lang="en">{e(magic.ENGLISH[record])}</span></th>{where((4, n))}</tr>\n'; used.add((4, n))
            n += 1
        if body: spells += f'<tbody><tr><th class="group" colspan="4" scope="rowgroup">{title}</th></tr>\n{body}</tbody>\n'
    assert used == set(stock), set(stock) - used
    beds = '<tbody>\n' + ''.join(row(e(arm.outside(r, *at)), p) for r, t, at, p in sorted(inns, key=lambda i: (i[0], i[3]))) + '</tbody>\n'

    toc = [('nauczyciele', 'Nauczyciele'), ('targowanie', 'Targowanie się'), ('kupcy', 'Kupcy'), ('bron', 'Sklepy z bronią'), ('czary', 'Sklepy z magią'), ('gospody', 'Gospody')]
    h3 = lambda i: f'<h3 id="handel-{toc[i][0]}">{toc[i][1]}</h3>\n'
    out = f'''<section class="post armoury" id="handel"><h2>Handel i umiejętności</h2>
<p class="post-meta">{DATE}</p>
<p>Wszystkie ceny są w sztukach złota, bez targowania się. Najkorzystniejsza cena jest pogrubiona.</p>
<ul class="arm-toc"><li><a href="#handel-umiejetnosci">Umiejętności</a></li>{''.join(f'<li><a href="#handel-{a}">{t}</a></li>' for a, t in toc)}</ul>
<h3 id="handel-umiejetnosci">Umiejętności</h3>
<p>Poziom umiejętności wynosi od 0 do 100. Poza kieszonkowstwem jest to po prostu szansa powodzenia w procentach.</p>
{table('Umiejętności', ['Umiejętność', 'Działanie'], skills, 'cmds')}{h3(0)}<p>Zwykły nauczyciel uczy do poziomu 80, a mistrz dopiero od poziomu 81. Lekcje można powtarzać.</p>
{table('Nauczyciele', ['Nauczyciel', 'Gdzie znaleźć', 'Nauka', 'Cena', 'Cena za 1 pkt'], teachers, 'trade teachers')}{h3(1)}<p>Udane targowanie obniża cenę kupna i tak samo podnosi cenę sprzedaży. Nieudane nic nie kosztuje, a po ponownym wybraniu towaru można spróbować jeszcze raz.</p>
{table('Targowanie się', ['Poziom', 'Zniżka lub dopłata'], haggle, 'cmds')}{h3(2)}<p>Ci kupcy stoją poza sklepami i handlują jednym towarem, po jednej sztuce. Z nimi nie można się targować.</p>
{table('Kupcy', ['Wygląd', 'Towar', 'Kupno', 'Sprzedaż', 'Największy zysk'], goods, 'trade goods')}{h3(3)}<p>Każdy sklep odkupuje przedmioty za połowę swojej ceny.</p>
{table('Sklepy z bronią', ['Nazwa', *regions], weapons, 'trade shops')}{h3(4)}{table('Sklepy z magią', ['Nazwa', *regions], spells, 'trade shops')}{h3(5)}<p>Nocleg przywraca pełne PZ i PM całej drużynie.</p>
{table('Gospody', ['Gdzie znaleźć', 'Cena'], beds, 'cmds inns')}<p>Źródło: pliki gry (STORE.DB, weaponItem.db, MiscItem.db, npcmap1-3.ref, Dlgmap1-3.dlg, Event1251-1593.scr, Dispel.exe; obrazki: item_consumption/*.spr)</p>
</section>'''
    goods_page = f'''<section class="post armoury" id="akcesoria"><h2>Akcesoria</h2>
<p class="post-meta">2026-12-29</p>
<p>Wszystkie ceny są w sztukach złota, bez targowania się. Najkorzystniejsza cena jest pogrubiona.</p>
<p class="en-only" lang="en">The English names of these goods come from the names of their picture files. <a href="https://github.com/fureksu/dispel-museum/blob/master/docs/research/english-names.md#healing-items">Full list</a>.</p>
{table('Akcesoria', ['Wygląd', 'Nazwa', 'Działanie', *regions], healing, 'trade shops looks')}<p>Źródło: pliki gry (STORE.DB, HealItem.db, npcmap1-3.ref, Dispel.exe; obrazki: item_consumption/*.spr)</p>
</section>
<hr class="post-sep">
<section class="post armoury" id="ulepszenia"><h2>Ulepszenia</h2>
<p class="post-meta">2026-12-29</p>
<p>Wszystkie ceny są w sztukach złota, bez targowania się. Najkorzystniejsza cena jest pogrubiona.</p>
<p class="en-only" lang="en">The English names of these goods come from the names of their picture files. <a href="https://github.com/fureksu/dispel-museum/blob/master/docs/research/english-names.md#upgrade-items">Full list</a>.</p>
<p>Ulepszenie udaje się zawsze, gdy przedmiot ma dość wytrzymałości (WYT w <a href="#zbrojownia">Zbrojowni</a>). Gdy jej zabraknie, przepadają i przedmiot, i składniki.</p>
<p>Każdy składnik zmniejsza WYT ulepszanego przedmiotu, a koszty się sumują.</p>
<p>TRF i UNK nie mogą przekroczyć 100.</p>
{table('Ulepszenia', ['Wygląd', 'Nazwa', 'Działanie', 'Koszt WYT', *regions, 'Gdzie znaleźć'], upgrades, 'trade shops looks upgrades')}<p>Źródło: pliki gry (STORE.DB, EditItem.db, npcmap1-3.ref, extdun01-25.ref, mondun01-25.ref, Dispel.exe; obrazki: item_consumption/*.spr)</p>
</section>'''
    for mark, text in (('goods', goods_page), ('trade', out)):
        a, z = f'<!-- {mark}:start -->', f'<!-- {mark}:end -->'
        s = s[:s.index(a) + len(a)] + '\n' + text + '\n' + s[s.index(z):]
    page.write_text(s, encoding='utf-8')
    print(sum(map(len, teach.values())), 'teachers,', sum(len(d) for t in (buy, sell) for d in t.values()), 'merchants,', len(stock), 'goods in shops,', len(inns), 'inns')


if __name__ == '__main__': main()
