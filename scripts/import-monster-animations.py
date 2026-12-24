#!/usr/bin/env python3
"""Save the standing, walking and dying animations of every monster in Monster.ini, seen from 5 sides, to assets/monsters/.

mNN-D.png is a still picture. D: 0 back, 1, 2 side (facing right), 3, 4 front; the other three sides are mirror images, as in the
game. All stills of one monster share one size, with the point it stands on in the middle, so it turns on the spot and can be
mirrored. Real size.
mNN-sD.webp (standing), mNN-wD.webp (walking) and mNN-dD.webp (dying, played once) hold all frames side by side, because browsers freeze animated pictures under
reduced motion; blog-bestiary.js steps through them. The frame time is not in the game data. frames.json has for every side:
[frame width, height, left and top on the still picture, number of frames]; each frame has an empty 1 px rim.
Frames come from MonsterInGame/*.spr, sequences 0-4 (standing), 5-9 (walk) and the last five (death; pies has none), through dispel-extractor, which already lines up the frames of a sequence.
Run: python3 scripts/import-monster-animations.py /path/to/Dispel /path/to/dispel-extractor
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
GAME, TOOL = Path(sys.argv[1]), Path(sys.argv[2]).resolve()
OUT = ROOT / 'assets/monsters'
LOW = {17, 21}   # Nietoperz and Kąsający robak fall from high above their row
SIDES, ROOM = 5, 177   # ROOM: widest picture that fits the column at its widest (WIDE in blog-bestiary.js)


def as_565(im):
    """Read a picture decoded as RGB555 again as the RGB565 it is."""
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            r, g, b = (round(v * 31 / 255) for v in (r, g, b))
            raw = r << 10 | g << 5 | b
            px[x, y] = (round((raw >> 11) * 255 / 31), round((raw >> 5 & 63) * 255 / 63), round((raw & 31) * 255 / 31), a)
    return im


def lower(q, room):
    """Shorten a fall that is taller than the row: every frame keeps its size, only the distance between them shrinks."""
    seen = [i.getbbox() for i in q]
    top, travel = min(b[1] for b in seen), max(b[3] for b in seen) - min(b[1] for b in seen)
    out = []
    for i, b in zip(q, seen):
        way = travel - (b[3] - b[1])                 # how far this frame could move in the full fall
        at = round((b[1] - top) / way * (room - (b[3] - b[1]))) if way else 0
        out.append(Image.new('RGBA', i.size)); out[-1].paste(i.crop(b), (b[0], top + max(0, at)))
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    files = {f.name.lower(): f for f in (GAME / 'MonsterInGame').iterdir()}
    total, places = 0, {}
    for line in (GAME / 'Monster.ini').read_text(encoding='cp1250').splitlines():
        p = line.split(',')
        if not p[0].strip().isdigit() or int(p[0]) == 0: continue
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copy(files[p[2].strip().lower()], Path(tmp) / 'a.spr')
            run = lambda *a: subprocess.run([TOOL, 'sprite', 'a.spr', *a], cwd=tmp, check=True, capture_output=True, text=True).stdout
            info = [q['frames'] for q in json.loads(run('--info'))['sequences']]; run()
            info = info[:2 * SIDES] + (info[-SIDES:] if len(info) > 2 * SIDES else [])
            pics = [[Image.open(Path(tmp) / f'a.spr_{d}-{i}.png').convert('RGBA') for i in range(len(q))] for d, q in enumerate(info)]
        if any(f['pixel_format'] == 'Rgb555' for q in info for f in q): pics = [[as_565(i) for i in q] for q in pics]
        info, walk_info, die_info = (info[n:n + SIDES] for n in (0, SIDES, 2 * SIDES))
        pics, walks, dies = (pics[n:n + SIDES] for n in (0, SIDES, 2 * SIDES))
        # the standing point inside every picture of a side
        at = [(max(f['origin_x'] for f in q), max(f['origin_y'] for f in q)) for q in info]
        half = max(max(x, q[0].width - x) for q, (x, _) in zip(pics, at))
        walk_at = [(max(f['origin_x'] for f in q), max(f['origin_y'] for f in q)) for q in walk_info]
        die_at = [(max(f['origin_x'] for f in q), max(f['origin_y'] for f in q)) for q in die_info]
        if 2 * half > ROOM:   # Czerwony smok: too wide around that point, so each side is centred by itself
            at = [(q[0].width // 2, y) for q, (_, y) in zip(pics, at)]
            walk_at = [(q[0].width // 2, y) for q, (_, y) in zip(walks, walk_at)]
            die_at = [(q[0].width // 2, y) for q, (_, y) in zip(dies, die_at)]
            half = max((q[0].width + 1) // 2 for q in pics)
        # rows used by any frame of any side; Nietoperz flies high above the point it stands on
        boxes = [(i.getbbox(), y) for q, (_, y) in zip(pics, at) for i in q]
        up, down = max(y - b[1] for b, y in boxes), max(b[3] - y for b, y in boxes)
        size, sizes = 0, places.setdefault(int(p[0]), {'stand': [], 'walk': [], 'die': []})
        for d, (q, (x, y)) in enumerate(zip(pics, at)):
            still = Image.new('RGBA', (2 * half, up + down)); still.paste(q[0], (half - x, up - y))
            still.save(OUT / f'm{int(p[0]):02d}-{d}.png', optimize=True)
        for kind, sides in ('stand', zip(pics, at)), ('walk', zip(walks, walk_at)), ('die', zip(dies, die_at)):
            for d, (q, (x, y)) in enumerate(sides):
                short = kind == 'die' and int(p[0]) in LOW
                if short: q = lower(q, up + down + 8)
                seen = [i.getbbox() for i in q]
                box = min(b[0] for b in seen), min(b[1] for b in seen), max(b[2] for b in seen), max(b[3] for b in seen)
                w, h = box[2] - box[0] + 2, box[3] - box[1] + 2
                strip = Image.new('RGBA', (w * len(q), h))
                for n, i in enumerate(q): strip.paste(i.crop(box), (n * w + 1, 1))
                name = OUT / f'm{int(p[0]):02d}-{kind[0]}{d}.webp'
                strip.save(name, lossless=True, quality=100, method=6)
                size += name.stat().st_size
                sizes[kind].append([w, h, half - x + box[0] - 1, -5 if short else up - y + box[1] - 1, len(q)])
        total += 1; print(p[0], p[1], (2 * half, up + down), size)
    (OUT / 'frames.json').write_text(json.dumps(places) + '\n')
    print(total, 'monsters')


main()
