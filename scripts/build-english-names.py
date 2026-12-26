#!/usr/bin/env python3
"""Write docs/research/english-names.md, the English names that Dispel's own files already hold, and blog-names.js, the names and labels the English and Korean Blog show.

File names, program text, Korean names and Polish names are read from the files; the English readings below are ours.
Words for the Blog that are written by hand are in blog_languages.py.
Run: python3 scripts/build-english-names.py /path/to/CD-version /path/to/Patch565 /path/to/Korean-game   (CD version: clean Polish game, PL 1.41; Korean: 1.42)
"""
import importlib.util, json, re, struct, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blog_languages as words

GAME, P565, KOREAN = map(Path, sys.argv[1:4])
OUT = Path(__file__).resolve().parent.parent / 'docs/research/english-names.md'
exe, old = (GAME / 'Dispel.exe').read_bytes(), (P565 / 'Dispel.exe').read_bytes()
multi = (P565 / 'DispelMulti.exe').read_bytes()
dec = lambda b, c='cp1250': b.split(b'\0', 1)[0].decode(c, 'replace').strip()
rows_of = lambda path, c: [l.split(',') for l in path.read_bytes().decode(c, 'replace').splitlines() if l[:1].isdigit()]
lines = lambda text: [x.strip() for x in text.strip().splitlines()]
strings = lambda b: [m[0].decode() for m in re.finditer(rb'[\x20-\x7e]{3,}', b)]


def names(folder, file, size, code='cp1250'):
    b = (folder / f'CharacterInGame/{file}.db').read_bytes()
    return [dec(b[4 + size * i:][:30], code) for i in range(struct.unpack_from('<i', b)[0])]


# t = translated from Korean; everything else is an English word written in Korean letters
WEAPONS = lines('''
Leather Armor t|Ring Mail|Short-sleeved Shirt t|Scale Mail|Chain Mail|Lamellar|Leather Trousers t|Cloth Trousers t|Chain Mail Trousers|Wrist Guard t|Gauntlet
Leather Boots|Cloth Boots|Metal Boots|Sandal|Robe|Battle Robe|Silk Robe|Web Robe|Archangel's Robe|Plate Armor|Ancient Armor t|Holy Armor t|Bone Armor
Leather Cap|Metal Cap|Open Helm|Full Helm|Ancient Helmet t|Holy Helmet t
Black Eagle Badge t|Black Lion Badge t|Black Cross Badge t|Red Eagle Badge t|Red Lion Badge t|Red Cross Badge t|Blue Eagle Badge t|Blue Lion Badge t|Blue Cross Badge t
Dagger t|Long Sword|Broad Sword|Short Sword|Ebony Sword|Falchion|Flamberge
Small Shield|Round Shield|Knight Shield|Bone Shield|Kite Shield|Tower Shield
Axe|Great Axe|Double Axe|Long Battle Axe|Maul|Bulova ?|Scythe
Spear|Dragon Spear|Lancer|War Fork|Trident|Pole Axe|Halberd
Short Bow|Long Bow|Bone Bow|Bow of Shining|Bow of Shadow|Composite Bow|Hunter's Bow
Staff|Arc Staff|Battle Staff|War Staff|Danahi Staff ?|Wooden Puppet|Asmodai
Chakra's Gauntlet|Dragon Armor|Red Dragon Armor|Horus's Bow|Robe of Possibility|Abel Staff|Sabnak Wood ?
''')
WEAPONS = [w for l in WEAPONS for w in l.split('|')]
KINDS = [(0, 'Armour'), (6, 'Trousers'), (9, 'Wrists and gloves'), (11, 'Boots'), (15, 'Robes'), (20, 'Plate armour'), (24, 'Helmets'), (30, 'Badges'), (39, 'Swords'), (46, 'Shields'),
         (52, 'Axes, maces and scythe'), (59, 'Spears and polearms'), (66, 'Bows'), (73, 'Staffs'), (80, 'Special items')]
