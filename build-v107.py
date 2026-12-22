#!/usr/bin/env python3
"""v107: homepage carousel + below product logos re-aligned to each panel.

Savannah: logos in the sent pictures all look crooked. Root cause: v106
pasted every wordmark pixel-horizontal, but the machines are photographed
at an angle, so a horizontal logo fights the slanted panel top edge and
reads as crooked. Fix: rotate each wordmark (no stretch, no shear, true
aspect from the HD master) so its baseline is parallel to that panel's
own top edge, centered on the panel, upper area. Angles measured from
grid overlays of each panel's top edge.
"""
import base64, io, os, re, shutil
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

_master = Image.open(IMG + 'aolary-wordmark-white.png').convert('RGBA')
_master = _master.crop(_master.getbbox())  # 2496x767, aspect 3.254
def wordmark(color, w):
    h = round(w * _master.size[1] / _master.size[0])
    a = _master.split()[3].resize((w, h), Image.LANCZOS)
    rgb = (255, 255, 255) if color == 'white' else (0, 73, 134)  # #004986
    im = Image.new('RGBA', (w, h), rgb + (0,))
    im.putalpha(a)
    return im

def erase(im, bbox, color='blue'):
    x0, y0, x1, y1 = bbox
    crop = np.array(im.crop(bbox)).astype(float)
    r, g, b = crop[:, :, 0], crop[:, :, 1], crop[:, :, 2]
    if color == 'blue':
        mask = (b - r > 22) & (b > 50)
    else:
        mask = (r > 150) & (g > 150) & (b > 150) & (np.max(crop, axis=2) - np.min(crop, axis=2) < 50)
    m = mask.copy()
    for _ in range(6):
        m[1:, :] |= mask[:-1, :]; m[:-1, :] |= mask[1:, :]
        m[:, 1:] |= mask[:, :-1]; m[:, :-1] |= mask[:, 1:]
        mask = m.copy()
    work = crop.copy(); work[mask] = np.median(crop[~mask], axis=0)
    for _ in range(600):
        avg = (np.roll(work, 1, 0) + np.roll(work, -1, 0) + np.roll(work, 1, 1) + np.roll(work, -1, 1)) / 4
        work[mask] = avg[mask]
    im.paste(Image.fromarray(np.clip(work, 0, 255).astype('uint8')), (x0, y0))
    return im

# src, dst, erase bbox, center, width, slope_deg (baseline dy/dx angle,
# negative = rises to the right, matching panel top edge), color
JOBS = [
    # carousel 1 boiler panel x1735-1895 top 102->78 (-8.5deg at top,
    # bottom flat; -6deg at logo height reads straight on the panel)
    ('backup-logo-v100/scene/living-warm-v97.svg', 'scene/living-warm-v97.svg',
     (1750, 108, 1875, 178), (1815, 146), 94, -6.0, 'blue'),
    # carousel 2 heat pump dark strip x1575-1670, top flat
    ('backup-logo-v100/scene/house-snow-v97.svg', 'scene/house-snow-v97.svg',
     (1583, 624, 1665, 648), (1622, 640), 76, 0.0, 'white'),
    # carousel 3 boiler panel x1505-1695 top 100->72
    ('backup-logo-v100/solutions/underfloor-v97.svg', 'solutions/underfloor-v97.svg',
     (1510, 105, 1665, 178), (1600, 138), 102, -6.0, 'blue'),
    # below hero panel x535-902 top 308->282
    ('backup-logo-v100/scene-gen/hero-bright.svg', 'scene-gen/hero-bright.svg',
     (640, 362, 792, 442), (718, 402), 116, -3.2, 'blue'),
    # Q01 card panel x225-1015 top 25->45
    ('backup-logo-v100/catalog-hd/q01.svg', 'catalog-hd/q01.svg',
     (455, 205, 780, 325), (620, 268), 282, 1.4, 'blue'),
    # HP5 card panel x295-705 top 275->290
    ('backup-logo-v100/heat-pump/hp-5-v3.svg', 'heat-pump/hp-5-v3.svg',
     (355, 315, 620, 405), (500, 362), 232, 1.5, 'white'),
    # partnership boiler panel x260-485, strip slope slight +
    ('assets/img/scene-gen/partnership.svg', 'scene-gen/partnership.svg',
     (298, 212, 402, 252), (372, 230), 96, 0.5, 'blue'),
    # premix whole panel x110-470 top 100->108
    ('assets/img/catalog-pages/premix-whole-internal.svg', 'catalog-pages/premix-whole-internal.svg',
     (205, 172, 365, 232), (290, 202), 146, 1.3, 'blue'),
    # secondary whole panel x135-400 top 222->210
    ('assets/img/catalog-pages/secondary-whole-internal.svg', 'catalog-pages/secondary-whole-internal.svg',
     (195, 262, 330, 312), (267, 286), 116, -2.2, 'blue'),
]

os.makedirs('backup-logo-v107/assets/img', exist_ok=True)
changed = []
for src, dst, bbox, center, w, slope, color in JOBS:
    cur = IMG + dst
    bak = 'backup-logo-v107/' + cur
    os.makedirs(os.path.dirname(bak), exist_ok=True)
    if not os.path.exists(bak):
        shutil.copy(cur, bak)
    im = load(src)
    im = erase(im, bbox, color).convert('RGBA')
    logo = wordmark(color, w)
    # PIL rotate: positive angle = counter-clockwise = baseline rises right
    rot = logo.rotate(-slope, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(rot, (round(center[0] - rot.width / 2),
                             round(center[1] - rot.height / 2)))
    im = im.convert('RGB')
    save(cur, im)
    webp = cur.replace('.svg', '.webp')
    if os.path.exists(webp):
        im.save(webp, 'WEBP', quality=92)
    changed.append(dst)
    print(dst, im.size, 'center', center, 'w', w, 'slope', slope)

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
            s = re.sub(re.escape(base) + r'(\?v=\d+)?', base + '?v=107', s)
        if s != orig:
            open(p, 'w').write(s)
            html_changed.append(p[2:] if p.startswith('./') else p)
print('html changed', len(html_changed))
open('/tmp/v107-changed.txt', 'w').write('\n'.join(
    ['assets/img/' + c for c in changed] + html_changed + ['build-v107.py']))
