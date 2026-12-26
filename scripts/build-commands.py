#!/usr/bin/env python3
"""Build the Komendy section of blog.html: console codes, debug commands, items for GETITEM and events for EVENT.

Commands were read from the console function of Dispel.exe PL 1.41 (0x46fce3) and the functions it calls; the text must match
exactly, letter case included. Items come from CharacterInGame/*.db, diary entries from ExtraInGame/Quest.scr, events from
Event.ini and Ref/Event*.scr. Event descriptions are the comments of Event.ini, corrected in WORDS.
Original game only: events that had no script in 2001 (NULL_2001) are left out, and what a script does is left out when the
fan patch changed it and no 2001 copy is known.
Writes between commands:start / commands:end.
Run after build-maps.py: python3 scripts/build-commands.py /path/to/Dispel /path/to/Patch565 /path/to/fan-patch/_Data /path/to/CD-version [-v]
"""
import html, importlib.util, re, struct, sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('spells', Path(__file__).with_name('build-spells.py'))
magic = importlib.util.module_from_spec(spec); spec.loader.exec_module(magic)
arm = magic.arm
GAME, ORIGINAL, FAN, CD = (Path(a) for a in sys.argv[1:5])   # CD: clean PL 1.41, the source of item and diary names
e = html.escape

CODES = [
    ('Show me the monkey', '10 000 szt. złota'),
    ('Avatar comes', 'Kondycja i mądrość 999, a z nimi więcej PZ i PM'),
    ('Pupil of archmage', 'Wszystkie czary'),
    ("Honey, It's too dark", 'Wyłącza ciemność w lochach'),
    ('Turn off the light', 'Włącza ciemność'),
    ('Not enough blood', 'Włącza krew'),
    ('Too cruel', 'Wyłącza krew'),
]
HERO = [
    ('GETGOLD(n)', 'Dodaje n szt. złota'),
    ('EXPERIENCE(n)', 'Dodaje n punktów doświadczenia'),
    ('MORAL(n)', 'Dodaje n do morale (od -100 do 100)'),
    ('STRENGTH(n)', 'Dodaje n do siły (do 999)'),
    ('AGILITY(n)', 'Dodaje n do zwinności (do 999)'),
    ('CONSTITUTION(n)', 'Dodaje n do kondycji (do 999)'),
    ('WISDOM(n)', 'Dodaje n do mądrości (do 999)'),
    ('EDGEDWEAPON(n)', 'Doświadczenie w broni krawędziowej; każde 100 to jeden poziom'),
    ('BLUNTEDWEAPON(n)', 'To samo dla broni obuchowej'),
    ('POLEARM(n)', 'To samo dla broni drzewcowej'),
    ('ARCHERY(n)', 'To samo dla łuków'),
    ('WIZARDRY(n)', 'To samo dla magii prostej'),
    ('HOLYMAGIC(n)', 'To samo dla magii świętej'),
    ('DARKMAGIC(n)', 'To samo dla czarnej magii'),
    ('HAGGLE(n)', 'Dodaje n do targowania się (do 100)'),
    ('DETECTTRAP(n)', 'Dodaje n do percepcji (do 100)'),
    ('DISARMTRAP(n)', 'Dodaje n do rozbrajania pułapek (do 100)'),
    ('PICKPOCKET(n)', 'Dodaje n do kieszonkowstwa (do 100)'),
    ('LOCKPICK(n)', 'Dodaje n do włamywania (do 100)'),
]
DEBUG = [
    ('GETITEM(k,p,o)', 'Daje przedmiot: k - rodzaj, p - numer, o - obrazek. Gotowe komendy są na <a href="#komendy-przedmioty">liście przedmiotów</a>'),
    ('EVENT(n)', 'Uruchamia zdarzenie n, nawet jeśli już było. Numery są na <a href="#komendy-zdarzenia">liście zdarzeń</a>'),
    ('TELEPORT(x,y)', 'Przenosi na pole x,y tej samej mapy; obie liczby większe od 0'),
    ('REVIVE(n)', 'Stawia obok towarzysza n: {party}'),
    ('COMEON', 'Przywołuje drużynę do bohatera'),
    ('COMPLETEDIARY(n)', 'Oznacza wpis n w dzienniku jako zakończony, jeśli już w nim jest. Numery są na <a href="#komendy-dziennik">liście wpisów</a>'),
    ('RESETQUEST', 'Czyści dziennik'),
    ('RESETEVENT', 'Wczytuje od nowa Event.ini - gra zapomina, które zdarzenia już były'),
    ('RESETEXTRA', 'Wczytuje od nowa obiekty na mapie, np. skrzynie i drzwi'),
    ('RESETNPC', 'Wczytuje od nowa postacie na mapie'),
    ('SHOWEVENT', 'Pokazuje na polach numery zdarzeń'),
    ('HIDEEVENT', 'Ukrywa numery zdarzeń'),
    ('SHOWACCESS', 'Pokazuje na polach, co je zajmuje'),
    ('HIDEACCESS', 'Ukrywa zajęte pola'),
    ('SHOWBLDG', 'Pokazuje na polach numery budynków'),
    ('HIDEBLDG', 'Ukrywa numery budynków'),
    ('PRINTNOWFRAME', 'Włącza lub wyłącza licznik klatek na sekundę'),
    ('FRAME(n)', 'Ustawia limit klatek na sekundę'),
    ('PLUSMAXFRAME', 'Podnosi limit o 1'),
    ('MINUSMAXFRAME', 'Obniża limit o 1 (najmniej do 1)'),
]
# file, category of GETITEM, record size, number of the inventory picture, heading; it decides the space the item takes
ITEMS = [('weaponItem', 0, 284, 1, 'Broń i ekwipunek'), ('HealItem', 1, 252, 0, 'Lecznicze'), ('EditItem', 2, 268, 0, 'Do ulepszania ekwipunku'),
         ('MiscItem', 3, 256, 0, 'Różne i zwoje'), ('EventItem', 4, 240, 0, 'Przedmioty z zadań')]