HEAL = ['Herb', 'Heal Potion', 'Leb Flower', 'Leb Potion', 'Antidote', 'Basilisk (sting)', 'Truth Mirror']
EDIT = ['Blood Moss', 'Leb Seed', 'Lead', "Troll's Skin", "Blink Dog's Hair", 'Hawk Eye', 'Leb Worm Egg', "Ogre's Nail", "Roc's Feather", "Serpent's Head", 'Mandrake Root', "Bat's Fang", 'Fire Worm Larva', 'Firming Potion', 'Solvent (the file says bond)']
MISC = ['Gold', 'Master Key', 'Runestone 1', 'Runestone 2', 'Runestone 3', 'Feather', 'Sextans (sextant)'] + [f'Soul Jam {n} (soul gem)' for n in range(1, 9)]
EVENT = lines('''
Book|Rich Key|Letter|Necklace|Bandit Key|Hammer|Orchid|Papal (court card)|"capmark" (palace mark)|Pendant|Bara (Vara's spirit stone)|Numa (spirit stone)|Haras (spirit stone)|Sky (gem)|Earth (gem)|Dream (staff)
Dead Man (crown)|Armlet|Horseshoes|Fish|Rum|Elder Key|Stone|Medal|Dman (chronicle)|Pack|"eorchid" (fake orchid)|Gem 1|Gem 2|Gem 3|Gem 4|Gem 5|Lantern|Peren Mail|Peren Key|Soldier's Letter
Dog Tooth|Snow|Mask|Minstrel (lute)|Shatra (leaf)|Ashes|Orgel (letter)|Scale|Sahban (diary)|Heart|Light Tarot|Death Tarot|Red Scale|Dyeing (dye)|Magic Dyeing (dye)|"cletter" (tailor's letter)|Wisdom Potion
Prince's Necklace|Mud|Kindling|Ice Pendant|Devil's Cube|Chicken Feather|Knight License|Rope|Basilisk Egg|Will (testament)|"fnote" (fishery note)|"cring" (royal ring)|Bear Sole|Vane|Undead Arm|Snow Crystal
Medical Stuff|Creation Key|Keep Key|Destruction Key|Ice Hammer|Crystal Hammer|"rashes" 1|"rashes" 2|"rashes" 3|"rashes" 4|Eye Gem 1|Eye Gem 2|Eye Gem 3|Blood|Rib|Rusty Sickle|Rusty Sword|Beast Eye|Dead Man Key
''')
EVENT = [x for l in EVENT for x in l.split('|')]
SPELLS = [None, 'Fire Bolt', 'Magic Arrow', 'Healing', 'Cure', 'Flame Arrow', 'Heal Other', 'Lightning', 'Fire Ball', 'Chain Lightning', 'Invisibility', 'Dispel Polymorph', 'Electric Field', 'Fire Wall',
          'Bless', 'Holy Grab', 'Divine Armor', 'Light Orb', 'Lore Backdraft', 'Divine Grab', 'Turn Undead', 'Circle Orb', 'Continuous Orb', 'Judgment', 'Curse', 'Bloodlust', 'Dark Orb', 'Venom', 'Spread Dark Orb',
          'Ghost Redemption', 'Pain Resurrection', 'Polymorph', 'Great Dark Orb', 'Hell Scream', 'Salamander', 'Efreet', 'Melow', 'Undine', 'Dryad', 'Gnome', 'Sylph', 'Djinni']
SCHOOLS = [(1, 'Normal magic'), (14, 'Holy magic'), (24, 'Dark magic'), (34, 'Spiritual magic')]
# scroll pictures in MiscItem.db order (from number 15), as Magic.db numbers
SCROLLS = [1, 2, 3, 6, 4, 8, 5, 11, 7, 9, 13, 10, 12, 14, 17, 15, 16, 18, 19, 20, 22, 21, 23, 24, 26, 25, 27, 29, 32, 30, 31, 28, 33] + list(range(34, 42))
# shown in the Blog: the file names above, completed by us where they say too little
BLOG_EVENT = lines('''
Master's Book|Rich Man's Key|Uncle's Letter|Rich Man's Necklace|Bandit Key|Craftsman's Hammer|Orchid of the Gods|Papal Court Card|Shereg Palace Mark|Jusen's Pendant|Vara's Spirit Stone|Numa's Spirit Stone|Harass's Spirit Stone|Sky Gem|Earth Gem|Dream Staff
Dead Man's Crown|Merchant's Armlet|Best Horseshoes|Pirapi Fish|Slime Rum|Elder's House Key|Ebony Stone|Earth Medal|Dman Chronicle|Mhudin's Pack|Fake Orchid|Light Gem 1|Light Gem 2|Light Gem 3|Light Gem 4|Light Gem 5|Light Lantern|Pelen's Letter|Pelen's Key|Soldier's Letter
Wolf's Tooth|Eternal Snow|Mask of Maim|Minstrel's Lute|Shatra Leaf|Ashes|Orgel's Letter|White Dragon Scale|Savan's Diary|Frozen Heart|Light Tarot|Death Tarot|Red Dragon Scale|Dyes|Magic Dyes|Tailor's Letter|Wisdom Potion
Prince's Necklace|Mud|Kindling|Ice Pendant|Devil's Cube|Chicken Feather|Knight's License|Rope|Basilisk Egg|Beth Yam's Will|Fishery Note|Royal Family Ring|White Bear Paws|Wind Spirit Vane|Undead Arm|Snow Crystal
Medical Supplies|Creation Key|Keep Key|Destruction Key|Ice Hammer|Crystal Hammer|Lich Dungeon Ashes 1|Lich Dungeon Ashes 2|Lich Dungeon Ashes 3|Lich Dungeon Ashes 4|Eye Gem|Eye Gem|Eye Gem|Blood|Rib|Rusty Sickle|Rusty Sword|Beast Eyes|Dead Man's Key
''')
BLOG_EVENT = [x for l in BLOG_EVENT for x in l.split('|')]
BLOG_HEAL = HEAL[:5] + ['Basilisk Sting', 'Truth Mirror']
BLOG_EDIT = EDIT[:14] + ['Solvent']
BLOG_MISC = MISC[:6] + ['Sextant'] + [f'Soul Gem ({n})' for n in ('Unks', 'Shass', 'Badal', 'Jin', 'Palchen', 'Haren', 'Hakk', 'Hara')]
BLOG_ALSO = {'Bandyta': 'Bandit', 'Szkielet': 'Skeleton', 'Klejnoty gałki ocznej': 'Eye Gems', 'klejnot gałki ocznej': 'Eye Gem', 'Kamień Runiczny': 'Runestone', 'Biały smok': 'White Dragon',
             'Karta Światła': 'Light Tarot', 'Karta Śmierci': 'Death Tarot',
             'Czerwona smocza zbroja łuskowa': 'Red Dragon Armor', 'Podeszwa stopy białego niedźwiedzia': 'White Bear Paws', 'Oczy bestii': 'Beast Eyes', 'Klucz posłańca': "Dead Man's Key"}   # map legends, quest items and quests
