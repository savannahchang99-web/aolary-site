#!/usr/bin/env python3
# V18 queue: solutions images+details, spec tables, products 3-cat, home carousel, factory strength
import os,re,base64,io
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
changed=set(['assets/css/styles.css','assets/js/site.js','build-v18.py'])
LANGS={'en':'','ru':'ru/','zh':'zh/'}
def pre(lang,depth): return '../'*depth
def shell(lang,src_rel):
    tpl=open(LANGS[lang]+src_rel,encoding='utf-8').read()
    return tpl.split('<main>')[0],'</main>'+tpl.split('</main>')[1]
def fixhead(head,lang,title,desc,rel,depth):
    head=re.sub(r'<title>.*?</title>',f'<title>{title} | Aolary</title>',head)
    head=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',head)
    head=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="https://aolarytech.com/{LANGS[lang]}{rel}">',head)
    names={'en':'English','ru':'Русский','zh':'中文'}
    for l,d in LANGS.items():
        head=re.sub(rf'(<option value=")[^"]*("{" selected" if l==lang else ""}>{names[l]})',
            lambda m,d=d: m.group(1)+'../'*depth+d+rel+m.group(2),head)
    return head
# ---- solution images to embedded svg ----
os.makedirs('assets/img/solutions',exist_ok=True)
RAW={'underfloor':'8914baba','radiators':'6b3594e6','hot-water':'ad1e33a9','commercial':'800da7ea'}
import glob
for name,key in RAW.items():
    f=glob.glob(f'assets/img/solutions-raw/*{key}*.webp')[0]
    im=Image.open(f).convert('RGB'); im.thumbnail((1600,900))
    buf=io.BytesIO(); im.save(buf,'WEBP',quality=82)
    b64=base64.b64encode(buf.getvalue()).decode()
    open(f'assets/img/solutions/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" href="data:image/webp;base64,{b64}"/></svg>')
    changed.add(f'assets/img/solutions/{name}.svg')
