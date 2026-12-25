#!/usr/bin/env python3
"""Build the Czary section of blog.html: every spell with its icon, real stats and where to find it.

Names follow the archived fan site (archives/prv/magia1-4.html). Stats come from MagicInGame/Magic.db (2000, untouched by the
fan patch), read the way the game uses them: power + 3 per school skill + 40% of magic power, mana - 2 per skill (at least 5),
hit chance + 5 per skill. Chests and shops use the same code and the same "original game only" rule as build-armoury.py.
Icons: scripts/import-item-icons.py. Writes between spells:start / spells:end.
Run: python3 scripts/build-spells.py /path/to/Dispel [-v]
"""
import html, importlib.util, struct, sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('armoury', Path(__file__).with_name('build-armoury.py'))
arm = importlib.util.module_from_spec(spec); spec.loader.exec_module(arm)

FIRST = 15   # MiscItem.db index of the first scroll; the others follow in the order below
# name, Magic.db record, effect; {p} = power, {h} = points healed
SCHOOLS = [
    ('prosta', 'Magia prosta', [
        ('Ognisty piorun', 1, 'Obrażenia {p}'), ('Magiczna strzała', 2, 'Obrażenia {p}'), ('Wyleczenie', 3, 'Leczy {h} PZ'), ('Wyleczenie innych', 6, 'Leczy {h} PZ'),
        ('Lekarstwo', 4, 'Usuwa zatrucie'), ('Ognista kula', 8, 'Obrażenia {p}'), ('Paląca strzała', 5, 'Obrażenia {p}'), ('Rozwiej polimorfy', 11, 'Usuwa polimorfię'),
        ('Błyskawica', 7, 'Obrażenia {p}'), ('Łańcuch błyskawic', 9, 'Obrażenia {p}'), ('Ściana ognia', 13, 'Obrażenia {p}'), ('Niewidzialność', 10, 'Niewidzialność'),
        ('Pole elektryczne', 12, 'Obrażenia {p}')]),
    ('swieta', 'Magia święta', [
        ('Błogosławieństwo', 14, 'Zwiększa atak, obronę i moc magiczną'), ('Kula światła', 17, 'Obrażenia {p}'), ('Święte przejęcie', 15, 'Paraliżuje'), ('Święta zbroja', 16, 'Zwiększa obronę'),
        ('Ryk z zaświatów', 18, 'Odbiera {p} PM'), ('Boskie przejęcie', 19, 'Paraliżuje'), ('Zmiana ożywieńców', 20, 'Obrażenia {p}'), ('Kula nieskończoności', 22, 'Obrażenia {p}'),
        ('Wirująca kula', 21, 'Obrażenia {p}'), ('Wyrok', 23, 'Obrażenia {p}')]),
    ('czarna', 'Czarna magia', [
        ('Klątwa', 24, 'Osłabia atak, obronę i moc magiczną'), ('Ciemna kula', 26, 'Obrażenia {p}'), ('Żądza krwi', 25, 'Zwiększa atak'), ('Jad', 27, 'Zatruwa'),
        ('Odkupienie ducha', 29, 'Obrażenia {p}'), ('Wielka ciemna kula', 32, 'Obrażenia {p}'), ('Wzbudzenie bólu', 30, 'Przywołuje potwory'), ('Polimorf', 31, 'Zamienia w zmutowaną kurę'),
        ('Pięć kul', 28, 'Obrażenia {p}'), ('Piekielny wrzask', 33, 'Obrażenia {p}')]),
    ('duchow', 'Magia duchów', [
        ('Szpon Salamandra', 34, 'Obrażenia {p}'), ('Wściekłość Efreeta', 35, 'Obrażenia {p}'), ('Łza Melowa', 36, 'Obrażenia {p}'), ('Obietnica Undina', 37, 'Sama ostrzeliwuje pobliskich wrogów, obrażenia 10'),
        ('Smutek Dryada', 38, 'Przywołuje potwora'), ('Stąpnięcie Gnoma', 39, 'Obrażenia {p}'), ('Taniec Elfa', 40, 'Obezwładnia, 8 obrażeń przy każdym obrocie'), ('Życzenie Dżina', 41, 'Zamienia rzucającego w demona')]),
]
# English version of the site: the game's own names (Dispel.exe of Patch565, 2001), Magic.db order, spelling corrected
ENGLISH = [None, 'Fire Bolt', 'Magic Arrow', 'Healing', 'Cure', 'Flame Arrow', 'Heal Other', 'Lightning', 'Fire Ball', 'Chain Lightning', 'Invisibility',
           'Dispel Polymorph', 'Electric Field', 'Fire Wall', 'Bless', 'Holy Grab', 'Divine Armor', 'Light Orb', 'Lore Backdraft', 'Divine Grab', 'Turn Undead',
           'Circle Orb', 'Continuous Orb', 'Judgment', 'Curse', 'Bloodlust', 'Dark Orb', 'Venom', 'Spread Dark Orb', 'Ghost Redemption', 'Pain Resurrection',
           'Polymorph', 'Great Dark Orb', 'Hell Scream', 'Salamander', 'Efreet', 'Melow', 'Undine', 'Dryad', 'Gnome', 'Sylph', 'Djinni']
