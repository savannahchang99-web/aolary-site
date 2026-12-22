#!/usr/bin/env python3
# V11 per SPEC-V3: design system, Mega Menu, drawer, H01-H12 home,
# Q01 flagship page, AS19+compare, heat pumps, technology centre+3 topics,
# partners 4 entrances, resources, privacy. EN/RU/ZH. Idempotent.
import os, re, json
ROOT=os.path.dirname(os.path.abspath(__file__))
WA="https://wa.me/8618923280374"; MAIL="savannah.chang@aolarytech.com"

CSS=r'''
/* V11 SPEC-V3 design system */
:root{--blue:#004986;--navy:#0C1C30;--grey:#64748B;--silver:#DCE3E9;--bg:#F4F6F8}
body{font-size:17px;line-height:1.6}
.wrap{max-width:1320px;padding:0 60px}
h1{font-size:64px}h2{font-size:44px}h3{font-size:26px}
.sec{padding:112px 0}
.btn{min-height:52px;display:inline-flex;align-items:center;justify-content:center;padding:0 30px}
.btn.small{min-height:40px;padding:0 18px}
header.site{position:sticky;top:0}
header.site .wrap{height:80px;transition:height .25s}
header.site.shrunk .wrap{height:60px}
header.site.shrunk .logo img{height:22px}
.logo img{transition:height .25s}
/* Mega menu */
.hasdrop{position:static}
nav.main{position:relative}
.drop.mega{left:50%;transform:translateX(-50%);top:calc(100% + 14px);width:min(920px,92vw);
 padding:28px;border-radius:6px;display:none;grid-template-columns:1.4fr 1fr 1.2fr;gap:28px}
.hasdrop:hover .drop.mega,.hasdrop:focus-within .drop.mega{display:grid}
.drop.mega h4{margin:0 0 12px;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--blue)}
.drop.mega a{white-space:normal;padding:7px 10px}
.drop.mega small{display:block;color:var(--grey);font-size:13px}
/* Hero H01 left5 right7 */
.hero{padding:0;text-align:left}
.hero-grid{display:grid;grid-template-columns:5fr 7fr;gap:48px;align-items:center;min-height:720px;padding:64px 0}
.hero .lede{margin:0 0 34px}
.hero .cta{justify-content:flex-start}
.hero-visual{background:linear-gradient(160deg,#fff,#e9eef3);border:1px solid var(--silver);border-radius:6px;
 display:flex;align-items:center;justify-content:center;min-height:560px}
.hero-visual img{height:540px;width:auto;object-fit:contain}
/* H02 matrix 6+3+3 */
.matrix{display:grid;grid-template-columns:repeat(12,1fr);gap:24px}
.matrix .mcard{border-radius:6px;padding:36px;background:#fff;border:1px solid #e2e8f0;display:flex;flex-direction:column}
.matrix .mcard:first-child{grid-column:span 6;background:var(--navy);color:#fff}
.matrix .mcard:nth-child(2),.matrix .mcard:nth-child(3){grid-column:span 3}
.matrix .mcard img{height:260px;width:100%;object-fit:contain;margin:18px 0}
.matrix .mcard p{color:var(--grey);flex:1}.matrix .mcard:first-child p{color:#b9c6d6}
.matrix .more{font-weight:600;color:var(--blue)}.matrix .mcard:first-child .more{color:#7db8e8}
/* H03 interactive tech */
.tech4{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.tech4 .feat{transition:.2s;cursor:pointer}
.tech4 .feat:hover,.tech4 .feat:focus-within{transform:translateY(-4px);border-color:rgba(255,255,255,.4)}
.tech4 .num{font-size:15px;font-weight:700;color:#7db8e8;letter-spacing:.1em}
.tech4 a{color:#7db8e8;font-weight:600}
/* chapter nav */
.chapnav{position:sticky;top:60px;z-index:40;background:rgba(255,255,255,.92);backdrop-filter:blur(14px);
 border-bottom:1px solid #e2e8f0;overflow-x:auto;white-space:nowrap}
.chapnav .wrap{display:flex;gap:28px;padding-top:14px;padding-bottom:14px}
.chapnav a{font-size:15px;color:var(--grey);font-weight:500}
.chapnav a.on{color:var(--blue);font-weight:700}
/* gallery */
.gallery-main{background:var(--bg);border:1px solid var(--silver);border-radius:6px;padding:28px}
.gallery-main img{height:520px;width:100%;object-fit:contain}
.thumbs{display:flex;gap:12px;margin-top:12px}
.thumbs button{border:2px solid transparent;background:var(--bg);border-radius:6px;padding:6px;cursor:pointer}
.thumbs button.on{border-color:var(--blue)}
.thumbs img{height:72px;width:72px;object-fit:contain}
select.pw-sel{border:1.5px solid #d2d2d7;border-radius:6px;padding:13px 16px;font-size:16px;font-family:inherit;background:#fff;min-height:52px}
.loop{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:28px 0}
.loop .feat{text-align:center}
.dir6{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.dir6 .feat a{display:block;padding:4px 0;color:var(--blue);font-weight:500}
.article h2{font-size:32px;margin-top:56px}
.entrances{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
@media(max-width:1024px){.wrap{padding:0 32px}h1{font-size:48px}h2{font-size:36px}.sec{padding:80px 0}
 .hero-grid{min-height:640px}.tech4,.entrances{grid-template-columns:1fr 1fr}.dir6{grid-template-columns:1fr 1fr}}
@media(max-width:768px){.wrap{padding:0 20px}h1{font-size:36px}h2{font-size:28px}h3{font-size:22px}
 .sec{padding:56px 0}header.site .wrap{height:64px}
 .hero-grid{grid-template-columns:1fr;min-height:0;padding:48px 0}
 .hero-visual{min-height:0}.hero-visual img{height:380px}
 .matrix .mcard{grid-column:span 12!important}
 .tech4,.entrances,.dir6,.loop{grid-template-columns:1fr}
 /* drawer */
 nav.main{display:flex;position:fixed;top:0;right:0;bottom:0;width:min(320px,86vw);background:#fff;z-index:80;
  flex-direction:column;align-items:flex-start;padding:88px 28px 28px;gap:20px;font-size:17px;
  box-shadow:-18px 0 44px rgba(12,28,48,.18);transform:translateX(105%);transition:transform .28s;overflow-y:auto}
 nav.main.open{transform:none}
 .menu-btn{display:block;z-index:90;position:relative}
 .drop.mega{position:static;transform:none;width:auto;grid-template-columns:1fr;padding:12px 0 4px;box-shadow:none;border:0}
 .hasdrop:hover .drop.mega{display:none}
 .hasdrop.open .drop.mega{display:grid}
 .chapnav{top:64px}.gallery-main img{height:360px}}
'''

JS=r'''
(function(){
 var h=document.querySelector('header.site');
 addEventListener('scroll',function(){if(h)h.classList.toggle('shrunk',scrollY>40)},{passive:true});
 // Mega menu built from stylesheet path (prefix) + html lang
 var link=document.querySelector('link[rel=stylesheet]');
 var pre=link?link.getAttribute('href').replace('assets/css/styles.css',''):'';
 var lang=document.documentElement.lang||'en';
 var L={en:{gb:'Gas Boilers',cond:'Condensing boilers',conv:'Conventional boilers',comm:'Commercial / project',hp:'Heat Pumps',as:'Air source heat pumps',comp:'Components',comb:'Combustion systems',hx:'Heat exchangers',hyd:'Hydraulic systems',ctl:'Control systems',all:'All products →'},
 ru:{gb:'Газовые котлы',cond:'Конденсационные котлы',conv:'Обычные котлы',comm:'Коммерческие / проектные',hp:'Тепловые насосы',as:'Воздушные тепловые насосы',comp:'Компоненты',comb:'Системы сгорания',hx:'Теплообменники',hyd:'Гидравлические системы',ctl:'Системы управления',all:'Вся продукция →'},
 zh:{gb:'燃气壁挂炉',cond:'冷凝壁挂炉',conv:'常规壁挂炉',comm:'商用/工程机',hp:'热泵',as:'空气源热泵',comp:'核心配件',comb:'燃烧系统',hx:'换热器',hyd:'水力系统',ctl:'控制系统',all:'全部产品 →'}}[lang]||{};
 var d=(lang==='en'?'':lang+'/');
 var drop=document.querySelector('nav.main .hasdrop .drop');
 if(drop&&L.gb){drop.classList.add('mega');drop.innerHTML=
  '<div><h4>'+L.gb+'</h4><a href="'+pre+d+'products/c9-pro.html">'+L.cond+'<small>C9 Pro Q01 · 24–32 kW · 108%</small></a>'+
  '<a href="'+pre+d+'products/c7.html">'+L.cond+'<small>C7 · 20–40 kW · 104%</small></a>'+
  '<a href="'+pre+d+'products/a-series.html">'+L.conv+'<small>A Series · 20–40 kW · 95%</small></a>'+
  '<a href="'+pre+d+'products/as19.html">'+L.conv+'<small>AS19</small></a>'+
  '<a href="'+pre+d+'products/m6.html">'+L.comm+'<small>M6 · 50–65 kW</small></a></div>'+
  '<div><h4>'+L.hp+'</h4><a href="'+pre+d+'products/heat-pumps.html">'+L.as+'</a></div>'+
  '<div><h4>'+L.comp+'</h4><a href="'+pre+d+'components/burner.html">'+L.comb+'</a>'+
  '<a href="'+pre+d+'components/heat-exchanger.html">'+L.hx+'</a>'+
  '<a href="'+pre+d+'components/pump.html">'+L.hyd+'</a>'+
  '<a href="'+pre+d+'components/control.html">'+L.ctl+'</a>'+
  '<a href="'+pre+d+'products.html">'+L.all+'</a></div>';}
 // drawer: close on link click; mega toggle on mobile
 document.querySelectorAll('nav.main a').forEach(function(a){a.addEventListener('click',function(){
   document.querySelector('nav.main').classList.remove('open')})});
 var hd=document.querySelector('nav.main .hasdrop > a');
 if(hd)hd.addEventListener('click',function(e){if(innerWidth<=768&&!hd.parentElement.classList.contains('open')){
   e.preventDefault();hd.parentElement.classList.add('open')}});
 // chapter nav highlight
 var chap=document.querySelectorAll('.chapnav a');
 if(chap.length){var secs=[].map.call(chap,function(a){return document.querySelector(a.getAttribute('href'))});
  addEventListener('scroll',function(){var idx=0;secs.forEach(function(s,i){if(s&&s.getBoundingClientRect().top<160)idx=i});
   chap.forEach(function(a,i){a.classList.toggle('on',i===idx)})},{passive:true});}
 // gallery
 document.querySelectorAll('.thumbs button').forEach(function(b){b.onclick=function(){
  var main=document.querySelector('.gallery-main img');if(main)main.src=b.dataset.src;
  document.querySelectorAll('.thumbs button').forEach(function(x){x.classList.remove('on')});b.classList.add('on')}});
})();
'''

