#!/usr/bin/env python3
# v92: AS16/AS19 full detail + missing MAX-AS18/BH1/AS06/H06/H06B (catalog 11 series complete)
import os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))

MODELS = {
 'as16': dict(name='AS16', img='as16',
   zh=dict(sub='AS16 · 舒适两用系列 · 采暖 / 生活热水', items=[('清晰界面，操作从容','温度与功能集中呈现，减少查看与调节的繁琐。'),('多样配置，适配需求','板换、套管与控制配置按需选择，衔接不同用户与采购需求。'),('居家温暖，工程之选','住宅供暖、标准供货与项目配套，共享成熟两用平台的选择。')], feats=['多点恒温传感器','水温波动 ±1℃','45dB 轻音','板换 / 套管可选']),
   en=dict(sub='AS16 · Comfort Combi Series · Heating / Hot Water', items=[('Clear interface, calm operation','Temperature and functions presented together, less fuss in viewing and adjusting.'),('Varied configurations','Plate, coaxial and control configurations chosen to need.'),('Home warmth, project choice','Home heating, standard supply and project matching on one mature combi platform.')], feats=['Multi-point temperature sensing','Water temperature ±1°C','45 dB quiet operation','Plate / coaxial options']),
   ru=dict(sub='AS16 · Комфортная двухконтурная серия · Отопление / ГВС', items=[('Понятный интерфейс','Температура и функции показаны вместе — меньше суеты при настройке.'),('Разнообразие конфигураций','Пластинчатая, коаксиальная и управляющая конфигурации по потребности.'),('Тепло дома, выбор проектов','Домашнее отопление и проекты на одной зрелой платформе.')], feats=['Многоточечные датчики температуры','Температура воды ±1°C','Тихая работа 45 дБ','Пластинчатый / коаксиальный варианты'])),
 'as19': dict(name='AS19', img='as19',
   zh=dict(sub='AS19 · 横屏两用系列 · 采暖 / 生活热水', items=[('横屏显示，清晰直观','黑色横屏集中呈现温度与状态，日常查看更清楚。'),('采暖热水两用','一台设备承接供暖与日常热水，让温暖贯穿居家生活。'),('简洁外观，灵活配套','简洁白色机身配合多档功率，兼顾居家搭配与渠道选品。')], feats=['黑色横屏显示','多点恒温传感器','水温波动 ±1℃','45dB 轻音']),
   en=dict(sub='AS19 · Wide-Screen Combi Series · Heating / Hot Water', items=[('Wide-screen display, clear at a glance','The black wide screen presents temperature and status together.'),('Heating and hot water in one','One unit carries heating and daily hot water through home life.'),('Clean look, flexible matching','A clean white body with many power grades for home and channel.')], feats=['Black wide-screen display','Multi-point temperature sensing','Water temperature ±1°C','45 dB quiet operation']),
   ru=dict(sub='AS19 · Двухконтурная серия с широким экраном · Отопление / ГВС', items=[('Широкий экран, всё наглядно','Чёрный широкий экран показывает температуру и состояние вместе.'),('Отопление и горячая вода в одном','Один котёл несёт отопление и повседневную горячую воду.'),('Чистый вид, гибкий подбор','Чистый белый корпус и много ступеней мощности.')], feats=['Чёрный широкий экран','Многоточечные датчики температуры','Температура воды ±1°C','Тихая работа 45 дБ'])),
 'max-as18': dict(name='MAX-AS18', img='max-as18',
   zh=dict(sub='MAX-AS18 · 智控两用系列 · 采暖 / 生活热水', items=[('宽屏 LED，物联网智控','远程调温与状态查看，采暖管理更主动。'),('无氧铜主换热器','不锈钢燃烧器与分段燃烧，传热与燃烧协同。'),('62 重安全防护','变频风机与水泵配合，运行更平稳。')], feats=['宽屏 LED 显示','物联网远程调温','无氧铜主换热器','62 重安全防护']),
   en=dict(sub='MAX-AS18 · Smart Combi Series · Heating / Hot Water', items=[('Wide LED screen, IoT control','Remote temperature adjustment and status viewing.'),('Oxygen-free copper main exchanger','Stainless burner with staged combustion for coordinated heat transfer.'),('62 safety protections','Variable-speed fan and pump for steadier operation.')], feats=['Wide LED display','IoT remote control','Oxygen-free copper exchanger','62 safety protections']),
   ru=dict(sub='MAX-AS18 · Умная двухконтурная серия · Отопление / ГВС', items=[('Широкий LED-экран, IoT-управление','Дистанционная настройка температуры и просмотр состояния.'),('Главный теплообменник из бескислородной меди','Нержавеющая горелка и ступенчатое сгорание.'),('62 уровня защиты','Вентилятор и насос с переменной скоростью.')], feats=['Широкий LED-дисплей','Дистанционное IoT-управление','Медный теплообменник','62 уровня защиты'])),
 'bh1': dict(name='BH1', img='bh1',
   zh=dict(sub='BH1 · 智控两用系列 · 采暖 / 生活热水', items=[('宽屏 LED，APP 智控','手机远程调温，回家即享温暖。'),('宽幅分段燃烧','按负荷调节火力，采暖热水更从容。'),('34 重安全防护','可选零冷水配置，按需求选配。')], feats=['宽屏 LED 显示','APP 远程智控','宽幅分段燃烧','34 重安全防护']),
   en=dict(sub='BH1 · Smart Combi Series · Heating / Hot Water', items=[('Wide LED screen, app control','Remote temperature adjustment from your phone.'),('Wide-range staged combustion','Firepower follows the load for heating and hot water.'),('34 safety protections','Optional zero-cold-water configuration.')], feats=['Wide LED display','App remote control','Wide-range staged combustion','34 safety protections']),
   ru=dict(sub='BH1 · Умная двухконтурная серия · Отопление / ГВС', items=[('Широкий LED-экран, управление через приложение','Дистанционная настройка температуры с телефона.'),('Широкодиапазонное ступенчатое сгорание','Мощность следует за нагрузкой отопления и ГВС.'),('34 уровня защиты','Опциональная конфигурация без холодной воды.')], feats=['Широкий LED-дисплей','Управление через приложение','Ступенчатое сгорание','34 уровня защиты'])),
 'as06': dict(name='AS06', img='as06',
   zh=dict(sub='AS06 · 经典两用系列 · 采暖 / 生活热水', items=[('多点恒温，波动更小','多点恒温传感器，水温波动 ±1℃。'),('采暖热水两用','一台承接供暖与日常热水。'),('45dB 轻音运行','安静融入居家空间。')], feats=['多点恒温传感器','水温波动 ±1℃','45dB 轻音','板换 / 套管可选']),
   en=dict(sub='AS06 · Classic Combi Series · Heating / Hot Water', items=[('Multi-point sensing, steadier water','Multi-point temperature sensors, water within ±1°C.'),('Heating and hot water in one','One unit for heating and daily hot water.'),('45 dB quiet operation','Quietly at home in living spaces.')], feats=['Multi-point temperature sensing','Water temperature ±1°C','45 dB quiet operation','Plate / coaxial options']),
   ru=dict(sub='AS06 · Классическая двухконтурная серия · Отопление / ГВС', items=[('Многоточечные датчики, стабильная вода','Температура воды в пределах ±1°C.'),('Отопление и горячая вода в одном','Один котёл для отопления и повседневной горячей воды.'),('Тихая работа 45 дБ','Тихо вписывается в жилое пространство.')], feats=['Многоточечные датчики температуры','Температура воды ±1°C','Тихая работа 45 дБ','Пластинчатый / коаксиальный варианты'])),
 'h06': dict(name='H06', img='h06',
   zh=dict(sub='H06 · 经典两用系列 · 采暖 / 生活热水', items=[('多点恒温，波动更小','多点恒温传感器，水温波动 ±1℃。'),('采暖热水两用','一台承接供暖与日常热水。'),('45dB 轻音运行','安静融入居家空间。')], feats=['多点恒温传感器','水温波动 ±1℃','45dB 轻音','板换 / 套管可选']),
   en=dict(sub='H06 · Classic Combi Series · Heating / Hot Water', items=[('Multi-point sensing, steadier water','Multi-point temperature sensors, water within ±1°C.'),('Heating and hot water in one','One unit for heating and daily hot water.'),('45 dB quiet operation','Quietly at home in living spaces.')], feats=['Multi-point temperature sensing','Water temperature ±1°C','45 dB quiet operation','Plate / coaxial options']),
   ru=dict(sub='H06 · Классическая двухконтурная серия · Отопление / ГВС', items=[('Многоточечные датчики, стабильная вода','Температура воды в пределах ±1°C.'),('Отопление и горячая вода в одном','Один котёл для отопления и повседневной горячей воды.'),('Тихая работа 45 дБ','Тихо вписывается в жилое пространство.')], feats=['Многоточечные датчики температуры','Температура воды ±1°C','Тихая работа 45 дБ','Пластинчатый / коаксиальный варианты'])),
 'h06b': dict(name='H06B', img='h06b',
   zh=dict(sub='H06B · 经典两用系列 · 采暖 / 生活热水', items=[('多点恒温，波动更小','多点恒温传感器，水温波动 ±1℃。'),('采暖热水两用','一台承接供暖与日常热水。'),('45dB 轻音运行','安静融入居家空间。')], feats=['多点恒温传感器','水温波动 ±1℃','45dB 轻音','板换 / 套管可选']),
   en=dict(sub='H06B · Classic Combi Series · Heating / Hot Water', items=[('Multi-point sensing, steadier water','Multi-point temperature sensors, water within ±1°C.'),('Heating and hot water in one','One unit for heating and daily hot water.'),('45 dB quiet operation','Quietly at home in living spaces.')], feats=['Multi-point temperature sensing','Water temperature ±1°C','45 dB quiet operation','Plate / coaxial options']),
   ru=dict(sub='H06B · Классическая двухконтурная серия · Отопление / ГВС', items=[('Многоточечные датчики, стабильная вода','Температура воды в пределах ±1°C.'),('Отопление и горячая вода в одном','Один котёл для отопления и повседневной горячей воды.'),('Тихая работа 45 дБ','Тихо вписывается в жилое пространство.')], feats=['Многоточечные датчики температуры','Температура воды ±1°C','Тихая работа 45 дБ','Пластинчатый / коаксиальный варианты'])),
}

