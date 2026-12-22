#!/usr/bin/env python3
# V17: technology center - 30 topics x3 langs, diagrams, internal photos; then mega-menu fix
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B='#004986'; N='#0C1C30'; G='#64748B'; S='#DCE3E9'; BG='#F4F6F8'; OR='#E86A17'; RD='#C0392B'; GN='#1E7A4C'
def svg(name, inner):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" font-family="Inter,Arial,sans-serif"><rect width="1200" height="675" fill="{N}"/><g stroke="{S}" stroke-width="1" opacity=".25">' + ''.join(f'<path d="M{x} 0V675"/>' for x in range(100,1200,100)) + ''.join(f'<path d="M0 {y}H1200"/>' for y in range(100,675,100)) + '</g>' + inner + '</svg>'
    open(f'assets/img/tech/{name}.svg','w').write(s)
def box(x,y,w,h,t,sub='',c=B):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#12283F" stroke="{c}" stroke-width="2.5"/><text x="{x+w/2}" y="{y+h/2-4}" fill="#fff" font-size="27" font-weight="700" text-anchor="middle">{t}</text>' + (f'<text x="{x+w/2}" y="{y+h/2+30}" fill="#9FB3C8" font-size="19" text-anchor="middle">{sub}</text>' if sub else '')
def arr(x1,y1,x2,y2,c=OR):
    return f'<path d="M{x1} {y1}H{x2}" stroke="{c}" stroke-width="5" fill="none"/><path d="M{x2} {y2}l-18-10v20z" fill="{c}"/>'
# combustion flow
svg('combustion', box(60,270,200,130,'FAN','air')+box(340,270,220,130,'GAS VALVE','metered gas')+box(640,270,220,130,'MIXER','air + gas')+box(940,240,200,190,'BURNER','flame',OR)+arr(260,335,335,335)+arr(560,335,635,335)+arr(860,335,935,335)
 + f'<path d="M1040 240c-40-70 30-90 0-160 55 55 70 110 0 160z" fill="{OR}" opacity=".9"/><text x="600" y="120" fill="#fff" font-size="40" font-weight="800" text-anchor="middle">Combustion System</text><text x="600" y="560" fill="#9FB3C8" font-size="23" text-anchor="middle">Air–gas ratio controlled across the modulation range</text>')
# heat exchange counterflow
fins=''.join(f'<path d="M{330+i*55} 190v300" stroke="{S}" stroke-width="7"/>' for i in range(11))
svg('heat', f'<text x="600" y="110" fill="#fff" font-size="40" font-weight="800" text-anchor="middle">Heat Exchange</text><rect x="300" y="170" width="600" height="340" rx="14" fill="#12283F" stroke="{B}" stroke-width="3"/>{fins}'
 + f'<path d="M120 260h760" stroke="{OR}" stroke-width="8"/><path d="M880 260l-26-14v28z" fill="{OR}"/><text x="150" y="235" fill="{OR}" font-size="25" font-weight="700">Flue gas →</text>'
 + f'<path d="M1080 430H320" stroke="#3FA7D6" stroke-width="8"/><path d="M320 430l26-14v28z" fill="#3FA7D6"/><text x="880" y="480" fill="#3FA7D6" font-size="25" font-weight="700">← Heated water</text><text x="600" y="590" fill="#9FB3C8" font-size="23" text-anchor="middle">Counter-flow: maximum temperature difference, maximum recovery</text>')
# hydraulic pump curve
svg('hydraulic', f'<text x="600" y="100" fill="#fff" font-size="40" font-weight="800" text-anchor="middle">Pump &amp; System Curve</text><path d="M220 540V160M220 540h760" stroke="#fff" stroke-width="4"/>'
 + f'<path d="M240 200C480 210 760 320 960 500" stroke="#3FA7D6" stroke-width="7" fill="none"/><path d="M240 530C500 520 760 400 950 210" stroke="{OR}" stroke-width="7" fill="none"/>'
 + f'<circle cx="640" cy="375" r="16" fill="#fff"/><path d="M640 375V540M640 375H220" stroke="{S}" stroke-dasharray="8 8" stroke-width="3"/>'
 + f'<text x="760" y="300" fill="#3FA7D6" font-size="26" font-weight="700">Pump curve</text><text x="700" y="470" fill="{OR}" font-size="26" font-weight="700">System resistance</text><text x="665" y="360" fill="#fff" font-size="24" font-weight="700">Duty point</text><text x="150" y="180" fill="#9FB3C8" font-size="22">Head</text><text x="900" y="585" fill="#9FB3C8" font-size="22">Flow</text>')
