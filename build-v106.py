#!/usr/bin/env python3
"""v106: carousel + below-carousel product logos straightened.
Start from pre-v100 backups (clean panels), erase old generated logo,
paste HD real Aolary wordmark (white HD master recolored #004986 for blue)
with perspective matching each panel, centered, upper 1/6."""
import base64, io, os, re
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
IMG = 'assets/img/'

def load(p):
    s = open(p).read()
    m = re.search(r'data:image/[^;]+;base64,([A-Za-z0-9+/=]+)', s)
    return Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert('RGB')

def save(p, im):
    buf = io.BytesIO(); im.save(buf, 'WEBP', quality=92)
    b64 = base64.b64encode(buf.getvalue()).decode()
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" '
           f'viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" '
           f'href="data:image/webp;base64,{b64}"/></svg>')
    open(p, 'w').write(svg)

# HD master: white wordmark 2700px; blue = same alpha recolored trademark blue
_master = Image.open(IMG + 'aolary-wordmark-white.png').convert('RGBA')
_master = _master.crop(_master.getbbox())
def wordmark(color):
    a = _master.split()[3]
    rgb = (255, 255, 255) if color == 'white' else (0, 73, 134)  # #004986
    im = Image.new('RGBA', _master.size, rgb + (0,))
    im.putalpha(a)
    return im
WM = {'blue': wordmark('blue'), 'white': wordmark('white')}

def erase_column_interp(im, bbox, color='blue'):
    """Erase only old-logo pixels (color mask) by Laplace diffusion from panel."""
    x0, y0, x1, y1 = bbox
    crop = np.array(im.crop((x0, y0, x1, y1))).astype(float)
    r, g, b = crop[:, :, 0], crop[:, :, 1], crop[:, :, 2]
    if color == 'blue':
        mask = (b - r > 22) & (b > 50)
    else:
        mask = (r > 150) & (g > 150) & (b > 150) & (np.max(crop, axis=2) - np.min(crop, axis=2) < 50)
    m = mask.copy()
    for _ in range(5):
        m[1:, :] |= mask[:-1, :]; m[:-1, :] |= mask[1:, :]
        m[:, 1:] |= mask[:, :-1]; m[:, :-1] |= mask[:, 1:]
        mask = m.copy()
    work = crop.copy(); known = ~mask
    work[mask] = np.median(crop[known], axis=0)
    for _ in range(800):
        avg = (np.roll(work, 1, 0) + np.roll(work, -1, 0) + np.roll(work, 1, 1) + np.roll(work, -1, 1)) / 4
        work[mask] = avg[mask]
    im.paste(Image.fromarray(np.clip(work, 0, 255).astype('uint8')), (x0, y0))
    return im

def find_coeffs(target, source):
    matrix = []
    for p1, p2 in zip(source, target):
        matrix.append([p1[0], p1[1], 1, 0, 0, 0, -p2[0] * p1[0], -p2[0] * p1[1]])
        matrix.append([0, 0, 0, p1[0], p1[1], 1, -p2[1] * p1[0], -p2[1] * p1[1]])
    A = np.array(matrix, dtype=float)
    B = np.array(target).reshape(8)
    return np.linalg.solve(A, B)

def paste_quad(im, logo, quad):
    """quad = TL,TR,BR,BL destination corners for logo image."""
    w, h = logo.size
    coeffs = find_coeffs([(0, 0), (w, 0), (w, h), (0, h)], quad)
    warped = logo.transform(im.size, Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    im.paste(warped, (0, 0), warped)
    return im

# src backup, dst, erase bbox, logo quad TL/TR/BR/BL, color
# Quad centers = panel center x, y = panel top + height/6; tilt = panel top edge slope.
JOBS = [
    # carousel 1 living boiler: panel x1735-1883, top 98->80, bottom 442; cx1809 cy148
    ('backup-logo-v100/scene/living-warm-v97.svg', 'scene/living-warm-v97.svg',
     (1760, 112, 1862, 162), [(1765, 134), (1853, 134), (1853, 161), (1765, 161)], 'blue'),
    # carousel 2 heat pump dark strip x1558-1668, unit top590 bottom970; cx1613 cy645
    ('backup-logo-v100/scene/house-snow-v97.svg', 'scene/house-snow-v97.svg',
     (1583, 624, 1665, 648), [(1591, 632), (1659, 632), (1659, 654), (1591, 654)], 'white'),
    # carousel 3 underfloor boiler: panel x1498-1672, top102->72, bottom388; cx1585 cy140
    ('backup-logo-v100/solutions/underfloor-v97.svg', 'solutions/underfloor-v97.svg',
     (1520, 112, 1650, 162), [(1537, 125), (1633, 125), (1633, 155), (1537, 155)], 'blue'),
    # below carousel hero boiler: panel x535-905, top315->285, bottom990; cx720 cy412
    ('backup-logo-v100/scene-gen/hero-bright.svg', 'scene-gen/hero-bright.svg',
     (648, 372, 782, 422), [(665, 395), (775, 395), (775, 429), (665, 429)], 'blue'),
    # below: Q01 card panel x225-1015, top28->48, bottom1445; cx620 cy270
    ('backup-logo-v100/catalog-hd/q01.svg', 'catalog-hd/q01.svg',
     (460, 208, 775, 322), [(480, 227), (760, 227), (760, 313), (480, 313)], 'blue'),
    # below: HP5 card panel x300-695, top285, bottom975; cx497 cy395
    ('backup-logo-v100/heat-pump/hp-5-v3.svg', 'heat-pump/hp-5-v3.svg',
     (362, 318, 612, 402), [(382, 360), (612, 360), (612, 431), (382, 431)], 'white'),
]

changed = []
for src, dst, bbox, quad, color in JOBS:
    im = load(src)
    im = erase_column_interp(im, bbox, color)
    im = paste_quad(im.convert('RGBA'), WM[color], quad).convert('RGB')
    save(IMG + dst, im)
    changed.append(dst)
    webp = IMG + dst.replace('.svg', '.webp')
    if os.path.exists(webp):
        im.save(webp, 'WEBP', quality=92)
    print(dst, im.size, 'quad', quad)

# cache-bust references v100 -> v106 for these images only
html_changed = []
for dp, _, fs in os.walk('.'):
    if any(x in dp for x in ('backup', 'shots')):
        continue
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p).read(); orig = s
        for c in changed:
            base = 'assets/img/' + c
            s = re.sub(re.escape(base) + r'(\?v=\d+)?', base + '?v=106', s)
        if s != orig:
            open(p, 'w').write(s); html_changed.append(p[2:] if p.startswith('./') else p)
print('html changed', len(html_changed))
open('/tmp/v106-changed.txt', 'w').write('\n'.join(
    ['assets/img/' + c for c in changed] + html_changed + ['build-v106.py']))