T={
'en':dict(dir='',nav=['Products','Technology','Solutions','Partnerships','Resources','About Us','Contact','Request a Quote'],
 eyebrow='HEATING & THERMAL TECHNOLOGY',h1='Engineered for Warmth.<br>Built for Reliability.',
 lede='Gas boilers, air source heat pumps and precision heating components for professional heating applications.',
 explore='Explore Products',quote='Request a Quote',
 h02='Heating Technology for Every Application.',h02s='Three product pillars on one engineering platform.',
 matrix=[('Gas Boilers','Condensing and conventional heating systems, 20–65 kW.','Explore Gas Boilers','products.html','assets/img/catalog-hd/q01.svg'),
 ('Heat Pumps','Air source heating technology for low-temperature systems.','Explore Heat Pumps','products/heat-pumps.html','assets/img/catalog-hd/as01.svg'),
 ('Components','Precision heating components for OEM, production and service.','Explore Components','components.html','assets/img/mac-hd/burner.svg')],
 h03='Technology Inside. Performance Outside.',h03s='The engineering behind the heat — four systems working as one.',
 tech4=[('Combustion','Energy conversion: premixed and atmospheric combustion, wide-range modulation, low NOx.','technology/full-premix.html'),
 ('Heat Transfer','Heat recovery: condensing, plate and fin-tube exchangers.','technology/condensing.html'),
 ('Hydraulics','Heat transport: pump curves, system resistance, working point.','technology.html'),
 ('Intelligent Control','Sensing, load response and safety protection.','technology.html')],
 h04='FLAGSHIP CONDENSING SERIES',h04s='Full-premix Condensing Gas Boiler',
 h04n='Modulation ratio and power range to be verified per model test data — not stated as measured values here.',
 discover='Discover Q01',
 h05='Core engineering performance',
 h05c=[('Precision Combustion','Air–gas ratio, flame stability, wide-range modulation and part-load running.','technology/full-premix.html'),
 ('Advanced Heat Transfer','Exchanger materials, flow paths, flue-gas heat recovery and condensing.','technology/condensing.html'),
 ('Intelligent Control','Temperature response, load matching, monitoring and safety protection.','technology.html')],
 h06='Precision in Every Component.',
 comps=[('Burners','components/burner.html'),('Gas Valves','components/gas-valve.html'),('Pumps','components/pump.html'),
 ('Heat Exchangers','components/heat-exchanger.html'),('Fans','components/fan.html'),('Controls','components/control.html')],
 h07='System solutions',h07s='Underfloor heating, radiators, domestic hot water, commercial and cold-climate systems.',
 h08='Manufacturing & quality',h08s='Built in Foshan, China since 2013 — hundreds of thousands of units a year, every boiler tested before packing. Projects running in Kazakhstan and Uzbekistan; partners welcome to visit.',
 h09='Commercial partnerships',h09s='OEM, distribution, project procurement and China supply-chain services.',
 partners=['OEM Partnership','Distribution','Project Procurement','Supply-Chain Services'],
 h10='Engineering tools',h10s='Modulation, hot-water, flow and gas calculators plus series comparison.',
 h11='Technical resources',h11s='Catalogues, datasheets, manuals and technical articles.',
 h12='Talk to us directly.',view='View →',open_tools='Open engineering tools',res='Resources',
 foot='Gas boilers, heat pumps and precision heating components · Foshan, China',privacy='Privacy Policy'),
'ru':dict(dir='ru/',nav=['Продукция','Технологии','Решения','Сотрудничество','Документация','О компании','Контакты','Запросить предложение'],
 eyebrow='HEATING & THERMAL TECHNOLOGY',h1='Инженерные решения для тепла.<br>Надёжность в каждой детали.',
 lede='Газовые котлы, воздушные тепловые насосы и высокоточные компоненты для профессиональных систем отопления.',
 explore='Смотреть продукцию',quote='Запросить предложение',
 h02='Отопительные технологии для любых задач.',h02s='Три продуктовых направления на одной инженерной платформе.',
 matrix=[('Газовые котлы','Конденсационные и обычные системы отопления, 20–65 кВт.','Смотреть котлы','products.html','assets/img/catalog-hd/q01.svg'),
 ('Тепловые насосы','Воздушные тепловые насосы для низкотемпературных систем.','Смотреть насосы','products/heat-pumps.html','assets/img/catalog-hd/as01.svg'),
 ('Компоненты','Высокоточные компоненты для OEM, производства и сервиса.','Смотреть компоненты','components.html','assets/img/mac-hd/burner.svg')],
 h03='Технологии внутри. Производительность снаружи.',h03s='Инженерия тепла — четыре системы как единое целое.',
 tech4=[('Сгорание','Преобразование энергии: предварительное смешение и атмосферное сгорание, широкая модуляция, низкие NOx.','technology/full-premix.html'),
 ('Теплообмен','Утилизация тепла: конденсационные, пластинчатые и ребристые теплообменники.','technology/condensing.html'),
 ('Гидравлика','Транспорт тепла: кривые насоса, сопротивление системы, рабочая точка.','technology.html'),
 ('Интеллектуальное управление','Датчики, реакция на нагрузку и защитные функции.','technology.html')],
 h04='ФЛАГМАНСКАЯ КОНДЕНСАЦИОННАЯ СЕРИЯ',h04s='Конденсационный котёл с полным предварительным смешиванием',
 h04n='Диапазон модуляции и мощности подлежит проверке по данным испытаний модели — здесь не заявляется как измеренное значение.',
 discover='Подробнее о Q01',
 h05='Ключевая инженерная производительность',
 h05c=[('Точное сгорание','Соотношение воздух–газ, стабильность пламени, широкая модуляция и частичная нагрузка.','technology/full-premix.html'),
 ('Продвинутый теплообмен','Материалы теплообменников, тракты, утилизация тепла дымовых газов и конденсация.','technology/condensing.html'),
 ('Интеллектуальное управление','Реакция температуры, согласование нагрузки, мониторинг и защита.','technology.html')],
 h06='Точность в каждом компоненте.',
 comps=[('Горелки','components/burner.html'),('Газовые клапаны','components/gas-valve.html'),('Насосы','components/pump.html'),
 ('Теплообменники','components/heat-exchanger.html'),('Вентиляторы','components/fan.html'),('Управление','components/control.html')],
 h07='Системные решения',h07s='Тёплый пол, радиаторы, горячее водоснабжение, коммерческие и холодные регионы.',
 h08='Производство и качество',h08s='Производим в Фошане, Китай, с 2013 года — сотни тысяч единиц в год, каждый котёл тестируется перед упаковкой. Проекты в Казахстане и Узбекистане; партнёрам рады показать.',
 h09='Коммерческое сотрудничество',h09s='OEM, дистрибуция, проектные закупки и услуги цепочки поставок в Китае.',
 partners=['OEM-партнёрство','Дистрибуция','Проектные закупки','Услуги цепочки поставок'],
 h10='Инженерные инструменты',h10s='Калькуляторы модуляции, горячей воды, расхода и газа, сравнение серий.',
 h11='Техническая документация',h11s='Каталоги, паспорта, руководства и технические статьи.',
 h12='Свяжитесь с нами напрямую.',view='Смотреть →',open_tools='Открыть инструменты',res='Документация',
 foot='Газовые котлы, тепловые насосы и высокоточные компоненты · Фошань, Китай',privacy='Политика конфиденциальности'),
'zh':dict(dir='zh/',nav=['产品中心','技术中心','解决方案','商业合作','资源中心','关于我们','联系我们','获取报价'],
 eyebrow='HEATING & THERMAL TECHNOLOGY',h1='为温暖而设计，<br>为可靠而制造。',
 lede='面向专业采暖应用的燃气壁挂炉、空气源热泵及精密采暖配件。',
 explore='探索产品',quote='获取报价',
 h02='面向不同应用的采暖技术。',h02s='三大产品支柱，同一工程平台。',
 matrix=[('燃气壁挂炉','冷凝与常规采暖系统，20–65 kW。','探索壁挂炉','products.html','assets/img/catalog-hd/q01.svg'),
 ('热泵','面向低温采暖系统的空气源热泵技术。','探索热泵','products/heat-pumps.html','assets/img/catalog-hd/as01.svg'),
 ('核心配件','面向OEM、生产与售后的精密采暖配件。','探索配件','components.html','assets/img/mac-hd/burner.svg')],
 h03='内部技术，外部性能。',h03s='热量背后的工程——四大系统协同工作。',
 tech4=[('燃烧','能量转换：全预混与大气式燃烧、宽幅调节、低氮。','technology/full-premix.html'),
 ('换热','热量回收：冷凝、板式与翅片管换热器。','technology/condensing.html'),
 ('水力','热量输送：水泵曲线、系统阻力、工作点。','technology.html'),
 ('智能控制','温度检测、负荷响应与安全保护。','technology.html')],
 h04='旗舰冷凝系列',h04s='全预混冷凝壁挂炉',
 h04n='调节比与功率范围待按型号测试数据核验——此处不作为实测值发布。',
 discover='了解 Q01',
 h05='核心技术性能',
 h05c=[('精密燃烧控制','空燃比、火焰稳定性、宽幅调节与部分负荷运行。','technology/full-premix.html'),
 ('高效热量传递','换热材料、流道结构、烟气余热回收与冷凝技术。','technology/condensing.html'),
 ('智能运行控制','温度响应、负荷匹配、运行监测与安全保护。','technology.html')],
 h06='每一个配件，都精密。',
 comps=[('燃烧器','components/burner.html'),('燃气阀','components/gas-valve.html'),('循环水泵','components/pump.html'),
 ('换热器','components/heat-exchanger.html'),('风机','components/fan.html'),('控制系统','components/control.html')],
 h07='系统解决方案',h07s='地暖、散热器、生活热水、商用采暖与寒冷地区系统。',
 h08='制造及质量管理',h08s='2013年起在中国佛山制造，年产几十万台，每台出厂前检测。哈萨克斯坦与乌兹别克斯坦有项目运行，欢迎合作伙伴参观。',
 h09='商业合作',h09s='OEM、经销商、工程采购与中国供应链服务。',
 partners=['OEM合作','经销商合作','工程采购','供应链服务'],
 h10='工程工具',h10s='调节比、热水、流量、燃气计算与系列对比。',
 h11='技术知识与资源',h11s='图册、参数表、手册与技术文章。',
 h12='直接与我们联系。',view='查看 →',open_tools='打开工程工具',res='资源中心',
 foot='燃气壁挂炉、热泵与精密采暖配件 · 中国佛山',privacy='隐私政策'),
}

