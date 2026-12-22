#!/usr/bin/env python3
# v89: Q01 scene F3->Q01 stainless living scene; unit fig contain no crop;
# wide spec table; intro beside hero; remove F3 scene from non-F3 detail pages
import re, glob

css = open('assets/css/clean.css', encoding='utf-8').read()
if 'v89 detail fixes' not in css:
    css += """
/* v89 detail fixes */
.d-fig img{width:auto;height:auto;max-height:680px;object-fit:contain}
.d-scene img{width:100%;height:auto;max-height:none;object-fit:contain}
.d-hero-grid{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center;max-width:1080px;margin:0 auto;text-align:left}
.d-hero-grid .d-hero{padding:0;text-align:center}
.d-intro p{color:#334155;font-size:17px;line-height:1.75;margin:0 0 18px}
.d-intro ul{margin:0 0 8px;padding:0;list-style:none}
.d-intro li{padding:9px 0 9px 26px;position:relative;border-bottom:1px solid #EEF2F6;font-weight:600}
.d-intro li:before{content:"✓";position:absolute;left:2px;color:#004986;font-weight:800}
.d-spec-wide{width:100%;max-width:1120px;margin:24px auto;border-collapse:collapse;font-size:15px}
.d-spec-wide td{border:1px solid #DCE3E9;padding:13px 16px;text-align:left;vertical-align:top}
.d-spec-wide td.lab{background:#F5F7FA;color:#64748B;width:17%;font-weight:600}
.d-spec-wide td.val{width:33%;font-weight:600}
@media(max-width:800px){.d-hero-grid{grid-template-columns:1fr;gap:28px}.d-spec-wide{font-size:13px}.d-spec-wide td{padding:9px 10px}}
"""
    open('assets/css/clean.css', 'w', encoding='utf-8').write(css)
    print('css v89')

INTRO = {
 'zh/products/c9-pro.html': (
   'Q01 是奥岚瑞全预混冷凝壁挂炉：燃气与空气先充分混合再燃烧，烟气余热经冷凝换热回收，热效率 108%（LHV）。一台同时管客厅采暖与生活热水，24 / 28 / 32 kW 三个功率可选，适合 80–230 ㎡ 住宅。',
   ['全预混燃烧，NOx ≤30','冷凝回收烟气潜热，省气','±0.5°C 精准控温，热水稳定','GRUNDFOS 循环水泵，多重安全保护']),
 'products/c9-pro.html': (
   'Q01 is Aolary\'s full-premix condensing wall-hung boiler: gas and air are fully mixed before combustion, and flue-gas waste heat is recovered through condensing exchange for 108% efficiency (LHV). One unit covers living-room heating and domestic hot water, in 24 / 28 / 32 kW for homes of 80–230 m².',
   ['Full-premix combustion, NOx ≤30','Condensing latent-heat recovery saves gas','±0.5°C precise control, stable hot water','GRUNDFOS circulation pump, multiple safety protections']),
 'ru/products/c9-pro.html': (
   'Q01 — конденсационный настенный котёл Aolary с полным предварительным смешением: газ и воздух полностью смешиваются перед горением, а тепло дымовых газов возвращается через конденсационный теплообмен, КПД 108% (LHV). Один котёл — отопление и горячая вода, 24 / 28 / 32 кВт для домов 80–230 м².',
   ['Полное смешение, NOx ≤30','Возврат скрытой теплоты экономит газ','Точность ±0,5°C, стабильная горячая вода','Насос GRUNDFOS, многоуровневая защита']),
}
CTA = {
 'zh/products/c9-pro.html': '咨询 Q01 报价',
 'products/c9-pro.html': 'Ask for a Q01 quote',
 'ru/products/c9-pro.html': 'Запросить цену Q01',
}

