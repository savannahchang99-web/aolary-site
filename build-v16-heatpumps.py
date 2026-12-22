#!/usr/bin/env python3
"""V16: heat pump logo reposition (flat panel, upper 1/6), clickable cards, 3 detail pages x EN/RU/ZH.
Params from Mac Ducati folder param sheets (6HP/60HP) + existing 5HP documentation."""
import base64, glob, io, os, re
from PIL import Image, ImageDraw
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
changed=set()
def svg_embed(im,out,max_w=1000):
    if im.width>max_w: im=im.resize((max_w,int(im.height*max_w/im.width)),Image.LANCZOS)
    buf=io.BytesIO(); im.save(buf,'WEBP',quality=85)
    b64=base64.b64encode(buf.getvalue()).decode()
    open(out,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" href="data:image/webp;base64,{b64}"/></svg>')
    changed.add(out); print(out)
def trim(im):
    b=im.split()[3].getbbox(); return im.crop(b) if b else im
blue=trim(Image.open('assets/img/aolary-wordmark-blue.png').convert('RGBA'))
white=trim(Image.open('assets/img/aolary-wordmark-white.png').convert('RGBA'))
home=os.path.expanduser('~')
srcs={'hp-5':glob.glob(home+'/uploads/*/白底图_杜卡迪5匹*.png')[0],
      'hp-6':glob.glob(home+'/uploads/*/6匹商品白底图*.png')[0],
      'hp-60':glob.glob(home+'/uploads/*/60匹商品白底图*.png')[0]}
os.makedirs('shots-v16',exist_ok=True)
for slug,src in srcs.items():
    im=Image.open(src).convert('RGB'); W,H=im.size; d=ImageDraw.Draw(im)
    if slug=='hp-5':
        # front flat dark panel approx x .20-.60, top y .215; logo centred on panel, upper 1/6 of body
        logo=white; lw=int(W*0.17); lh=int(logo.height*lw/logo.width)
        cx,cy=int(W*0.41),int(H*0.30)
    elif slug=='hp-6':
        # erase stickers on right dark panel + fan centre marks
        panel=im.getpixel((int(W*0.72),int(H*0.72)))
        d.rectangle([int(W*0.645),int(H*0.115),int(W*0.825),int(H*0.50)],fill=panel)
        for fy in (0.27,0.715):
            d.ellipse([int(W*0.38),int(H*(fy-0.035)),int(W*0.44),int(H*(fy+0.035))],fill=(25,28,34))
        logo=white; lw=int(W*0.155); lh=int(logo.height*lw/logo.width)
        cx,cy=int(W*0.735),int(H*0.17)  # flat right panel, upper sixth
    else:
        # top front frame beam (flat grey) above coil; blue logo centred, not on fins
        logo=blue; lw=int(W*0.15); lh=int(logo.height*lw/logo.width)
        cx,cy=int(W*0.355),int(H*0.665)  # flat lower cabinet door, clearly visible
    lg=logo.resize((lw,lh),Image.LANCZOS)
    im.paste(lg,(cx-lw//2,cy-lh//2),lg)
    im.save(f'shots-v16/{slug}-audit.jpg',quality=90)
    svg_embed(im,f'assets/img/heat-pump/{slug}-v2.svg')

# ---------- content ----------
# rows: (label_en,label_ru,label_zh,value) ; sections per model
M={
'hp-5':dict(slug='heat-pump-5hp',img='hp-5-v2',
 name={'en':'5 HP Commercial Heat Pump Water Heater','ru':'Коммерческий тепловой насос 5 HP для ГВС','zh':'5匹商用空气能热水机'},
 tag={'en':'CENTRAL HOT WATER · CIRCULATING TYPE','ru':'ЦЕНТРАЛИЗОВАННОЕ ГВС · ЦИРКУЛЯЦИОННЫЙ ТИП','zh':'集中热水 · 循环式主机'},
 intro={'en':'Circulating air-source heat pump for central hot-water systems. It heats a storage tank in a loop and holds temperature automatically — built for hotels, schools, factory dormitories and bath centres with steady daily hot-water demand.',
        'ru':'Циркуляционный воздушный тепловой насос для централизованного горячего водоснабжения: нагревает бак-аккумулятор по замкнутому контуру и автоматически поддерживает температуру. Для отелей, школ, общежитий и банных комплексов со стабильным ежедневным расходом горячей воды.',
        'zh':'循环式空气源热泵集中热水主机，与保温水箱循环加热、自动恒温。适用于酒店、学校、工厂宿舍、洗浴中心等每日热水需求稳定的场所。'},
 feat={'en':['Circulating heating with storage tank — stable outlet temperature, no peak-hour shortage when sized correctly','Rated heating capacity 19.5 kW, reference water output ≈420 L/h at rated conditions','Water temperature 15–60 °C, ambient range −7 to 43 °C (normal-temperature model)','R410A refrigerant, IPX4 protection, noise ≤58 dB(A)','DN25 circulation connection, recommended circulation flow ≥4 m³/h'],
       'ru':['Циркуляционный нагрев с баком-аккумулятором — стабильная температура, без провалов в пиковые часы при правильном подборе','Номинальная теплопроизводительность 19,5 кВт, справочная производительность ≈420 л/ч при номинальных условиях','Температура воды 15–60 °C, наружная температура −7…43 °C (модель для умеренного климата)','Хладагент R410A, защита IPX4, шум ≤58 дБ(A)','Подключение циркуляции DN25, рекомендуемый расход ≥4 м³/ч'],
       'zh':['与保温水箱循环加热，温度稳定，选型正确时高峰用水不缺水','额定制热量19.5 kW，额定工况参考产水量约420 L/h','出水温度15–60℃，适用环境温度-7～43℃（常温机型）','R410A制冷剂，IPX4防护，噪声≤58 dB(A)','循环接口DN25，建议循环水流量≥4 m³/h']},
 rows=[('Rated heating capacity','Номинальная теплопроизводительность','额定制热量','19.5 kW'),('Rated input power','Номинальная потребляемая мощность','额定输入功率','4.6 kW'),('Max input power / current','Макс. мощность / ток','最大输入功率/电流','6.8 kW / 10.8 A'),('Power supply','Электропитание','电源规格','380V 3N~ / 50Hz'),('Reference water output','Справочная производительность по воде','参考产水量','≈420 L/h'),('Water temperature range','Диапазон температуры воды','出水温度范围','15–60 °C'),('Recommended circulation flow','Рекомендуемый расход циркуляции','建议循环水流量','≥4 m³/h'),('Refrigerant','Хладагент','制冷剂','R410A'),('Ambient range','Диапазон наружной температуры','适用环境温度','−7 to 43 °C'),('Circulation connection','Подключение циркуляции','循环接口','DN25'),('Noise','Шум','噪声','≤58 dB(A)'),('Protection','Защита','防水等级','IPX4'),('Dimensions','Габариты','外形尺寸','750×750×1100 mm'),('Net weight','Масса','机组净重','≈130 kg'),('COP','COP','COP','—')],
 note={'en':'Reference water output is at rated conditions, not constant all-weather output. COP is published only with test conditions. This is a normal-temperature circulating model; cold-climate projects need model re-confirmation. Final configuration confirmed before quotation.',
       'ru':'Справочная производительность — при номинальных условиях. COP публикуется только с условиями испытаний. Модель для умеренного климата; для холодного климата модель подтверждается отдельно. Конфигурация подтверждается до предложения цены.',
       'zh':'参考产水量为额定工况值，非全天候恒定产水；COP注明测试工况后发布。本机为常温循环机，严寒地区需重新确认低温机型。最终配置报价前确认。'}),
'hp-6':dict(slug='heat-pump-6hp',img='hp-6-v2',
 name={'en':'6 HP DC Inverter Heat Pump','ru':'Инверторный тепловой насос 6 HP','zh':'6匹直流变频热泵'},
 tag={'en':'DC INVERTER · LOW-TEMPERATURE HEATING','ru':'DC-ИНВЕРТОР · НИЗКОТЕМПЕРАТУРНОЕ ОТОПЛЕНИЕ','zh':'直流变频 · 超低温采暖'},
 intro={'en':'DC inverter air-source heat pump for water-based heating and cooling: underfloor heating, fan coils and radiators. Inverter control matches output to load instead of on/off cycling, and the low-temperature design keeps heating at −20 °C ambient (see performance table).',
        'ru':'Воздушный тепловой насос с DC-инвертором для водяного отопления и охлаждения: тёплый пол, фанкойлы и радиаторы. Инвертор подстраивает мощность под нагрузку вместо циклов вкл/выкл, низкотемпературное исполнение сохраняет отопление при −20 °C (см. таблицу).',
        'zh':'直流变频空气源热泵，水系统采暖制冷两用：地暖、风机盘管、暖气片均可匹配。变频按负荷调节输出、不靠启停调温；超低温设计，-20℃工况仍可制热（见性能表）。'},
 feat={'en':['DC inverter compressor — stepless output matching, steadier water temperature at part load','Heating at −20 °C ambient: 10.8 kW (underfloor) / 9.31 kW (radiators)','At 7 °C ambient: 19 kW heating, COP 3.95 (underfloor, inlet 40 °C / outlet 45 °C)','Cooling 13.44 kW at 35 °C ambient (fan coil)','Max outlet 60 °C, ambient range −35 to 45 °C, IPX4, noise ≤55 dB(A)'],
       'ru':['DC-инверторный компрессор — плавная регулировка мощности, стабильная температура при частичной нагрузке','Отопление при −20 °C: 10,8 кВт (тёплый пол) / 9,31 кВт (радиаторы)','При 7 °C: 19 кВт, COP 3,95 (тёплый пол, вход 40 °C / выход 45 °C)','Охлаждение 13,44 кВт при 35 °C (фанкойл)','Макс. выход 60 °C, наружная температура −35…45 °C, IPX4, шум ≤55 дБ(A)'],
       'zh':['直流变频压缩机，无级调节输出，部分负荷水温更稳','-20℃工况制热：地暖10.8 kW / 暖气片9.31 kW','7℃工况：制热量19 kW，能效系数3.95（地暖，进水40℃/出水45℃）','35℃工况制冷13.44 kW（风机盘管）','最高出水60℃，环境温度-35～45℃，IPX4，噪声≤55 dB(A)']},
 rows=[('Type','Тип','产品名称','DC inverter, −35 °C low-temp / 直流变频-35度超低温机'),('Dimensions (L×W×H)','Габариты (Д×Ш×В)','长×宽×高','1035×445×1370 mm'),('Net weight','Масса','净重量','135 kg'),('Power supply','Электропитание','电源','220V-50Hz / 380V-50Hz'),('Refrigerant / charge','Хладагент / заправка','制冷剂/注入量','R410A / 3.5 kg'),('Max power / current','Макс. мощность / ток','最大功率/电流','6.34 kW / 33.9A / 18A'),('Ambient range','Диапазон наружной температуры','使用环境温度','−35 to 45 °C'),('Max outlet temperature','Макс. температура выхода','最高出水温度','60 °C'),('Heat exchanger max pressure','Макс. давление теплообменника','热交换器最大工作压力','4.2 MPa'),('Noise','Шум','噪音','≤55 dB(A)'),('Protection','Защита','防水等级','IPX4'),
       ('Heating −20 °C (underfloor / fan coil / radiator)','Отопление −20 °C (пол / фанкойл / радиатор)','-20℃制热（地暖/风机盘管/暖气片）','10.8 / 10.42 / 9.31 kW, COP 2.25 / 2.17 / 1.94'),
       ('Heating −12 °C (underfloor / fan coil / radiator)','Отопление −12 °C (пол / фанкойл / радиатор)','-12℃制热（地暖/风机盘管/暖气片）','13.08 / 12.53 / 10.7 kW, COP 2.71 / 2.61 / 2.23'),
       ('Heating 7 °C (underfloor / fan coil / radiator)','Отопление 7 °C (пол / фанкойл / радиатор)','7℃制热（地暖/风机盘管/暖气片）','19 / 17.14 / 15.36 kW, COP 3.95 / 3.57 / 3.2'),
       ('Cooling 35 °C (fan coil)','Охлаждение 35 °C (фанкойл)','35℃制冷（风机盘管）','13.44 kW, EER 2.65'),
       ('Seasonal efficiency (underfloor / fan coil / radiator)','Сезонная эффективность (пол / фанкойл / радиатор)','综合能效（地暖/风机盘管/暖气片）','3.4 / 3.2 / 2.4')],
 note={'en':'Test conditions: heating 7/6 °C dry/wet bulb, inlet 40 °C outlet 45 °C; −12/−14 °C, inlet 36 °C outlet 45 °C; −20/−22 °C, inlet 36 °C outlet 45 °C; cooling 35/24 °C, inlet 12 °C outlet 7 °C. Data from model parameter sheet; supply voltage and configuration confirmed before quotation.',
       'ru':'Условия испытаний: отопление 7/6 °C (сухой/влажный термометр), вход 40 °C выход 45 °C; −12/−14 °C, вход 36 °C выход 45 °C; −20/−22 °C, вход 36 °C выход 45 °C; охлаждение 35/24 °C, вход 12 °C выход 7 °C. Данные из таблицы параметров модели; напряжение и конфигурация подтверждаются до предложения цены.',
       'zh':'测试工况：7℃制热干球7℃/湿球6℃、进水40℃出水45℃；-12℃干球-12℃/湿球-14℃、进水36℃出水45℃；-20℃干球-20℃/湿球-22℃、进水36℃出水45℃；35℃制冷干球35℃/湿球24℃、进水12℃出水7℃。数据来自型号参数表；供电制式与配置报价前确认。'}),
'hp-60':dict(slug='heat-pump-60hp',img='hp-60-v2',
 name={'en':'60 HP Commercial Heat Pump','ru':'Коммерческий тепловой насос 60 HP','zh':'60匹商用热泵'},
 tag={'en':'COMMERCIAL ENGINEERING · HEATING & COOLING','ru':'КОММЕРЧЕСКИЙ ИНЖЕНЕРНЫЙ · ОТОПЛЕНИЕ И ОХЛАЖДЕНИЕ','zh':'商用工程机 · 冷暖两用'},
 intro={'en':'Large commercial air-source heat pump for building heating and cooling projects — hotels, schools, hospitals, factories and district systems. Twin refrigeration circuits, V-type finned coil and shell-and-tube water-side exchanger; multiple units run in parallel for larger loads.',
        'ru':'Крупный коммерческий воздушный тепловой насос для отопления и охлаждения зданий — отели, школы, больницы, заводы и районные системы. Два холодильных контура, V-образный оребрённый теплообменник и кожухотрубный водяной теплообменник; несколько установок работают параллельно.',
        'zh':'大型商用空气源热泵，面向酒店、学校、医院、工厂及区域供暖等建筑冷暖工程。双制冷系统、V型翅片换热器、壳管式水侧换热器；可多台并联扩容。'},
 feat={'en':['Nominal heating 150 kW at 7/6 °C, COP 3.41; 104 kW at −12/−14 °C, COP 2.4','Low-temperature heating 86 kW at −20/−21 °C, COP 2.0; ambient range −35 to 45 °C','Nominal cooling 115 kW at 35/24 °C, EER 2.56; seasonal IPLVH 2.99','Heating outlet 30–60 °C, cooling outlet 10–25 °C, DN80 flanged water connection','Twin scroll compressors, electronic expansion valves, 2 fans, R410A, noise 72 dB(A)'],
       'ru':['Номинальное отопление 150 кВт при 7/6 °C, COP 3,41; 104 кВт при −12/−14 °C, COP 2,4','Низкотемпературное отопление 86 кВт при −20/−21 °C, COP 2,0; наружная температура −35…45 °C','Номинальное охлаждение 115 кВт при 35/24 °C, EER 2,56; сезонный IPLVH 2,99','Выход отопления 30–60 °C, охлаждения 10–25 °C, водяное подключение DN80 фланец','Два спиральных компрессора, электронные ТРВ, 2 вентилятора, R410A, шум 72 дБ(A)'],
       'zh':['名义制热150 kW（7/6℃），COP 3.41；-12/-14℃低温名义制热104 kW，COP 2.4','-20/-21℃低温制热86 kW，COP 2.0；运行环境-35～45℃','名义制冷115 kW（35/24℃），EER 2.56；综合能效IPLVH 2.99','制热出水30–60℃、制冷出水10–25℃，进出水DN80法兰','双涡旋压缩机、电子膨胀阀、双风机，R410A，噪声72 dB(A)']},
 rows=[('Model (parameter sheet)','Модель (таблица параметров)','参数表型号','AKL600LD2'),('Nominal heating / power / COP (7/6 °C)','Ном. отопление / мощность / COP (7/6 °C)','名义制热/功率/COP（7/6℃）','150 kW / 44 kW / 3.41'),('Low-temp nominal heating / COP (−12/−14 °C)','Низкотемп. ном. отопление / COP (−12/−14 °C)','低温名义制热/COP（-12/-14℃）','104 kW / 43 kW / 2.4'),('Low-temp heating / COP (−20/−21 °C)','Низкотемп. отопление / COP (−20/−21 °C)','低温制热/COP（-20/-21℃）','86 kW / 43 kW / 2.0'),('Seasonal IPLVH','Сезонный IPLVH','综合能效IPLVH','2.99'),('Nominal cooling / power / EER (35/24 °C)','Ном. охлаждение / мощность / EER (35/24 °C)','名义制冷/功率/EER（35/24℃）','115 kW / 45 kW / 2.56'),('Power supply','Электропитание','电源','380V 3N~ / 50Hz'),('Max current','Макс. ток','最大电流','115 A'),('Rated water flow','Номинальный расход воды','额定流量','26 m³/h'),('Ambient range','Диапазон наружной температуры','运行环境温度','−35 to 45 °C'),('Outlet temperature','Температура выхода','出水温度','Heating 30–60 °C / Cooling 10–25 °C'),('Water-side exchanger','Водяной теплообменник','水侧换热器','Shell-and-tube, 1.2 MPa, 55 kPa'),('Water connection','Водяное подключение','进出水管','DN80 flange'),('Fans / refrigeration circuits','Вентиляторы / контуры','风机/制冷系统','2 / 2'),('Refrigerant','Хладагент','制冷剂','R410A'),('Dimensions (L×W×H)','Габариты (Д×Ш×В)','外形尺寸','2206×1195×2420 mm'),('Noise','Шум','噪音','72 dB(A)'),('Weight','Масса','重量','880 kg')],
 note={'en':'Test conditions: heating 7/6 °C inlet/outlet 40/45 °C; −12/−14 °C inlet/outlet 36/41 °C; low-temp −20/−21 °C outlet 41 °C; cooling 35/24 °C outlet 9 °C. Data from model parameter sheet AKL600LD2; external circulation pump sized per system design. Final model and configuration confirmed before quotation.',
       'ru':'Условия испытаний: отопление 7/6 °C вход/выход 40/45 °C; −12/−14 °C вход/выход 36/41 °C; низкотемп. −20/−21 °C выход 41 °C; охлаждение 35/24 °C выход 9 °C. Данные из таблицы параметров AKL600LD2; внешний циркуляционный насос подбирается по проекту системы. Модель и конфигурация подтверждаются до предложения цены.',
       'zh':'测试工况：制热7/6℃进/出水40/45℃；-12/-14℃进/出水36/41℃；低温-20/-21℃出水41℃；制冷35/24℃出水9℃。数据来自AKL600LD2参数表；外置循环泵按水系统设计选型。供货型号与配置报价前确认。'}),
}
UI={'en':dict(feat='Key features',spec='Technical specifications',quote='Request a Quote',back='All heat pumps',inq='Request a quote'),
    'ru':dict(feat='Ключевые особенности',spec='Технические характеристики',quote='Запросить предложение',back='Все тепловые насосы',inq='Запросить предложение'),
    'zh':dict(feat='产品特点',spec='技术参数',quote='获取报价',back='全部热泵',inq='获取报价')}
LANGS={'en':('','../'),'ru':('ru/','../../'),'zh':('zh/','../../')}
for key,m in M.items():
 for lang,(dirp,pre) in LANGS.items():
    tpl=open(f"{dirp}products/heat-pumps.html",encoding='utf-8').read()
    head=tpl.split('<main>')[0]; tail='</main>'+tpl.split('</main>',1)[1]
    # fix title/meta/canonical/langsel
    head=re.sub(r'<title>.*?</title>',f"<title>{m['name'][lang]} | Aolary</title>",head)
    head=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{m["intro"][lang][:150]}">',head)
    head=head.replace('products/heat-pumps.html',f"products/{m['slug']}.html")
    rows=''.join(f"<tr><th>{r[0 if lang=='en' else 1 if lang=='ru' else 2]}</th><td>{r[3]}</td></tr>" for r in m['rows'])
    feats=''.join(f"<li>{f}</li>" for f in m['feat'][lang])
    u=UI[lang]
    main=(f'<main><section class="sec top scene-product"><div class="wrap split product">'
      f'<div class="gallery-main"><img src="{pre}assets/img/heat-pump/{m["img"]}.svg" alt="Aolary {m["name"][lang]}"></div>'
      f'<div><div class="tag">{m["tag"][lang]}</div><h1 class="h1">{m["name"][lang]}</h1>'
      f'<p class="sub">{m["intro"][lang]}</p>'
      f'<div class="cta left"><a class="btn" href="#inquiry">{u["quote"]}</a> <a class="btn ghost" href="heat-pumps.html">{u["back"]}</a></div></div></div></section>'
      f'<section class="sec"><div class="wrap"><h2>{u["feat"]}</h2><ul class="feat">{feats}</ul>'
      f'<h2 style="margin-top:56px">{u["spec"]}</h2><table class="spec">{rows}</table>'
      f'<p class="note">{m["note"][lang]}</p></div></section>')
    # inquiry section from template, model preset
    inq=re.search(r'<section class="sec" id="inquiry">.*?</section>',tpl,re.S).group(0)
    inq=inq.replace('value="Heat Pump"',f'value="{m["name"][lang]}"').replace('>Heat Pump</span>',f'>{m["name"][lang]}</span>')
    out=f"{dirp}products/{m['slug']}.html"
    open(out,'w',encoding='utf-8').write(head+main+inq+tail)
    changed.add(out); print(out)
# clickable cards on listing pages
for lang,(dirp,pre) in LANGS.items():
    p=f"{dirp}products/heat-pumps.html"; s=open(p,encoding='utf-8').read(); orig=s
    for key,m in M.items():
        s=s.replace(f'<div class="card"><div class="ph"><img src="{pre}assets/img/heat-pump/{m["img"]}.svg"',
                    f'<a class="card" href="{m["slug"]}.html"><div class="ph"><img src="{pre}assets/img/heat-pump/{m["img"]}.svg"')
    # close anchors: card bd ends </p></div></div> -> </p></div></a> (only first 3 occurrences in cards block)
    s=re.sub(r'(<div class="bd"><h3>.*?</p>)</div></div>',r'\1</div></a>',s,count=3,flags=re.S)
    # richer card text
    for key,m in M.items():
        pass
    if s!=orig: open(p,'w',encoding='utf-8').write(s); changed.add(p); print('cards',p)
# sitemap
if os.path.exists('sitemap.xml'):
    s=open('sitemap.xml').read()
    for m in M.values():
        for dirp,_ in LANGS.values():
            u=f"https://aolarytech.com/{dirp}products/{m['slug']}.html"
            if u not in s: s=s.replace('</urlset>',f'<url><loc>{u}</loc></url></urlset>')
    open('sitemap.xml','w').write(s); changed.add('sitemap.xml')
open('/tmp/v16-changed.txt','w').write('\n'.join(sorted(changed)))
print('changed',len(changed))