def header(lang,pre,page):
 t=T[lang]; d=t['dir']
 opts=''
 for lg,lab in [('en','English'),('ru','Русский'),('zh','中文')]:
  sel=' selected' if lg==lang else ''
  opts+=f'<option value="{pre}{T[lg]["dir"]}{page}"{sel}>{lab}</option>'
 n=t['nav']
 return f'''<header class="site"><div class="wrap">
<a class="logo" href="{pre}{d}index.html"><img src="{pre}assets/img/aolary-wordmark-blue.png" alt="Aolary"></a>
<button class="menu-btn" type="button" aria-label="Menu" onclick="document.querySelector('nav.main').classList.toggle('open')">☰</button>
<nav class="main"><span class="hasdrop"><a href="{pre}{d}products.html">{n[0]}</a><span class="drop"></span></span>
<a href="{pre}{d}technology.html">{n[1]}</a><a href="{pre}{d}solutions.html">{n[2]}</a>
<a href="{pre}{d}dealers.html">{n[3]}</a><a href="{pre}{d}resources.html">{n[4]}</a>
<a href="{pre}{d}factory.html">{n[5]}</a><a href="{pre}{d}contact.html">{n[6]}</a></nav><div class="sp"></div>
<select class="langsel" aria-label="Language" onchange="location.href=this.value">{opts}</select>
<a class="btn small" href="{pre}{d}contact.html#inquiry">{n[7]}</a></div></header>'''

def footer(lang,pre):
 t=T[lang]; d=t['dir']
 return f'''<footer><div class="wrap"><div class="fgrid">
<div><img class="flogo" src="{pre}assets/img/aolary-wordmark-blue.png" alt="Aolary"><p>{t['foot']}</p></div>
<div><h4>{t['nav'][0]}</h4><a href="{pre}{d}products/a-series.html">A Series</a><a href="{pre}{d}products/c7.html">C7</a><a href="{pre}{d}products/c9-pro.html">C9 Pro Q01</a><a href="{pre}{d}products/as19.html">AS19</a><a href="{pre}{d}products/heat-pumps.html">{t['matrix'][1][0]}</a><a href="{pre}{d}components.html">{t['matrix'][2][0]}</a></div>
<div><h4>{t['nav'][6]}</h4><a href="mailto:{MAIL}">{MAIL}</a><a href="{WA}">WhatsApp +86 189 2328 0374</a><a href="{pre}{d}privacy.html">{t['privacy']}</a></div>
</div><div class="fbot">© Aolary · aolarytech.com</div></div></footer>
<div class="mbar"><a href="mailto:{MAIL}">Email</a><a href="{WA}">WhatsApp</a><a href="{pre}{d}contact.html#inquiry">Inquiry</a></div>
<script src="{pre}assets/js/site.js" defer></script></body></html>'''

def page(lang,pre,rel,title,desc,body):
 return (f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8">'
 f'<meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} | Aolary</title>'
 f'<meta name="description" content="{desc}"><link rel="canonical" href="https://aolarytech.com/{T[lang]["dir"]}{rel}">'
 f'<link rel="stylesheet" href="{pre}assets/css/styles.css"></head><body>'
 +header(lang,pre,rel)+'<main>'+body+'</main>'+footer(lang,pre))

def inquiry(lang,model):
 lab={'en':('Request a quote','Name','Company','Country','Email','Quantity','Requirements','Send inquiry'),
 'ru':('Запросить предложение','Имя','Компания','Страна','Email','Количество','Требования','Отправить запрос'),
 'zh':('获取报价','姓名','公司','国家','邮箱','数量','需求','发送询盘')}[lang]
 return f'''<section class="sec" id="inquiry"><div class="wrap"><h2>{lab[0]} · <span id="inq-model-t">{model}</span></h2>
<form class="inq" onsubmit="return sendInq(this)"><label>{lab[1]}<input name="name" required></label>
<label>{lab[2]}<input name="company"></label><label>{lab[3]}<input name="country"></label>
<label>{lab[4]}<input name="email" type="email" required></label><label>WhatsApp<input name="wa"></label>
<label>Model<input name="model" id="inq-model" value="{model}"></label><label>{lab[5]}<input name="qty"></label>
<label class="full">{lab[6]}<textarea name="msg" rows="4"></textarea></label>
<button class="btn" type="submit">{lab[7]}</button></form>
<script>function sendInq(f){{var d=new FormData(f),lines=[];d.forEach(function(v,k){{if(v)lines.push(k+': '+v)}});
lines.push('source: '+location.href);var q=new URLSearchParams(location.search);
['utm_source','utm_medium','utm_campaign'].forEach(function(k){{if(q.get(k))lines.push(k+': '+q.get(k))}});
location.href='mailto:{MAIL}?subject='+encodeURIComponent('Inquiry '+(d.get('model')||'Aolary'))+'&body='+encodeURIComponent(lines.join('\\n'));return false;}}</script></div></section>'''

def write(rel,content):
 p=os.path.join(ROOT,rel); os.makedirs(os.path.dirname(p),exist_ok=True)
 open(p,'w').write(content); print('wrote',rel)

# --- CSS + JS ---
cssp=os.path.join(ROOT,'assets/css/styles.css'); css=open(cssp).read()
if 'V11 SPEC-V3' not in css: open(cssp,'w').write(css+CSS); print('css appended')
os.makedirs(os.path.join(ROOT,'assets/js'),exist_ok=True)
open(os.path.join(ROOT,'assets/js/site.js'),'w').write(JS)