NPCS = {9: 'Aesh soldier', 10: 'Shereg soldier', 11: 'Yam soldier', 13: 'Papal guard', 14: 'Papal guard captain', 15: 'Yam knights', 16: 'King of Aesh', 17: 'King of Shereg', 18: 'King of Yam', 19: 'Pope Piach', 20: 'Pope Piach',
        21: 'Hen', 22: 'Hen 2', 23: 'Cow', 24: 'Puppy', 25: 'Horse 1', 26: 'Horse 2', 27: 'Horse 3', 28: 'Cow', 31: 'Grandfather', 32: 'Pot-bellied father', 33: 'Village woman, pink skirt', 34: 'Village woman, blue skirt',
        35: 'Village woman, green skirt', 36: 'Village woman, dark red', 37: 'Village woman, maid', 38: 'Woman', 39: 'Middle-aged man', 40: 'Young man 1', 41: 'Young man 2', 42: 'Boy', 43: 'Girl', 44: 'Drunk',
        51: 'Adventurer 1', 52: 'Adventurer 2', 53: 'Adventurer 3', 55: 'Unicorn', 56: 'Bicorn', 57: 'Tricorn', 58: 'Quadcorn', 59: 'Spooky Corn', 60: 'Little Quadcorn', 61: 'Sage, brown', 62: 'Sage, grey', 63: 'Sage, red',
        67: 'Old priest', 68: 'Middle-aged priest', 69: 'Young priest', 71: 'Palace minister', 73: 'Merchant', 74: 'Merchant', 75: 'Merchant', 76: 'Merchant', 77: 'Merchant woman', 78: 'Merchant woman', 79: 'Sitting woman', 80: 'Sitting man',
        81: 'White Dragon, healthy', 82: 'White Dragon, wounded', 83: 'Galgadol', 84: 'Leather Mace', 85: 'Ronin Galuc', 86: 'Abel Yam', 87: 'Yabo Yam', 88: 'Casra Aesh', 89: 'Rewa Chkel', 90: 'Parte', 91: 'Berkus Yam (king)', 92: 'Berkus Yam (commoner)', 93: 'Yass Hen'}
OBJECTS = {1: 'Chest 1', 2: 'Chest 2', 3: 'Chest 3', **{5 + n: f'Signpost {n}' for n in range(1, 9)}, 16: 'Weapon shop sign 1 (low)', 17: 'Item shop sign 1 (low)', 18: 'Inn sign 1 (low)', 19: 'Magic shop sign 1 (low)', 20: 'Tavern sign 1 (low)',
           21: 'Weapon shop sign 2 (high)', 22: 'Item shop sign 2 (high)', 23: 'Inn sign 2 (high)', 24: 'Magic shop sign 2', 25: 'Tavern sign 2 (high)', 36: 'Round door', 41: 'Rope ladder', 42: 'Orchid', 43: 'Altar, release', 44: 'Stone pillar',
           45: 'Sky Gem', 46: 'Earth Gem', 47: "Haras's Heart", 48: 'Soul Net', 49: 'Bandit dungeon door', 50: "Prince's corpse", 51: 'Moonstone altar', **{52 + i: f'Hint pillar, {k} dungeon' for i, k in enumerate(['volcano'] * 2 + ['ice'] * 2 + ['cave'] * 2)},
           **{60 + i: f'Sinking pillar, {k} dungeon' for i, k in enumerate(['volcano'] * 3 + ['cave'] * 3 + ['ice'] * 3)}, 69: 'Lever', 73: 'Teleport tile', 81: 'Door of Creation', 82: 'Door of Keeping', 83: 'Door of Destruction',
           84: 'Statue with a sickle', 85: 'Statue with a sickle', 86: 'Altar awaiting a sword', 87: 'Altar with a sword', 88: 'Door', **{88 + n: f'Eye pillar {n}' for n in range(1, 7)}, 95: 'Teleport pillar', 96: 'Turning-head pillar',
           97: "Adventurer's corpse", 98: 'Ice wall', 99: 'Evil Orb and altar', 100: 'White Dragon door', 101: 'Question pillar', 102: 'Iron door', 103: 'Blood altar', 104: 'Flesh altar', 105: 'Eye wall 1', 106: 'Eye wall 2', 107: 'Eye wall 3',
           **{107 + n: f'Bone altar {n}' for n in range(1, 5)}, 112: 'Door', 113: 'Girl and crystal', 114: 'Blue candle', 115: 'Red candle', 116: 'Door of the "saja" (see Mismatches)', 117: 'Teleport pillar', 118: 'Rope', 119: 'Magic circle',
           130: 'Altar of rebirth', 136: 'Shatra tree', 137: 'Grave', 138: 'Basilisk eggs', 139: 'Chicken cage', 140: 'Earth altar', 141: 'Spirit ember pillar', 142: 'Undying fire', 143: 'Wind spirit pillar'}