NULL_2001 = {661, 666}
# first event of each group that has no "Misja" heading of its own
GROUPS = {1: 'Start gry i przejścia między krainami', 6: 'Zamki i dwór papieski', 14: 'Lochy w Aesh', 30: 'Lochy w Shereg', 44: 'Lochy w Yam', 58: 'Loch Pieczęci (Harass)',
          70: 'Główny wątek', 201: None, 801: 'Duchy żywiołów', 901: 'Drużyna', 1001: 'Ogólne', 1031: 'Loch Pieczęci', 1095: 'Loch Wilka', 1111: 'Loch Mainamaia', 1121: 'Loch Yeti',
          1131: 'Loch Halroma', 1171: 'Loch Białego Smoka', 1181: 'Loch Czerwonego Smoka', 1191: 'Loch Balroka', 1201: 'Loch Kościejów', 1251: 'Handel: Śniegowy Kryształ',
          1281: 'Handel: Wieczny Śnieg', 1311: 'Handel: przedmioty medyczne', 1341: 'Handel: Szlamowy Rum', 1371: 'Handel: ryba Pirapi', 1401: 'Handel: lecznicze błoto',
          1441: 'Nauka targowania się', 1466: 'Nauka percepcji', 1491: 'Nauka rozbrajania pułapek', 1516: 'Nauka kieszonkowstwa', 1541: 'Nauka włamywania', 1571: 'Mistrzowie umiejętności'}
