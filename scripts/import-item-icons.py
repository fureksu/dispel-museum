#!/usr/bin/env python3
"""Inventory pictures of the game's items for the Zbrojownia section and spell icons for Czary, as transparent PNGs in assets/items/.

Usage: python3 scripts/import-item-icons.py /path/to/Dispel [/path/to/dispel-extractor]
The extractor (Projects/dispel-extractor) turns .spr into .png. Which picture belongs to which item is read from Dispel.exe
(Polish 1.41): weapons from a table of 45-byte names, quest items from the loader's file names, which run from item 87 down to 0.
Writes w00.png-w86.png (weaponItem.db index), e00.png-e87.png (EventItem.db index), h00.png-h06.png (HealItem.db), u00.png-u14.png (EditItem.db)
and s15.png-s55.png (scroll's MiscItem.db index; the spell book icons run in the same order). Safe to re-run.
All these pictures are RGB565, but the extractor takes a dark one that never sets the top bit for RGB555 and tints it
(grey boots came out green), so such pictures are converted back here.
"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
GAME = Path(sys.argv[1])
TOOL = Path(sys.argv[2]) if len(sys.argv) > 2 else Path.home() / 'Projects/dispel-extractor/target/debug/dispel-extractor'
OUT = ROOT / 'assets/items'
WEAPON_TABLE, WEAPONS, EVENTS = 0x90fa4, 87, 88   # male set: interface, inventory and ground picture per item


def as_565(file):
    """Read a picture decoded as RGB555 again as the RGB565 it is."""
    im = Image.open(file).convert('RGBA'); px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            r, g, b = (round(v * 31 / 255) for v in (r, g, b))
            raw = r << 10 | g << 5 | b
            px[x, y] = (round((raw >> 11) * 255 / 31), round((raw >> 5 & 63) * 255 / 63), round((raw & 31) * 255 / 31), a)
    im.save(file)


def sprites(kind=1):
    """Picture file of every item as the program names it: key of the PNG -> inter\\...spr (build-armoury.py shows it under the item's name).
    kind, for equipment only: 0 interface, 1 inventory, 2 ground."""
    exe = (GAME / 'Dispel.exe').read_bytes()
    names = {}
    for i in range(WEAPONS):
        at = WEAPON_TABLE + 45 * (3 * i + kind)
        names[f'w{i:02d}'] = exe[at:at + 45].split(b'\0')[0].decode('ascii')
    quest = [m[0].decode('ascii') for m in re.finditer(rb'inter\\item_consumption\\ev_[^\0]+', exe, re.I)]
    assert len(quest) == EVENTS and quest[-1].endswith('ev_book.spr'), len(quest)
    names |= {f'e{EVENTS - 1 - n:02d}': q for n, q in enumerate(quest)}
    goods = [m[0].decode('ascii') for m in re.finditer(rb'inter\\item_consumption\\[^\0]+', exe, re.I)][::-1]   # from item 0 up: healing, upgrades
    assert goods[0].lower().endswith('1_herb.spr') and goods[7].lower().endswith('1_moss.spr') and goods[21].lower().endswith('f_bond.spr')
    names |= {f'h{n:02d}': g for n, g in enumerate(goods[:7])} | {f'u{n:02d}': g for n, g in enumerate(goods[7:22])}
    scroll = 15
    for school, count in enumerate((13, 10, 10, 8), 1):
        for n in range(1, count + 1):
            names[f's{scroll}'] = f'subwindow\\mg{school}{n:02d}.spr'; scroll += 1
    return names


def main():
    names = sprites()
    files = {str(f.relative_to(GAME / 'Inter')).lower(): f for d in ('item_clothes', 'item_consumption', 'subwindow') for f in (GAME / 'Inter' / d).iterdir()}
    fixed = []
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for key, name in names.items():
            src = Path(tmp) / f'{key}.spr'
            shutil.copy(files[name.lower().replace('\\', '/').removeprefix('inter/')], src)
            subprocess.run([TOOL, 'sprite', src.name], cwd=tmp, check=True, capture_output=True)
            out = Path(tmp) / f'{key}.spr_0-0.png'
            info = subprocess.run([TOOL, 'sprite', src.name, '--info'], cwd=tmp, check=True, capture_output=True, text=True).stdout
            if '"Rgb555"' in info: as_565(out); fixed.append(key)
            shutil.copy(out, OUT / f'{key}.png')
    print(len(names), 'pictures; colours corrected:', *fixed)


if __name__ == '__main__': main()