# control loop
svg('control', f'<text x="600" y="100" fill="#fff" font-size="40" font-weight="800" text-anchor="middle">Closed-Loop Control</text>'
 + box(80,270,220,130,'SENSOR','temperature')+box(390,270,240,130,'CONTROLLER','PID logic')+box(720,270,200,130,'ACTUATOR','valve · fan · pump')+box(980,270,160,130,'ROOM','comfort',GN)
 + arr(300,335,385,335)+arr(630,335,715,335)+arr(920,335,975,335)
 + f'<path d="M1060 400v110H190V405" stroke="{GN}" stroke-width="5" fill="none" stroke-dasharray="12 9"/><path d="M190 405l-11 20h22z" fill="{GN}"/><text x="620" y="555" fill="{GN}" font-size="24" font-weight="700" text-anchor="middle">Feedback: measure → compare → adjust</text>')
# safety layers
rows=''.join(box(300,150+i*95,600,72,t,'',c) for i,(t,c) in enumerate([('Flame supervision',OR),('Overheat cut-out',RD),('Flue / fan monitoring',B),('Frost protection',GN)]))
svg('safety', f'<text x="600" y="95" fill="#fff" font-size="40" font-weight="800" text-anchor="middle">Layered Safety</text>'+rows+f'<text x="600" y="600" fill="#9FB3C8" font-size="23" text-anchor="middle">Independent protections — one fault must not defeat the system</text>')
# heat pump cycle
svg('heatpump', f'<text x="600" y="95" fill="#fff" font-size="40" font-weight="800" text-anchor="middle">Heat Pump Cycle</text>'
 + box(150,180,300,120,'EVAPORATOR','absorbs outdoor heat')+box(750,180,300,120,'COMPRESSOR','raises pressure',OR)+box(750,430,300,120,'CONDENSER','releases heat to water',RD)+box(150,430,300,120,'EXPANSION','pressure drops',GN)
 + arr(450,240,745,240)+f'<path d="M900 300v125" stroke="{OR}" stroke-width="5"/><path d="M900 430l-10-18h20z" fill="{OR}"/>'
 + f'<path d="M750 490H455" stroke="{OR}" stroke-width="5"/><path d="M455 490l18-10v20z" fill="{OR}"/><path d="M300 430V305" stroke="{OR}" stroke-width="5"/><path d="M300 305l-10 18h20z" fill="{OR}"/>'
 + f'<text x="600" y="375" fill="#9FB3C8" font-size="24" text-anchor="middle">Move heat — do not make it</text>')

# ---- data ----
DATA={}
for i in (1,2,3):
    DATA.update(json.load(open(f'tech-data-{i}.json',encoding='utf-8')))
GROUPS=[
 ('combustion',{'en':'Combustion Engineering','ru':'Инженерия горения','zh':'燃烧工程'},['atmospheric-combustion','full-premix','modulation','low-nox','ignition-stability','combustion-acoustics']),
 ('heat',{'en':'Heat Transfer Engineering','ru':'Теплообмен','zh':'换热工程'},['copper-fin-tube','plate-heat-exchange','condensing','secondary-condensing','corrosion-scaling']),
 ('hydraulic',{'en':'Hydraulic Engineering','ru':'Гидравлика','zh':'水力工程'},['pump-performance','hydraulic-balancing','system-resistance','flow-matching','bypass-system']),
 ('control',{'en':'Control Engineering','ru':'Управление','zh':'控制工程'},['temperature-control','load-response','weather-compensation','fault-diagnostics','remote-control']),
 ('safety',{'en':'Safety Engineering','ru':'Безопасность','zh':'安全工程'},['combustion-safety','overheat-protection','flue-monitoring','frost-protection']),
 ('heatpump',{'en':'Heat Pump Engineering','ru':'Тепловые насосы','zh':'热泵工程'},['refrigeration-cycle','low-ambient-heating','inverter-control','cop-scop','defrost']),
]
# real internal / component photo per topic (existing deployed svg)
IMG={
 'atmospheric-combustion':'components-codex/burner.svg','full-premix':'internal-condensing.svg','modulation':'components-codex/gas-valve.svg',
 'low-nox':'flue-gas-test.svg','ignition-stability':'components-codex/burner.svg','combustion-acoustics':'components-codex/fan.svg',
 'copper-fin-tube':'components-codex/heat-exchanger.svg','plate-heat-exchange':'components-codex/plate-exchanger.svg',
 'condensing':'components-codex/condensing-exchanger.svg','secondary-condensing':'internal-condensing.svg','corrosion-scaling':'mac-hd/exchanger.svg',
 'pump-performance':'components-codex/pump.svg','hydraulic-balancing':'internal-layout.svg','system-resistance':'components-codex/pump.svg',
 'flow-matching':'mac-hd/pump.svg','bypass-system':'internal-real.svg',
 'temperature-control':'control-display.svg','load-response':'control-real.svg','weather-compensation':'control-display.svg',
 'fault-diagnostics':'control-real.svg','remote-control':'control-display.svg',
 'combustion-safety':'testing-bench.svg','overheat-protection':'internal-real.svg','flue-monitoring':'flue-gas-test.svg','frost-protection':'internal-layout.svg',
 'refrigeration-cycle':'heat-pump/hp-6-v2.svg','low-ambient-heating':'scene/house-snow.svg','inverter-control':'heat-pump/hp-6-v2.svg',
 'cop-scop':'heat-pump/hp-60-v2.svg','defrost':'scene/heat-pump-site.svg',
}
REL={'combustion':('products/c9-pro.html','Q01'),'heat':('products/c7.html','C7'),'hydraulic':('components/pump.html','Pump'),
     'control':('components/control.html','Control'),'safety':('products/a-series.html','A Series'),'heatpump':('products/heat-pumps.html','Heat Pumps')}