SOL=[
 ('home-heating','scene/living-warm.svg',{'zh':('家庭住宅供暖','一台壁挂炉，采暖与生活热水一体。','按户型热负荷选功率：小户型20–24kW、中户型28–32kW、大户型36–40kW或工程机。冷凝机型低温水运行效率最高，配地暖或大面积散热器收益最明显。','Q01全预混冷凝108% / C7二次冷凝104% / A系列95%','选型先算热负荷再定功率，过大频繁启停、过小严寒不够热；烟道、燃气压力与冷凝水排放安装前确认。'),
  'en':('Residential Home Heating','One boiler for space heating and domestic hot water.','Size by heat load: 20–24 kW small homes, 28–32 kW medium, 36–40 kW or commercial units for large homes. Condensing models perform best at low water temperatures with underfloor heating or generously sized radiators.','Q01 fully premixed condensing 108% / C7 secondary condensing 104% / A Series 95%','Calculate heat load before choosing power — oversizing short-cycles, undersizing fails in cold snaps. Confirm flue route, gas pressure and condensate drainage before installation.'),
  'ru':('Отопление частного дома','Один котёл — отопление и горячая вода.','Мощность по теплопотерям: 20–24 кВт малые дома, 28–32 кВт средние, 36–40 кВт или коммерческие модели для больших. Конденсационные котлы эффективнее всего при низкой температуре воды с тёплым полом или увеличенными радиаторами.','Q01 полное предварительное смешение 108% / C7 вторичная конденсация 104% / серия A 95%','Сначала расчёт теплопотерь, затем мощность: избыток — тактование, недостаток — холод в морозы. Дымоход, давление газа и отвод конденсата подтвердить до монтажа.')}),
 ('underfloor','solutions/underfloor.svg',{'zh':('地暖系统','低温水大面积辐射，脚暖头凉、温度均匀。','地暖供水通常35–45℃，正是冷凝炉回收潜热的最佳工况。分集水器分区控制、每回路流量平衡，地面材料导热决定升温速度。','Q01 / C7冷凝系列，配温度补偿曲线运行','地暖热惰性大，适合连续低温运行不适合频繁启停；铺设前做水压试验，膨胀水箱与系统水量匹配。'),
  'en':('Underfloor Heating','Low-temperature radiant heat — warm feet, even comfort.','Underfloor circuits typically run 35–45 °C supply — exactly where condensing boilers recover latent heat best. Manifold zoning and per-loop flow balancing; floor finish conductivity sets warm-up speed.','Q01 / C7 condensing with weather-compensation curve','High thermal inertia suits continuous low-temperature operation, not frequent on/off. Pressure-test before screeding; match expansion vessel to system volume.'),
  'ru':('Тёплый пол','Низкотемпературное лучистое тепло — тёплые ноги, равномерный комфорт.','Контуры тёплого пола обычно 35–45 °C — именно там конденсационный котёл лучше всего возвращает скрытую теплоту. Коллекторное зонирование и балансировка петель; скорость прогрева зависит от покрытия.','Q01 / C7 конденсационные с погодной компенсацией','Большая инерция — для непрерывной низкотемпературной работы, не для частых включений. Опрессовка до стяжки; расширительный бак по объёму системы.')}),
 ('radiators','solutions/radiators.svg',{'zh':('散热器系统','响应快、改造简单，老房升级首选。','散热器按房间热负荷选片数与组数，供水温度越高散热越强但冷凝收益越低；放大散热器面积可用更低水温换取冷凝效率。','A系列 / C7 / Q01均可，恒温阀分区','系统最高点排气、最低点排水；老系统改造先冲洗管路防堵塞板换，水质决定寿命。'),
  'en':('Radiator Systems','Fast response, simple retrofit — first choice for upgrades.','Size radiators per room heat load. Higher supply temperature gives more output but less condensing gain; oversizing radiators lets lower water temperatures recover condensing efficiency.','A Series / C7 / Q01, thermostatic radiator valves for zoning','Vent at high points, drain at low points. Flush old pipework before retrofit to protect the plate exchanger — water quality decides service life.'),
  'ru':('Радиаторное отопление','Быстрый отклик, простой монтаж — первый выбор при модернизации.','Радиаторы по теплопотерям комнат. Выше температура подачи — больше теплоотдача, но меньше конденсационный выигрыш; увеличенные радиаторы позволяют снизить температуру и вернуть эффективность.','Серия A / C7 / Q01, термостатические клапаны по зонам','Воздухоотводчики в верхних точках, слив в нижних. Промывка старых труб перед заменой котла защищает пластинчатый теплообменник.')}),
 ('hot-water','solutions/hot-water.svg',{'zh':('家用生活热水','即开即热，洗澡做饭互不干扰。','双功能机通过板式换热器即时加热生活水，产热水率按ΔT30K标注：24kW约10–11.7kg/min。恒温控制±0.5°C，多点同时用水按总流量选功率。','Q01 24/28/32kW产热水10/11.8/13.4 kg/min（ΔT30K）','水压过低影响点火与流量，进水加过滤防结垢；大户型多浴室考虑储水式或更大功率。'),
  'en':('Domestic Hot Water','Instant hot water for shower and kitchen at once.','Combi boilers heat domestic water instantly via a plate exchanger; output is rated at ΔT30K — about 10–11.7 kg/min at 24 kW. ±0.5 °C control; size by total simultaneous draw-off.','Q01 24/28/32 kW: 10/11.8/13.4 kg/min at ΔT30K','Low water pressure affects ignition and flow; fit inlet filtration against scale. Multi-bathroom homes may need storage or higher power.'),
  'ru':('Горячее водоснабжение','Мгновенная горячая вода для душа и кухни одновременно.','Двухконтурный котёл греет воду мгновенно через пластинчатый теплообменник; производительность при ΔT30K — около 10–11,7 кг/мин при 24 кВт. Контроль ±0,5 °C; мощность по суммарному водоразбору.','Q01 24/28/32 кВт: 10/11,8/13,4 кг/мин при ΔT30K','Низкое давление воды влияет на розжиг и расход; фильтр на входе против накипи. Для нескольких санузлов — накопитель или большая мощность.')}),
 ('commercial','solutions/commercial.svg',{'zh':('商用供暖','酒店、学校、宿舍与小型商业建筑的集中供暖。','大功率工程机或多台并联级联：按负荷自动增减台数，部分负荷只开所需台数，单台维护不停暖。热泵60匹商用机组适合集中热水与采暖。','M6工程机50–65kW双水泵双风机 / 60匹商用热泵','商用项目先做负荷计算与水力平衡，预留检修空间与备件；级联控制与烟道系统按项目设计确认。'),
  'en':('Commercial Heating','Central heating for hotels, schools, dormitories and small commercial buildings.','High-power units or cascaded boilers stage automatically with load — part load runs only the units needed, and one unit can be serviced without losing heat. The 60 HP commercial heat pump suits central hot water and heating.','M6 commercial 50–65 kW, twin pump & fan / 60 HP commercial heat pump','Commercial projects start with load calculation and hydraulic balancing, service access and spares planning; cascade control and flue system confirmed per project design.'),
  'ru':('Коммерческое отопление','Центральное отопление гостиниц, школ, общежитий и малых коммерческих зданий.','Мощные котлы или каскад с автоматическим подключением по нагрузке: на частичной нагрузке работают только нужные агрегаты, обслуживание одного не останавливает тепло. Коммерческий тепловой насос 60 л.с. для централизованной горячей воды и отопления.','M6 коммерческий 50–65 кВт, два насоса и вентилятора / тепловой насос 60 л.с.','Проект начинается с расчёта нагрузки и гидравлической балансировки, доступа для сервиса и запчастей; каскад и дымоход — по проекту.')}),
 ('cold-climate','scene/house-snow.svg',{'zh':('寒冷气候','严寒地区稳定供暖，防冻与低温制热双保险。','壁挂炉不受室外温度影响，是严寒地区主力热源；变频热泵6匹有-20℃工况参数表，可与壁挂炉组成双热源系统，极寒自动切换。','Q01/C7冷凝炉 + 6匹变频热泵（-20℃工况参数）','管道保温与防冻保护按型号说明书设置，停电风险地区预留备用电源方案；热泵低温能力按工况表选型不看铭牌峰值。'),
  'en':('Cold-Climate Heating','Reliable heat in severe cold — frost protection plus low-ambient heat pump.','Gas boilers are unaffected by outdoor temperature and remain the primary heat source in severe climates; the 6 HP inverter heat pump publishes -20 °C condition data and can pair with a boiler as a dual-source system with automatic changeover.','Q01/C7 condensing boiler + 6 HP inverter heat pump (-20 °C data)','Pipe insulation and frost protection per model manual; plan backup power where outages are a risk. Size heat pumps by condition tables, not nameplate peaks.'),
  'ru':('Холодный климат','Надёжное тепло в сильные морозы — защита от замерзания и низкотемпературный тепловой насос.','Газовый котёл не зависит от уличной температуры и остаётся основным источником в суровом климате; инверторный тепловой насос 6 л.с. публикует данные при -20 °C и работает в паре с котлом с автоматическим переключением.','Q01/C7 конденсационный + тепловой насос 6 л.с. (данные при -20 °C)','Теплоизоляция труб и защита от замерзания по инструкции модели; резервное питание при риске отключений. Подбор насоса по таблицам условий, не по пиковой табличке.')}),
]
UI={'zh':dict(eyebrow='解决方案',h1='按场景选系统，不按参数表猜。',sub='六个典型应用场景：系统怎么设计、配什么产品、安装注意什么。点进每一项看完整方案。',design='系统设计',prod='推荐产品',note='工程要点',quote='获取报价',back='← 全部解决方案',more='查看方案 →'),
'en':dict(eyebrow='SOLUTIONS',h1='Choose by scenario, not by spec sheet.',sub='Six typical applications: how the system is designed, which products fit, and what to watch during installation. Open each for the full solution.',design='System design',prod='Recommended products',note='Engineering notes',quote='Request a Quote',back='← All solutions',more='View solution →'),
'ru':dict(eyebrow='РЕШЕНИЯ',h1='Выбор по сценарию, а не по таблице.',sub='Шесть типовых применений: как проектируется система, какая продукция подходит и что учесть при монтаже. Откройте каждое решение полностью.',design='Проектирование системы',prod='Рекомендуемая продукция',note='Инженерные замечания',quote='Запросить цену',back='← Все решения',more='Смотреть решение →')}
os.makedirs('solutions',exist_ok=True)
for lang,dirp in LANGS.items():
    u=UI[lang]; os.makedirs(dirp+'solutions',exist_ok=True)
    cards=''
    for slug,img,txt in SOL:
        t,intro,design,prod,note=txt[lang]
        head,tail=shell(lang,'technology/full-premix.html')
        head=fixhead(head,lang,t,intro[:150],f'solutions/{slug}.html',2 if lang!='en' else 1)
        p='../../' if lang!='en' else '../'
        main=(f'<main><section class="sec top"><div class="wrap"><div class="eyebrow">{u["eyebrow"]}</div><h1 class="h1">{t}</h1><p class="sub">{intro}</p>'
          f'<img src="{p}assets/img/{img}" alt="{t}" style="width:100%;border-radius:18px;margin-top:36px"></div></section>'
          f'<section class="sec"><div class="wrap article"><h2>{u["design"]}</h2><p>{design}</p><h2>{u["prod"]}</h2><p>{prod}</p>'
          f'<h2>{u["note"]}</h2><p>{note}</p><div class="cta left"><a class="btn" href="{p}{dirp}contact.html#inquiry">{u["quote"]}</a>'
          f'<a class="btn ghost" href="{p}{dirp}solutions.html">{u["back"]}</a></div></div></section>')
        out=f'{dirp}solutions/{slug}.html'; open(out,'w',encoding='utf-8').write(head+main+tail); changed.add(out)
        cards+=(f'<a class="card" href="{dirp and "../"+dirp or ""}solutions/{slug}.html"><div class="ph"><img src="{("../" if lang!="en" else "")}assets/img/{img}" alt="{t}" loading="lazy" style="width:100%;height:220px;object-fit:cover"></div>'
                f'<div class="bd"><h3>{t}</h3><p>{intro}</p><span class="more">{u["more"]}</span></div></a>')
    # solutions index: replace first section
    path=dirp+'solutions.html'; s=open(path,encoding='utf-8').read()
    newsec=f'<section class="sec top"><div class="wrap"><div class="eyebrow">{u["eyebrow"]}</div><h1 class="h1">{u["h1"]}</h1><p class="sub">{u["sub"]}</p><div class="cards three">{cards}</div></div></section>'
    s=re.sub(r'<section class="sec top">.*?</section>',newsec,s,count=1,flags=re.S)
    open(path,'w',encoding='utf-8').write(s); changed.add(path)