STATS = [('HP', 'PZ', 'Hit points'), ('MP', 'PM', 'Magic points'), ('OFF', 'ATK', 'Offence (attack)'), ('DEF', 'OBR', 'Defence'), ('MGP', 'PGM', 'Magic power'), ('ToH', 'TRF', 'To hit'), ('ToD', 'UN', 'To dodge'), ('STR', 'SIŁ', 'Strength'),
         ('AGI', 'ZW', 'Agility'), ('WIS', 'MM', 'Wisdom'), ('CON', 'TF', 'Constitution'), ('DUR', 'WYT', 'Durability'), ('REQ', 'REQ', 'Requirement'), ('Resist', 'Oporność', 'Durability used up by the upgrade'), ('HP DRAIN', '-', "Bat's Fang effect"), ('FLAME', '-', 'Fire Worm Larva effect')]


def table(heads, rows):
    cell = lambda x: str(x).replace('|', '\\|') or '-'
    return '\n'.join(['| ' + ' | '.join(heads) + ' |', '|' + ' --- |' * len(heads)] + ['| ' + ' | '.join(map(cell, r)) + ' |' for r in rows]) + '\n'


def main():
    code = lambda x: f'`{x}`'
    big = lambda s: s[:1].upper() + s[1:]
    # ---- monsters
    pl, kdb = rows_of(GAME / 'Monster.ini', 'cp1250'), (GAME / 'MonsterInGame/Monster.db').read_bytes()
    waves = {int(r[0]): r[1] for r in rows_of(GAME / 'wave.ini', 'cp1250')}
    on_disk = {f.name.lower() for d in ('MonsterInGame', 'NpcInGame', 'ExtraInGame', 'CharacterInGame') for f in (GAME / d).iterdir()}
    beasts = []
    for r in pl:
        i = int(r[0])
        if not i: continue
        assert r[2].strip().lower() in on_disk, r
        sound = re.sub(r'\d+\.snf$', '', waves[int(r[3])], flags=re.I)
        beasts.append((i, r[2].strip()[:-4].replace('-', ' '), code(r[2].strip()), code(sound), dec(kdb[160 * (i - 1):][:24], 'cp949'), big(r[1].strip())))
    # ---- weapons
    wpl, wko = names(GAME, 'weaponItem', 284), names(P565, 'weaponItem', 284, 'cp949')
    assert len(WEAPONS) == len(wpl) == len(wko) == 87, len(WEAPONS)
    gear = ''
    for n, (first, title) in enumerate(KINDS):
        last = KINDS[n + 1][0] if n + 1 < len(KINDS) else 87
        rows = []
        for i in range(first, last):
            w = WEAPONS[i]; basis = 'translated' if w.endswith(' t') else 'uncertain' if w.endswith(' ?') else 'English word'
            pics = [dec(exe[0x90fa4 + 45 * (3 * i + j):][:45]).split('\\')[-1] for j in (1, 2)]
            rows.append((i, re.sub(r' [t?]$', '', w), basis, wko[i], code(pics[0]), code(pics[1]), big(wpl[i])))
        gear += f'### {title}\n\n' + table(['No.', 'English', 'Korean name is', 'Korean (2001)', 'Inventory picture', 'Ground picture', 'Polish 1.41'], rows) + '\n'
    # ---- items, from the order in which the program loads their pictures (last to first)
    pics = [m[0].decode().split('\\')[-1] for m in re.finditer(rb'(?i)inter\\item_consumption\\[^\0]+', exe)][::-1]
    heal, edit, misc, event = (names(GAME, f, s) for f, s in (('HealItem', 252), ('EditItem', 268), ('MiscItem', 256), ('EventItem', 240)))
    assert pics[0] == '1_herb.spr' and pics[-1] == 'ev_dmkey.spr'
    heal_p, edit_p, misc_p, event_p = pics[:7], pics[7:22], pics[22:22 + 56], pics[78:]
    edit_p = edit_p[:len(edit)]
    assert len(pics) == 7 + 15 + 56 + 88 and misc_p[0] == 'gold.spr' and misc_p[15] == '1_firebolt.spr' and event_p[0] == 'ev_book.spr', (len(pics), pics[20:25], misc_p[15])
    assert len(EVENT) == 88 == len(event_p) and len(HEAL) == 7 and len(EDIT) == 15 == len(edit)
    eko = names(P565, 'EditItem', 268, 'cp949')
    # ---- spells
    up = [s for s in strings(old)]; at = up.index('FIREBOLT', up.index('UNDINEFIRE')); magic = up[at - 41:at + 2][::-1]
    assert magic[0] == 'ARROW' and magic[42] == 'UNDINEFIRE' and magic[1] == 'FIREBOLT' and magic[41] == 'DIJINI', magic
    mu = strings(multi); a = mu.index('DIJINI'); b = mu.index('ARROW', a); online = mu[a:b + 1]
    simple = lambda s: re.sub('[^A-Z]', '', s.upper())
    odd = [(m, s) for m, s in zip(magic[1:42], SPELLS[1:]) if simple(s) != m]
    spells = ''
    scroll = {n: (misc_p[15 + k], misc[15 + k]) for k, n in enumerate(SCROLLS)}
    assert sorted(SCROLLS) == list(range(1, 42))
    starts = [s for s, _ in SCHOOLS] + [42]
    for (s, title), end in zip(SCHOOLS, starts[1:]):
        spells += f'### {title}\n\n' + table(['No.', 'English', 'In the program', 'Scroll picture', 'Polish 1.41 (scroll, cut off by the file)'], [(n, SPELLS[n], code(magic[n]), code(scroll[n][0]), big(re.sub(r'^.*?\(|\)$', '', scroll[n][1]))) for n in range(s, end)]) + '\n'
    # ---- people and objects
    npc = {int(r[0]): (r[1].strip(), r[2].strip()) for r in rows_of(GAME / 'Npc.ini', 'cp949') if r[1].strip() != 'null' and len(r) > 2}
    party = rows_of(GAME / 'Ref/PartyRef.ref', 'cp1250'); jobs = {'Mag': 'Magician', 'Łucznik': 'Archer', 'Rycerz': 'Knight', 'Wojownik': 'Warrior'}
    folk = [(int(r[0]) + 1, r[1], jobs[r[2]], code(npc[int(r[0]) + 1][0]), npc[int(r[0]) + 1][1], r[1]) for r in party]
    assert {i for i in npc if i > 8} == set(NPCS), {i for i in npc if i > 8} ^ set(NPCS)
    obj = {int(r[0]): (r[1].strip(), r[3].strip()) for r in rows_of(GAME / 'Extra.ini', 'cp949') if r[1].strip() != 'null'}
    assert set(obj) == set(OBJECTS), set(obj) ^ set(OBJECTS)
    t = up.index('Slaughterer'); titles = up[t:up.index('Knight', t) + 1]
    pick = sorted(({s.strip() for s in up if re.fullmatch(r' ?(STRENGTH|AGILITY|WISDOM|CONSTITUTION|PICKPOCKET|LOCKPICK|HAGGLE|PERCEPTION|DISARMTRAP) ?', s)}))
    assert len(pick) == 9
    sounds = [(k, v[:-4]) for k, v in ((int(r[0]), r[1].strip()) for r in rows_of(P565 / 'wave.ini', 'cp949'))]
    group = lambda lo, hi: ', '.join(code(n) for n in dict.fromkeys(re.sub(r'\d+$', '', v) if k not in (6, 7) else v for k, v in sounds if lo <= k <= hi))

    voices = ', '.join(code(n) for n in dict.fromkeys(re.sub(r'\d[MF]$', '', v) for k, v in sounds if 15 <= k <= 72))

    out = f'''# English names in the Dispel files

English names that the game's own files already contain, used by the English version of the Blog (`blog-names.js`, which also holds the Korean names). Generated by `scripts/build-english-names.py`; do not edit by hand.

## Where the names come from

The game was made in Korean, but its authors named files in English, and the `Dispel.exe` of the 2001 patch shows some text in English.

| Source | What it gives | How far to trust it |
| --- | --- | --- |
| Picture and sound file names | Monsters, items, objects, people | The authors' own words, but often shortened or misspelled |
| `Dispel.exe` from the 2001 patch | Spells, attributes, skills, classes, titles | Exact text; spelling errors are the game's |
| Korean names in the 2001 `weaponItem.db`, `EditItem.db`, `Npc.ini`, `Extra.ini` | Weapons, armour, upgrades, people, objects | Many are English words written in Korean letters; the reading is ours |
| `DispelMulti.exe` | Spells and monsters found only in multiplayer | Exact text |

- **English** columns are a cleaned-up spelling. `Code style` marks the exact text in the files.
- Words in brackets are ours: they explain a file name that says too little.
- "Polish 1.41" is the name in the Polish game, to help find the item.
- Place names in English are on the journal map of the Korean game, see Places.
- Not found in English anywhere: quests and dialogs. The Blog's English journal titles are our translation of the Korean `Quest.scr`.

## Monsters

Names from `Monster.ini` and the picture files. All {len(beasts)} monsters have one.

{table(['No.', 'English', 'Picture file', 'Sound files', 'Korean (Monster.db)', 'Polish 1.41'], beasts)}
Files of monsters that are not in `Monster.ini`; `wave.ini` lists the sounds of all three as added for multiplayer:

{table(['English', 'Picture file'], [(n, code(n.lower() + '.spr')) for n in ('Cyclops', 'Lizardman', 'Specter')])}
## Weapons and equipment

The picture files only give a type and a number (`9i_sword5.spr`), so the names come from the Korean 2001 `weaponItem.db`:

- **English word** - the Korean name, or its main part, is an English word in Korean letters, such as 롱소드 = "long sword".
- **translated** - a Korean word that we translated.
- **uncertain** - looks like a foreign name, but the original spelling is a guess.

{gear}## Healing items

{table(['No.', 'English', 'Picture file', 'Polish 1.41'], [(i, HEAL[i], code(heal_p[i]), big(heal[i])) for i in range(7)])}
## Upgrade items

{table(['No.', 'English', 'Picture file', 'Korean (2001)', 'Polish 1.41'], [(i, EDIT[i], code(edit_p[i]), eko[i], big(edit[i])) for i in range(15)])}
## Other items

Numbers 15 to 55 are the spell scrolls, listed under Spells.

{table(['No.', 'English', 'Picture file', 'Polish 1.41'], [(i, MISC[i], code(misc_p[i]), big(misc[i])) for i in range(15)])}
## Spells

Numbers are those of `Magic.db`. The program writes the names in capitals without spaces; the 2001 `Dispel.exe` shows them to the player. The school names come from its button texts ("Normal Magic Button" and so on).

{spells}Also in the program, but not spells to learn: {code(magic[0])} (0) and {code(magic[42])} (42).

Only in multiplayer (`DispelMulti.exe`): {', '.join(code(s) for s in online if s not in magic)}. They read as {', '.join({'WINDYARMOR': 'Windy Armor', 'INFRAVISION': 'Infravision', 'CONCENTRATION': 'Concentration'}[s] for s in online if s not in magic)}.

## Quest items

Names from the picture files `ev_*.spr`. The files are often shortened, so the Blog completes some of them: that part of the name is ours.

{table(['No.', 'English', 'In the Blog', 'Picture file', 'Polish 1.41'], [(i, EVENT[i], BLOG_EVENT[i], code(event_p[i]), big(event[i])) for i in range(88)])}
## People

### Party members

The spelling is that of the Polish game; the 2001 file has them in Korean only. Classes are the English names in `Dispel.exe`.

{table(['No.', 'Name', 'Class', 'Picture file', 'Korean'], [f[:5] for f in folk])}
### Other characters

"English" is our translation of the Korean note in `Npc.ini`.

{table(['No.', 'English', 'Picture file', 'Korean note'], [(i, NPCS[i], code(npc[i][0]), npc[i][1]) for i in sorted(NPCS)])}
## Objects

"English" is our translation of the Korean note in `Extra.ini`.

{table(['No.', 'English', 'Picture file', 'Korean note'], [(i, OBJECTS[i], code(obj[i][0]), obj[i][1]) for i in sorted(OBJECTS)])}
## Places

From `ExtraInGame/Quest.spr` of the Korean game (all versions, 1.00 to 1.42), the map in the journal. Typing errors are the game's. The Blog keeps the town spelling of the Polish game.

{table(['English label', 'Polish label', 'In the Blog'], words.MAP_LABELS)}
Korean dungeon names are in `AllMap.ini`. It calls `dun01` the goblins' dungeon and `dun05` 놈, the gnome's: the map label "goblins' cave" is translated as "jaskinia Nhom", "gnome's cave" as "jaskinia goblinów", so the two maps disagree here. "Nhom" is 놈, "gnome".

## Attributes, skills, classes and titles

From the 2001 `Dispel.exe`:

- **Attributes and skills:** {', '.join(code(s) for s in pick)}
- **Classes:** `Knight`, `Warrior`, `Archer`, `Magician`
- **Titles, in file order:** {', '.join(code(s) for s in titles)}

Short forms used in the 2001 item descriptions:

{table(['English', 'Polish 1.41', 'Meaning'], [(code(a), code(b) if b != '-' else b, c) for a, b, c in STATS])}
## Sounds

Groups in `wave.ini` that are not monster names, without their numbers and the M/F for male and female voices:

- **Hero:** {group(0, 14)}
- **People:** {voices}
- **Surroundings:** {group(242, 249)}
- **Interface:** {group(250, 266)}
- **Magic:** {group(267, 285)}
- **Pope:** {group(286, 290)}

## Misspellings in the files

Spells: {', '.join(f'{code(m)} = {s}' for m, s in odd)}.

Others: `Necromencer` = Necromancer, `ev_dcuve.spr` = Devil's Cube, `ev_dtallot.spr` and `ev_ltallot.spr` = Tarot, `guntlet.spr` = Gauntlet, `5_framearrow.spr` = Flame Arrow, `VENDER1.SPR` = Vendor, `Restst` (Blood Moss) = Resist. The Balrog's sounds are called `Barlog`, which is also its Polish name.

## Mismatches worth checking

Where the English file name or the Korean name says something else than the Polish game:

| Polish 1.41 | English in the files | Note |
| --- | --- | --- |
| Hiena | Blink Dog | Korean 블링크독 is also "Blink Dog" |
| Minotaur | Minotaur | The Korean name in `Monster.db` is 켄타로스, "Centaurus" |
| Kostka władzy | Lead | Korean 납덩어리 is "lump of lead" |
| Szpony Orka | Nail | Korean 오거의 손톱 is "ogre's nail" |
| Buława | Bulova ? | Korean 블로바; `b_axe6.spr` puts it among the axes |
| Partyzana | Pole Axe | Korean 폴 엑스 |
| Nadziak | Lancer | Korean 랜서 |
| Barwiąca pigułka, magiczna barwiona pigułka | Dyeing, Magic Dyeing | The files speak of dye only, not pills |
| Wędrowny minstrel Ryutt | Minstrel | The item is a lute. The Polish dialogs call it Rhoot |
| Mięso | Rib | The altar it goes to is `FleshAltar.spr` |
| Pochodzenie duchów | Kindling | `Extra.ini` calls the matching pillar 정령의 불씨, "spirit ember" |
| Karta Śmierci Tarota, Karta Światła Tarota | Light Tarot, Death Tarot | The two Polish names are swapped in `EventItem.db`: item 46 (`ev_ltallot.spr`) is the Light card, item 47 (`ev_dtallot.spr`) the Death card. See fix 23 |
| Rozpuszczalnik | Bond | Korean 용매 is "solvent", like the Polish name |
| Szklany Młot | "chammer" | Probably Crystal Hammer |
| Klucz Ochotników | "kkey" | Probably Keep Key: the matching door in `Extra.ini` is 유지의 문, "door of keeping" |
| Korona posłańca, klucz posłańca | Dead Man, "dmkey" | The door in `Extra.ini` is 사자의 문; 사자 can mean messenger, lion or the dead. The file name points to the dead |
'''
    for f in ('ev_dcuve.spr', 'ev_dtallot.spr', 'ev_ltallot.spr', 'ev_rib.spr', 'ev_kindling.spr', 'ev_chammer.spr', 'ev_kkey.spr', 'ev_dmkey.spr', 'ev_deadman.spr'): assert f in event_p, f
    OUT.write_text(out, encoding='utf-8')
    blog_names(beasts, wpl, heal, edit, misc, event)
    print(len(beasts), 'monsters,', len(WEAPONS), 'weapons and equipment,', 7 + 15 + 15, 'items,', 41, 'spells,', 88, 'quest items,', len(folk) + len(NPCS), 'people,', len(OBJECTS), 'objects')