STALE = {534, 535, 536, 537, 538, 548, 549, 819}   # the comment above belongs to an earlier event
SWAPPED = {954: 955, 955: 954, 964: 965, 965: 964}   # their two comments are the wrong way round
PLAIN = {n for n in GROUPS if n < 70 or n in (1031, 1251, 1281, 1311, 1341, 1371, 1401) or n > 1440}   # the comment there only repeats the heading
WORDS = {
    'Podaj kartę światła i oceń, czy to już koniec': 'sprawdzenie, czy oddano kartę światła', 'czy masz kartę zgonu': 'czy masz kartę śmierci',
    'związane z kartą światła': 'oddanie karty światła', 'związane z kartą zgonu': 'oddanie karty śmierci', 'kupno karty zgonu': 'kupno karty śmierci',
    'sprawdzenie czy masz wystarczająco dużo pieniędzy aby kupić kartę światła': 'sprawdzenie, czy starczy pieniędzy na kartę światła',
    'sprawdzenie czy masz wystarczająco dużo pieniędzy aby kupić kartę zgonu': 'sprawdzenie, czy starczy pieniędzy na kartę śmierci',
    'Perception': 'percepcja', 'Disarm Traps': 'rozbrajanie pułapek', 'Pick Pocket': 'kieszonkowstwo', 'Pickpocket': 'kieszonkowstwo', 'Lock Pick': 'włamywanie', 'Lockpick': 'włamywanie', 'Haggle': 'targowanie się',
    'Loch Harrasa, 2. piętro': '',
    'aby otrzymać web lob': 'otrzymanie togi plecionej', 'sprawdzenie czy program zażądał ryby': 'sprawdzenie, czy Skim poprosił o rybę',
    'czy Schemat prosił o przywiezienie ryby': 'czy Skim prosił o przyniesienie ryby', 'nagi poszukiwacz przygód': 'poszukiwacz przygód Naga',
    'zdarzenie, które zamienia się w bogate i rozmawia': 'rozmowa z Richiem', 'propozycja Richa zostanie zaakceptowana': 'przyjęcie propozycji Richiego',
    'kafelki teleportujące': 'pole teleportu', 'czy kazałem ci przynieść śluzowy rum': 'czy była prośba o Szlamowy Rum', 'wypadnięcie Boskiej Orchidei': 'wypada Orchidea Bogów',
    'Wyrok za przyjęcie oferty': 'sprawdzenie, czy przyjęto ofertę', 'Orzeczenie czy oferta została odrzucona': 'sprawdzenie, czy odrzucono ofertę', 'Wyrok za zdobycie klucza': 'sprawdzenie, czy zdobyto klucz',
    'Targowanie się (liczba ponad 95 wyroków i przypadków kłamstw)': 'targowanie się',
    'ustawienie waruneku szlamowego rumu': 'ustawienie warunku Szlamowego Rumu',
    'ocena morale': 'sprawdzenie morale', 'ocena rozmowy z Parte': 'sprawdzenie rozmowy z Parte', 'aby otrzymać Szatę w prezencie': 'otrzymanie szaty w prezencie', 'w wyniku powodzenia': 'powodzenie',
    'aby uzyskać boski kamień Haras': 'Kamień Ducha Harassa', 'aby wejść do ogrodu światła': 'wejście do Ogrodu Światła', 'aby zablokować pałac papieski': 'blokada pałacu papieskiego',
    'aby uniemożliwić wejście...': 'blokada wejścia', 'Lochy Balroga po teleporcie, 2. piętro': 'po teleporcie, 2 poziom', 'Loch Harrasa, 1. piętro': '1 poziom',
}
# the comments use the item names of the fan patch; the Blog has those of the CD version
CD_WORDS = [('naszyjnik bogacza', 'Naszyjnik Bogactwa'), ('naszyjnika księcia', 'naszyjnika księżniczki'), ('naszyjnik księcia', 'naszyjnik księżniczki'), ('klucz do domu Starszego', 'klucz do domu seniora'),
            ('masz kronikę', 'masz księgę historyczną'), ('masz lutnię', 'masz Rhoot'), ('masz prochy', 'masz piopioły'), ('magicznych eliksirów', 'magicznej barwionej pigułki'), ('magiczne eliksiry', 'magiczną barwioną pigułkę'),
            ('masz eliksiry', 'masz barwiącą pigułkę'), ('masz łapy niedźwiedzia', 'masz podeszwę stopy niedźwiedzia')]