# ---- spec tables: CSS center+shrink, rename headings ----
css=open('assets/css/styles.css').read()
css+="""
/* Spec tables v18: centered, compact */
table.spec{max-width:860px;margin:0 auto;font-size:15px}
table.spec th,table.spec td{padding:10px 14px}
.catalogue-params .wrap{text-align:center}
.catalogue-params table.spec{text-align:left}
"""
open('assets/css/styles.css','w').write(css)
REN=[('图册参数（2026竖版宣传手册）','技术参数'),('Параметры по каталогу (вертикальный буклет 2026)','Технические характеристики'),
     ('Catalogue parameters (2026 vertical brochure)','Technical specifications'),('Catalog parameters (2026 vertical brochure)','Technical specifications')]
for root,_,fs in os.walk('.'):
    if 'shots' in root or 'backup' in root: continue
    for f in fs:
        if f.endswith('.html'):
            p=os.path.join(root,f); s=open(p,encoding='utf-8',errors='ignore').read(); o=s
            for a,b in REN: s=s.replace(a,b)
            if s!=o: open(p,'w',encoding='utf-8').write(s); changed.add(p)
# ---- products page: 3 categories + more ----
CAT={'zh':dict(eyebrow='产品中心',h1='三类产品，一个工程平台。',sub='壁挂炉、热泵、零部件——先选类别，再选型号。',
  cats=[('壁挂炉','冷凝与常规，20–65kW。Q01全预混108%、C7二次冷凝104%、A系列95%、M6工程机。','catalog-hd/q01.svg','products/c9-pro.html'),
        ('热泵','5匹商用热水、6匹变频、60匹商用机组，参数按工况发布。','heat-pump/hp-6-v2.svg','products/heat-pumps.html'),
        ('零部件','火排、比例阀、换热器、水泵、风机、膨胀水箱与控制系统。','components-codex/burner.svg','components.html')],
  more='更多产品',morep='全部11个壁挂炉型号与配件清单。',view='查看 →'),
'en':dict(eyebrow='PRODUCTS',h1='Three product lines. One engineering platform.',sub='Gas boilers, heat pumps and components — choose the category, then the model.',
  cats=[('Gas Boilers','Condensing and conventional, 20–65 kW. Q01 fully premixed 108%, C7 secondary condensing 104%, A Series 95%, M6 commercial.','catalog-hd/q01.svg','products/c9-pro.html'),
        ('Heat Pumps','5 HP commercial hot water, 6 HP inverter, 60 HP commercial units — data published by condition.','heat-pump/hp-6-v2.svg','products/heat-pumps.html'),
        ('Components','Burners, gas valves, heat exchangers, pumps, fans, expansion vessels and control systems.','components-codex/burner.svg','components.html')],
  more='More products',morep='All 11 boiler models and the full component list.',view='View →'),
'ru':dict(eyebrow='ПРОДУКЦИЯ',h1='Три линейки. Одна инженерная платформа.',sub='Газовые котлы, тепловые насосы и компоненты — сначала категория, затем модель.',
  cats=[('Газовые котлы','Конденсационные и обычные, 20–65 кВт. Q01 108%, C7 104%, серия A 95%, M6 коммерческий.','catalog-hd/q01.svg','products/c9-pro.html'),
        ('Тепловые насосы','5 л.с. коммерческая горячая вода, 6 л.с. инвертор, 60 л.с. коммерческие — данные по условиям.','heat-pump/hp-6-v2.svg','products/heat-pumps.html'),
        ('Компоненты','Горелки, газовые клапаны, теплообменники, насосы, вентиляторы, расширительные баки и управление.','components-codex/burner.svg','components.html')],
  more='Больше продукции',morep='Все 11 моделей котлов и полный список компонентов.',view='Смотреть →')}
