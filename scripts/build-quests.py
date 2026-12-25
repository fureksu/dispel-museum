#!/usr/bin/env python3
"""Build the Zadania section of blog.html from scripts/quests.py, with the rewards read from the event scripts.

Writes between quests:start / quests:end. Run after build-maps.py:
python3 scripts/build-quests.py /path/to/Dispel /path/to/2001-patch-files /path/to/fan-patch/_Data [-v]
A script known only from the fan patch stops the build: write that reward by hand from a 2001 source, or as quests.NONE, and move the quest to OPEN.
"""
import collections, html, importlib.util, re, sys
from pathlib import Path

from quests import FILES, MAIN, OPEN, SIDE

spec = importlib.util.spec_from_file_location('commands', Path(__file__).with_name('build-commands.py'))
cmd = importlib.util.module_from_spec(spec); spec.loader.exec_module(cmd)
arm, e = cmd.arm, html.escape
NAMES = {'Smocza zbroja 2': 'Czerwona smocza zbroja łuskowa'}   # as in Zbrojownia
UNITS = ['szt. złota', 'PD', 'morale']


def reward(parts, scripts, item):
    """Adds up several events. Gold the player pays is left out: the text says so."""
    sums, things = collections.Counter(), collections.Counter()
    for part in parts:
        if isinstance(part, str):
            m = re.fullmatch(r'([+-]?\d+) (szt\. złota|PD|morale)', part)
            if m: sums[m[2]] += int(m[1])
            else: things[part] += 1
            continue
        source = scripts(part)
        for a, b, n in re.findall(r'(?i)addskilltochar\(\s*\w+\s*,\s*(1[234])()\s*,\s*(-?\d+)\s*\)', source): sums[{'12': 'morale', '13': 'PD', '14': 'szt. złota'}[a]] += int(n)
        got = [(int(k), int(i)) for k, i in re.findall(r'(?i)getitem\(\s*(\d+)\s*,\s*(\d+)', source)] + [divmod(int(n), 256) for n in re.findall(r'(?i)drawitem\(\s*(\d+)', source)]
        for key in got: things[NAMES.get(item[key], item[key])] += 1
    gold = [f'{sums["szt. złota"]} szt. złota'] if sums['szt. złota'] > 0 else []
    return ', '.join(gold + [n + (f' ×{c}' if c > 1 else '') for n, c in things.items()] + ([f'{sums["PD"]} PD'] if sums['PD'] else []) + ([f'{sums["morale"]:+d} morale'] if sums['morale'] else []))


def main():
    page = arm.ROOT / 'blog.html'; s = page.read_text(encoding='utf-8')
    titles, item = arm.map_titles(s), cmd.items()
    now, old, fan = (cmd.files(folder / 'Ref') for folder in (cmd.GAME, cmd.ORIGINAL, cmd.FAN))

    def scripts(n):
        file = f'event{n:04d}.scr'
        assert file in old or file not in fan, f'event {n} is known only from the fan patch'
        return cmd.text(old.get(file, now.get(file))).split('[ACT]', 1)[-1]

    def cell(text):
        return '<br>'.join(re.sub(r'\{(\d+)\}', lambda m: f'<a href="#{arm.BLOG[int(m[1])]}">{e(titles[arm.BLOG[int(m[1])]])}</a>', e(t)) for t in text.split('|'))

    def files(title, rewards):
        runs = [[int(n) for n in run.split('-')] for run in FILES.get(title, '').split()]
        numbers = {n for run in runs for n in range(run[0], run[-1] + 1)}
        used.update(numbers); titles_seen.add(title)
        for n in numbers: assert f'event{n:04d}.scr' in now, f'{title}: no script for event {n}'
        for n in (p for _, parts in rewards for p in parts if isinstance(p, int)): assert n in numbers, f'{title}: reward event {n} is not in FILES'
        return '<br>'.join('Event' + '-'.join(f'{n:04d}' for n in run) + '.scr' for run in runs) or '-'

    used, titles_seen = set(), set()

    def table(label, groups):
        out = f'<div class="arm-frame" tabindex="0" role="region" aria-label="{label}"><table class="arm quests"><thead><tr><th scope="col">Zadanie</th><th scope="col">Zleceniodawca</th><th scope="col">Co zrobić</th><th scope="col">Nagroda</th><th scope="col">Pliki</th></tr></thead>\n'
        for group, quests in groups:
            out += f'<tbody><tr><th class="group" colspan="5" scope="rowgroup">{group}</th></tr>\n'
            for title, who, what, rewards in quests:
                got = [(f'{e(l)}: ' if l else '') + e(reward(parts, scripts, item)) for l, parts in rewards]
                prize = '<br>'.join(got) if len(got) < 2 else '<ul>' + ''.join(f'<li>{g}</li>' for g in got) + '</ul>'
                if '-v' in sys.argv: print(title, '|', ' / '.join(html.unescape(g) for g in got) or '-')
                out += f'<tr><th scope="row">{e(title)}</th><td>{cell(who)}</td><td>{cell(what)}</td><td>{prize or "-"}</td><td class="files">{files(title, rewards)}</td></tr>\n'
            out += '</tbody>\n'
        return out + '</table></div>\n'

    out = f'''<section class="post armoury" id="zadania"><h2>Zadania</h2>
<p class="post-meta">{arm.DATE}</p>
<p>PD to punkty doświadczenia. Gdy zadanie można zakończyć na kilka sposobów, każda nagroda jest podana osobno. Pliki to skrypty zdarzeń z folderu <code>Ref</code> gry.</p>
<ul class="arm-toc"><li><a href="#zadania-glowne">Zadania główne</a></li><li><a href="#zadania-poboczne">Zadania poboczne</a></li><li><a href="#zadania-inne">Nieustalone i niedostępne</a></li></ul>
<h3 id="zadania-glowne">Zadania główne</h3>
{table('Zadania główne', MAIN)}<h3 id="zadania-poboczne">Zadania poboczne</h3>
{table('Zadania poboczne', SIDE)}<h3 id="zadania-inne">Nieustalone i niedostępne</h3>
{table('Nieustalone i niedostępne', OPEN)}<p>Źródło: <a href="viewer.html?site=prv">Dispel RPG PRV</a>, pliki gry (Event*.scr, Quest.scr, Dlg*.dlg, Pgp*.pgp, weaponItem.db, HealItem.db, EditItem.db, MiscItem.db, EventItem.db)</p>
</section>'''
    a, z = '<!-- quests:start -->', '<!-- quests:end -->'
    page.write_text(s[:s.index(a) + len(a)] + '\n' + out + '\n' + s[s.index(z):], encoding='utf-8')
    assert titles_seen >= set(FILES), set(FILES) - titles_seen
    if '-v' in sys.argv: print('scripts in no quest:', [n for n in range(70, 822) if f'event{n:04d}.scr' in now and n not in used])
    count = lambda groups: sum(len(q) for _, q in groups)
    print(count(MAIN), 'main and', count(SIDE), 'side quests,', count(OPEN), 'open or unavailable')


if __name__ == '__main__': main()