SKILLS = ['kieszonkowstwo', 'włamywanie', 'targowanie się', 'percepcja', 'rozbrajanie pułapek', 'broń krawędziowa', 'broń obuchowa', 'łuki', 'broń drzewcowa', 'magia prosta', 'magia święta', 'czarna magia']
text = lambda path: path.read_bytes().decode('cp1250', 'replace').replace('\r', '')
files = lambda folder: {f.name.lower(): f for f in sorted(folder.iterdir(), reverse=True)}
big = lambda s: s[:1].upper() + s[1:]


# names longer than the 30 letters of the file
FULL = {(0, 82): 'Czerwona smocza zbroja łuskowa', (4, 65): 'Podeszwa stopy białego niedźwiedzia', (4, 86): 'Oczy bestii', (4, 87): 'Klucz posłańca'}


def items():
    out = {}
    for file, kind, size, picture, _ in ITEMS:
        b = files(CD / 'CharacterInGame')[f'{file}.db'.lower()].read_bytes()
        for i in range(struct.unpack_from('<i', b)[0]): out[kind, i] = big(arm.dec(b[4 + size * i:][:30]))
    out[4, 46], out[4, 47] = out[4, 47], out[4, 46]   # Tarot cards: the Polish file has the two names the wrong way round (fix 23)
    out.update(FULL)
    names = [name for _, _, spells in magic.SCHOOLS for name, _, _ in spells]
    for n, name in enumerate(names): out[3, magic.FIRST + n] = f'Zwój: {name}'   # the names in the file are cut off
    return out


def diary():
    rows = [l.split('|') for l in text(files(CD / 'ExtraInGame')['quest.scr']).split('\n') if l[:1].isdigit()]
    return {int(r[0]): r[2].strip() for r in rows if len(r) > 2 and r[2].strip() not in ('', 'null')}


def actions(source, item, quest, party, levels, maps):
    """What a script does, in words. All branches are listed, as the conditions depend on the state of the game."""
    out, talk = [], False
    for name, args in re.findall(r'(?im)^\s*([a-z]+)\s*\(([^)\n]*)\)', source.split('[ACT]', 1)[-1]):
        name, a = name.lower(), [x.strip() for x in args.split(',')]
        n = [int(x) if re.fullmatch(r'-?\d+', x) else None for x in a]
        if name == 'setmap' and n[0] in maps: out.append('Przejście: ' + levels[maps[n[0]]])
        elif name == 'teleport' and len(n) > 2 and n[2] in levels: out.append('Teleport: ' + levels[n[2]])
        elif name == 'getitem' and (n[0], n[1]) in item: out.append('Daje: ' + item[n[0], n[1]])
        elif name == 'deleteitem' and (n[0], n[1]) in item: out.append('Zabiera: ' + item[n[0], n[1]])
        elif name == 'drawitem' and n[0] is not None: out.append('Kładzie na ziemi: ' + item[divmod(n[0], 256)])
        elif name == 'addskilltochar' and n[1] is not None and n[2]:
            out.append(f'{n[2]:+d} ' + {12: 'morale', 13: 'PD', 14: 'szt. złota'}.get(n[1], '')) if n[1] > 11 else out.append(f'{big(SKILLS[n[1]])} {n[2]:+d}')
        elif name == 'addquest' and n[0] in quest: out.append(f'Wpis w dzienniku: {quest[n[0]]}')
        elif name == 'setquest' and n[0] in quest: out.append(f'Kończy wpis: {quest[n[0]]}')
        elif name == 'jointoparty': out.append('Dołącza ' + party[n[0]])
        elif name == 'returntonpc': out.append('Odchodzi ' + party[n[0]])
        elif name == 'reviveparty': out.append('Wskrzesza: ' + party[n[0]])
        elif name == 'execevent' and n[0]: out.append(f'Uruchamia zdarzenie {n[0]}')
        elif name in ('execextra', 'showextra', 'hideextra'): out.append('Zmienia obiekty na mapie')
        elif name == 'damage': out.append(f'Obrażenia {n[1]}')
        elif name == 'changestatus' and n[1] == 1: out.append('Zatruwa')
        elif name == 'startevent': out.append('Scenka')
        elif name in SIMPLE: out.append(SIMPLE[name])
        elif name.startswith('dialog'): talk = True
    out = list(dict.fromkeys(out))
    return out or (['Rozmowa'] if talk else ['Sprawdza warunek'] if re.search(r'(?im)^\s*(if|chkitem|get\w*eventstate)\b', source) else [])