for lang,dirp in LANGS.items():
    u=CAT[lang]; p='../' if lang!='en' else ''
    cards=''.join(f'<a class="card" href="{p}{dirp}{link}"><div class="ph"><img src="{p}assets/img/{img}" alt="{t}" loading="lazy"></div><div class="bd"><h3>{t}</h3><p>{d}</p><span class="more">{u["view"]}</span></div></a>' for t,d,img,link in u['cats'])
    more=(f'<details style="margin-top:40px"><summary style="cursor:pointer;font-size:20px;font-weight:700;color:#004986">{u["more"]} — {u["morep"]}</summary>'
          f'<div class="models" style="margin-top:24px">' + ''.join(
            f'<a class="model" href="{p}{dirp}products/{link}"><img src="{p}assets/img/catalog-hd/{img}.svg" alt="{name}" loading="lazy"><span>{name}</span></a>'
            for name,img,link in [('Q01','q01','c9-pro.html'),('F3','f3','c7.html'),('MAX-AS18','max-as18','a-series.html'),('BH1','bh1','a-series.html'),('AS01','as01','a-series.html'),('AS16','as16','a-series.html'),('AS19','as19','as19.html'),('AS06','as06','a-series.html'),('H06','h06','a-series.html'),('H06B','h06b','a-series.html'),('AS01-A','as01-a','m6.html')])
          + f'</div><p style="margin-top:20px"><a href="{p}{dirp}components.html">{u["cats"][2][0]} →</a></p></details>')
    path=dirp+'products.html'; s=open(path,encoding='utf-8').read()
    newsec=f'<section class="sec top"><div class="wrap"><div class="eyebrow">{u["eyebrow"]}</div><h1 class="h1">{u["h1"]}</h1><p class="sub">{u["sub"]}</p><div class="cards three">{cards}</div>{more}</div></section>'
    s=re.sub(r'<section class="sec top">.*?</section>',newsec,s,count=1,flags=re.S)
    open(path,'w',encoding='utf-8').write(s); changed.add(path)