# --- Home H01-H12 ---
for lang,t in T.items():
 d=t['dir']; pre='../' if d else ''
 matrix=''.join(f'<a class="mcard" href="{pre}{d}{href}"><h3>{name}</h3><img src="{pre}{img}" alt="Aolary {name}" loading="lazy"><p>{desc}</p><span class="more">{more} →</span></a>'
   for name,desc,more,href,img in t['matrix'])
 tech4=''.join(f'<div class="feat"><div class="num">0{i+1}</div><h3>{n}</h3><p>{desc}</p><a href="{pre}{d}{href}">{t["view"]}</a></div>'
   for i,(n,desc,href) in enumerate(t['tech4']))
 h05=''.join(f'<a class="card" href="{pre}{d}{href}"><div class="bd"><h3>{n}</h3><p>{desc}</p><span class="more">{t["view"]}</span></div></a>' for n,desc,href in t['h05c'])
 comps=''.join(f'<a class="model" href="{pre}{d}{href}"><span>{n}</span></a>' for n,href in t['comps'])
 partners=''.join(f'<a class="feat" href="{pre}{d}dealers.html"><h3>{p}</h3><p>{t["view"]}</p></a>' for p in t['partners'])
 body=f'''
<section class="hero scene-product"><div class="wrap hero-grid"><div>
<div class="eyebrow">{t['eyebrow']}</div><h1>{t['h1']}</h1><p class="lede">{t['lede']}</p>
<div class="cta"><a class="btn" href="{pre}{d}products.html">{t['explore']}</a>
<a class="btn ghost" href="{pre}{d}contact.html#inquiry">{t['quote']}</a></div></div>
<div class="hero-visual"><img src="{pre}assets/img/catalog-hd/q01.svg" alt="Aolary Q01"></div></div></section>
<section class="sec"><div class="wrap"><h2>{t['h02']}</h2><p class="sub">{t['h02s']}</p><div class="matrix">{matrix}</div></div></section>
<section class="sec scene-lab"><div class="wrap"><div class="eyebrow">AOLARY ENGINEERING</div><h2>{t['h03']}</h2><p class="sub">{t['h03s']}</p><div class="tech4">{tech4}</div></div></section>
<section class="sec scene-product"><div class="wrap split"><div><div class="eyebrow">{t['h04']}</div>
<h2>Q01</h2><h3>{t['h04s']}</h3><div class="stats" style="justify-content:flex-start;border:0">
<div style="padding:20px 36px 20px 0"><b>1:10</b><span>Modulation*</span></div>
<div style="padding:20px 36px"><b>24–32</b><span>kW</span></div>
<div style="padding:20px 0 20px 36px"><b>108%</b><span>LHV</span></div></div>
<p class="note">*{t['h04n']}</p><div class="cta left"><a class="btn" href="{pre}{d}products/c9-pro.html">{t['discover']}</a></div></div>
<div class="hero-visual"><img src="{pre}assets/img/catalog-hd/q01.svg" alt="Aolary Q01" loading="lazy"></div></div></section>
<section class="sec"><div class="wrap"><h2>{t['h05']}</h2><div class="cards three">{h05}</div></div></section>
<section class="sec alt"><div class="wrap"><h2>{t['h06']}</h2><div class="models">{comps}</div></div></section>
<section class="sec scene-living"><div class="wrap"><h2>{t['h07']}</h2><p class="sub">{t['h07s']}</p>
<div class="cta left"><a class="btn ghost" href="{pre}{d}solutions.html">{t['view']}</a></div></div></section>
<section class="sec"><div class="wrap split"><img class="round" src="{pre}assets/img/mac-hd/inspection.svg" alt="Aolary quality testing" loading="lazy">
<div><h2>{t['h08']}</h2><p class="sub">{t['h08s']}</p><a class="btn ghost" href="{pre}{d}factory.html">{t['view']}</a></div></div></section>
<section class="sec alt"><div class="wrap"><h2>{t['h09']}</h2><p class="sub">{t['h09s']}</p><div class="entrances">{partners}</div></div></section>
<section class="sec scene-lab"><div class="wrap"><h2>{t['h10']}</h2><p class="sub">{t['h10s']}</p>
<div class="cta left"><a class="btn" href="{pre}{d}tools.html">{t['open_tools']}</a></div></div></section>
<section class="sec"><div class="wrap"><h2>{t['h11']}</h2><p class="sub">{t['h11s']}</p>
<div class="cta left"><a class="btn ghost" href="{pre}{d}resources.html">{t['res']}</a></div></div></section>
<section class="sec center alt"><div class="wrap"><h2>{t['h12']}</h2><div class="cta">
<a class="btn" href="{WA}">WhatsApp +86 189 2328 0374</a><a class="btn ghost" href="mailto:{MAIL}">{MAIL}</a></div></div></section>'''
 write(d+'index.html',page(lang,pre,'index.html','Aolary',t['lede'],body))