T = {
 'zh': dict(prefix='../../', langdir='zh/', nav=['壁挂炉','热泵','配件','技术','工厂','合作','联系'], crumb='← 常规壁挂炉',
   quote='咨询报价 · WhatsApp +86 189 2328 0374', power='高功率配置可选',
   powertext='40kW 版本可提供 35.2kW 最大供暖热输出，搭配 10L 膨胀水箱，拓展住宅及项目选配空间。',
   spech='实力参数，一目了然', item='技术项目', param='配置 / 参数',
   specs=[('供货功率','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('40kW 最大供暖热输出','35.2 kW'),('40kW 最小热输入','12 kW'),('40kW 膨胀水箱','10 L'),('20/24/28kW 机身尺寸','740×410×300 mm'),('40kW 机身尺寸','780×540×345 mm'),('采暖温度','散热器 30–80℃；地暖 30–60℃'),('最高采暖水压','0.3 MPa')],
   note='功率为额定热输入；板换、套管及控制版本按完整型号确认。',
   stats=[('95%','热效率'),('20–40 kW','额定热输入'),('±1℃','水温波动'),('45dB','轻音运行')],
   scene_h='在家感受到的温暖', scene_p='客厅采暖与生活热水，一台全包。',
   tech_h='整机内部，真实结构', tech_p='主换热器、燃烧器、风机、水泵与控制器在同一台设备内协同运行，内部结构真实可见。',
   plate_h='板式换热，生活热水', plate_p='采暖水与生活水隔板传热：采暖水路供热，自来水经板换加热为生活热水。',
   ctl_h='控制与安全', ctl_p='温度、燃烧与多重保护协同工作，运行状态清晰反馈。',
   feat_h='技术特点'),
 'en': dict(prefix='../', langdir='', nav=['Boilers','Heat Pumps','Components','Technology','Factory','Partner','Contact'], crumb='← Conventional Wall-Hung Boilers',
   quote='Ask for a quote · WhatsApp +86 189 2328 0374', power='High-power option',
   powertext='The 40 kW version delivers 35.2 kW maximum heating output with a 10 L expansion vessel, widening choice for homes and projects.',
   spech='Key specifications at a glance', item='Item', param='Configuration / Parameter',
   specs=[('Available power','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('Max heating output 40kW','35.2 kW'),('Min heat input 40kW','12 kW'),('Expansion vessel 40kW','10 L'),('Dimensions 20/24/28kW','740×410×300 mm'),('Dimensions 40kW','780×540×345 mm'),('Heating temperature','Radiators 30–80°C; floor 30–60°C'),('Max heating pressure','0.3 MPa')],
   note='Power is rated heat input; plate, coaxial and control versions are confirmed by full model.',
   stats=[('95%','Thermal efficiency'),('20–40 kW','Rated heat input'),('±1°C','Water temperature'),('45 dB','Quiet operation')],
   scene_h='Warmth felt at home', scene_p='Living-room heating and domestic hot water from one unit.',
   tech_h='Inside the unit, real structure', tech_p='Main exchanger, burner, fan, pump and controller working together inside one unit.',
   plate_h='Plate exchange for hot water', plate_p='Heating water and domestic water exchange heat across plates: mains water is heated into domestic hot water.',
   ctl_h='Control and safety', ctl_p='Temperature, combustion and multiple protections working together with clear status feedback.',
   feat_h='Technical features'),
 'ru': dict(prefix='../../', langdir='ru/', nav=['Котлы','Тепловые насосы','Комплектующие','Технологии','Завод','Партнёрам','Контакты'], crumb='← Обычные настенные котлы',
   quote='Запросить цену · WhatsApp +86 189 2328 0374', power='Вариант высокой мощности',
   powertext='Версия 40 кВт даёт 35,2 кВт максимальной мощности отопления с расширительным баком 10 л.',
   spech='Ключевые параметры одним взглядом', item='Позиция', param='Конфигурация / Параметр',
   specs=[('Доступная мощность','20 / 24 / 26 / 28 / 32 / 36 / 40 кВт'),('Макс. мощность отопления 40 кВт','35,2 кВт'),('Мин. тепловая мощность 40 кВт','12 кВт'),('Расширительный бак 40 кВт','10 л'),('Размеры 20/24/28 кВт','740×410×300 мм'),('Размеры 40 кВт','780×540×345 мм'),('Температура отопления','Радиаторы 30–80°C; тёплый пол 30–60°C'),('Макс. давление отопления','0,3 МПа')],
   note='Мощность — номинальная тепловая; версии подтверждаются по полной модели.',
   stats=[('95%','Тепловая эффективность'),('20–40 кВт','Номинальная мощность'),('±1°C','Температура воды'),('45 дБ','Тихая работа')],
   scene_h='Тепло, которое чувствуется дома', scene_p='Отопление гостиной и горячая вода от одного котла.',
   tech_h='Внутри котла, реальная конструкция', tech_p='Главный теплообменник, горелка, вентилятор, насос и контроллер работают вместе в одном котле.',
   plate_h='Пластинчатый теплообмен для ГВС', plate_p='Вода отопления и бытовая вода обмениваются теплом через пластины: водопроводная вода нагревается в горячую.',
   ctl_h='Управление и безопасность', ctl_p='Температура, сгорание и многоуровневая защита работают вместе с понятной обратной связью.',
   feat_h='Технические особенности'),
}

paths=[]
for slug, m in MODELS.items():
  for lang in ['zh','en','ru']:
    t=T[lang]; d=m[lang]; pre=t['prefix']; ld=t['langdir']
    items=''.join(f'<div class="cat-item"><b class="num">0{i+1}</b><div><h3>{a}</h3><p>{b}</p></div></div>' for i,(a,b) in enumerate(d['items']))
    rows=''
    sp=t['specs']
    for i in range(0,len(sp),2):
      a=sp[i]; b=sp[i+1] if i+1<len(sp) else ('','')
      rows+=f'<tr><td class="lab">{a[0]}</td><td class="val">{a[1]}</td><td class="lab">{b[0]}</td><td class="val">{b[1]}</td></tr>'
    stats=''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in t['stats'])
    feats=''.join(f'<div class="d-feat">{f}</div>' for f in d['feats'])
    navlinks=[f'{pre}{ld}products/boilers.html',f'{pre}{ld}products/heat-pumps.html',f'{pre}{ld}components.html',f'{pre}{ld}technology.html',f'{pre}{ld}factory.html',f'{pre}{ld}dealers.html',f'{pre}{ld}contact.html']
    nav=''.join(f'<a href="{u}">{n}</a>' for u,n in zip(navlinks,t['nav']))
    html=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{m['name']} | Aolary</title><link rel="stylesheet" href="{pre}assets/css/clean.css?v=92"></head><body>
<header><div class="wrap nav"><a class="logo" href="{pre}{ld}index.html"><img src="{pre}assets/img/aolary-wordmark-blue.png" alt="Aolary"></a><nav>{nav}</nav><span class="lang"><a href="{pre}products/{slug}.html">EN</a><a href="{pre}zh/products/{slug}.html">中文</a><a href="{pre}ru/products/{slug}.html">RU</a></span></div></header>
<main class="detail"><div class="d-crumb"><a href="conventional.html">{t['crumb']}</a></div>
<section class="cat-sec"><div class="cat-grid"><div class="cat-intro"><div class="eyebrow">PRODUCT SERIES</div><h2>{m['name']}</h2><p class="cat-sub">{d['sub']}</p>{items}<a class="btn" href="https://wa.me/8618923280374">{t['quote']}</a><a class="btn ghost" style="border-color:#004986;color:#004986" href="mailto:savannah.chang@aolarytech.com">savannah.chang@aolarytech.com</a></div><figure><img src="{pre}assets/img/catalog-hd/{m['img']}.svg" alt="Aolary {m['name']}"></figure></div><div class="cat-power"><div><b>40 kW</b><span>{t['power']}</span></div><p>{t['powertext']}</p></div><h3 class="cat-h">{t['spech']}</h3><table class="d-spec-wide cat-spec"><tr class="cat-head"><td colspan="2">{t['item']}</td><td colspan="2">{t['param']}</td></tr>{rows}</table><p class="cat-note">{t['note']}</p></section>
<div class="d-stats">{stats}</div>
<section class="d-sec"><h2>{t['scene_h']}</h2><p class="lead">{t['scene_p']}</p><figure class="d-fig d-scene"><img src="{pre}assets/img/scene/{m['img']}-living.svg" alt="{m['name']} {t['scene_h']}" loading="lazy"></figure></section>
<section class="d-sec"><h2>{t['tech_h']}</h2><p class="lead">{t['tech_p']}</p><figure class="d-fig"><img src="{pre}assets/img/internal-real.svg" style="max-height:640px;object-fit:contain" alt="{t['tech_h']}" loading="lazy"></figure></section>
<section class="d-sec"><h2>{t['plate_h']}</h2><p class="lead">{t['plate_p']}</p><figure class="d-fig"><img src="{pre}assets/img/tech/plate-exchange-annotated.svg" alt="{t['plate_h']}" loading="lazy"></figure></section>
<section class="d-sec"><h2>{t['ctl_h']}</h2><p class="lead">{t['ctl_p']}</p><figure class="d-fig"><img src="{pre}assets/img/tech/control-safety-annotated.svg" alt="{t['ctl_h']}" loading="lazy"></figure></section>
<section class="d-sec"><h2>{t['feat_h']}</h2><div class="d-feats">{feats}</div></section>
<div class="d-cta"><a class="btn" href="https://wa.me/8618923280374">WhatsApp +86 189 2328 0374</a><a class="btn ghost" style="border-color:#004986;color:#004986" href="mailto:savannah.chang@aolarytech.com">savannah.chang@aolarytech.com</a></div>
</main>
<footer><div class="wrap foot"><div><b>Aolary</b><br>Foshan, Guangdong, China</div><div>savannah.chang@aolarytech.com<br>WhatsApp +86 18923280374</div><div>© Aolary</div></div></footer>
<script src="{pre}assets/js/site.js?v=92" defer></script>
</body></html>'''
    out=f"{ld}products/{slug}.html"
    open(out,'w',encoding='utf-8').write(html); paths.append(out)

# lists: conventional + boilers, all langs
conv=[('a-series','as01','AS01'),('as16','as16','AS16'),('as19','as19','AS19'),('max-as18','max-as18','MAX-AS18'),('bh1','bh1','BH1'),('as06','as06','AS06'),('h06','h06','H06'),('h06b','h06b','H06B')]
for lang in ['zh','en','ru']:
  t=T[lang]; pre=t['prefix']; ld=t['langdir']
  for page, cards, title in [
    ('conventional', conv, {'zh':'常规壁挂炉','en':'Conventional Wall-Hung Boilers','ru':'Обычные настенные котлы'}[lang]),
    ('boilers', [('c9-pro','q01','Q01'),('c7','f3','F3')]+conv+[('m6','as01-a','M6 / AS01-A'),('eqd','h06','EQD')], {'zh':'燃气壁挂炉','en':'Gas Boilers','ru':'Газовые котлы'}[lang])]:
    p=f"{ld}products/{page}.html"; s=open(p,encoding='utf-8').read()
    cardhtml=''.join(f'<a class="card" href="{slug}.html"><img src="{pre}assets/img/catalog-hd/{img}.svg" alt="{name}"><div><h3>{name}</h3></div></a>' for slug,img,name in cards)
    s=re.sub(r'<div class="cards">.*?</div></div></section>', f'<div class="cards">{cardhtml}</div></div></section>', s, flags=re.S)
    s=re.sub(r'<h1>[^<]*</h1>', f'<h1>{title}</h1>', s)
    s=re.sub(r'clean\.css\?v=\d+','clean.css?v=92',s)
    # fix lang links to this page
    s=re.sub(r'(<span class="lang">).*?(</span>)', rf'\g<1><a href="{pre}products/{page}.html">EN</a><a href="{pre}zh/products/{page}.html">中文</a><a href="{pre}ru/products/{page}.html">RU</a>\g<2>', s)
    open(p,'w',encoding='utf-8').write(s); paths.append(p)

# menu in site.js
js=open('assets/js/site.js',encoding='utf-8').read()
old="""  '<a href="'+pre+d+'products/c7.html">C7</a>'+
  '<a href="'+pre+d+'products/conventional.html"><strong>'+L.conv+'</strong></a>'+
  '<a href="'+pre+d+'products/a-series.html">A Series</a>'+
  '<a href="'+pre+d+'products/as19.html">AS19</a>'+
  '<a href="'+pre+d+'products/commercial.html"><strong>'+L.comm+'</strong></a>'+
  '<a href="'+pre+d+'products/m6.html">M6</a></div>'+"""
new="""  '<a href="'+pre+d+'products/c7.html">F3</a>'+
  '<a href="'+pre+d+'products/conventional.html"><strong>'+L.conv+'</strong></a>'+
  '<a href="'+pre+d+'products/a-series.html">AS01</a>'+
  '<a href="'+pre+d+'products/as16.html">AS16</a>'+
  '<a href="'+pre+d+'products/as19.html">AS19</a>'+
  '<a href="'+pre+d+'products/max-as18.html">MAX-AS18</a>'+
  '<a href="'+pre+d+'products/bh1.html">BH1</a>'+
  '<a href="'+pre+d+'products/as06.html">AS06</a>'+
  '<a href="'+pre+d+'products/h06.html">H06</a>'+
  '<a href="'+pre+d+'products/h06b.html">H06B</a>'+
  '<a href="'+pre+d+'products/commercial.html"><strong>'+L.comm+'</strong></a>'+
  '<a href="'+pre+d+'products/m6.html">M6 / AS01-A</a>'+
  '<a href="'+pre+d+'products/eqd.html">EQD</a></div>'+"""
assert old in js, 'menu pattern not found'
js=js.replace(old,new); open('assets/js/site.js','w',encoding='utf-8').write(js); paths.append('assets/js/site.js')

paths=list(dict.fromkeys(paths))
open('/tmp/v92-paths.txt','wb').write(b'\0'.join(x.encode() for x in paths)+b'\0')
print(len(paths),'files'); print('\n'.join(paths))