def blog_names(beasts, weapon, heal, edit, misc, event):
    """Polish name -> English and Korean name, for every spelling the Blog uses: the game's and the one in Zbrojownia."""
    spec = importlib.util.spec_from_file_location('spells', Path(__file__).with_name('build-spells.py'))
    magic = importlib.util.module_from_spec(spec); spec.loader.exec_module(magic)
    gear = [re.sub(r' [t?]$', '', w) for w in WEAPONS]
    kgear, kheal, kedit, kmisc, kevent = (names(KOREAN, f, s, 'cp949') for f, s in (('weaponItem', 284), ('HealItem', 252), ('EditItem', 268), ('MiscItem', 256), ('EventItem', 240)))
    for a, b in ((weapon, kgear), (heal, kheal), (edit, kedit), (misc, kmisc), (event, kevent)): assert len(a) == len(b)
    kmisc[2:5] = [f'{n} {i}' for i, n in enumerate(kmisc[2:5], 1)]
    for start, end in ((27, 32), (75, 79)): kevent[start:end] = [f'{n} {i}' for i, n in enumerate(kevent[start:end], 1)]
    scroll = {n: re.sub(r'\s+', ' ', kmisc[15 + k]) for k, n in enumerate(SCROLLS)}
    event = event[:]; event[46], event[47] = event[47], event[46]   # the Polish file has these two swapped (fix 23)
    assert len(BLOG_EVENT) == 88 and len(BLOG_HEAL) == 7 and len(BLOG_EDIT) == len(BLOG_MISC) == 15
    rows = [(b[5], b[1], b[4]) for b in beasts] + [*zip(weapon, gear, kgear), *zip(heal, BLOG_HEAL, kheal), *zip(edit, BLOG_EDIT, kedit), *zip(misc, BLOG_MISC, kmisc), *zip(event, BLOG_EVENT, kevent)]
    korean = {en: ko for _, en, ko in rows} | words.ALSO_KOREAN
    rows += [(pl, en, korean[en]) for pl, en in BLOG_ALSO.items()]
    spells = [(name, SPELLS[n], scroll[n]) for _, _, group in magic.SCHOOLS for name, n, _ in group]
    rows += [r for r in spells if r[0] != 'Święta zbroja']   # also a suit of armour, which is the one named in the text
    rows += [(f'Zwój: {pl}', f'Scroll: {en}', f'스크롤: {ko}') for pl, en, ko in spells]
    for page, _, ids in magic.arm.PAGES: rows += [(re.sub(r'^Laska(\d)$', r'Laska \1', w[0]), gear[i], kgear[i]) for i, (_, w) in zip(ids, magic.arm.rows(page)[1])]
    table = {}
    def add(pl, en, ko):
        assert table.setdefault(pl.lower(), [en, ko]) == [en, ko], f'{pl}: {table[pl.lower()]} or {[en, ko]}'
    for row in rows: add(*row)
    for form, name in words.FORMS.items():
        if form.lower() not in table: add(form, *(table[name.lower()] if name.lower() in table else [re.sub(r' 1$', '', x) for x in table[name.lower() + ' 1']]))

    # people, by their place in the character files, which is the same in both games
    people, back = {}, {}
    for file in sorted((GAME / 'NpcInGame').glob('[Nn]pc*.ref')):
        a, b = file.read_bytes(), (KOREAN / 'NpcInGame' / file.name).read_bytes()
        assert len(a) == len(b), file.name
        n = struct.unpack_from('<i', a)[0]; size = (len(a) - 4) // n
        for at in range(4, 4 + size * n, size):
            pl, ko = dec(a[at + 8:][:260]), dec(b[at + 8:][:260], 'cp949')
            if pl[:1].isupper() and re.search('[가-힣]', ko) and pl.lower() not in table: people[pl] = [pl, ko]; back[ko.split()[0]] = pl
    for forms, en, ko in words.PEOPLE:
        for form in forms.split('/'): people[form] = [en, ko]
    places = {form: [en, ko] for forms, en, ko in words.PLACES for form in forms.split('/')}
    dungeons = {form: [en, ko] for *forms, en, ko in words.DUNGEONS for form in forms if form != '-'}

    # journal: number -> Polish, English and Korean title
    title = lambda folder, code: {int(p[0]): re.sub(r'\s+', ' ', p[2]).strip() for p in (l.split('|') for l in (folder / 'ExtraInGame/Quest.scr').read_bytes().decode(code, 'replace').splitlines()) if p[0].isdigit()}
    tpl, tko, journal = title(GAME, 'cp1250'), title(KOREAN, 'cp949'), {}
    towns = {ko: en for _, en, ko in words.PLACES} | {'페테': 'Fetae'}
    for n, pl in tpl.items():
        if pl == 'null': continue
        en = words.JOURNAL.get(n)
        if not en:
            m = re.fullmatch(r'(?:쉐레그 |에쉬 )?(?:(\S+) )?(?:주점 주인 )?(\S+)의 ?(.+?)', tko[n]); assert m, (n, tko[n])
            town, who, what = m.groups()
            who = back.get(who) or words.TITLE_PEOPLE[who]
            en = f'{who}: {words.GOODS[what]}' + (f' ({towns[town]})' if town else '')
        journal[n] = [pl, en, tko[n]]
    quests = {}
    for pl, en, ko in journal.values(): quests.setdefault(pl, [en, ko])
    quests |= {pl: [en, ko] for pl, en, ko in words.QUESTS}
    fixed = {pl: [en, ko] for pl, en, ko in words.WORDS + words.SENTENCES + words.EVENTS}
    data = {'names': dict(sorted(table.items())), 'people': dict(sorted(people.items())), 'places': places, 'dungeons': dungeons, 'words': fixed, 'spells': {pl.lower(): ko for pl, _, ko in spells}, 'quests': quests, 'journal': journal}
    show = lambda d: '{\n' + ',\n'.join(json.dumps(str(k), ensure_ascii=False) + ': ' + json.dumps(v, ensure_ascii=False) for k, v in d.items()) + '\n}'
    head = '// Generated by scripts/build-english-names.py - do not edit by hand. Polish -> [English, Korean]; journal: number -> [Polish, English, Korean].\n'
    (OUT.parent.parent.parent / 'blog-names.js').write_text(head + 'window.DISPEL_LANGUAGES = {\n' + ',\n'.join(f'{k}: {show(v)}' for k, v in data.items()) + '\n};\n', encoding='utf-8')
    print({k: len(v) for k, v in data.items()})


main()