# --- Q01 flagship (c9-pro) ---
Q={
'en':dict(crumb='Products / Gas Boilers / Condensing Series / Q01',tag='CONDENSING SERIES',sub='Full-premix Condensing Gas Boiler',
 lede='Designed for stable heating and efficient heat recovery.',
 feats=['Full-premix combustion','Wide-range modulation','Intelligent temperature control'],
 chap=['Overview','Technology','Performance','Specifications','Installation','Downloads'],
 choose='Choose power',spec='Specifications',dl='Download Datasheet',quote='Request a Quote',
 rows=['Heating area','Hot water ΔT30°C','Expansion tank','Dimensions (H×W×D)','Net weight','Thermal efficiency (LHV)','NOx','Circulation pump'],
 pending='To be confirmed per model datasheet',
 secs=[('combustion','Precision Combustion. Consistent Performance.','Full-premix combustion combines fuel and air before ignition, enabling controlled combustion across a range of operating loads. The combustion system coordinates gas delivery, airflow and flame monitoring to support stable heating performance. Key parts: gas proportional valve, fan, premix unit, burner, ignition and flame detection.'),
 ('modulation','Small Flame. Steady Warmth.','Wide-range modulation matches burner output to building load, reducing start–stop cycling at part load. The interactive demo below assumes a 24 kW unit with 1:10 modulation — a theoretical demonstration, not measured Q01 output or flame behaviour. Verified minimum stable load and flue-gas data will be published per model after testing.'),
 ('condensing','Recover More Heat from Every Combustion Cycle.','Sensible heat passes from hot flue gas to the water circuit; latent heat is recovered when water vapour condenses, which depends on return-water temperature. Low-temperature underfloor and radiator systems gain most. Exchanger material, corrosion design and condensate drainage are confirmed in the model datasheet — no other brand’s exchanger is shown as Q01 structure.'),
 ('control','Intelligent Temperature Control.','Sensors measure, the controller decides, combustion load follows, and temperature feedback closes the loop. The ±0.5°C figure refers to controlled water temperature on Q01; inlet temperature, flow change, setpoint and test period are stated in the model test conditions.'),
 ('hydraulics','Hydraulic System.','Circulation pump, hydraulic module, three-way valve, plate heat exchanger, expansion vessel and flow detection work as one water circuit. Q01 uses a GRUNDFOS pump; the applicable pump model and its real head–flow curve are confirmed per configuration — headline head never replaces head at working flow.'),
 ('quiet','Designed for Quiet Operation.','Fan acoustics, combustion noise, gas-path vibration, pump noise and casing isolation are engineered together. A 28 dB figure is a target under verification and is not published as measured performance until test conditions are confirmed.')],
 demo='Building heat-load demand',demo_out='Simulated output',
 install='Installation',install_s='Clearances, gas, power, water circuit, flue and condensate requirements follow the installation manual for the exact model. Ask us for the manual before project design.',
 downloads='Downloads',dl_s='Catalogue, datasheet and installation manual are sent matched to the selected power.'),
'ru':dict(crumb='Продукция / Газовые котлы / Конденсационная серия / Q01',tag='КОНДЕНСАЦИОННАЯ СЕРИЯ',sub='Конденсационный котёл с полным предварительным смешиванием',
 lede='Стабильное отопление и эффективное использование тепла.',
 feats=['Полное предварительное смешивание','Широкая модуляция','Интеллектуальное управление температурой'],
 chap=['Обзор','Технологии','Производительность','Характеристики','Монтаж','Документация'],
 choose='Выберите мощность',spec='Технические характеристики',dl='Скачать паспорт',quote='Запросить предложение',
 rows=['Площадь отопления','Горячая вода ΔT30°C','Расширительный бак','Габариты (В×Ш×Г)','Масса нетто','Тепловой КПД (LHV)','NOx','Циркуляционный насос'],
 pending='Подтверждается по паспорту модели',
 secs=[('combustion','Точное сгорание. Стабильная работа.','Полное предварительное смешивание соединяет газ и воздух до розжига, обеспечивая управляемое сгорание в диапазоне нагрузок. Система согласует подачу газа, поток воздуха и контроль пламени. Ключевые узлы: модулирующий газовый клапан, вентилятор, узел смешения, горелка, розжиг и контроль пламени.'),
 ('modulation','Малое пламя. Ровное тепло.','Широкая модуляция согласует мощность горелки с нагрузкой здания и сокращает пуски-остановки на частичной нагрузке. Демонстрация ниже предполагает котёл 24 кВт с модуляцией 1:10 — теоретическая демонстрация, а не измеренная мощность Q01. Проверенная минимальная устойчивая нагрузка и данные дымовых газов будут опубликованы по модели после испытаний.'),
 ('condensing','Больше тепла из каждого цикла сгорания.','Явное тепло переходит от дымовых газов к водяному контуру; скрытое тепло возвращается при конденсации пара, что зависит от температуры обратки. Больше всех выигрывают тёплый пол и низкотемпературные радиаторы. Материал теплообменника, антикоррозионная конструкция и отвод конденсата подтверждаются паспортом модели.'),
 ('control','Интеллектуальное управление температурой.','Датчики измеряют, контроллер решает, нагрузка сгорания следует, обратная связь замыкает контур. Значение ±0,5°C относится к управляемой температуре воды Q01; условия испытаний указаны в документации модели.'),
 ('hydraulics','Гидравлическая система.','Циркуляционный насос, гидромодуль, трёхходовой клапан, пластинчатый теплообменник, расширительный бак и датчик расхода работают как единый контур. В Q01 насос GRUNDFOS; применимая модель и реальная кривая напор–расход подтверждаются по конфигурации.'),
 ('quiet','Спроектирован для тихой работы.','Акустика вентилятора, шум сгорания, вибрация газового тракта, шум насоса и изоляция корпуса прорабатываются вместе. Значение 28 дБ — цель на проверке и не публикуется как измеренная характеристика до подтверждения условий испытаний.')],
 demo='Потребность здания в тепле',demo_out='Моделируемая мощность',
 install='Монтаж',install_s='Требования к зазорам, газу, электричеству, водяному контуру, дымоходу и конденсату — по руководству по монтажу точной модели. Запросите руководство до проектирования.',
 downloads='Документация',dl_s='Каталог, паспорт и руководство по монтажу отправляются под выбранную мощность.'),
'zh':dict(crumb='产品中心 / 燃气壁挂炉 / 冷凝系列 / Q01',tag='冷凝系列',sub='全预混冷凝壁挂炉',
 lede='为稳定采暖与高效热回收而设计。',
 feats=['全预混燃烧','宽幅功率调节','智能温度控制'],
 chap=['概览','技术','性能','技术参数','安装','资料下载'],
 choose='选择功率',spec='技术参数',dl='下载参数表',quote='获取报价',
 rows=['采暖面积','生活热水 ΔT30°C','膨胀水箱','尺寸（高×宽×深）','净重','热效率（LHV）','NOx','循环水泵'],
 pending='按型号参数表确认',
 secs=[('combustion','精密燃烧，稳定运行。','全预混燃烧在点火前混合燃气与空气，使燃烧系统在不同负荷下受控运行；燃气供应、空气流量与火焰监测协同控制。关键部件：燃气比例阀、风机、预混装置、燃烧器、点火与火焰检测。'),
 ('modulation','小火苗，稳暖和。','宽幅调节使燃烧功率匹配建筑负荷，减少部分负荷启停。下方演示假设24kW、1:10调节比，为理论演示，不代表Q01实测输出或火焰形态；最小稳定负荷与烟气数据待按型号测试后发布。'),
 ('condensing','从燃烧过程中回收更多热量。','显热由高温烟气传给水路；水蒸气冷凝时回收潜热，取决于回水温度，低温地暖与散热器系统收益最大。换热器材料、耐腐蚀设计与冷凝水排放按型号参数表确认，不用其他品牌换热器冒充Q01结构。'),
 ('control','智能温度控制。','传感器采集、控制器判断、燃烧负荷调节、温度反馈形成闭环。±0.5°C指Q01受控水温；入口水温、流量变化、设定温度与测试周期见型号测试条件。'),
 ('hydraulics','水力系统。','循环水泵、水路模块、三通阀、板式换热器、膨胀水箱与流量检测组成统一水路。Q01配置格兰富水泵；适用型号与真实扬程-流量曲线按配置确认，最大扬程不代替工作流量下的可用扬程。'),
 ('quiet','为安静运行而设计。','风机声学、燃烧噪音、气路振动、水泵噪音与机身隔振协同设计。28dB为待核实目标，测试条件确认前不作为实测性能发布。')],
 demo='建筑热负荷需求',demo_out='模拟输出功率',
 install='安装要求',install_s='安装空间、燃气、电源、水路、排烟与冷凝水要求按具体型号安装手册。项目设计前请向我们索取手册。',
 downloads='技术资料',dl_s='图册、参数表与安装手册按所选功率匹配发送。'),
}
P=[dict(kw=24,area='80–150 m²',dhw='10 kg/min',tank='5 L'),dict(kw=28,area='150–190 m²',dhw='11.8 kg/min',tank='5 L'),dict(kw=32,area='190–230 m²',dhw='13.4 kg/min',tank='7 L')]
for lang,q in Q.items():
 d=T[lang]['dir']; pre='../../' if d else '../'
 chap=''.join(f'<a href="#{i}">{c}</a>' for i,c in zip(['overview','technology','performance','specs','installation','downloads'],q['chap']))
 feats=''.join(f'<span>{f}</span>' for f in q['feats'])
 thumbs=''.join(f'<button type="button" class="{"on" if i==0 else ""}" data-src="{pre}{src}"><img src="{pre}{src}" alt="Q01 view {i+1}"></button>'
  for i,src in enumerate(['assets/img/catalog-hd/q01.svg','assets/img/mac-hd/inspection.svg','assets/img/mac-hd/burner.svg','assets/img/mac-hd/pump.svg']))
 secs=''
 for sid,title,text in q['secs']:
  extra=''
  if sid=='modulation':
   extra=f'''<label>{q['demo']}: <b id="demo-pct">50%</b></label>
   <input type="range" id="demo-load" min="10" max="100" step="5" value="50">
   <div class="out" id="demo-out" style="font-size:40px;font-weight:700;color:#004986">12.0 kW</div><div>{q['demo_out']}</div>
   <script>var dl=document.getElementById("demo-load");function demo(){{var v=+dl.value;
   document.getElementById("demo-pct").textContent=v+"%";
   document.getElementById("demo-out").textContent=Math.max(2.4,24*v/100).toFixed(1)+" kW";}}
   dl.addEventListener("input",demo);demo();</script>'''
  if sid=='control':
   loop=['Sensor','Controller','Combustion load','Temperature feedback'] if lang=='en' else (['Датчик','Контроллер','Нагрузка сгорания','Обратная связь'] if lang=='ru' else ['传感器采集','控制器判断','燃烧负荷调节','温度反馈'])
   extra='<div class="loop">'+''.join(f'<div class="feat"><b>{x}</b></div>' for x in loop)+'</div>'
  secs+=f'<section class="sec" id="{sid}"><div class="wrap article"><h2>{title}</h2><p>{text}</p>{extra}</div></section>'
 body=f'''
<nav class="crumbs wrap">{q['crumb']}</nav>
<section class="sec top" id="overview"><div class="wrap split product">
<div><div class="gallery-main"><img id="q01-main" src="{pre}assets/img/catalog-hd/q01.svg" alt="Aolary Q01"></div>
<div class="thumbs">{thumbs}</div></div>
<div><div class="tag">{q['tag']}</div><h1 class="h1">Q01</h1><h3>{q['sub']}</h3><p class="sub">{q['lede']}</p>
<div class="badges">{feats}</div>
<h3 class="choose">{q['choose']}</h3>
<select class="pw-sel" id="pw-sel">{''.join(f'<option value="{i}">{p["kw"]} kW</option>' for i,p in enumerate(P))}</select>
<h3 class="choose">{q['spec']} · <span id="sp-kw">24 kW</span></h3>
<table class="spec">
<tr><th>{q['rows'][0]}</th><td id="sp-area">{P[0]['area']}</td></tr>
<tr><th>{q['rows'][1]}</th><td id="sp-dhw">{P[0]['dhw']}</td></tr>
<tr><th>{q['rows'][2]}</th><td id="sp-tank">{P[0]['tank']}</td></tr>
<tr><th>{q['rows'][3]}</th><td>— <small>({q['pending']})</small></td></tr>
<tr><th>{q['rows'][4]}</th><td>— <small>({q['pending']})</small></td></tr>
<tr><th>{q['rows'][5]}</th><td>108%</td></tr><tr><th>{q['rows'][6]}</th><td>≤30</td></tr>
<tr><th>{q['rows'][7]}</th><td>GRUNDFOS</td></tr></table>
<div class="cta left"><a class="btn" href="#inquiry">{q['quote']}</a>
<a class="btn ghost" id="dl-link" href="mailto:{MAIL}?subject=Q01%2024kW%20datasheet">{q['dl']}</a></div>
</div></div></section>
<nav class="chapnav"><div class="wrap">{chap}</div></nav>
<div id="technology"></div><div id="performance"></div>{secs}
<section class="sec alt" id="specs"><div class="wrap article"><h2>{q['spec']}</h2><p>{q['pending']}: dimensions, net weight, gas inlet pressure, pump head and modulation test data are published per model after verification — blank fields are never filled with estimates.</p></div></section>
<section class="sec" id="installation"><div class="wrap article"><h2>{q['install']}</h2><p>{q['install_s']}</p></div></section>
<section class="sec alt" id="downloads"><div class="wrap article"><h2>{q['downloads']}</h2><p>{q['dl_s']}</p>
<div class="cta left"><a class="btn ghost" href="{pre}{d}resources.html">{T[lang]['res']}</a></div></div></section>
{inquiry(lang,'Q01 24 kW')}
<script>var P={json.dumps(P)};
document.getElementById('pw-sel').addEventListener('change',function(){{var p=P[+this.value];
document.getElementById('sp-kw').textContent=p.kw+' kW';
['area','dhw','tank'].forEach(function(k){{document.getElementById('sp-'+k).textContent=p[k]}});
var m='Q01 '+p.kw+' kW';document.getElementById('inq-model').value=m;
document.getElementById('inq-model-t').textContent=m;
document.getElementById('dl-link').href='mailto:{MAIL}?subject='+encodeURIComponent(m+' datasheet');}});
var h=location.hash.match(/(\\d+)kw/);if(h){{var i=P.findIndex(function(p){{return p.kw==h[1]}});
if(i>0){{var s=document.getElementById('pw-sel');s.value=i;s.dispatchEvent(new Event('change'));}}}}</script>'''
 write(d+'products/c9-pro.html',page(lang,pre,'products/c9-pro.html','Q01',q['lede'],body))

