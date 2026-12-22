#!/usr/bin/env python3
"""v100: straighten Aolary logos (centered, upper 1/6 of panel) across
catalog / heat-pump / scene images; KZ+UZ project claim -> Eurasia (zh/en/ru/de)."""
import base64, io, os, re
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
IMG = 'assets/img/'

def load(p):
    s = open(IMG + p).read()
    m = re.search(r'data:image/[^;]+;base64,([A-Za-z0-9+/=]+)', s)
    return Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert('RGB')

def save(p, im):
    buf = io.BytesIO(); im.save(buf, 'WEBP', quality=90)
    b64 = base64.b64encode(buf.getvalue()).decode()
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" '
           f'viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" '
           f'href="data:image/webp;base64,{b64}"/></svg>')
    open(IMG + p, 'w').write(svg)

def wordmark(color):
    im = Image.open(IMG + f'aolary-wordmark-{color}.png').convert('RGBA')
    return im.crop(im.getbbox())

WM = {'blue': wordmark('blue'), 'white': wordmark('white')}

def erase(im, bbox, color):
    """Inpaint logo pixels inside bbox by diffusion from surroundings."""
    x0, y0, x1, y1 = bbox
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(im.width, x1), min(im.height, y1)
    crop = np.array(im.crop((x0, y0, x1, y1))).astype(float)
    r, g, b = crop[:, :, 0], crop[:, :, 1], crop[:, :, 2]
    if color == 'blue':
        mask = (b > 45) & (b - r > 22) & (g < 205)
    else:
        mask = (r > 155) & (g > 155) & (b > 155) & (np.max(crop,axis=2)-np.min(crop,axis=2) < 45)
    # dilate mask 3px
    m = mask.copy()
    for _ in range(6):
        m[1:, :] |= mask[:-1, :]; m[:-1, :] |= mask[1:, :]
        m[:, 1:] |= mask[:, :-1]; m[:, :-1] |= mask[:, 1:]
        mask = m.copy()
    if not mask.any():
        # fall back: fill whole bbox with border median
        border = np.concatenate([crop[0], crop[-1], crop[:, 0], crop[:, -1]])
        crop[:] = np.median(border, axis=0)
    else:
        work = crop.copy()
        known = ~mask
        work[mask] = np.median(crop[known], axis=0) if known.any() else 128
        for _ in range(600):
            avg = (np.roll(work, 1, 0) + np.roll(work, -1, 0) +
                   np.roll(work, 1, 1) + np.roll(work, -1, 1)) / 4
            work[mask] = avg[mask]
        crop = work
    im.paste(Image.fromarray(np.clip(crop, 0, 255).astype('uint8')), (x0, y0))
    return im

def erase_fill(im, bbox):
    x0,y0,x1,y1=bbox
    crop=np.array(im.crop((x0,y0,x1,y1))).astype(float); h,w,_=crop.shape
    def corner(yy,xx): return np.median(crop[yy:yy+6,xx:xx+6].reshape(-1,3),axis=0)
    tl,tr,bl,br=corner(0,0),corner(0,w-6),corner(h-6,0),corner(h-6,w-6)
    tx=np.linspace(0,1,w)[None,:,None]; ty=np.linspace(0,1,h)[:,None,None]
    fill=(tl*(1-tx)*(1-ty)+tr*tx*(1-ty)+bl*(1-tx)*ty+br*tx*ty)
    im.paste(Image.fromarray(np.clip(fill,0,255).astype('uint8')),(x0,y0))
    return im

def fix(path, edits):
    im = load(path)
    for bbox, cx, cy, w, color in edits:
        im = erase_fill(im, bbox) if path.startswith('heat-pump/') else erase(im, bbox, color)
        wm = WM[color]
        h = round(w * wm.height / wm.width)
        logo = wm.resize((w, h), Image.LANCZOS)
        im.paste(logo, (round(cx - w / 2), round(cy - h / 2)), logo)
    save(path, im)
    print(path, im.size)