SIMPLE = {'runmonster': 'Uruchamia potwory', 'stopmonster': 'Zatrzymuje potwory', 'recallguard': 'Wzywa straż', 'killallmonster': 'Zabija wszystkie potwory', 'setendgame': 'Koniec gry'}


def events(item, quest, party):
    now, old, fan = files(GAME / 'Ref'), files(ORIGINAL / 'Ref'), files(FAN / 'Ref')
    titles = arm.map_titles((arm.ROOT / 'blog.html').read_text(encoding='utf-8'))
    rows = [l.split(',') for l in text(GAME / 'AllMap.ini').split('\n') if l[:1].isdigit()]
    levels = {int(r[0]): titles[arm.BLOG[int(r[1][3:])]] if r[1].startswith('dun') else r[2] for r in rows}
    maps = {int(r[0]): int(r[4]) for r in (l.split(',') for l in text(now['map.ini']).split('\n')) if r[0].isdigit()}
    groups, name, word, missing, unknown = [], '', '', 0, 0
    for line in text(GAME / 'Event.ini').split('\n'):
        if line.startswith(';'):
            t = re.sub(r'^-->\s*', '', line[1:].strip().rstrip(', ')).strip()
            mission = re.match(r'Misja (\d+)\s*-\s*"?(.*?)"?$', t)
            if mission and int(mission[1]) < 150: name, word = 'Zadanie: ' + quest.get(int(mission[1]), mission[2].replace('"', '')), ''
            else: word = quest.get(int(mission[1]), mission[2]) if mission else WORDS.get(t, t)
            for a, b in CD_WORDS: word = re.sub(re.escape(a), b, word, flags=re.I)
            if t in party.values(): who = t
            continue
        r = line.strip().split(',')
        if not r[0].isdigit(): continue
        n, file = int(r[0]), r[3].lower()
        if GROUPS.get(n): name = GROUPS[n]
        if n in PLAIN or n in STALE or n < 14: word = ''
        if file == 'null' or n in NULL_2001: continue
        if file not in now: missing += 1; continue
        if file in fan and file not in old: did = []; unknown += 1
        else: did = actions(text(old.get(file, now[file])), item, quest, party, levels, maps)
        about = big(word) + (f' ({who})' if name == 'Drużyna' and 910 < n < 1000 and n != 950 else '')
        did = did if did != ['Sprawdza warunek'] or not about else []
        line = '; '.join(did) if did and about else (did[0] + ''.join('; ' + d for d in did[1:]) if did else '')
        if not groups or groups[-1][0] != name: groups.append((name, []))
        groups[-1][1].append((n, about, line))
    for _, rows in groups:
        words = {n: about for n, about, _ in rows}
        rows[:] = [(n, words.get(SWAPPED.get(n, n), about), did) for n, about, did in rows]
    return groups, missing, unknown


def table(rows, label, head='Komenda'):
    return f'<div class="arm-frame" tabindex="0" role="region" aria-label="{label}"><table class="arm cmds"><thead><tr><th scope="col">{head}</th><th scope="col">Działanie</th></tr></thead><tbody>\n' + ''.join(f'<tr><th scope="row"><code>{e(c)}</code></th><td>{d}</td></tr>\n' for c, d in rows) + '</tbody></table></div>\n'


def fold(title, count, body):
    return f'<details class="cmd-fold"><summary>{e(title)} ({count})</summary>\n{body}</details>\n'