paths = []
for p, (intro, points) in INTRO.items():
    s = open(p, encoding='utf-8').read(); orig = s
    # 1. F3 scene -> Q01 stainless living scene
    s = s.replace('assets/img/scene-gen/boiler-living.svg', 'assets/img/scene/living-warm.svg')
    # 2. unit operation fig: contain, capped height, whole unit incl. bottom display
    s = s.replace('q01-unit-operation.svg" alt=', 'q01-unit-operation.svg" style="max-height:640px;object-fit:contain" alt=')
    s = s.replace(' loading="lazy" style="max-height:760px"', ' loading="lazy"')
    # 3. intro beside hero image
    if 'd-hero-grid' not in s:
        lis = ''.join(f'<li>{x}</li>' for x in points)
        intro_html = (f'<div class="d-intro"><p>{intro}</p><ul>{lis}</ul>'
                      f'<a class="btn" href="https://wa.me/8618923280374">{CTA[p]}</a>'
                      f'<a class="btn ghost" style="border-color:#004986;color:#004986" href="mailto:savannah.chang@aolarytech.com">savannah.chang@aolarytech.com</a></div>')
        s = re.sub(r'<div class="d-hero">(<img[^>]*>)</div>',
                   r'<div class="d-hero-grid"><div class="d-hero">\1</div>' + intro_html + '</div>', s, count=1)
    # 4. wide spec table: pair rows into 4 columns
    m = re.search(r'<table class="d-spec">(.*?)</table>', s, re.S)
    if m:
        rows = re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td></tr>', m.group(1), re.S)
        trs = []
        for i in range(0, len(rows), 2):
            a = rows[i]; b = rows[i+1] if i+1 < len(rows) else ('', '')
            trs.append(f'<tr><td class="lab">{a[0]}</td><td class="val">{a[1]}</td><td class="lab">{b[0]}</td><td class="val">{b[1]}</td></tr>')
        s = s[:m.start()] + '<table class="d-spec-wide">' + ''.join(trs) + '</table>' + s[m.end():]
    s = re.sub(r'clean\.css\?v=\d+', 'clean.css?v=89', s)
    if s != orig:
        open(p, 'w', encoding='utf-8').write(s); paths.append(p); print(p, 'Q01 v89')

# 5. remove F3 living scene from every non-F3 detail page (products + components, 3 langs)
removed = []
for p in sorted(glob.glob('products/*.html') + glob.glob('components/*.html') +
                glob.glob('zh/products/*.html') + glob.glob('zh/components/*.html') +
                glob.glob('ru/products/*.html') + glob.glob('ru/components/*.html')):
    if p.endswith('c9-pro.html'):
        continue
    s = open(p, encoding='utf-8').read()
    if 'boiler-living' not in s:
        continue
    orig = s
    s = re.sub(r'<section class="sec"><div class="wrap"><figure[^>]*>(?:(?!</figure>).)*boiler-living(?:(?!</figure>).)*</figure></div></section>', '', s, flags=re.S)
    s = re.sub(r'<figure[^>]*>(?:(?!</figure>).)*boiler-living(?:(?!</figure>).)*</figure>', '', s, flags=re.S)
    s = re.sub(r'clean\.css\?v=\d+', 'clean.css?v=89', s)
    if s != orig:
        open(p, 'w', encoding='utf-8').write(s); paths.append(p); removed.append(p)
print('F3 scene removed from', len(removed), 'pages:', removed)

# checklist note
cl = open('CHECKLIST-2026-12-22-night.md', encoding='utf-8').read()
note = '- [x] v89：Q01 场景 F3 图换 Q01 不锈钢客厅场景；整机运行图 contain 不裁底部屏显；参数改宽表双列并排；主图旁加简介+卖点+联系入口；F3 场景图从非 F3 详情页（A系列/AS19/EQD/M6/9配件×3语）撤下\n'
if 'v89' not in cl:
    open('CHECKLIST-2026-12-22-night.md', 'w', encoding='utf-8').write(cl + note)

paths = list(dict.fromkeys(paths))
open('/tmp/v89-paths.txt', 'wb').write(b'\0'.join(x.encode() for x in paths +
    ['assets/css/clean.css', 'build-v89.py', 'CHECKLIST-2026-12-22-night.md']) + b'\0')
print(len(paths), 'files to push')