# (erase bbox, cx, cy, width, color) — cx = panel center, cy = panel top + height/6
CATALOG = {
 'q01':    ((470,210,765,315), 625, 280, 285, 'blue'),
 'f3':     ((425,405,650,485), 540, 405, 215, 'blue'),
 'as01':   ((370,295,645,390), 580, 310, 265, 'blue'),
 'as01-a': ((475,495,625,555), 530, 500, 185, 'blue'),
 'as06':   ((545,500,660,550), 595, 550, 115, 'blue'),
 'as16':   ((450,325,655,400), 585, 395, 195, 'blue'),
 'as19':   ((420,295,695,400), 500, 415, 265, 'blue'),
 'bh1':    ((540,490,655,540), 600, 535, 150, 'blue'),
 'h06':    ((525,460,670,520), 515, 560, 145, 'blue'),
 'h06b':   ((665,450,780,500), 650, 570, 115, 'blue'),
 'max-as18': ((535,485,660,535), 600, 520, 135, 'white'),
}
HP = {
 5:  ((375,285,695,405), 475, 345, 220, 'white'),
 6:  ((775,160,990,245), 882, 230, 190, 'white'),
 8:  ((575,230,740,320), 655, 285, 120, 'white'),
 10: ((575,230,715,295), 645, 290, 120, 'white'),
 12: ((575,240,740,330), 655, 305, 130, 'white'),
 15: ((575,240,740,330), 655, 305, 130, 'white'),
 25: ((540,460,785,545), 662, 505, 180, 'blue'),
 30: ((615,525,815,600), 714, 555, 170, 'blue'),
 40: ((460,105,565,150), 512, 128, 110, 'blue'),
 50: ((430,185,540,235), 485, 210, 120, 'blue'),
 60: ((630,200,815,285), 722, 345, 150, 'white'),
}
SCENE = {
 'scene/as06-living.svg': [((1275,165,1395,195), 1335, 165, 100, 'blue')],
 'scene/as16-living.svg': [((1150,185,1230,225), 1188, 205, 70, 'blue')],
 'scene/as19-living.svg': [((1120,130,1230,175), 1225, 118, 95, 'blue')],
 'scene/bh1-living.svg': [((1260,235,1350,280), 1306, 258, 80, 'blue')],
 'scene/h06-living.svg': [((1220,155,1350,210), 1285, 183, 100, 'blue')],
 'scene/h06b-living.svg': [((1375,125,1480,175), 1405, 218, 95, 'blue')],
 'scene/max-as18-living.svg': [((1260,230,1355,280), 1306, 255, 85, 'white')],
 'scene/living-warm-v97.svg': [((1770,120,1865,170), 1818, 145, 75, 'blue')],
 'scene/house-snow-v97.svg': [((1480,590,1560,630), 1555, 613, 70, 'white')],
 'scene-gen/hero-bright.svg': [((665,375,760,420), 713, 398, 85, 'blue')],
 'scene-gen/partnership-v99.svg': [((490,115,705,195), 598, 155, 190, 'blue')],
 'scene-gen/heatpump-house.svg': [((835,315,930,370), 881, 342, 85, 'blue')],
 'solutions/commercial.svg': [((440,165,590,235), 515, 200, 130, 'blue'), ((790,200,905,265), 848, 233, 110, 'blue'), ((1040,230,1140,285), 1090, 258, 95, 'blue')],
 'solutions/hot-water.svg': [((1290,220,1380,270), 1335, 245, 85, 'blue')],
 'solutions/radiators.svg': [((905,150,985,185), 955, 138, 75, 'blue')],
 'solutions/underfloor-v97.svg': [((1550,120,1655,175), 1603, 148, 90, 'blue')],
}

changed = []
for name, edit in CATALOG.items():
    p = f'catalog-hd/{name}.svg'; fix(p, [edit]); changed.append(p)
    # keep .webp twin in sync
    im = load(p); im.save(IMG + f'catalog-hd/{name}.webp', 'WEBP', quality=90)
for n, edit in HP.items():
    p = f'heat-pump/hp-{n}-v3.svg'; fix(p, [edit]); changed.append(p)
    im = load(p); im.save(IMG + f'heat-pump/hp-{n}-v3.webp', 'WEBP', quality=90)