# --- AS19 + compare + heat pumps ---
A={
'en':dict(as_t='Practical Heating. Everyday Comfort.',as_s='Conventional gas boiler series for residential heating and domestic hot water. Reliable, serviceable, mature technology — configured per market.',
 as_mods=[('Conventional combustion','Fire-row burner, proportional gas regulation and combustion stability.'),('Primary heat exchanger','Copper tube and fin structure, heat-exchange area and durability — confirmed per model.'),('Domestic hot water','Hot-water response, temperature control and exchange method per configuration.'),('Hydraulic circulation','Pump, water circuit and system matching.'),('Safety protection','Flame, overheat, low-water and flue protections as fitted to the model.'),('Controls & maintenance','Real control panel, component access and service convenience.')],
 cmp_t='Condensing vs Conventional',cmp_s='Different markets, budgets, gas conditions and service capacity decide suitability — conventional is not “outdated”, it is a different fit.',
 cmp_cols=['Dimension','Full-premix condensing','Conventional'],cmp_rows=[['Combustion','Full-premix','Per actual burner structure'],['Heat recovery','Flue-gas latent heat usable','Sensible heat recovery'],['Minimum load','Per model test data','Per model test data'],['System fit','Low-temperature systems gain condensing advantage','Conventional heating systems'],['Condensate drain','Required','Usually no dedicated condensate drain'],['Purchase cost','Per configuration quotation','Per configuration quotation'],['Maintenance','Per structure and manual','Per structure and manual']],
 hp_t='Heat from the Air. Engineered for Modern Heating.',hp_s='Air source heat pumps use an independent product template: refrigeration cycle, low-temperature capacity, inverter control, COP/SCOP with test conditions, defrost, refrigerant and performance curves. Model data below is to be confirmed — no COP is published without air/water temperature conditions (e.g. A7/W35, A−7/W35, A−7/W55).',
 hp_rows=['Rated heating capacity','Heating input power','COP / SCOP','Minimum operating ambient','Maximum flow temperature','Refrigerant','Compressor type','Rated water flow / resistance','Sound power','Power supply','Dimensions / net weight'],pending='To be confirmed per model'),
'ru':dict(as_t='Практичное отопление. Повседневный комфорт.',as_s='Обычная серия газовых котлов для жилого отопления и горячего водоснабжения. Надёжная, обслуживаемая, зрелая технология — конфигурация под рынок.',
 as_mods=[('Обычное сгорание','Горелка с огненными рядами, пропорциональное регулирование газа и стабильность сгорания.'),('Первичный теплообменник','Медная труба и рёбра, площадь теплообмена и долговечность — по модели.'),('Горячее водоснабжение','Отклик горячей воды, управление температурой и способ теплообмена по конфигурации.'),('Гидравлическая циркуляция','Насос, водяной контур и согласование с системой.'),('Защитные функции','Пламя, перегрев, низкий уровень воды и дымоход — как установлено на модели.'),('Управление и обслуживание','Реальная панель управления, доступ к узлам и удобство сервиса.')],
 cmp_t='Конденсационный или обычный',cmp_s='Рынок, бюджет, условия газа и сервисные возможности определяют пригодность — обычный котёл не «устаревший», а другой вариант под задачу.',
 cmp_cols=['Критерий','Полное предварительное смешение','Обычный'],cmp_rows=[['Сгорание','Полное предварительное смешивание','По реальной конструкции горелки'],['Утилизация тепла','Скрытое тепло дымовых газов доступно','Утилизация явного тепла'],['Минимальная нагрузка','По данным испытаний модели','По данным испытаний модели'],['Система','Низкотемпературные системы выигрывают от конденсации','Обычные системы отопления'],['Отвод конденсата','Требуется','Обычно отдельный отвод не предусмотрен'],['Стоимость покупки','По котировке конфигурации','По котировке конфигурации'],['Обслуживание','По конструкции и руководству','По конструкции и руководству']],
 hp_t='Тепло из воздуха. Для современного отопления.',hp_s='Воздушные тепловые насосы используют отдельный шаблон: холодильный цикл, низкотемпературная мощность, инверторное управление, COP/SCOP с условиями испытаний, оттайка, хладагент и кривые производительности. Данные моделей ниже подлежат подтверждению — COP не публикуется без условий воздух/вода (например A7/W35, A−7/W35, A−7/W55).',
 hp_rows=['Номинальная тепловая мощность','Потребляемая мощность','COP / SCOP','Минимальная температура работы','Максимальная температура подачи','Хладагент','Тип компрессора','Расход воды / сопротивление','Звуковая мощность','Электропитание','Габариты / масса нетто'],pending='Подтверждается по модели'),
'zh':dict(as_t='实用采暖，日常舒适。',as_s='常规燃气壁挂炉系列，面向住宅采暖与生活热水。可靠、易维护、技术成熟——按市场配置。',
 as_mods=[('常规燃烧系统','火排、燃气比例调节及燃烧稳定性。'),('主换热器','铜管翅片结构、换热面积及耐久性，按型号确认。'),('生活热水','热水响应、温度控制与换热方式按配置。'),('水力循环','水泵、水路结构及系统匹配。'),('安全保护','熄火、过热、缺水、排烟等按型号实际配置。'),('操作与维护','真实控制面板、配件可达性与维护便利性。')],
 cmp_t='冷凝与常规对比',cmp_s='不同市场的采购预算、燃气条件、安装环境和售后能力决定适用性——常规机不是落后，而是不同适配。',
 cmp_cols=['对比维度','全预混冷凝系列','常规系列'],cmp_rows=[['燃烧方式','全预混','按实际燃烧结构确认'],['热量回收','可利用烟气冷凝潜热','常规显热回收'],['最小运行负荷','以具体型号测试为准','以具体型号测试为准'],['系统匹配','低温采暖具有冷凝运行优势','常规采暖系统'],['冷凝水排放','需要','通常不设置专用冷凝排水'],['采购成本','根据配置报价','根据配置报价'],['维护要求','根据结构及说明书','根据结构及说明书']],
 hp_t='取热于空气，为现代采暖而设计。',hp_s='空气源热泵采用独立产品模板：制冷循环、低温制热能力、变频控制、带测试条件的COP/SCOP、智能除霜、制冷剂与性能曲线。以下型号数据待确认——无空气/水温工况（如A7/W35、A−7/W35、A−7/W55）不发布COP。',
 hp_rows=['额定制热量','制热输入功率','COP / SCOP','最低运行环境温度','最高出水温度','制冷剂','压缩机类型','额定水流量 / 水阻','声功率级','供电电压','尺寸 / 净重'],pending='按型号待确认'),
}
for lang,a in A.items():
 d=T[lang]['dir']; pre='../../' if d else '../'
 mods=''.join(f'<div class="feat"><h3>{n}</h3><p>{x}</p></div>' for n,x in a['as_mods'])
 body=f'''<section class="sec top"><div class="wrap split product">
<div class="gallery-main"><img src="{pre}assets/img/catalog-hd/as19.svg" alt="Aolary AS19"></div>
<div><div class="tag">CONVENTIONAL GAS BOILER SERIES</div><h1 class="h1">AS19</h1><h3>{a['as_t']}</h3>
<p class="sub">{a['as_s']}</p><div class="badges"><span>95%</span></div>
<div class="cta left"><a class="btn" href="#inquiry">{T[lang]['quote']}</a>
<a class="btn ghost" href="{pre}{d}products/compare.html">{a['cmp_t']}</a></div></div></div></section>
<section class="sec alt"><div class="wrap"><div class="cards three">{mods}</div></div></section>{inquiry(lang,'AS19')}'''
 write(d+'products/as19.html',page(lang,pre,'products/as19.html','AS19',a['as_s'],body))
 rows=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in a['cmp_rows'])
 body=f'''<section class="sec top"><div class="wrap"><h1 class="h1">{a['cmp_t']}</h1><p class="sub">{a['cmp_s']}</p>
<table class="compare"><tr>{''.join(f'<th>{c}</th>' for c in a['cmp_cols'])}</tr>{rows}</table>
<div class="cta left"><a class="btn" href="{pre}{d}products/c9-pro.html">Q01</a>
<a class="btn ghost" href="{pre}{d}products/as19.html">AS19</a></div></div></section>'''
 write(d+'products/compare.html',page(lang,pre,'products/compare.html',a['cmp_t'],a['cmp_s'],body))
 hprows=''.join(f'<tr><th>{r}</th><td>— <small>({a["pending"]})</small></td></tr>' for r in a['hp_rows'])
 body=f'''<section class="sec top scene-product"><div class="wrap"><div class="eyebrow">AOLARY HEAT PUMP TECHNOLOGY</div>
<h1 class="h1">{a['hp_t']}</h1><p class="sub">{a['hp_s']}</p>
<table class="spec">{hprows}</table>
<div class="cta left"><a class="btn" href="#inquiry">{T[lang]['quote']}</a></div></div></section>{inquiry(lang,'Heat Pump')}'''
 write(d+'products/heat-pumps.html',page(lang,pre,'products/heat-pumps.html','Heat Pumps',a['hp_s'],body))

