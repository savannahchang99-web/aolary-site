#!/usr/bin/env python3
"""v101: remove Resources from nav site-wide; single product center:
products.html canonical (all categories), products/boilers.html redirects to it."""
import os, re
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
changed = []
for dp, _, fs in os.walk('.'):
    if any(x in dp for x in ('backup', 'shots')):
        continue
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p).read(); orig = s
        # remove nav resources item (plain anchor in header nav)
        s = re.sub(r'<a href="[^"]*resources\.html">[^<]*</a>', '', s)
        # homepage resource card/button: drop whole card anchor / ghost button
        s = re.sub(r'<a class="btn ghost" href="[^"]*resources\.html">[^<]*</a>', '', s)
        s = re.sub(r'<a class="card" href="[^"]*resources\.html">.*?</a>', '', s, flags=re.S)
        if s != orig:
            open(p, 'w').write(s); changed.append(p[2:] if p.startswith('./') else p)

# boilers list -> redirect to single product center (en/zh/ru/de)
for lang, target, label in [('', '../products.html', 'Products'),
                            ('zh/', '../products.html', '产品中心'),
                            ('ru/', '../products.html', 'Продукция'),
                            ('de/', '../products.html', 'Produkte')]:
    p = f'{lang}products/boilers.html'
    if not os.path.exists(p):
        continue
    html = (f'<!doctype html><html lang="{lang.rstrip("/") or "en"}"><head><meta charset="utf-8">'
            f'<meta http-equiv="refresh" content="0;url={target}">'
            f'<link rel="canonical" href="{target}"><title>{label} | Aolary</title></head>'
            f'<body><p><a href="{target}">{label}</a></p>'
            f'<script>location.replace("{target}")</script></body></html>')
    open(p, 'w').write(html)
    if p not in changed:
        changed.append(p)

# menu links: any boilers.html link -> products.html equivalent
for dp, _, fs in os.walk('.'):
    if any(x in dp for x in ('backup', 'shots')):
        continue
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        if p.endswith('products/boilers.html'):
            continue
        s = open(p).read(); orig = s
        s = s.replace('products/boilers.html', 'products.html')
        s = s.replace('../boilers.html', '../products.html')
        if s != orig:
            open(p, 'w').write(s)
            rel = p[2:] if p.startswith('./') else p
            if rel not in changed:
                changed.append(rel)
print('changed', len(changed))
open('/tmp/v101-changed.txt', 'w').write('\n'.join(sorted(changed) + ['build-v101.py']))
