#!/usr/bin/env python3
# v88 Q01 detail template (Haier structure + Apple flow) zh/en/ru + component specs + heat pump image
from PIL import Image
import base64, io, re

# heat pump real image -> svg
im = Image.open('/tmp/media-generation-edit-this-heat-pump-photo-only-0-6e4ec0b5-c54b-43bd-a680-a9c20b22f9dd.webp').convert('RGB')
im.thumbnail((1000,1000)); buf=io.BytesIO(); im.save(buf,'WEBP',quality=85)
b64=base64.b64encode(buf.getvalue()).decode()
open('assets/img/heat-pump/hp-real-aolary.svg','w').write(
 f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" href="data:image/webp;base64,{b64}"/></svg>')
print('hp-real-aolary',im.size)

# clean.css detail template
css=open('assets/css/clean.css',encoding='utf-8').read()
if 'v88 detail template' not in css:
    css+="""
/* v88 detail template: Haier structure + Apple flow */
.detail{max-width:1180px;margin:0 auto;padding:0 24px}
.d-crumb{color:#64748B;font-size:14px;padding:22px 0 0}
.d-head{text-align:center;padding:36px 0 8px}
.d-head .eyebrow{color:#004986}
.d-head h1{font-size:64px;margin:8px 0 4px}
.d-head .sub{font-size:22px;margin:0}
.d-hero{text-align:center;padding:28px 0 8px}
.d-hero img{max-height:620px;width:auto;max-width:100%;margin:0 auto;object-fit:contain}
.d-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;max-width:980px;margin:36px auto;padding:28px 0;border-top:1px solid #E6EBF0;border-bottom:1px solid #E6EBF0;text-align:center}
.d-stats b{font-size:34px;color:#004986;display:block}
.d-stats span{color:#64748B;font-size:14px}
.d-sec{padding:64px 0}
.d-sec h2{text-align:center;font-size:36px}
.d-sec .lead{text-align:center;color:#64748B;max-width:760px;margin:0 auto 30px;font-size:17px;line-height:1.7}
.d-fig{text-align:center;margin:0 auto}
.d-fig img{margin:0 auto;border-radius:16px;max-width:100%}
.d-fig figcaption{color:#64748B;font-size:15px;margin-top:14px;line-height:1.65}
.d-scene img{width:100%;height:520px;object-fit:cover}
.d-feats{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;max-width:980px;margin:0 auto}
.d-feat{background:#F5F7FA;border-radius:16px;padding:24px;text-align:center;font-weight:700}
.d-spec{width:min(560px,92vw);margin:24px auto;font-size:15px}
.d-spec td{padding:11px 14px}
.d-spec td:first-child{color:#64748B;width:42%}
.d-cta{text-align:center;padding:56px 0 72px}
.reveal{opacity:0;transform:translateY(26px);transition:opacity .8s cubic-bezier(.22,.61,.36,1),transform .8s cubic-bezier(.22,.61,.36,1)}
.reveal.in{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){.reveal{opacity:1!important;transform:none!important;transition:none!important}}
@media(max-width:700px){.d-head h1{font-size:44px}.d-stats{grid-template-columns:1fr 1fr}.d-feats{grid-template-columns:1fr 1fr}.d-scene img{height:320px}.d-sec{padding:44px 0}}
"""
    open('assets/css/clean.css','w',encoding='utf-8').write(css); print('clean css v88')

D={
 'zh':dict(path='zh/products/c9-pro.html',pre='../../',home='../../zh/index.html',back='boilers.html',back_t='← 冷凝壁挂炉',
   nav=[('壁挂炉','../../zh/products/boilers.html'),('热泵','../../zh/products/heat-pumps.html'),('配件','../../zh/components.html'),('技术','../../zh/technology.html'),('工厂','../../zh/factory.html'),('合作','../../zh/dealers.html'),('联系','../../zh/contact.html')],
   eyebrow='全预混冷凝壁挂炉',sub='先混合，再燃烧。热量用足，温暖到家。',
   stats=[('108%','热效率（LHV）'),('24–32 kW','额定热输入'),('≤30','NOx'),('±0.5°C','精准控温')],
   scene_h='在家感受到的温暖',scene_p='客厅采暖与生活热水，一台 Q01 全包。',
   unit_h='整机运行，一眼看清',unit_p='预混气路、燃烧与冷凝换热、循环与压力管理、控制与状态反馈，在同一台设备内协同运行。',
   op_h='全预混冷凝，运行过程可见',op_p='预混燃烧产生热量，水路隔壁吸热，烟气与冷凝水分别排出。燃烧路径：空气+燃气 → 预混 → 燃烧 → 气侧换热 → 排烟；采暖水路：回水 → 换热器水侧 → 供水。',
   core_h='冷凝核心，把余热留下',core_p='燃烧器建立热源，换热面分隔传热，低温回水利于冷凝，凝结排水独立处理。',
   feat_h='技术特点',feats=['全预混燃烧','冷凝回收潜热','格兰富循环水泵','多重安全保护'],
   spec_h='技术参数',cta='咨询 Q01 报价',
   specs=[('型号','LL1GBQ24 / LL1GBQ28 / LL1GBQ32'),('额定热输入','24 / 28 / 32 kW'),('热效率（LHV）','108%'),('NOx','≤30'),
          ('参考供暖面积','80–150 / 150–190 / 190–230 ㎡'),('产热水率 ΔT30K','10 / 11.8 / 13.4 kg/min'),
          ('采暖温度','暖气片 30–80℃ · 地暖 30–60℃'),('生活热水温度','30–60℃'),('膨胀水箱','5 / 5 / 7 L'),
          ('循环水泵','GRUNDFOS'),('燃气压力','天然气 1500–3000 Pa'),('采暖最高水压','0.3 MPa'),
          ('生活热水水压','0.02–0.6 MPa'),('尺寸 / 净重','按型号参数表确认')]),
 'en':dict(path='products/c9-pro.html',pre='../',home='../index.html',back='boilers.html',back_t='← Condensing Boilers',
   nav=[('Boilers','../products/boilers.html'),('Heat Pumps','../products/heat-pumps.html'),('Components','../components.html'),('Technology','../technology.html'),('Factory','../factory.html'),('Partners','../dealers.html'),('Contact','../contact.html')],
   eyebrow='Full-Premix Condensing Boiler',sub='Mix first, then burn. Every bit of heat, home.',
   stats=[('108%','Efficiency (LHV)'),('24–32 kW','Rated heat input'),('≤30','NOx'),('±0.5°C','Precise control')],
   scene_h='Warmth you can feel at home',scene_p='Living-room heating and domestic hot water from one Q01.',
   unit_h='The whole unit, at a glance',unit_p='Premix gas path, combustion and condensing exchange, circulation and pressure management, control and status feedback — working together in one unit.',
   op_h='Full-premix condensing, visible in operation',op_p='Premix combustion makes the heat, the water circuit absorbs it through the wall, flue gas and condensate leave separately.',
   core_h='Condensing core — keeping the waste heat',core_p='Burner heat source, separated heat-transfer surface, low return temperature for condensing, independent condensate drainage.',
   feat_h='Technical Features',feats=['Full-premix combustion','Condensing latent-heat recovery','GRUNDFOS circulation pump','Multiple safety protections'],
   spec_h='Specifications',cta='Ask for a Q01 quote',
   specs=[('Models','LL1GBQ24 / LL1GBQ28 / LL1GBQ32'),('Rated heat input','24 / 28 / 32 kW'),('Efficiency (LHV)','108%'),('NOx','≤30'),
          ('Heating area','80–150 / 150–190 / 190–230 m²'),('Hot water ΔT30K','10 / 11.8 / 13.4 kg/min'),
          ('Heating temperature','Radiators 30–80°C · Underfloor 30–60°C'),('Hot water temperature','30–60°C'),('Expansion vessel','5 / 5 / 7 L'),
          ('Circulation pump','GRUNDFOS'),('Gas pressure','Natural gas 1500–3000 Pa'),('Max heating pressure','0.3 MPa'),
          ('Hot water pressure','0.02–0.6 MPa'),('Dimensions / weight','Confirmed by model datasheet')]),
 'ru':dict(path='ru/products/c9-pro.html',pre='../../',home='../../ru/index.html',back='boilers.html',back_t='← Конденсационные котлы',
   nav=[('Котлы','../../ru/products/boilers.html'),('Тепловые насосы','../../ru/products/heat-pumps.html'),('Компоненты','../../ru/components.html'),('Технологии','../../ru/technology.html'),('Завод','../../ru/factory.html'),('Партнёрам','../../ru/dealers.html'),('Контакты','../../ru/contact.html')],
   eyebrow='Конденсационный котёл с полным смешением',sub='Сначала смешение, затем горение. Всё тепло — домой.',
   stats=[('108%','КПД (LHV)'),('24–32 кВт','Номинальная мощность'),('≤30','NOx'),('±0,5°C','Точное управление')],
   scene_h='Тепло, которое чувствуется дома',scene_p='Отопление гостиной и горячая вода — от одного Q01.',
   unit_h='Весь котёл — одним взглядом',unit_p='Газовый тракт смешения, горение и конденсационный теплообмен, циркуляция и управление давлением, контроль и обратная связь.',
   op_h='Полное смешение и конденсация в работе',op_p='Горение смеси создаёт тепло, водяной контур поглощает его через стенку, дымовые газы и конденсат отводятся раздельно.',
   core_h='Конденсационное ядро — тепло остаётся',core_p='Горелка, разделённая поверхность теплообмена, низкая обратка для конденсации, независимый отвод конденсата.',
   feat_h='Технические особенности',feats=['Полное предварительное смешение','Возврат скрытой теплоты','Насос GRUNDFOS','Многоуровневая защита'],
   spec_h='Технические характеристики',cta='Запросить цену Q01',
   specs=[('Модели','LL1GBQ24 / LL1GBQ28 / LL1GBQ32'),('Номинальная мощность','24 / 28 / 32 кВт'),('КПД (LHV)','108%'),('NOx','≤30'),
          ('Площадь отопления','80–150 / 150–190 / 190–230 м²'),('Горячая вода ΔT30K','10 / 11,8 / 13,4 кг/мин'),
          ('Температура отопления','Радиаторы 30–80°C · Тёплый пол 30–60°C'),('Температура горячей воды','30–60°C'),('Расширительный бак','5 / 5 / 7 л'),
          ('Циркуляционный насос','GRUNDFOS'),('Давление газа','Природный газ 1500–3000 Па'),('Макс. давление отопления','0,3 МПа'),
          ('Давление горячей воды','0,02–0,6 МПа'),('Размеры / вес','По паспорту модели')]),
}
paths=[]
for lang,d in D.items():
    pre=d['pre']
    nav=''.join(f'<a href="{h}">{t}</a>' for t,h in d['nav'])
    stats=''.join(f'<div><b>{v}</b><span>{k}</span></div>' for v,k in d['stats'])
    feats=''.join(f'<div class="d-feat">{f}</div>' for f in d['feats'])
    specs=''.join(f'<tr><td>{k}</td><td>{v}</td></tr>' for k,v in d['specs'])
    html=f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Q01 | Aolary</title><link rel="stylesheet" href="{pre}assets/css/clean.css?v=88"></head><body>
<header><div class="wrap nav"><a class="logo" href="{d['home']}"><img src="{pre}assets/img/aolary-wordmark-blue.png" alt="Aolary"></a>
<nav>{nav}</nav><span class="lang"><a href="{pre}products/c9-pro.html">EN</a><a href="{pre}zh/products/c9-pro.html">中文</a><a href="{pre}ru/products/c9-pro.html">RU</a></span></div></header>
<main class="detail">
<div class="d-crumb"><a href="{d['back']}">{d['back_t']}</a></div>
<div class="d-head"><div class="eyebrow">{d['eyebrow']}</div><h1>Q01</h1><p class="sub">{d['sub']}</p></div>
<div class="d-hero"><img src="{pre}assets/img/catalog-hd/q01.svg" alt="Aolary Q01"></div>
<div class="d-stats">{stats}</div>
<section class="d-sec"><h2>{d['scene_h']}</h2><p class="lead">{d['scene_p']}</p>
<figure class="d-fig d-scene"><img src="{pre}assets/img/scene-gen/boiler-living.svg" alt="{d['scene_h']}" loading="lazy"></figure></section>
<section class="d-sec"><h2>{d['unit_h']}</h2><p class="lead">{d['unit_p']}</p>
<figure class="d-fig"><img src="{pre}assets/img/tech/q01-unit-operation.svg" alt="{d['unit_h']}" loading="lazy" style="max-height:760px"></figure></section>
<section class="d-sec"><h2>{d['op_h']}</h2><p class="lead">{d['op_p']}</p>
<figure class="d-fig"><img src="{pre}assets/img/tech/premix-operation-annotated.svg" alt="{d['op_h']}" loading="lazy"></figure></section>
<section class="d-sec"><h2>{d['core_h']}</h2><p class="lead">{d['core_p']}</p>
<figure class="d-fig"><img src="{pre}assets/img/tech/premix-core-exploded.svg" alt="{d['core_h']}" loading="lazy" style="max-height:640px"></figure></section>
<section class="d-sec"><h2>{d['feat_h']}</h2><div class="d-feats">{feats}</div></section>
<section class="d-sec"><h2>{d['spec_h']}</h2><table class="d-spec">{specs}</table></section>
<div class="d-cta"><a class="btn" href="https://wa.me/8618923280374">WhatsApp +86 189 2328 0374</a>
<a class="btn ghost" style="border-color:#004986;color:#004986" href="mailto:savannah.chang@aolarytech.com">savannah.chang@aolarytech.com</a></div>
</main>
<footer><div class="wrap foot"><div><b>Aolary</b><br>Foshan, Guangdong, China</div>
<div>savannah.chang@aolarytech.com<br>WhatsApp +86 18923280374</div><div>© Aolary</div></div></footer>
<script src="{pre}assets/js/site.js?v=87" defer></script>
</body></html>"""
    open(d['path'],'w',encoding='utf-8').write(html); paths.append(d['path']); print(d['path'],'Q01 template')

# component specs: fill verified, others quote-confirm note
NOTE={'':'Confirmed by model at quotation','zh/':'按型号报价确认','ru/':'Подтверждается по модели при расчёте цены'}
PUMP={'':'GRUNDFOS UPS15-50 · 230V 50Hz · 45/70/95 W (3 speeds) · IP44 · Max 0.3 MPa',
      'zh/':'GRUNDFOS UPS15-50 · 230V 50Hz · 45/70/95W 三档 · IP44 · 最高 0.3MPa',
      'ru/':'GRUNDFOS UPS15-50 · 230В 50Гц · 45/70/95 Вт (3 скорости) · IP44 · макс. 0,3 МПа'}
import glob
for lang,note in NOTE.items():
  for p in glob.glob(lang+'components/*.html'):
    s=open(p,encoding='utf-8').read(); orig=s
    s=s.replace('<td>—</td>',f'<td>{note}</td>')
    if p.endswith('pump.html'):
        # first spec row gets verified pump data
        s=s.replace(f'<td>{note}</td>',f'<td>{PUMP[lang]}</td>',1)
    s=re.sub(r'clean\.css\?v=\d+','clean.css?v=88',s)
    if s!=orig: open(p,'w',encoding='utf-8').write(s); paths.append(p)
print('component specs filled')

# heat pump real image: heat-pumps listing + hp-60 detail main image
for lang in ['','zh/','ru/']:
  for page in ['products/heat-pumps.html','products/heat-pump-60hp.html']:
    p=lang+page
    try: s=open(p,encoding='utf-8').read()
    except FileNotFoundError: print(p,'missing'); continue
    orig=s
    s=re.sub(r'heat-pump/hp-60-v2\.svg','heat-pump/hp-real-aolary.svg',s)
    if page.endswith('heat-pumps.html') and 'hp-real-aolary' not in s:
        pre='../' if lang=='' else '../../'
        fig=f'<figure class="d-fig" style="text-align:center"><img src="{pre}assets/img/heat-pump/hp-real-aolary.svg" alt="Aolary heat pump" loading="lazy" style="max-height:640px;margin:0 auto;border-radius:16px"></figure>'
        s=s.replace('</main>',fig+'</main>',1) if '</main>' in s else s.replace('<footer',fig+'<footer',1)
    s=re.sub(r'clean\.css\?v=\d+','clean.css?v=88',s)
    if s!=orig: open(p,'w',encoding='utf-8').write(s); paths.append(p); print(p,'hp real')

paths=list(dict.fromkeys(paths))
open('/tmp/v88-paths.txt','wb').write(b'\0'.join(x.encode() for x in paths+[
 'assets/css/clean.css','assets/img/heat-pump/hp-real-aolary.svg','build-v88-q01.py','CHECKLIST-2026-12-22-night.md'])+b'\0')
print(len(paths),'files')