# --- Technology centre + 3 topics (10-section structure) ---
SYS={
'en':[('Combustion Engineering',['Atmospheric combustion','Full-premix combustion','Wide-range modulation','Low-NOx combustion','Ignition stability','Combustion acoustics']),
('Heat Transfer Engineering',['Copper fin-tube','Plate heat exchange','Condensing heat exchange','Secondary condensing','Corrosion & fouling']),
('Hydraulic Engineering',['Pump performance','Hydraulic balance','System resistance','Flow matching','Bypass systems']),
('Control Engineering',['Temperature control','Load response','Weather compensation','Fault diagnostics','Remote control']),
('Safety Engineering',['Combustion safety','Overheat protection','Flue monitoring','Frost protection']),
('Heat Pump Engineering',['Refrigeration cycle','Low-temperature heating','Inverter control','COP & SCOP','Defrost technology'])],
'ru':[('Инженерия сгорания',['Атмосферное сгорание','Полное предварительное смешивание','Широкая модуляция','Низкие NOx','Стабильность розжига','Акустика сгорания']),
('Инженерия теплообмена',['Медные ребристые','Пластинчатый теплообмен','Конденсационный теплообмен','Вторичная конденсация','Коррозия и загрязнение']),
('Гидравлическая инженерия',['Характеристики насоса','Гидравлическая балансировка','Сопротивление системы','Согласование расхода','Байпасные системы']),
('Инженерия управления',['Управление температурой','Реакция на нагрузку','Погодная компенсация','Диагностика неисправностей','Удалённое управление']),
('Инженерия безопасности',['Безопасность сгорания','Защита от перегрева','Контроль дымохода','Защита от замерзания']),
('Инженерия тепловых насосов',['Холодильный цикл','Низкотемпературное отопление','Инверторное управление','COP и SCOP','Технология оттайки'])],
'zh':[('燃烧工程',['大气式燃烧','全预混燃烧','宽幅调节','低氮燃烧','点火稳定性','燃烧声学']),
('换热工程',['铜管翅片换热','板式换热','冷凝换热','二次冷凝','腐蚀与结垢']),
('水力工程',['水泵性能','水力平衡','系统阻力','流量匹配','旁通系统']),
('控制工程',['恒温控制','负荷响应','温度补偿','故障诊断','远程控制']),
('安全工程',['燃烧安全','过热保护','排烟监测','防冻保护']),
('热泵工程',['制冷循环','低温制热','变频控制','COP与SCOP','除霜技术'])],
}
TOPIC_LINKS={'en':['technology/full-premix.html','technology/modulation.html','technology/condensing.html'],
'ru':['technology/full-premix.html','technology/modulation.html','technology/condensing.html'],
'zh':['technology/full-premix.html','technology/modulation.html','technology/condensing.html']}
for lang in T:
 d=T[lang]['dir']; pre='../' if d else ''
 cards=''
 for i,(name,topics) in enumerate(SYS[lang]):
  links=''
  for j,tp in enumerate(topics):
   href=None
   if i==0 and j==1: href=TOPIC_LINKS[lang][0]
   if i==0 and j==2: href=TOPIC_LINKS[lang][1]
   if i==1 and j==2: href=TOPIC_LINKS[lang][2]
   links+=f'<a href="{pre}{d}{href}">{tp} →</a>' if href else f'<span style="display:block;padding:4px 0;color:#64748B">{tp}</span>'
  cards+=f'<div class="feat"><h3>{name}</h3>{links}</div>'
 title={'en':'Understanding Heat. Engineering Performance.','ru':'Понимать тепло. Проектировать производительность.','zh':'理解热量，工程性能。'}[lang]
 sub={'en':'Explore the science and engineering behind modern heating systems. Industry knowledge is distinguished from Aolary product capability throughout.',
 'ru':'Наука и инженерия современных систем отопления. Отраслевые знания везде отделены от возможностей продукции Aolary.',
 'zh':'探索现代采暖系统背后的科学与工程。全站区分行业通用知识与Aolary具体产品能力。'}[lang]
 body=f'''<section class="sec top scene-lab"><div class="wrap"><div class="eyebrow">AOLARY TECHNOLOGY</div>
<h1 class="h1">{title}</h1><p class="sub">{sub}</p></div></section>
<section class="sec"><div class="wrap"><div class="dir6">{cards}</div></div></section>'''
 write(d+'technology.html',page(lang,pre,'technology.html','Technology',sub,body))

SEC_T={'en':['The engineering problem','Working principle','Core components & structure','Key performance variables','Engineering data & curves','Application value','Limits & conditions','Related products & components','Standards & test basis','Technical consultation'],
'ru':['Инженерная задача','Принцип работы','Ключевые узлы и структура','Ключевые переменные производительности','Инженерные данные и кривые','Ценность применения','Ограничения и условия','Связанные продукты и компоненты','Стандарты и основа испытаний','Техническая консультация'],
'zh':['解决什么工程问题','工作原理','核心部件及结构','影响性能的关键变量','工程数据与性能曲线','实际应用价值','技术限制与适用条件','相关产品及配件','参考标准与检测依据','技术咨询']}
TOPICS={
'full-premix':{
 'en':('Full-premix Combustion','Gas and air are mixed before the burner so the flame burns with a controlled air–gas ratio across the load range.'),
 'ru':('Горение с полным предварительным смешиванием','Газ и воздух смешиваются до горелки, поэтому пламя горит с контролируемым соотношением воздух–газ во всём диапазоне нагрузки.'),
 'zh':('全预混燃烧技术','燃气与空气在燃烧器前预先混合，火焰在不同负荷下以受控空燃比燃烧。')},
'modulation':{
 'en':('Wide-range Modulation','Modulation matches burner output to building load instead of full-power start–stop cycling.'),
 'ru':('Широкая модуляция мощности','Модуляция согласует мощность горелки с нагрузкой здания вместо пусков-остановок на полной мощности.'),
 'zh':('宽幅功率调节','调节使燃烧功率匹配建筑负荷，而不是满功率启停运行。')},
'condensing':{
 'en':('Condensing Heat Recovery','Condensing boilers recover latent heat from flue-gas water vapour when return water is cool enough.'),
 'ru':('Конденсационная утилизация тепла','Конденсационные котлы возвращают скрытое тепло водяного пара дымовых газов, когда обратка достаточно холодная.'),
 'zh':('冷凝热回收','当回水温度足够低时，冷凝壁挂炉回收烟气中水蒸气的潜热。')},
}
GEN={
'en':['Part-load operation, emissions and comfort are decided here — not at full power alone.',
 'Energy, mass and control flows are balanced as one system; changing one variable moves the others.',
 'Valve, fan, burner, exchanger, pump and controller must be matched — a single upgraded part does not make a system.',
 'Gas quality and pressure, air supply, water temperatures, flow rate and installation quality dominate real results.',
 'Curves are published only from verified model test data with conditions stated. Demonstration values are labelled as demonstrations.',
 'Stable temperature, fewer start–stop cycles, lower fuel use at part load and fewer service callbacks.',
 'Performance depends on system temperatures, gas supply and installation. Industry principles do not imply every model has every capability.',
 'See Q01, C7, AS19 and the components centre for the products using this technology.',
 'Applicable standards and test reports are confirmed per model and market before quotation.',
 'Send us your market, gas conditions and target power — we reply with matched models and documents.'],
'ru':['Работа на частичной нагрузке, выбросы и комфорт решаются здесь — не только на полной мощности.',
 'Потоки энергии, массы и управления сбалансированы как единая система; изменение одной переменной двигает остальные.',
 'Клапан, вентилятор, горелка, теплообменник, насос и контроллер должны быть согласованы — одна улучшенная деталь не делает систему.',
 'Качество и давление газа, подача воздуха, температуры воды, расход и качество монтажа определяют реальный результат.',
 'Кривые публикуются только по проверенным данным испытаний модели с указанием условий. Демонстрационные значения помечены как демонстрации.',
 'Стабильная температура, меньше пусков-остановок, меньше расход топлива на частичной нагрузке и меньше повторных вызовов.',
 'Производительность зависит от температур системы, подачи газа и монтажа. Отраслевые принципы не означают, что каждая модель обладает каждой возможностью.',
 'Смотрите Q01, C7, AS19 и центр компонентов — продукты с этой технологией.',
 'Применимые стандарты и протоколы испытаний подтверждаются по модели и рынку до котировки.',
 'Пришлите рынок, условия газа и целевую мощность — ответим подобранными моделями и документами.'],
'zh':['部分负荷运行、排放与舒适性在这里决定——不只在满功率时。',
 '能量、质量与控制流作为一个系统平衡；改变一个变量会影响其他变量。',
 '阀、风机、燃烧器、换热器、水泵与控制器必须匹配——单个升级部件不等于系统。',
 '燃气品质与压力、空气供应、水温、流量与安装质量决定真实结果。',
 '曲线只按已核验型号测试数据发布并注明条件；演示值明确标注为演示。',
 '温度稳定、启停更少、部分负荷更省气、售后回调更少。',
 '性能取决于系统温度、供气与安装。行业原理不意味着每个型号都具备每项能力。',
 '见Q01、C7、AS19与配件中心中采用该技术的产品。',
 '适用标准与检测报告在报价前按型号与市场确认。',
 '告诉我们您的市场、燃气条件与目标功率——我们回复匹配型号与资料。']}