UI={
 'en':dict(eyebrow='AOLARY TECHNOLOGY',h1='Understand heat. Engineer performance.',sub='The science and engineering behind modern heating — every topic explained in depth: principle, structure, engineering value, parameter basis and customer benefit. Industry principles are distinguished from Aolary product capability throughout.',
   secs=['How it works','Structure & key components','Engineering value','Parameter basis','Customer benefit','Limits & applicability'],
   diagram='Engineering diagram',photo='Inside the product',related='Related product',quote='Request a Quote',back='← Technology Centre',more='Read in depth →',
   note='Parameters are published per model with test conditions. Values not yet verified for a specific model are confirmed before quotation — never assumed.'),
 'ru':dict(eyebrow='ТЕХНОЛОГИИ AOLARY',h1='Понимать тепло. Проектировать результат.',sub='Наука и инженерия современного отопления — каждая тема подробно: принцип, конструкция, инженерная ценность, основа параметров и польза для клиента. Общие принципы отрасли отделены от возможностей продукции Aolary.',
   secs=['Принцип работы','Конструкция и ключевые узлы','Инженерная ценность','Основа параметров','Польза для клиента','Ограничения и применимость'],
   diagram='Инженерная схема',photo='Внутри изделия',related='Связанный продукт',quote='Запросить цену',back='← Центр технологий',more='Читать подробно →',
   note='Параметры публикуются по моделям с указанием условий испытаний. Значения, не подтверждённые для конкретной модели, уточняются перед коммерческим предложением.'),
 'zh':dict(eyebrow='AOLARY TECHNOLOGY',h1='理解热量，工程性能。',sub='现代采暖背后的科学与工程——每一项技术讲透：原理、结构、工程价值、参数依据与客户收益。全站区分行业通用原理与Aolary具体产品能力。',
   secs=['工作原理','结构与核心部件','工程价值','参数依据','客户收益','限制与适用条件'],
   diagram='技术示意图',photo='产品内部',related='相关产品',quote='获取报价',back='← 技术中心',more='深入了解 →',
   note='参数按型号发布并注明测试条件；具体型号未核实的值在报价前确认，不作假设。'),
}
LANGS={'en':('','../'),'ru':('ru/','../../'),'zh':('zh/','../../')}
changed=set()
def shell(lang,title,desc,path_rel,main,depth):
    # reuse existing page shell: header/footer from current technology page of that lang
    dirp,_=LANGS[lang]
    tpl=open(f'{dirp}technology.html',encoding='utf-8').read()
    head=tpl.split('<main>')[0]; tail='</main>'+tpl.split('</main>')[1]
    pre='../'*depth
    head=re.sub(r'<title>.*?</title>',f'<title>{title} | Aolary</title>',head)
    head=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',head)
    head=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="https://aolarytech.com/{dirp}{path_rel}">',head)
    # fix relative links for depth: existing shell is depth1 (../) for ru/zh, depth0 en
    base=1 if lang!='en' else 0
    if depth!=base:
        head=head.replace('../','@@').replace('@@'*0,'')
        # simpler: rebuild prefix swaps
    return head,tail
# Build shells from existing detail page (depth2 ru/zh, depth1 en) and index (depth1/0)
def get_shell(lang,detail):
    dirp,_=LANGS[lang]
    src=f'{dirp}technology/full-premix.html' if detail else f'{dirp}technology.html'
    tpl=open(src,encoding='utf-8').read()
    return tpl.split('<main>')[0], '</main>'+tpl.split('</main>')[1]