for p, edits in SCENE.items():
    fix(p, edits); changed.append(p)
    webp = p.replace('.svg', '.webp')
    if os.path.exists(IMG + webp):
        load(p).save(IMG + webp, 'WEBP', quality=90)

# Eurasia wording (project-visit claims only; market page names untouched)
REPL = [
 ('哈萨克斯坦·乌兹别克斯坦', '欧亚地区'),
 ('哈萨克斯坦 · 乌兹别克斯坦', '欧亚地区'),
 ('哈萨克斯坦、乌兹别克斯坦有实际项目可参观', '欧亚地区有实际项目可参观'),
 ('哈萨克斯坦与乌兹别克斯坦有项目运行', '欧亚地区有项目运行'),
 ('哈萨克斯坦与乌兹别克斯坦已有项目运行', '欧亚地区已有项目运行'),
 ('我们在哈萨克斯坦和乌兹别克斯坦的项目', '我们在欧亚地区的项目'),
 ('我们在哈萨克斯坦和乌兹别克斯坦有项目可参观', '我们在欧亚地区有项目可参观'),
 ('我们在哈萨克斯坦和乌兹别克斯坦有项目', '我们在欧亚地区有项目'),
 ('哈萨克斯坦有项目运行', '欧亚地区有项目运行'),
 ('projects in Kazakhstan and Uzbekistan open for visits', 'projects in Eurasia open for visits'),
 ('Projects running in Kazakhstan and Uzbekistan', 'Projects running in Eurasia'),
 ('Projects are already running in Kazakhstan and Uzbekistan', 'Projects are already running in Eurasia'),
 ('projects in Kazakhstan and Uzbekistan that partners can visit', 'projects in Eurasia that partners can visit'),
 ('our projects in Kazakhstan and Uzbekistan', 'our projects in Eurasia'),
 ('проекты в Казахстане и Узбекистане можно посетить', 'проекты в Евразии можно посетить'),
 ('Проекты в Казахстане и Узбекистане', 'Проекты в Евразии'),
 ('Проекты уже работают в Казахстане и Узбекистане', 'Проекты уже работают в Евразии'),
 ('проекты в Казахстане и Узбекистане, которые партнёры могут посмотреть', 'проекты в Евразии, которые партнёры могут посмотреть'),
 ('проекты в Казахстане и Узбекистане, которые партнёры могут посетить', 'проекты в Евразии, которые партнёры могут посетить'),
 ('наши проекты в Казахстане и Узбекистане', 'наши проекты в Евразии'),
 ('Projekte in Kasachstan und Usbekistan', 'Projekte in Eurasien'),
 ('Projekte laufen in Kasachstan und Usbekistan', 'Projekte laufen in Eurasien'),
 ('unsere Projekte in Kasachstan und Usbekistan', 'unsere Projekte in Eurasien'),
 ('KZ · UZ', 'Eurasia'),
]
# dealers stat label per language handled below by file path
html_changed = []
for dp, _, fs in os.walk('.'):
    if any(x in dp for x in ('backup', 'shots')):
        continue
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p).read(); orig = s
        for a, b in REPL:
            if a == 'KZ · UZ':
                if '/zh/' in p or p.startswith('./zh/'):
                    b = '欧亚地区'
                elif '/ru/' in p or p.startswith('./ru/'):
                    b = 'Евразия'
            s = s.replace(a, b)
        # cache-bust changed images
        for c in changed:
            base = 'assets/img/' + c
            s = re.sub(re.escape(base) + r'(\?v=\d+)?', base + '?v=100', s)
        if s != orig:
            open(p, 'w').write(s); html_changed.append(p)
print('html changed', len(html_changed))
for p in html_changed:
    print(' ', p)
open('/tmp/v100-changed.txt', 'w').write('\n'.join(
    ['assets/img/' + c for c in changed] +
    ['assets/img/catalog-hd/' + n + '.webp' for n in CATALOG] +
    [f'assets/img/heat-pump/hp-{n}-v3.webp' for n in HP] +
    [p[2:] if p.startswith('./') else p for p in html_changed] + ['build-v100.py']))
print('done')
