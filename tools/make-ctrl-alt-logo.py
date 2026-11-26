"""Ctrl Alt Office brand mark: a pixel-art monitor with a Jarvis face,
standing on a desk with Ctrl / Alt keycaps. Writes build/icon.{svg,png,ico,icns}
and docs/logo.png. Run: python3 tools/make-ctrl-alt-logo.py
"""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
N = 32  # pixel grid

PAL = {
    'B': '#14213d',  # tile background
    'b': '#1d2d50',  # tile inner band
    'F': '#e5e5e5',  # monitor frame
    'S': '#0b132b',  # screen
    'C': '#2ec4b6',  # Jarvis cyan
    'c': '#9ff3ea',  # cyan highlight
    'D': '#c08552',  # desk
    'd': '#8b5a2b',  # desk shadow
    'K': '#fca311',  # keycap
    'k': '#c47f00',  # keycap shadow
}

grid = [['B'] * N for _ in range(N)]

def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            grid[y][x] = c

rect(0, 22, 31, 31, 'b')            # floor band
rect(6, 4, 25, 18, 'F')             # monitor frame
rect(8, 6, 23, 16, 'S')             # screen
rect(14, 19, 17, 20, 'F')           # stand
rect(11, 21, 20, 21, 'F')           # base
# Jarvis face: two eyes + smile
rect(11, 9, 12, 10, 'C'); grid[9][11] = 'c'
rect(19, 9, 20, 10, 'C'); grid[9][19] = 'c'
rect(12, 13, 19, 13, 'C'); grid[12][11] = 'C'; grid[12][20] = 'C'
rect(3, 22, 28, 23, 'D')            # desk top
rect(3, 24, 28, 24, 'd')
# keycaps: Ctrl (wide) + Alt
rect(6, 26, 14, 28, 'K'); rect(6, 29, 14, 29, 'k')
rect(17, 26, 22, 28, 'K'); rect(17, 29, 22, 29, 'k')
rect(24, 26, 26, 28, 'K'); rect(24, 29, 26, 29, 'k')

def render(size):
    cell = size // N
    img = Image.new('RGBA', (N * cell, N * cell), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    for y in range(N):
        for x in range(N):
            dr.rectangle([x * cell, y * cell, (x + 1) * cell - 1, (y + 1) * cell - 1], fill=PAL[grid[y][x]])
    mask = Image.new('L', img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, img.size[0] - 1, img.size[1] - 1], radius=img.size[0] // 6, fill=255)
    img.putalpha(mask)
    return img

big = render(1024)
(ROOT / 'build').mkdir(exist_ok=True)
(ROOT / 'docs').mkdir(exist_ok=True)
big.save(ROOT / 'build/icon.png')
big.resize((512, 512), Image.NEAREST).save(ROOT / 'docs/logo.png')
big.save(ROOT / 'build/icon.ico', sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
big.save(ROOT / 'build/icon.icns')

cell = 32
rects = ''.join(
    f'<rect x="{x*cell}" y="{y*cell}" width="{cell}" height="{cell}" fill="{PAL[grid[y][x]]}"/>'
    for y in range(N) for x in range(N)
)
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024" shape-rendering="crispEdges">'
    '<title>Ctrl Alt Office</title><defs><clipPath id="t"><rect width="1024" height="1024" rx="170"/></clipPath></defs>'
    f'<g clip-path="url(#t)">{rects}</g></svg>\n'
)
(ROOT / 'build/icon.svg').write_text(svg)
print('wrote icons')
