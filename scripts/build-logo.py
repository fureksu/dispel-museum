#!/usr/bin/env python3
"""Draw the Blog's ASCII logo from the game's title picture.

usage: build-logo.py TITLE.png   (first frame of Menu/Title.spr, from dispel-extractor)

Each character cell is compared with the shape of every glyph, so edges follow
the letters. Bright parts of the picture become dense characters. The result goes
between the logo markers in blog.html.
"""
import html, re, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

COLS, CW, CH = 180, 12, 20          # cell of 0.6 em x 1 em, as in blog.css
FONT = '/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf'
GLYPHS = ''.join(map(chr, range(32, 127)))
PAGE = Path(__file__).resolve().parent.parent / 'blog.html'


def ink(path):
    pic = Image.open(path).convert('RGBA')
    back = Image.new('RGBA', pic.size, 'black')
    back.alpha_composite(pic)
    rows = round(COLS * CW * pic.height / pic.width / CH)
    a = np.asarray(back.convert('RGB').resize((COLS * CW, rows * CH), Image.LANCZOS), float) / 255
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    gold = np.clip((r - .55) / .15, 0, 1) * np.clip((g - .25) / .15, 0, 1) * np.clip((r - b - .3) / .15, 0, 1)
    lum = .35 * r + .5 * g + .15 * b
    soft = np.asarray(Image.fromarray((lum * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(24)), float) / 255
    smear = np.clip((r - 2.2 * g - .08) / .1, 0, 1)      # red brush stroke behind the hands
    hands = np.clip(lum / .42, 0, 1) ** .62 * .62 + (lum - soft) * 1.3 - .10
    hands = np.clip(hands, 0, .66) * (1 - smear)
    # blank rim around the letters keeps them apart from the fingers
    rim = Image.fromarray((gold * 255).astype('uint8')).filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(2))
    hands *= 1 - np.asarray(rim, float) / 255
    letters = .72 + .28 * np.clip((lum - .35) / .4, 0, 1)
    return hands * (1 - gold) + letters * gold, rows


def blocks(a, n=4, m=5):            # CH x CW cell -> m x n means
    return a.reshape(m, CH // m, n, CW // n).mean((1, 3)).ravel()


def draw(path):
    a, rows = ink(path)
    font = ImageFont.truetype(FONT, CH)
    shapes = []
    for c in GLYPHS:
        im = Image.new('L', (CW, CH))
        ImageDraw.Draw(im).text((0, CH * .8), c, 255, font=font, anchor='ls')
        shapes.append(blocks(np.asarray(im.filter(ImageFilter.GaussianBlur(1)), float) / 255))
    shapes = np.array(shapes)
    a = a * np.sort(shapes.mean(1))[-3]
    mean = shapes.mean(1)
    out = []
    for y in range(rows):
        line = ''
        for x in range(COLS):
            cell = blocks(a[y * CH:(y + 1) * CH, x * CW:(x + 1) * CW])
            # tone first, then shape
            cost = 9 * (mean - cell.mean()) ** 2 + (((shapes - mean[:, None]) - (cell - cell.mean()) * 1.6) ** 2).mean(1) * .8
            line += ' ' if cell.mean() < .02 else GLYPHS[cost.argmin()]
        out.append(line.rstrip())
    while not out[0]: out.pop(0)
    while not out[-1]: out.pop()
    return out


if __name__ == '__main__':
    lines = draw(sys.argv[1])
    lines[0] = lines[0][:160].rstrip()      # specks from the picture's corner
    art = ('<!-- logo:start -->\n<pre class="blog-logo" role="img" aria-label="Dispel">\n'
           + html.escape('\n'.join(l.ljust(COLS) for l in lines), quote=False) + '</pre>\n<!-- logo:end -->')
    page = PAGE.read_text(encoding='utf-8')
    page, n = re.subn(r'<!-- logo:start -->.*?<!-- logo:end -->', lambda _: art, page, flags=re.S)
    if n != 1: sys.exit('logo markers not found in blog.html')
    PAGE.write_text(page, encoding='utf-8')
    print(len(lines), 'lines')