for slug,langs in TOPICS.items():
 for lang,(title,intro) in langs.items():
  d=T[lang]['dir']; pre='../../' if d else '../'
  secs=''.join(f'<h2>{i+1}. {h}</h2><p>{GEN[lang][i]}</p>' for i,h in enumerate(SEC_T[lang]))
  body=f'''<section class="sec top scene-lab"><div class="wrap"><div class="eyebrow">AOLARY TECHNOLOGY</div>
<h1 class="h1">{title}</h1><p class="sub">{intro}</p></div></section>
<section class="sec"><div class="wrap article">{secs}
<div class="cta left"><a class="btn" href="{pre}{d}contact.html#inquiry">{T[lang]['quote']}</a>
<a class="btn ghost" href="{pre}{d}products/c9-pro.html">Q01</a></div></div></section>'''
  write(d+f'technology/{slug}.html',page(lang,pre,f'technology/{slug}.html',title,intro,body))

# --- Partners four entrances (inject), resources, privacy ---
PART={
'en':('Your Heating Technology Partner in China.','Product sourcing, technical evaluation, OEM coordination and quality management. Own manufacturing and partner manufacturing are distinguished clearly; services are published per real capability.',
 [('OEM Partnership','Configuration confirmation, brand & packaging customisation, sample review, production coordination, quality inspection, technical documents and delivery support.'),
 ('Distribution','Product portfolio, market configuration, technical documents, spare-parts supply, training and after-sales support.'),
 ('Project Procurement','Requirement analysis, equipment selection, supplier matching, parameter verification and delivery management.'),
 ('China Supply-Chain Services','Supplier evaluation, technical verification, configuration matching, sample validation, quality inspection, production coordination, multi-supplier consolidation and delivery coordination.')]),
'ru':('Ваш партнёр по отопительным технологиям в Китае.','Поиск продукции, техническая оценка, координация OEM и управление качеством. Собственное и партнёрское производство чётко разделяются; услуги публикуются по реальным возможностям.',
 [('OEM-партнёрство','Подтверждение конфигурации, бренд и упаковка, проверка образцов, координация производства, контроль качества, документация и поддержка поставки.'),
 ('Дистрибуция','Продуктовый портфель, конфигурация под рынок, документация, запчасти, обучение и послепродажная поддержка.'),
 ('Проектные закупки','Анализ требований, подбор оборудования, поиск поставщиков, проверка параметров и управление поставкой.'),
 ('Услуги цепочки поставок в Китае','Оценка поставщиков, техническая проверка, согласование конфигурации, валидация образцов, контроль качества, координация производства, консолидация поставщиков и поставки.')]),
'zh':('您在中国的采暖技术合作伙伴。','产品采购、技术评估、OEM协调与质量管理。自有制造与合作制造明确区分，服务按真实可执行能力发布。',
 [('OEM合作','产品配置确认、品牌及包装定制、样品审核、生产协调、质量检验、技术资料与交付支持。'),
 ('经销商合作','产品组合、目标市场配置、技术资料、备件供应、产品培训与售后支持。'),
 ('工程采购','需求分析、设备选型、供应商匹配、技术参数审核与交付管理。'),
 ('中国供应链服务','供应商筛选评估、参数技术核验、配置市场匹配、样品确认、质量检验、生产协调、多供应商整合与交付协调。')]),
}
for lang,(title,sub,cards) in PART.items():
 d=T[lang]['dir']; p=os.path.join(ROOT,d+'dealers.html'); h=open(p).read()
 if 'V11-PARTNERS' not in h:
  pre='../' if d else ''
  sec=f'''<!--V11-PARTNERS--><section class="sec scene-lab"><div class="wrap"><h2>{title}</h2><p class="sub">{sub}</p>
<div class="entrances">{''.join(f'<div class="feat"><h3>{n}</h3><p>{x}</p></div>' for n,x in cards)}</div></div></section>'''
  h=h.replace('</main>',sec+'</main>') if '</main>' in h else h.replace('<footer',sec+'<footer',1)
  open(p,'w').write(h); print('partners injected',lang)

RES={
'en':('Technical Resources','Catalogues, datasheets, installation manuals and technical articles — sent matched to model and language. Tell us the model and we reply with the matching files.',
 [('Product catalogue','Full range overview by series and power.'),('Datasheets','Parameter sheets per model and power.'),('Installation manuals','Installation, flue, condensate and commissioning requirements.'),('Technical articles','Combustion, heat transfer, hydraulics, control and safety.')]),
'ru':('Техническая документация','Каталоги, паспорта, руководства по монтажу и технические статьи — отправляются под модель и язык. Укажите модель, и мы пришлём подходящие файлы.',
 [('Каталог продукции','Обзор линейки по сериям и мощности.'),('Паспорта','Листы параметров по модели и мощности.'),('Руководства по монтажу','Монтаж, дымоход, конденсат и ввод в эксплуатацию.'),('Технические статьи','Сгорание, теплообмен, гидравлика, управление и безопасность.')]),
'zh':('资源中心','图册、参数表、安装手册与技术文章——按型号与语言匹配发送。告诉我们型号，我们回复对应文件。',
 [('产品图册','按系列与功率的完整产品概览。'),('参数表','按型号与功率的参数单页。'),('安装手册','安装、排烟、冷凝水与调试要求。'),('技术文章','燃烧、换热、水力、控制与安全。')]),
}
PRIV={
'en':('Privacy Policy','We collect only the information you send through inquiry forms and email — name, company, country, contact details, product interest and requirements — to reply to your inquiry and manage the business relationship. Inquiry data is sent to savannah.chang@aolarytech.com. We do not sell personal data. UTM parameters may be included to understand which channel an inquiry came from; we do not use invasive personal tracking. To access, correct or delete your data, email us.'),
'ru':('Политика конфиденциальности','Мы собираем только информацию, которую вы отправляете через формы запроса и email — имя, компанию, страну, контакты, интерес к продукции и требования — чтобы ответить на запрос и вести деловые отношения. Данные запроса отправляются на savannah.chang@aolarytech.com. Мы не продаём персональные данные. Параметры UTM могут включаться, чтобы понять канал запроса; мы не используем навязчивое персональное отслеживание. Для доступа, исправления или удаления данных напишите нам.'),
'zh':('隐私政策','我们只收集您通过询盘表单与邮件发送的信息——姓名、公司、国家、联系方式、意向产品与需求——用于回复询盘与管理业务关系。询盘数据发送至 savannah.chang@aolarytech.com。我们不出售个人数据。可能包含UTM参数以了解询盘渠道；我们不进行侵入式个人追踪。如需访问、更正或删除您的数据，请发邮件联系我们。'),
}
for lang,(title,sub,cards) in RES.items():
 d=T[lang]['dir']; pre='../' if d else ''
 body=f'''<section class="sec top"><div class="wrap"><h1 class="h1">{title}</h1><p class="sub">{sub}</p>
<div class="cards">{''.join(f'<div class="card"><div class="bd"><h3>{n}</h3><p>{x}</p><a class="more" href="mailto:{MAIL}?subject={n}">{T[lang]["view"]}</a></div></div>' for n,x in cards)}</div>
<div class="cta left"><a class="btn ghost" href="{pre}{d}knowledge.html">FAQ</a>
<a class="btn ghost" href="{pre}{d}tools.html">{T[lang]['h10']}</a></div></div></section>'''
 write(d+'resources.html',page(lang,pre,'resources.html',title,sub,body))
for lang,(title,text) in PRIV.items():
 d=T[lang]['dir']; pre='../' if d else ''
 body=f'<section class="sec top"><div class="wrap article"><h1 class="h1">{title}</h1><p>{text}</p></div></section>'
 write(d+'privacy.html',page(lang,pre,'privacy.html',title,text[:120],body))

# --- Patch all existing EN/RU/ZH pages: site.js + privacy footer link ---
for base,dirs,files in os.walk(ROOT):
 rel=os.path.relpath(base,ROOT)
 if rel.split(os.sep)[0] in ('de','tr','ar','es','fr','shots','backup-blur-20261222','backup-logo-position-20261222') or rel.startswith('shots'):
  continue
 for f in files:
  if not f.endswith('.html'): continue
  p=os.path.join(base,f); h=open(p).read()
  if 'assets/js/site.js' in h: continue
  depth=0 if rel=='.' else rel.count(os.sep)+1
  pre='../'*depth
  h=h.replace('</body>',f'<script src="{pre}assets/js/site.js" defer></script></body>')
  open(p,'w').write(h)
print('patched existing pages')

# --- Sitemap ---
sp=os.path.join(ROOT,'sitemap.xml'); sm=open(sp).read()
for d in ['','ru/','zh/']:
 for rel in ['products/as19.html','products/compare.html','products/heat-pumps.html','technology/full-premix.html',
  'technology/modulation.html','technology/condensing.html','resources.html','privacy.html']:
  url=f'https://aolarytech.com/{d}{rel}'
  if url not in sm: sm=sm.replace('</urlset>',f'<url><loc>{url}</loc></url>\n</urlset>')
open(sp,'w').write(sm); print('sitemap ok')