# ---- home carousel at top ----
CAR={'zh':['在家感受到的温暖','客厅采暖 · 壁挂炉','雪夜暖窗 · 热泵','地暖 · 低温高效'],
'en':['Warmth you can feel at home','Living-room heating · gas boiler','Warm windows on a snowy night · heat pump','Underfloor heating · low-temperature efficiency'],
'ru':['Тепло, которое чувствуется дома','Отопление гостиной · газовый котёл','Тёплые окна снежной ночью · тепловой насос','Тёплый пол · низкотемпературная эффективность']}
css=open('assets/css/styles.css').read()
css+="""
/* Home warm carousel v18 */
.warm-carousel{position:relative;overflow:hidden;background:#0C1C30}
.warm-carousel .slides{display:flex;transition:transform .7s ease}
.warm-carousel .slide{min-width:100%;position:relative}
.warm-carousel .slide img{width:100%;height:560px;object-fit:cover;display:block}
.warm-carousel .cap{position:absolute;left:0;right:0;bottom:0;padding:56px 0 36px;background:linear-gradient(transparent,rgba(12,28,48,.82));color:#fff}
.warm-carousel .cap h2{color:#fff;margin:0 0 6px}
.warm-carousel .cap p{margin:0;color:#DCE3E9}
.warm-carousel .arrow{position:absolute;top:50%;transform:translateY(-50%);width:52px;height:52px;border-radius:50%;border:0;background:rgba(255,255,255,.9);color:#0C1C30;font-size:26px;cursor:pointer;z-index:2}
.warm-carousel .prev{left:24px}.warm-carousel .next{right:24px}
.warm-carousel .dots{position:absolute;bottom:16px;right:32px;display:flex;gap:8px;z-index:2}
.warm-carousel .dots button{width:10px;height:10px;border-radius:50%;border:0;background:rgba(255,255,255,.45);cursor:pointer;padding:0}
.warm-carousel .dots button.on{background:#fff}
@media(max-width:768px){.warm-carousel .slide img{height:380px}}
"""
open('assets/css/styles.css','w').write(css)
js=open('assets/js/site.js').read()
js=js.replace("})();",""" // warm carousel auto-play
 var wc=document.querySelector('.warm-carousel');
 if(wc){var sl=wc.querySelector('.slides'),n=sl.children.length,idx=0,timer;
  var dots=wc.querySelectorAll('.dots button');
  function go(i){idx=(i+n)%n;sl.style.transform='translateX(-'+idx*100+'%)';
   dots.forEach(function(d,j){d.classList.toggle('on',j===idx)});}
  function auto(){clearInterval(timer);timer=setInterval(function(){go(idx+1)},4500);}
  wc.querySelector('.prev').onclick=function(){go(idx-1);auto();};
  wc.querySelector('.next').onclick=function(){go(idx+1);auto();};
  dots.forEach(function(d,j){d.onclick=function(){go(j);auto();};});
  wc.addEventListener('mouseenter',function(){clearInterval(timer)});
  wc.addEventListener('mouseleave',auto);auto();}
})();""")
open('assets/js/site.js','w').write(js)
for lang,dirp in LANGS.items():
    p='../' if lang!='en' else ''; caps=CAR[lang]
    imgs=['scene/living-warm.svg','scene/house-snow.svg','solutions/underfloor.svg']
    slides=''.join(f'<div class="slide"><img src="{p}assets/img/{im}" alt="{caps[i+1]}"><div class="cap"><div class="wrap"><h2>{caps[0]}</h2><p>{caps[i+1]}</p></div></div></div>' for i,im in enumerate(imgs))
    car=(f'<section class="warm-carousel" aria-label="{caps[0]}"><div class="slides">{slides}</div>'
         f'<button class="arrow prev" type="button" aria-label="Previous">‹</button><button class="arrow next" type="button" aria-label="Next">›</button>'
         f'<div class="dots"><button class="on" type="button" aria-label="1"></button><button type="button" aria-label="2"></button><button type="button" aria-label="3"></button></div></section>')
    path=dirp+'index.html'; s=open(path,encoding='utf-8').read()
    if 'warm-carousel' not in s:
        s=s.replace('<main>','<main>'+car,1)
        # remove old warm-scene section at bottom
        s=re.sub(r'<section class="sec warm-scene">.*?</section>','',s,flags=re.S)
        open(path,'w',encoding='utf-8').write(s); changed.add(path)
