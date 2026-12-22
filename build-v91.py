#!/usr/bin/env python3
# v91 self-audit: dedupe catalog pages, wide tables everywhere, contain images
import re, glob, os

CAT = ['products/c9-pro.html','products/c7.html','products/a-series.html','products/as19.html','products/as16.html','products/m6.html']
paths = []

def wide_table(s):
    def repl(m):
        rows = re.findall(r'<tr>(.*?)</tr>', m.group(1), re.S)
        cells = []
        for r in rows:
            tds = re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', r, re.S)
            if len(tds) >= 2:
                cells.append((tds[0], tds[1]))
            elif tds:
                cells.append((tds[0], ''))
        if not cells:
            return m.group(0)
        trs = []
        for i in range(0, len(cells), 2):
            a = cells[i]; b = cells[i+1] if i+1 < len(cells) else ('', '')
            trs.append(f'<tr><td class="lab">{a[0]}</td><td class="val">{a[1]}</td><td class="lab">{b[0]}</td><td class="val">{b[1]}</td></tr>')
        return '<table class="d-spec-wide">' + ''.join(trs) + '</table>'
    return re.sub(r'<table>(.*?)</table>', repl, s, flags=re.S)

for lp in ['', 'zh/', 'ru/']:
    # catalog pages: remove duplicate detail-hero + generic features
    for page in CAT:
        p = lp + page
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read(); orig = s
        if 'cat-sec' in s:
            s = re.sub(r'<div class="detail-hero">.*?</div></div>', '', s, count=1, flags=re.S)
            s = re.sub(r'<section class="features">.*?</section>', '', s, count=1, flags=re.S)
        s = re.sub(r'clean\.css\?v=\d+', 'clean.css?v=91', s)
        if s != orig:
            open(p, 'w', encoding='utf-8').write(s); paths.append(p); print(p, 'deduped')
    # all other detail pages: wide spec tables
    for p in sorted(glob.glob(lp + 'products/*.html') + glob.glob(lp + 'components/*.html')):
        if any(p.endswith(c) for c in CAT):
            continue
        s = open(p, encoding='utf-8').read()
        if '<table>' not in s:
            continue
        orig = s
        s = wide_table(s)
        s = re.sub(r'clean\.css\?v=\d+', 'clean.css?v=91', s)
        if s != orig:
            open(p, 'w', encoding='utf-8').write(s); paths.append(p); print(p, 'wide table')

css = open('assets/css/clean.css', encoding='utf-8').read()
if 'v91 audit' not in css:
    css += """
/* v91 audit: no cropped unit images anywhere on detail pages */
.detail-hero img{object-fit:contain}
.product-scene-fig img{object-fit:contain!important;height:auto!important;max-height:560px}
"""
    open('assets/css/clean.css', 'w', encoding='utf-8').write(css)
    print('css v91')

cl = open('CHECKLIST-2026-12-22-night.md', encoding='utf-8').read()
note = '- [x] v91 自查：图册产品页去重复页头/整机图/通用卖点段；EQD/热泵/配件参数表改宽表双列；详情整机图 contain 不裁\n'
if 'v91' not in cl:
    open('CHECKLIST-2026-12-22-night.md', 'w', encoding='utf-8').write(cl + note)

paths = list(dict.fromkeys(paths))
open('/tmp/v91-paths.txt', 'wb').write(b'\0'.join(x.encode() for x in paths +
    ['assets/css/clean.css', 'build-v91.py', 'CHECKLIST-2026-12-22-night.md']) + b'\0')
print(len(paths), 'files')