STARTER = {15}   # every new character knows it
# Checked against the event scripts and the 2001 walkthrough (archives/prv/solucja.html).
FIRE = 'Shereg, na wsch. od Lawy: Ożywiony ogień, za pochodzenie duchów'
WATER = 'Wodna Wyspa: Mantis, za Maskę Maim'
EARTH = 'Yam, na płd.-zach. od Tamu: Schody Ziemi, za Medal Ziemi'
WIND = 'Yam, na płn. od Nahashi: Filar Ducha Wiatru, za Wskaźnik Duchów Wiatru'
QUESTS = {16: 'Aesh, na wsch. od Jaken: Roken, za Księgę Mistrza', 48: FIRE, 49: FIRE, 50: WATER, 51: WATER, 52: EARTH, 53: EARTH, 54: WIND, 55: WIND}
UNHITTABLE = {30, 38}   # summons: no target, so no hit roll


def main():
    page = arm.ROOT / 'blog.html'; s = page.read_text(encoding='utf-8')
    titles, src = arm.map_titles(s), arm.sources(3, 4)
    magic = arm.read('MagicInGame/Magic.db')
    e, item, body, used = html.escape, FIRST, '', []
    for key, title, spells in SCHOOLS:
        body += f'<h3 id="czary-{key}">{title}</h3>\n<div class="arm-frame" tabindex="0" role="region" aria-label="{title}"><table class="arm spells"><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in ('Wygląd', 'Nazwa', 'PM', 'Działanie', 'Trafienie', 'Gdzie znaleźć')) + '</tr></thead><tbody>\n'
        for name, record, effect in spells:
            r = struct.unpack_from('<22i', magic, 88 * record)
            power, hit, mana, limit = r[2], r[3], r[4], r[8]
            heal = 10 * (power // 7)
            what = effect.format(p=power, h=f'{heal}-{heal + power - 1}')
            chance = '-' if record in UNHITTABLE else f'{hit}%' + (f'<br>MM do {limit}' if limit != 999 else '')
            place = arm.where(item, src, titles, STARTER, QUESTS, 'Sklepy z magią')
            if '-v' in sys.argv: print(item, name, mana, what, chance, html.unescape(arm.re.sub('<[^>]+>', ' ', place)), sep=' | ')
            body += f'<tr><td class="pic">{arm.picture(f"s{item}")}</td><th scope="row"><span class="name-pl">{e(name)}</span><span class="name-en" lang="en">{e(ENGLISH[record])}</span></th><td class="n">{mana}</td><td>{e(what)}</td><td class="n">{chance}</td><td class="where">{place}</td></tr>\n'
            used.append(record); item += 1
        body += '</tbody></table></div>\n'
    assert sorted(used) == list(range(1, 42)), 'every spell exactly once'
    toc = '<ul class="arm-toc">' + ''.join(f'<li><a href="#czary-{k}">{t}</a></li>' for k, t, _ in SCHOOLS) + '</ul>'
    out = f'''<section class="post armoury" id="czary"><h2>Czary</h2>
<p class="post-meta">{arm.DATE}</p>
<p>Współczynniki czarów odnoszą się tylko do poziomu podstawowego. Każdy poziom umiejętności magicznej obniża koszt o 2 PM (najmniej do 5), dodaje 3 do obrażeń lub leczenia i 5% do trafienia. Do obrażeń i leczenia dochodzi też 40% mocy magicznej (MM). Cel traci od 70% do 100% podanych obrażeń. „MM do 300” oznacza, że czar nie działa na cele z większą mocą magiczną.</p>
<p class="en-only" lang="en">The English spell names come from the game itself: the name table in Dispel.exe of the 2001 patch (Patch565). We added spaces and corrected the spelling, e.g. DIJINI to Djinni. For other English names found in the game files, see the <a href="https://github.com/fureksu/dispel-museum/blob/master/docs/research/english-names.md">full list with sources</a>.</p>
{toc}
{body}<p>Źródło: pliki gry (Magic.db, STORE.DB, Monster.ini, npcmap1-3.ref, extmap1-3.ref, extdun01-25.ref, monmap1-3.ref, mondun01-25.ref, Event*.scr, Dispel.exe; obrazki: subwindow/mg*.spr)</p>
</section>'''
    a, z = '<!-- spells:start -->', '<!-- spells:end -->'
    page.write_text(s[:s.index(a) + len(a)] + '\n' + out + '\n' + s[s.index(z):], encoding='utf-8')
    print(len(used), 'spells')


if __name__ == '__main__': main()
