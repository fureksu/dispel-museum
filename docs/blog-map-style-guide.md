# Blog and dungeon map style guide

Status: in use. All 25 dungeon maps are on `blog.html`.

Covers the new museum page **Blog** (`blog.html`) and the third version of the Dispel dungeon maps published there. The earlier versions (Kuczy's GIFs and the newer PNGs in `archives/prv/mapy/`) are source material and are never edited.

## 1. Principles

1. The picture holds geometry, symbols and codes. All words are HTML.
2. One symbol or code means one thing on every map.
3. Draw only what a source shows. Mark doubt, never guess.
4. Colour carries no information. Every map must work in black and white.
5. Each map must be readable on a phone and in both light and dark mode.

## 2. Blog page

- Same shell as `news.html`: desktop icons, one window, taskbar in Win-98 and Win-XP. In Archiwalny there is no window: top bar, contents list on the left, `blog.css` adjusted at the end of `archive.css`.
- Name: "Blog". It is separate from News: News = short site updates, Blog = longer illustrated posts.
- Body text: Tahoma, Verdana, Arial, sans-serif, 15px, line height 1.6, at most 70 characters per line. No Notepad monospace.
- Post order: title, date (`YYYY-MM-DD`), map, legend, source. No notes section on the page.
- The page opens with the ASCII logo (`.blog-logo`, drawn from the game's `Title.spr` by `scripts/build-logo.py`), a separator, then a centred list of section links (`.blog-sections`) with a separator line below. The list stays at the top while the Blog scrolls. It starts with a home icon that leads to the museum main page. A new section adds one link there; the maps section is `#mapy`, the armoury `#zbrojownia`, spells `#czary`, monsters `#bestiariusz`, quests `#zadania`, trade and skills `#handel`, console commands `#komendy`. The search box next to the links covers all sections (`blog-search.js`): map titles and legends, table rows and command lists. It ignores case and Polish letters, finds monsters, items and spells by both names (once English has been chosen), and lists name matches first.
- The moon / sun glyph at the right end of the menu switches the Blog to dark mode (`html.blog-dark`, remembered). The maps switch with it and can still be changed by their own button. Item pictures keep the grey #c0c0c0 background. New colours need a value in the dark block at the end of `blog.css`.
- Zbrojownia is built by `scripts/build-armoury.py <game folder>`: names from `archives/prv/`, stats and "Gdzie znaleźć" from the game files. Pictures are the game's own inventory icons at their real size, transparent PNGs in `assets/items/` from `scripts/import-item-icons.py`; the grey behind them is `.arm .pic` in `blog.css`. The name of the picture file (from `Dispel.exe`) stands in light grey at the bottom of the name's cell (`code.sprite`), also in Akcesoria, Ulepszenia and Czary; hovering shows its folder and, for equipment, the interface and ground pictures. Quest items are a separate hand-written table in `scripts/quest_items.py`. "Gdzie znaleźć" is always the last column and lists everything: starting gear, quest rewards, monsters, chests (locked ones marked) and shops by town. Items the game never gives stay in the table as "Niedostępne w grze". Original game only: a source known just from files changed by the 2022-23 fan patch, without a 2001 copy or the 2001 walkthrough to confirm it, is left out (`UNCONFIRMED_*` in the script). Run it after `build-maps.py` if a map title changes.
- **Polish names:** items, quests and people have the names of the Polish CD version (PL 1.41), not those of the 2022-23 fan patch, even where they are odd (Piopioły, Wędrowny minstrel Ryutt). Names the file cuts off are completed. Where the CD itself has two spellings, use the one in its dialogs (Paul, Rewa). Run the armoury, spells, bestiary and English names builds with the CD version as the game folder.
- **English and Korean versions:** the page is written in Polish; `blog-languages.js` adds the English and Korean texts from `blog-names.js`. A label, table cell or sentence made only of known words is translated whole; otherwise only the names in it change.
  - Names of items, monsters, people and journal titles are read from the game files. Everything written by hand (places, dungeons, labels, whole sentences) is in `scripts/blog_languages.py`, one `Polish | English | Korean` per line. After changing a Polish sentence, change its line there too, or it falls back to Polish.
  - Run `python3 scripts/build-english-names.py <PL 1.41> <Patch565> <Korean 1.42>`; do not edit `blog-names.js`.
  - Towns keep the Polish game's spelling in English; dungeons use the English labels of the Korean journal map, or a translation of `AllMap.ini` where the map has none. Attributes use the short names of the Korean game (HP, DEF, STR).
  - A note for the English version only gets the class `en-only`.
- Czary is built by `scripts/build-spells.py <game folder>`, with the same pictures, location wording and "original game only" rule as Zbrojownia. Values are the base ones from `MagicInGame/Magic.db`; the archived fan site lists mana already lowered by a skill level. The original English spell names are in `ENGLISH` in the script.
- Bestiariusz is built by `scripts/build-bestiary.py <game folder>`: every monster of `Monster.ini`, with the ranges the game really rolls from `Monster.db`. It is one list without subheadings; "Rodzaj" (right of the name) gives the class, with "boss" added for bosses. "Nagroda" gives experience (PD), gold (dropped by every second monster on average) and, for bosses only, the items they leave. "Gdzie znaleźć" is filled only for bosses, Mroczny ksiądz and Mroczny rycerz, and for monsters never placed in the game ("Niedostępne w grze"). Pictures are stills at real size with standing, walking and dying frames, in `assets/monsters/` from `scripts/import-monster-animations.py`; `blog-bestiary.js` turns them when dragged sideways or with the arrow keys (5 views from the game, 3 mirrored) and loads the other views only then; the picture column starts at 112 px, with wide monsters scaled down, and its right edge can be dragged up to 191 px, where all are at real size; pointing at a row (or tapping it) makes the monster walk; clicking the picture plays its death once and leaves the body, the next click brings the monster back (Pies has none in the game files). The "Animacje" switch above the table turns all movement on or off and is remembered; without a choice it follows the visitor's reduced-motion setting.
- Zadania is built by `scripts/build-quests.py <game folder> <2001 patch files> <fan patch _Data> <CD version>` from `scripts/quests.py`: its event scripts (Pliki, `FILES` in `quests.py`), who gives the quest, what to do, and a reward for every ending. The build stops when a listed script does not exist or a reward comes from a script that is not listed. Rewards are read from the event scripts; the build stops on a script known only from the fan patch, and such a reward is written from the 2001 walkthrough or as "Nie ustalono". Quests with such a gap and quests that no dialog starts ("Niedostępne w grze") are in a separate table at the bottom. Run it after `build-maps.py`.
- Handel i umiejętności is built by `scripts/build-trade.py <game folder> <2001 patch files> <fan patch _Data> <CD version>`: skills, teachers, haggling, merchants, shops and inns. Prices are the game's own without haggling: shop price = base price + the shop's markup from `STORE.DB`; teachers and merchants come from events 1251-1593 and the dialogs that start them. The best price in a row is bold. The archived fan site has the same tables with several misprints; the files win. Run it after `build-maps.py`.
- Komendy is built by `scripts/build-commands.py <game folder> <2001 patch files> <fan patch _Data> <CD version>`. The command tables in it were read from Dispel.exe PL 1.41; only commands of the original game belong there (`drawitem` is a script function, not a console command). Items come from the game databases as ready `GETITEM` commands. Events come from `Event.ini`: comments give the description, scripts the effect; events with no script are left out, and those whose script is known only from the fan patch show no effect. Wrong comments are corrected in `WORDS`, `STALE` and `SWAPPED`. Long lists are folded.
- Newest post first. Every post has its own address, e.g. `blog.html#harass-1`.
- Posts, map titles and legends are in Polish only for now. EN and KO come later; until then the Polish text shows in every museum language.
- Use a spaced hyphen ( - ), not a long dash.

## 3. Map file and size

- Maps are listed in `scripts/build-maps.py` in source-image pixels. The script traces the walls from the source, reports open rooms and colliding markers, and writes `blog-maps-data.js` and the posts.
- One size for all: canvas 640 units wide, 1 unit = 1 screen pixel at full size. Between Kuczy (273-433 px) and the newer maps (1194-2720 px). Height follows the map.
- Each source is scaled to fit 640 units in width and height. Lines, codes and symbols keep the same size on every map.
- A map may be stretched in height when its rooms are too small for the markers; record it in `notes`.
- Grid 4 units, side margin at least 24 units.
- No title, legend, credit or word inside the drawing.
- Keep the source's orientation and relative positions, including diagonals.
- Never scale below 75% (480px). On narrow screens the map scrolls inside its frame, not the page.

### Lines and rooms

| Element | Drawing |
|---|---|
| Corridor | single line, 2 units, square corners |
| Room | rectangle, 2-unit outline, light fill, about 32 units or more per side |
| Crossing | lines join; if they pass without joining, break one with an 8-unit gap |
| Dead end | 12-unit bar across the end of the corridor |
| Open end, source unclear | plain line end, as in the source |

### Text in the map

- Only monster codes and marker numbers.
- Tahoma, Verdana, Arial, sans-serif, bold. Codes 16 units, numbers and boss codes 13 units.
- Codes sit inside the room or beside a corridor, and never touch a line.
- In a crowded room codes may be 13 units, or stand just outside the room.

## 4. Colours

Colour is decoration only: one accent for all symbols, never a meaning. Three buttons above each map, applied to all maps and remembered:

- **Czarno-biała**: pure black and white, no room fill
- **Ciemne tło**: dark background
- **Potwory**: monsters and bosses with their legend groups, shown by default

| Role | Light | Dark | B/W | B/W dark |
|---|---|---|---|---|
| Background | `#ffffff` | `#14161a` | `#ffffff` | `#000000` |
| Room fill | `#f3f1ea` | `#23262c` | `#ffffff` | `#000000` |
| Lines, codes | `#111111` | `#eceae4` | `#000000` | `#ffffff` |
| Symbols | `#1457b8` | `#82b4ff` | `#000000` | `#ffffff` |

Default: light with accent. Do not use the `invert()` filter.

## 5. Symbols

Each symbol differs by shape alone.

| Meaning | Shape |
|---|---|
| Entrance, exit or both | solid triangle. It points into the dungeon for an entrance and out of it for an exit, following the source arrow. Kuczy's combined entrance / exit points up |
| Stairs down / up | square with a down / up chevron |
| Teleport / portal | ring with a dot, or with a number if the source has one |
| Portal with levers | small ring with four lines showing the lever positions, traced from the source |
| Item or place | solid diamond with a number, named in the legend |
| Altar | square with a cross |
| Pillar | solid square; a wall of pillars is a row of small squares |
| Gate, door or obstacle | two short bars across the corridor |
| Dead end | bar across the end of the corridor |
| Boss | code in a double frame |

- Anything found on one map only (keys, corpses, levers, quest items) is a numbered diamond, so the symbol set stays fixed.
- A map may give a symbol a more exact name in its legend, e.g. pillar = "Filar z Kości". The shape and general meaning stay the same.
- Named gates use the gate symbol with the name, and the key if there is one, in the legend.
- Mark quest items, but not ordinary chests (16-38 per level).
- State a teleport's destination only when it is confirmed by the source or the game scripts. Write it as one short line in the legend's "Przejścia" group: "1 ↔ 2" both ways, "1 → 2" one way.

## 6. Monster codes

Two capital letters taken from the Polish name. One monster = one code on all maps; a code is never reused.

The English and Korean versions have their own codes, from the English names (`ENGLISH` in `blog-maps.js`), unique among themselves: BT Bat, BW Bite Worm, BD Blink Dog, CH Chicken, CG Claw Goblin, DE Deer, LI Lich, SK Skeleton, SG Stone Golem, WF Wolf; bosses BK Bandit King, DM Demon, GK Goblin King, LK Lich King, RD Red Dragon. The other codes are the same in both. So DE is Demon in Polish and Deer in English.

| Code | PL | Code | PL |
|---|---|---|---|
| BA | Barlog (boss) | KU | Zmutowana kura |
| BE | Beholder | MI | Minotaur (boss) |
| BR | Broo | NI | Nietoperz |
| CS | Czerwony smok (boss) | OR | Ork |
| DE | Demon (boss) | RO | Kąsający robak |
| DR | Drake | SZ | Szkielet |
| GA | Gargulec | WI | Wilk |
| GO | Kamienny golem | YE | Yeti |
| HB | Herszt bandy (boss) | ZO | Zombie |
| HI | Hiena | KG | Król goblinów (boss) |
| KO | Kościej | GB | Goblin |
| PG | Pełzający goblin | BN | Bandyta |
| JE | Jeleń | KK | Król Kościejów (boss) |

- Polish names follow the fan site's bestiary. Exceptions: "Szkielet" and "Bandyta" cover both warrior and archer.
- Map titles follow the site list, except that Loch Goblinów and Loch Nhomów are swapped back to match the game (dun01 and dun05).
- When translation starts, EN and KO names must come from a game version or an official page, or be labelled as our translation.
- A code means "seen here", not a count.
- Monsters missing from the source image come from the game's `MonsterInGame/mondunNN.ref`; items, gates and altars from `ExtraInGame/extdunNN.ref`. Set `game='dunNN'` on the map; the credit becomes "Źródło: Kuczy, pliki gry (mondunNN.ref, extdunNN.ref)".
- Place things read from the game files with `U()`, in finished-map units.

## 7. Legend

- Each map has its own legend, listing only what is on that map.
- The legend sits beside the map, level with its top edge; it goes under the map only when the text area is under 600px wide.
- Symbols, codes and names come from one shared list in `blog-maps.js`, so they mean the same on every map.
- Group order: Znaki, Przedmioty i miejsca, Przejścia, Bossowie, Potwory. Empty groups are left out.
- Numbered diamonds are named in the legend; numbering starts at 1 on each map.
- HTML beside the map, or below it when there is no room.
- Pointing at or focusing a row marks its places on the map with a dashed frame, and the reverse. Clicking keeps it marked.

## 8. Names

- Map titles are the ones already used in the list on `archives/prv/mapy.html`, e.g. "1 poziom Lochu Pieczęci (Harass)". The region is shown on a separate line under the title.
- Region names: Aesh, Shereg, Yam.
- If sources disagree, keep the site list's name and record the others in `notes`.
- Loch Draków (Opuszczona Kopalnia) is in Shereg. Kuczy's image title says Aesh; this is recorded in `notes`.
- "Loch Pieczęci" (Kuczy) and the Harass maps are different levels. Never merge or pair them.

## 9. Credit and accuracy

- Credit is one short line under the map: "Źródło: Kuczy" for his GIFs, with the name linked to the maps page of the archived Dispel RPG PRV site, "Źródło: Fureksu" for the newer PNGs, plus ", pliki gry (mondunNN.ref, extdunNN.ref)" when game data was used. Every "pliki gry" credit names its files; the lists are written in the `scripts/build-*.py` files, so update them when a script reads something new.
- Zbrojownia, Czary, Bestiariusz, Handel i umiejętności and Komendy credit only "pliki gry": their data comes from the game. Zadania also credits Dispel RPG PRV, because some rewards rest on its 2001 walkthrough.
- Each map offers its source image for comparison.
- Maps are redrawn from the source and not checked in game. Once one is checked, add "sprawdzona w grze" to the credit line.
- Corrections to a source are recorded in the map's `notes` in `scripts/build-maps.py`. These are for editors and are not published.

## 10. Accessibility

- SVG has `role="img"` and a short Polish label.
- The legend and highlighting work by keyboard; targets are at least 32px high.
- Highlighting uses a dashed frame, not colour. No animation.

## 11. Checklist before publishing

- [ ] Compared with the source: every room, corridor and marker
- [ ] No words inside the SVG
- [ ] Every code and symbol is in this guide and in the legend
- [ ] Polish text proofread
- [ ] Checked in light, dark, black and white, all three themes and at 360px width
- [ ] Credit filled in; corrections recorded in `notes`

## Decided

- All 25 dungeon maps get a third version. The three region maps stay as they are.

## To check in the game files

Until checked, use the site list's spelling in map titles and do not mark the name as unconfirmed on the page.

1. "Barlog" (bestiary) or "Balrok" (map titles). Code BA fits both.
2. "Halrom" or "Harlom" (the site list uses both: "Loch Halroma (Sanktuarium Harloma)").