def fix_head(head,lang,title,desc,rel):
    dirp,_=LANGS[lang]
    head=re.sub(r'<title>.*?</title>',f'<title>{title} | Aolary</title>',head)
    head=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',head)
    head=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="https://aolarytech.com/{dirp}{rel}">',head)
    # lang switcher targets
    for l,(d,_) in LANGS.items():
        head=re.sub(rf'(<option value=")[^"]*("{" selected" if l==lang else ""}>{ {"en":"English","ru":"Русский","zh":"中文"}[l]})',
                    lambda m,d=d: m.group(1)+('../'*(2 if lang!='en' else 1))+d+rel+m.group(2),head)
    return head

for lang,(dirp,_) in LANGS.items():
    u=UI[lang]; pre='../../' if lang!='en' else '../'
    # detail pages
    for gslug,gname,topics in GROUPS:
        for slug in topics:
            d=DATA[slug][lang]
            head,tail=get_shell(lang,True)
            head=fix_head(head,lang,d['t'],d['intro'][:150],f'technology/{slug}.html')
            secs=''.join(f'<h2>{i+1}. {u["secs"][i]}</h2><p>{d[k]}</p>' for i,k in enumerate(['principle','structure','value','params','benefit','limits']))
            rel,relname=REL[gslug]
            main=(f'<main><section class="sec top scene-lab"><div class="wrap"><div class="eyebrow">{u["eyebrow"]} · {gname[lang]}</div>'
              f'<h1 class="h1">{d["t"]}</h1><p class="sub">{d["intro"]}</p></div></section>'
              f'<section class="sec"><div class="wrap"><div class="split" style="align-items:start"><div class="article" style="max-width:none">{secs}'
              f'<p class="note">{u["note"]}</p><div class="cta left"><a class="btn" href="{pre}{dirp}contact.html#inquiry">{u["quote"]}</a>'
              f'<a class="btn ghost" href="{pre}{dirp}{rel}">{u["related"]}: {relname}</a>'
              f'<a class="btn ghost" href="{pre}{dirp}technology.html">{u["back"]}</a></div></div>'
              f'<div><figure style="margin:0 0 24px"><img src="{pre}assets/img/tech/{gslug}.svg" alt="{d["t"]}" style="width:100%;border-radius:12px"><figcaption style="color:#64748B;font-size:14px;margin-top:8px">{u["diagram"]} · {gname[lang]}</figcaption></figure>'
              f'<figure style="margin:0"><img src="{pre}assets/img/{IMG[slug]}" alt="{d["t"]}" style="width:100%;border-radius:12px;background:#F4F6F8"><figcaption style="color:#64748B;font-size:14px;margin-top:8px">{u["photo"]}</figcaption></figure></div>'
              f'</div></div></section>')
            out=f'{dirp}technology/{slug}.html'
            open(out,'w',encoding='utf-8').write(head+main+tail); changed.add(out)
    # index page: all clickable with intro
    head,tail=get_shell(lang,False)
    head=fix_head(head,lang,{'en':'Technology','ru':'Технологии','zh':'技术中心'}[lang],u['sub'][:150],'technology.html')
    cards=''
    for gslug,gname,topics in GROUPS:
        links=''.join(f'<a href="{dirp and "../"+dirp or ""}technology/{s}.html">{DATA[s][lang]["t"]} →</a>' for s in topics)
        cards+=(f'<div class="feat"><img src="{("../" if lang!="en" else "")}assets/img/tech/{gslug}.svg" alt="{gname[lang]}" style="width:100%;border-radius:10px;margin-bottom:16px">'
                f'<h3>{gname[lang]}</h3>{links}</div>')
    main=(f'<main><section class="sec top scene-lab"><div class="wrap"><div class="eyebrow">{u["eyebrow"]}</div>'
          f'<h1 class="h1">{u["h1"]}</h1><p class="sub">{u["sub"]}</p></div></section>'
          f'<section class="sec"><div class="wrap"><div class="dir6">{cards}</div></div></section>')
    out=f'{dirp}technology.html'
    open(out,'w',encoding='utf-8').write(head+main+tail); changed.add(out)
for g,_,_ in GROUPS: changed.add(f'assets/img/tech/{g}.svg')
# sitemap
s=open('sitemap.xml').read()
for lang,(dirp,_) in LANGS.items():
    for _,_,topics in GROUPS:
        for slug in topics:
            url=f'https://aolarytech.com/{dirp}technology/{slug}.html'
            if url not in s: s=s.replace('</urlset>',f'<url><loc>{url}</loc></url></urlset>')
open('sitemap.xml','w').write(s); changed.add('sitemap.xml'); changed.add('build-v17-tech.py')
open('/tmp/v17-changed.txt','w').write('\n'.join(sorted(changed)))
print('changed',len(changed))