def main():
    page = arm.ROOT / 'blog.html'; s = page.read_text(encoding='utf-8')
    item, quest = items(), diary()
    party = {int(r[0]): r[1] for r in (l.split(',') for l in text(files(GAME / 'Ref')['partyref.ref']).split('\n')) if r[0].isdigit()}
    groups, missing, unknown = events(item, quest, party)
    listed = lambda rows: '<ul class="cmd-list">' + ''.join(f'<li><code>{c}</code> {e(t)}</li>' for c, t in rows) + '</ul>\n'
    people = ', '.join(f'{n} {name}' for n, name in party.items())
    things = ''
    for _, kind, _, picture, title in ITEMS:
        rows = [(f'GETITEM({k},{i},{picture})', t) for (k, i), t in item.items() if k == kind]; things += fold(title, len(rows), listed(rows))
    happen, total = '', 0
    for title, rows in groups:
        total += len(rows)
        if '-v' in sys.argv: print(f'== {title}'); [print('  ', *r, sep=' | ') for r in rows]
        happen += fold(title, len(rows), table([(f'EVENT({n})', '. '.join(e(x) for x in (a, d) if x) or 'Nie ustalono') for n, a, d in rows], e(title)))
    sections = [('kody', 'Kody'), ('postac', 'Rozwój postaci'), ('debug', 'Komendy testowe'), ('przedmioty', 'Lista przedmiotów'), ('zdarzenia', 'Lista zdarzeń'), ('dziennik', 'Wpisy w dzienniku')]
    toc = '<ul class="arm-toc">' + ''.join(f'<li><a href="#komendy-{k}">{t}</a></li>' for k, t in sections) + '</ul>'
    h = lambda k: f'<h3 id="komendy-{k}">{dict(sections)[k]}</h3>\n'
    out = f'''<section class="post armoury" id="komendy"><h2>Komendy</h2>
<p class="post-meta">{arm.DATE}</p>
<p>W grze naciśnij Enter, wpisz komendę i zatwierdź ją klawiszem Enter. Wielkość liter i odstępy muszą się zgadzać. W komendach z nawiasem podaj wszystkie liczby, bo bez nich gra może się zawiesić. Najpierw zapisz grę.</p>
{toc}
{h('kody')}{table([(c, e(d)) for c, d in CODES], 'Kody')}{h('postac')}<p>W miejsce n wpisz liczbę, najlepiej do 100 naraz. Większe są bezpieczne przy złocie, doświadczeniu i czterech cechach.</p>
{table([(c, e(d)) for c, d in HERO], 'Rozwój postaci')}{h('debug')}{table([(c, d.format(party=e(people))) for c, d in DEBUG], 'Komendy testowe')}{h('przedmioty')}<p>Każda komenda daje jedną sztukę.</p>
{things}{h('zdarzenia')}<p>Komenda pomija warunki, od których gra zwykle uzależnia zdarzenie. Część zdarzeń ma sens tylko na swojej mapie i może popsuć przebieg zadań. Gdy zdarzenie ma kilka wariantów, podane są skutki wszystkich. Zdarzeń, które same nic nie robią, nie ma na liście.</p>
{happen}{h('dziennik')}{fold('Numery wpisów', len(quest), listed([(f'COMPLETEDIARY({n})', t) for n, t in quest.items()]))}<p>Źródło: pliki gry (Dispel.exe, Event.ini, Event*.scr, Quest.scr, AllMap.ini, Map.ini, PartyRef.ref, weaponItem.db, HealItem.db, EditItem.db, MiscItem.db, EventItem.db)</p>
</section>'''
    a, z = '<!-- commands:start -->', '<!-- commands:end -->'
    page.write_text(s[:s.index(a) + len(a)] + '\n' + out + '\n' + s[s.index(z):], encoding='utf-8')
    print(len(CODES) + len(HERO) + len(DEBUG), 'commands,', len(item), 'items,', total, 'events in', len(groups), 'groups,', len(quest), 'diary entries;', missing, 'scripts missing,', unknown, 'known only from the fan patch')


if __name__ == '__main__': main()