# ---- factory strength ----
FAC={'zh':dict(h='工厂实力',stats=[('10,000+㎡','厂房面积'),('300,000台/年','年产能（按产线配置口径）'),('2013年起','壁挂炉制造经验'),('研发制造一体','设计、制造、检测同厂完成')],
 p='规模制造不是口号：多平台共线生产——经典机、二次冷凝、全预混冷凝与工程机共享核心部件平台；工序协同从火排、换热器到整机装配、逐台检测、包装装柜一条链；批量配套能力让经销商首单就能配齐整机与备件。研发与制造一体，型号改进直接在产线验证，质量、备件与交付由同一家工厂负责。',
 cap='产能口径：年产300,000台为产线配置产能，实际产量随订单结构与排产变化；对外引用以此口径为准。'),
'en':dict(h='Manufacturing Strength',stats=[('10,000+ m²','factory floor'),('300,000 units/year','annual capacity (line-configuration basis)'),('Since 2013','boiler manufacturing'),('R&D + manufacturing','design, build and test in one plant')],
 p='Scale manufacturing in practice: multiple platforms on shared lines — conventional, secondary-condensing, fully premixed condensing and commercial units share a core component platform; process coordination runs from burners and heat exchangers through assembly, per-unit testing, packing and container loading; batch kitting lets distributors stock complete units plus spares from the first order. R&D and manufacturing under one roof means model improvements are validated on the line, and one factory answers for quality, spares and delivery.',
 cap='Capacity basis: 300,000 units/year is configured line capacity; actual output varies with order mix and scheduling.'),
'ru':dict(h='Производственные возможности',stats=[('10 000+ м²','площадь завода'),('300 000 шт./год','годовая мощность (по конфигурации линий)'),('С 2013 года','производство котлов'),('НИОКР + производство','проектирование, сборка и испытания на одном заводе')],
 p='Масштабное производство на практике: несколько платформ на общих линиях — обычные, вторично-конденсационные, полностью предварительно смешанные и коммерческие котлы делят общую компонентную платформу; координация процессов от горелок и теплообменников до сборки, поштучных испытаний, упаковки и загрузки контейнеров; комплектация партиями позволяет дилеру с первого заказа держать котлы и запчасти. НИОКР и производство под одной крышей: улучшения проверяются на линии, один завод отвечает за качество, запчасти и поставку.',
 cap='Основа мощности: 300 000 шт./год — сконфигурированная мощность линий; фактический выпуск зависит от структуры заказов и графика.')}
