#!/usr/bin/env python3
"""Add "(poprawka #N)" links to blog.html, next to what a fix from fixes-data.js changes, and grey out the quest items known only from the fan patch 2.03
(they go to the end of their group).

The Blog describes the original game, so a link says only that a fix exists; places of restored things stand behind the spoiler on the fix page.
Run after any other build script that writes blog.html: python3 scripts/fix-links.py   A second run changes nothing.
"""
import re
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / 'blog.html'
END = None
NONE = 'Niedostępne w grze'
# heading id of the table, name of the row, the words the link follows (END: end of the last cell but files; a number: end of that cell), fix
LINKS = [
    ('zbrojownia-helmy', 'Święty hełm', NONE, 201), ('zbrojownia-dodatki', 'Emblemat Czerwonego Krzyża', NONE, 501), ('zbrojownia-dodatki', 'Emblemat Niebieskiego Orła', NONE, 501),
    ('zbrojownia-dzidy', 'Nadziak', NONE, 502), ('zbrojownia-luki', 'Łowczy łuk Horusa', NONE, 504), ('zbrojownia-luki', 'Łuk ciemności', NONE, 505),
    ('zbrojownia-luki', 'Łuk łowcy', 'Horus, za błoto z Tamu', 504), ('zbrojownia-zbroje', 'Czerwona smocza zbroja łuskowa', 'za Łuskę Czerwonego Smoka', 202),
    ('zbrojownia-zbroje', 'Zbroja pierścieniowa', 'na płn.-zach. od Komae', 503), ('zbrojownia-buty', 'Wygodne buty', 'na płn.-zach. od Komae', 503),
    ('zbrojownia-zadania', 'Klucz do domu seniora', NONE, 503), ('zbrojownia-zadania', 'Plecak Mhudina', END, 303), ('zbrojownia-zadania', 'Klejnot Światła 1', END, 201),
    ('zbrojownia-zadania', 'Łuska Czerwonego Smoka', 'Czerwona smocza zbroja łuskowa', 202), ('zbrojownia-zadania', 'Lecznicze błoto', 'Łuk łowcy', 504),
    ('zbrojownia-zadania', 'Karta Światła Tarota', 'i 1000 szt. złota', 403), ('zbrojownia-zadania', 'Karta Śmierci Tarota', '1000 szt. złota', 403),
    *(('zbrojownia-zadania', n, a, 'PRV') for n, a in (('Kamień Duchów Vary', 'na płn. od Jeya'), ('Kamień Duchów Numy', 'na wsch. od Lawy'), ('Kamień Ducha Harassa', 'na płn. od Tamu'))),
    ('zadania-glowne', 'Miejsce bogów', 'Ołtarz: Yam, na płn. od Tamu.', 'PRV'),
    ('zadania-poboczne', 'Worek Mudina', 'Loch Nhomów</a>.', 303), ('zadania-poboczne', 'Bohater Światła', '1 poziom Lochu Pieczęci</a>.', 201),
    ('zadania-poboczne', 'Wspaniałomyślność', 'Z góry: Łuk Łowcy', 504), ('zadania-poboczne', 'Smocza zbroja łuskowa', 'Łuska Czerwonego Smoka: Czerwona smocza zbroja łuskowa, 50 PD', 202),
    ('handel-nauczyciele', 'Renach', 'złoto przepada', 203),
    *(('ulepszenia', n, 2, 404) for n in ('Kostka władzy', 'Skóra Trola', 'Jajo Robaka Leb', 'Kły Nietoperzy', 'Larwa Ognistego Robaka')),
]
# one more chest that gives the thing only after the repair
CHESTS = [('zbrojownia-topory', 'Topór', 502), ('zbrojownia-zbroje', 'Koszula', 502), ('zbrojownia-helmy', 'Żelazny szyszak', 502)]
SPELLS = ('Dryad|Chain Lightning|Continuous Orb|Great Dark Orb|Salamander|Spread Dark Orb|Efreet|Fire Wall|Hell Scream|Invisibility|Healing|Undine|Djinni|Electric Field|Judgment|Circle Orb|'
          'Gnome|Melow|Divine Grab|Lore Backdraft|Turn Undead|Pain Resurrection|Sylph').split('|')
