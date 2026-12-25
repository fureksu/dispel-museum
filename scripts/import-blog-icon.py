#!/usr/bin/env python3
"""Turn the animated helmet GIF into assets/blog-icon-strip.png, the Blog icon in the Dispel Museum window.

The GIF is a 64x64 drawing enlarged 8 times. The strip holds it at its own size, one 64x64 picture per 0.05 s (longer frames
repeat), and style.css steps through it: some browsers freeze animated GIFs when the system asks for less motion.
The round corners are left to CSS. Prints the number of steps and the corner radius for style.css.
Run: python3 scripts/import-blog-icon.py /path/to/dark-to-light-loop.gif   (needs Pillow)
"""
import sys
from pathlib import Path

from PIL import Image, ImageSequence

OUT = Path(__file__).resolve().parent.parent / 'assets/blog-icon-strip.png'
SIZE, ZOOM, TICK, TEAL = 64, 8, 50, (0, 128, 128, 255)

steps = []
for frame in ImageSequence.Iterator(Image.open(sys.argv[1])):
    wait = frame.info['duration']; big = frame.convert('RGBA')
    assert big.size == (SIZE * ZOOM,) * 2 and wait % TICK == 0
    small = Image.new('RGBA', (SIZE, SIZE), TEAL)
    small.alpha_composite(big.crop((0, 0, *big.size)).resize((SIZE, SIZE), Image.NEAREST))
    steps += [small] * (wait // TICK)
radius = next(x for x in range(big.width) if big.getpixel((x, 0))[3]) / ZOOM
strip = Image.new('RGB', (SIZE * len(steps), SIZE))
for i, s in enumerate(steps): strip.paste(s.convert('RGB'), (SIZE * i, 0))
strip.quantize(256).save(OUT, optimize=True)
print(len(steps), 'steps,', len(steps) * TICK, 'ms, corner radius about', radius, 'of', SIZE, 'px,', OUT.stat().st_size, 'bytes')