for lang,dirp in LANGS.items():
    u=FAC[lang]; p='../' if lang!='en' else ''
    stats=''.join(f'<div><strong style="font-size:34px;color:#004986">{a}</strong><p>{b}</p></div>' for a,b in u['stats'])
    sec=(f'<section class="sec alt"><div class="wrap"><h2>{u["h"]}</h2><div class="stats" style="display:grid;grid-template-columns:repeat(4,1fr);gap:20px;margin:36px 0">{stats}</div>'
         f'<p class="lead">{u["p"]}</p><div class="split" style="margin-top:40px"><img src="{p}assets/img/line-assembly.svg" alt="Production line" style="width:100%;border-radius:14px">'
         f'<img src="{p}assets/img/quality-testing.svg" alt="Quality testing" style="width:100%;border-radius:14px"></div>'
         f'<p class="note">{u["cap"]}</p></div></section>')
    path=dirp+'factory.html'; s=open(path,encoding='utf-8').read()
    if u['h'] not in s:
        s=s.replace('</main>',sec+'</main>',1) if False else re.sub(r'(<section class="band">)',sec+r'\1',s,count=1)
        if u['h'] not in s: s=s.replace('</main>',sec+'</main>',1)
        open(path,'w',encoding='utf-8').write(s); changed.add(path)
# sitemap solutions
s=open('sitemap.xml').read()
for lang,dirp in LANGS.items():
    for slug,_,_ in SOL:
        url=f'https://aolarytech.com/{dirp}solutions/{slug}.html'
        if url not in s: s=s.replace('</urlset>',f'<url><loc>{url}</loc></url></urlset>')
open('sitemap.xml','w').write(s); changed.add('sitemap.xml')
open('/tmp/v18-changed.txt','w').write('\n'.join(sorted(changed)))
print('changed',len(changed))