TRIED = 'Z próby przywrócenia ('


def link(n, text=None): return f'<a href="fixes.html#fix-{n}">{text or "poprawka " + (n if isinstance(n, str) else f"#{n}")}</a>'
def note(n): return f' <span class="fix-ref">({link(n)})</span>'


def clean(s):
    s = re.sub(r'<li class="fix-ref">.*?</li>', '', s)
    s = re.sub(r' <span class="fix-ref">.*?</span>', '', s)
    return s.replace('<tr class="tried">', '<tr>').replace(link('2.03', 'łatka 2.03'), 'łatka 2.03')


def last(m):
    """The greyed-out rows stand at the end of their group."""
    if 'class="tried"' not in m[2]: return m[0]
    rows = [r.rstrip('\n') for r in re.findall(r'<tr[ >].*?</tr>\n?', m[2], re.S)]; end = m[2][len(m[2].rstrip('\n')):]
    return m[1] + '\n'.join(sorted(rows, key=lambda r: r.startswith('<tr class="tried">'))) + end


def main():
    s = clean(PAGE.read_text(encoding='utf-8'))

    def row(heading, name):
        start = re.search(rf'<(?:h3|section)\b[^>]* id="{heading}"', s).start(); stop = re.compile(r'<h3 id=|</section>').search(s, start + 5).start()
        found = [m for m in re.finditer(r'<tr>(?:(?!</tr>).)*</tr>', s[start:stop], re.S) if name in re.sub('<[^>]+>', '|', re.search(r'<th scope="row">(.*?)</th>', m[0], re.S)[1] if '<th scope="row">' in m[0] else '').split('|')]
        assert len(found) == 1, (heading, name, len(found))
        return start + found[0].start(), start + found[0].end()

    def change(heading, name, make):
        nonlocal s
        a, b = row(heading, name); s = s[:a] + make(s[a:b]) + s[b:]

    def after(words, n):
        def make(r):
            if words is END: at = r.rindex('</td>')
            elif isinstance(words, int): at = [m.start() for m in re.finditer('</td>', r)][words - 1]
            else: assert r.count(words) == 1, (words, r.count(words), r); at = r.index(words) + len(words)
            return r[:at] + note(n) + r[at:]
        return make

    for heading, name, words, n in LINKS: change(heading, name, after(words, n))
    for heading, name, n in CHESTS:
        def make(r):
            at = r.find('<li>Sklepy'); at = at if at >= 0 else r.index('</ul>')
            return r[:at] + f'<li class="fix-ref">Skrzynia ({link(n)})</li>' + r[at:]
        change(heading, name, make)
    schools = re.findall(r'<h3 id="(czary-\w+)"', s)
    for name in SPELLS:
        home = [h for h in schools if f'lang="en">{name}</span></th>' in s[s.index(f'<h3 id="{h}"'):re.compile(r'<h3 id=|</section>').search(s, s.index(f'<h3 id="{h}"') + 5).start()]]
        assert len(home) == 1, (name, home)
        change(home[0], name, lambda r: re.sub(r'(<th scope="row">.*?</th><td class="n">[^<]*</td><td>.*?)(</td>)', lambda m: m[1] + note(102) + m[2], r, count=1, flags=re.S))
    words = 'Każda komenda daje jedną sztukę.'; assert s.count(words) == 1; s = s.replace(words, words + note(106))
    s, n = re.subn(r'<tr>((?:(?!</tr>).)*' + re.escape(TRIED) + r')łatka 2\.03\)', lambda m: f'<tr class="tried">{m[1]}{link("2.03", "łatka 2.03")})', s, flags=re.S)
    assert n == 3, n
    s = re.sub(r'(<th class="group"[^>]*>(?:(?!</th>).)*</th></tr>\n?)((?:<tr[ >](?:(?!</tr>|class="group").)*</tr>\n?)+)', last, s, flags=re.S)
    PAGE.write_text(s, encoding='utf-8')
    print(s.count('class="fix-ref"'), 'links,', n, 'rows greyed out')


if __name__ == '__main__': main()
