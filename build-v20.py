#!/usr/bin/env python3
# V20: 9 catalogue pages extracted, rewritten, re-laid-out, Aolary branding
import os,base64,io
from PIL import Image,ImageFilter,ImageDraw,ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC='/home/hatch/workspace/user/media_library/image/'
changed=set(['build-v20.py']);os.makedirs('assets/img/catalog-pages',exist_ok=True)
def save(name,im):
    im.thumbnail((1500,1500));buf=io.BytesIO();im.save(buf,'WEBP',quality=84)
    p=f'assets/img/catalog-pages/{name}.svg'
    open(p,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" href="data:image/webp;base64,{base64.b64encode(buf.getvalue()).decode()}"/></svg>')
    changed.add(p)
def crop(name,f,box):
    im=Image.open(SRC+f).convert('RGB');w,h=im.size
    return im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
save('a-series-unit',crop('x','image-9d8efa26.png',(.625,0,1,.365)))
im=crop('x','image-c85e266c.png',(.565,.155,.905,.47));d=ImageDraw.Draw(im);w,h=im.size
d.rectangle((w*.32,h*.24,w*.70,h*.33),fill=(232,238,238))
try:font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(w*.075))
except:font=ImageFont.load_default()
d.text((w*.51,h*.285),'Aolary',font=font,fill=(0,73,134),anchor='mm');save('as01a-unit',im)
im=crop('x','image-9a18862e.png',(0,.165,1,.60))
small=im.resize((im.width//6,im.height//6)).resize(im.size).filter(ImageFilter.GaussianBlur(3));save('warehouse-stock',small)
save('dual-mode-homes',crop('x','image-0ea5e002.png',(0,.235,1,.615)))
save('service-team',crop('x','image-213c31ac.png',(.015,.145,.985,.59)))
save('partner-meeting',crop('x','image-7c6caca1.png',(.01,.145,.99,.525)))
LANGS={'en':'','ru':'ru/','zh':'zh/'}
def prefix(lang,rel):return '../'*(rel.count('/')+(1 if lang!='en' else 0))
def insert(lang,rel,marker,html):
    path=LANGS[lang]+rel
    if not os.path.exists(path):print('missing',path);return
    s=open(path,encoding='utf-8').read()
    if marker in s:return
    open(path,'w',encoding='utf-8').write(s.replace('</main>',html+'</main>',1));changed.add(path)
def matrix(head,rows):
    th=''.join(f'<th style="padding:10px 12px;text-align:left;background:#0C1C30;color:#fff;white-space:nowrap">{c}</th>' for c in head)
    trs=''
    for i,r in enumerate(rows):
        bg='#F4F6F8' if i%2 else '#fff'
        trs+='<tr>'+''.join(f'<td style="padding:9px 12px;background:{bg};white-space:nowrap">{c}</td>' for c in r)+'</tr>'
    return f'<div style="overflow-x:auto;max-width:980px;margin:26px auto"><table style="border-collapse:collapse;width:100%;font-size:15px"><tr>{th}</tr>{trs}</table></div>'
def section(lang,rel,marker,eyebrow,h,lead,img,items,note='',tbl='',dark=False):
    p=prefix(lang,rel)
    cards=''.join(f'<article style="background:{"#13283f" if dark else "#F4F6F8"};border-radius:14px;padding:22px"><span style="color:#5ea8d3;font-weight:700">{i+1:02d}</span><h3>{a}</h3><p>{b}</p></article>' for i,(a,b) in enumerate(items))
    fig=f'<img src="{p}assets/img/catalog-pages/{img}" alt="{h}" style="width:100%;border-radius:16px;margin:26px 0">' if img else ''
    style='background:#0C1C30;color:#fff' if dark else ''
    return (f'<section class="sec" id="{marker}" style="{style}"><div class="wrap"><div class="eyebrow">{eyebrow}</div><h2>{h}</h2>'
            f'<p class="lead">{lead}</p>{fig}<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px">{cards}</div>{tbl}'
            +(f'<p class="note">{note}</p>' if note else '')+'</div></section>')
# Tables (language-neutral numbers, headers localised in code below via dict)
T={
'a':(['','20','24','26','28','32','36','40 kW'],[
 ['zh:额定热输入|en:Rated heat input|ru:Номинальная тепловая мощность','20','24','26','28','32','36','40'],
 ['zh:最大供暖输出|en:Max heating output|ru:Макс. мощность отопления','17.9','21.1','22.2','24.7','28.2','31.7','35.2'],
 ['zh:膨胀水箱 L|en:Expansion vessel L|ru:Расширительный бак, л','6','6','6','6','8','8','10'],
 ['zh:机身 mm|en:Dimensions mm|ru:Габариты, мм','740×400×300','740×400×300','740×400×300','740×400×300','740×460×320','740×460×320','780×540×345']]),
'm6':(['','50','60','65 kW'],[
 ['zh:最小热输入 kW|en:Min heat input kW|ru:Мин. тепловая мощность, кВт','15','17.8','19.1'],
 ['zh:最大供暖输出 kW|en:Max heating output kW|ru:Макс. мощность отопления, кВт','44.5','53','56'],
 ['zh:膨胀水箱 L|en:Expansion vessel L|ru:Расширительный бак, л','12','12','12'],
 ['zh:产热水率 ΔT30K kg/min|en:Hot-water rate ΔT30K kg/min|ru:ГВС ΔT30K, кг/мин','19.5','22','23'],
 ['zh:机身 mm|en:Dimensions mm|ru:Габариты, мм','800×650×365','800×750×365','800×750×365']]),
'q01':(['','24','28','32 kW'],[
 ['zh:膨胀水箱 L|en:Expansion vessel L|ru:Расширительный бак, л','5','5','7'],
 ['zh:产热水率 ΔT30K kg/min|en:Hot-water rate ΔT30K kg/min|ru:ГВС ΔT30K, кг/мин','10','11.8','13.4'],
 ['zh:散热器/地暖水温|en:Radiator/underfloor temp|ru:Радиаторы/тёплый пол','30–80 / 30–60 °C','30–80 / 30–60 °C','30–80 / 30–60 °C'],
 ['zh:生活热水|en:Domestic hot water|ru:ГВС','30–60 °C · 0.02–0.6 MPa','30–60 °C · 0.02–0.6 MPa','30–60 °C · 0.02–0.6 MPa'],
 ['zh:燃气/电源|en:Gas/power|ru:Газ/питание','12T · 2000 Pa · 220V/50Hz/110W','12T · 2000 Pa · 220V/50Hz/110W','12T · 2000 Pa · 220V/50Hz/110W']]),
'f3':(['','20','24','26','28','32','36','40 kW'],[
 ['zh:最小热输入 kW|en:Min heat input kW|ru:Мин. тепловая мощность, кВт','6','7.2','7.6','8','9.6','10.2','11'],
 ['zh:最大输出 50/30°C kW|en:Max output 50/30 °C kW|ru:Макс. мощность 50/30 °C, кВт','20.3','24.8','25.2','28.5','—','—','—'],
 ['zh:膨胀水箱 L|en:Expansion vessel L|ru:Расширительный бак, л','6','6','6','6','8','8','10'],
 ['zh:净重/毛重 kg|en:Net/gross kg|ru:Нетто/брутто, кг','40/43','42/45','43/46','44/47','45/48','47/50','50/53'],
 ['zh:机身宽 mm (H740 D300)|en:Width mm (H740 D300)|ru:Ширина, мм (В740 Г300)','430','430','430','430','470','520','560']]),
'classic':(['','20','24','26','28','32','36','40 kW'],[
 ['zh:最小热输入 kW|en:Min heat input kW|ru:Мин. тепловая мощность, кВт','7.1','7.2','7.4','8.4','9.6','10.8','12'],
 ['zh:最大/最小供暖输出 kW|en:Max/min heating output kW|ru:Макс./мин. отопление, кВт','17.9/5.7','21.1/6.4','22.2/6.8','24.7/7.4','28.2/8.5','31.7/9.5','35.2/11.1'],
 ['zh:膨胀水箱 L|en:Expansion vessel L|ru:Расширительный бак, л','6','6','6','6','8','8','10'],
 ['zh:净重/毛重 kg|en:Net/gross kg|ru:Нетто/брутто, кг','33/35','34/36','34/36','36/38','43/45','43/45','47/50']])}
def tbl(key,lang):
    head,rows=T[key];out=[]
    for r in rows:
        labels=dict(x.split(':',1) for x in r[0].split('|'));out.append([labels[lang]]+r[1:])
    return matrix(head,out)
C={}
C['a']=(['products/a-series.html'],'a-series-unit.svg','a',False,{
 'zh':('A SERIES · 常规平台','换热方式与功率，按项目选','A系列提供板换与套管两种生活热水方案，20–40kW七档功率，机身随功率分档。渠道备货与工程配置可按末端形式、热水需求和安装空间组合。',[('两种换热','板换版分路传热，套管版结构简洁，按市场习惯与维护条件选择。'),('七档功率','20–40kW覆盖住宅到小型工程，40kW最大供暖输出35.2kW、配10L膨胀水箱。'),('分档机身','小功率740×400×300mm，大功率机身加宽加深，选型时同步核对安装位。')],'热效率95%。具体配置以订单确认单为准。'),
 'en':('A SERIES · CONVENTIONAL PLATFORM','Exchange type and power, chosen per project','The A series offers plate or coaxial domestic hot-water exchange across seven powers from 20 to 40 kW, with cabinet size stepping up by power. Channel stock and project configurations combine by emitter type, hot-water demand and installation space.',[('Two exchange options','Plate versions separate the circuits; coaxial versions keep the structure simple — choose by market practice and service conditions.'),('Seven powers','20–40 kW from homes to small projects; the 40 kW model delivers 35.2 kW heating with a 10 L expansion vessel.'),('Stepped cabinets','Smaller powers at 740×400×300 mm; larger powers wider and deeper — check the installation space when selecting.')],'Thermal efficiency 95%. Final configuration per order confirmation.'),
 'ru':('СЕРИЯ A · ОБЫЧНАЯ ПЛАТФОРМА','Тип теплообмена и мощность — под проект','Серия A предлагает пластинчатый или коаксиальный теплообмен ГВС и семь мощностей 20–40 кВт; размер корпуса растёт с мощностью. Конфигурации для каналов и проектов подбираются по приборам отопления, потребности в горячей воде и месту установки.',[('Два варианта теплообмена','Пластинчатая версия разделяет контуры; коаксиальная проще по конструкции — выбор по рынку и условиям обслуживания.'),('Семь мощностей','20–40 кВт от жилья до небольших объектов; модель 40 кВт — 35,2 кВт отопления и бак 10 л.'),('Корпуса по мощностям','Младшие мощности 740×400×300 мм, старшие шире и глубже — сверяйте место установки.')],'Тепловой КПД 95%. Итоговая конфигурация — по подтверждению заказа.')})
C['m6']=(['products/m6.html'],'as01a-unit.svg','m6',False,{
 'zh':('AS01-A · 大功率','大负荷项目的水力配置','AS01-A面向50/60/65kW工程负荷：双水泵保障大流量循环，大口径水路降低阻力，12L膨胀水箱吸收系统水量变化。',[('双泵循环','两台水泵服务高负荷回路，流量与扬程按系统阻力匹配。'),('大口径水路','进出口按大流量组织，减少局部阻力对末端分配的影响。'),('12L膨胀容积','三档功率统一配置，为较大系统水量预留压力缓冲。')],'65kW为额定热输入，最大供暖输出56kW。系统扩容、接口与安装按设计核算。'),
 'en':('AS01-A · HIGH POWER','Hydraulics for large heat loads','AS01-A serves 50/60/65 kW project loads: twin pumps for high-flow circulation, large-bore waterways to cut resistance, and a 12 L expansion vessel for system water-volume change.',[('Twin-pump circulation','Two pumps serve the high-load circuit; flow and head matched to system resistance.'),('Large-bore waterways','Inlet and outlet sized for high flow, limiting local resistance effects on distribution.'),('12 L expansion volume','Standard across all three powers, reserving pressure buffer for larger system volumes.')],'65 kW is rated heat input; maximum heating output 56 kW. System expansion, connections and installation per design calculation.'),
 'ru':('AS01-A · БОЛЬШАЯ МОЩНОСТЬ','Гидравлика для больших нагрузок','AS01-A для проектных нагрузок 50/60/65 кВт: два насоса для большого расхода, водяные тракты большого диаметра и расширительный бак 12 л.',[('Два насоса','Обслуживают контур большой нагрузки; расход и напор — по сопротивлению системы.'),('Тракты большого диаметра','Вход и выход под большой расход, меньше местное сопротивление.'),('Бак 12 л','Стандарт для всех трёх мощностей, запас на объём системы.')],'65 кВт — номинальная тепловая мощность; макс. отопление 56 кВт. Расширение, подключения и монтаж — по расчёту проекта.')})
C['q01']=(['products/c9-pro.html'],None,'q01',False,{
 'zh':('Q01 · 技术规格','核心档位参数对照','Q01全预混冷凝、板换两用，功率选择20–40kW；24/28/32kW为核心配置档位，膨胀水箱与产热水率随档位变化。',[('采暖水压','系统最高工作水压0.3MPa，选型时核对建筑高度与定压方式。'),('水温范围','散热器30–80°C、地暖30–60°C、生活热水30–60°C。'),('气源与电源','12T天然气、额定压力2000Pa，适用1500–3000Pa；220V/50Hz/110W，IPX4、I类。')],'热效率108%。20/36/40kW档位膨胀水箱与热水率按配置确认。'),
 'en':('Q01 · TECHNICAL SPECIFICATIONS','Core power ratings compared','Q01 fully premixed condensing combi with plate exchange, 20–40 kW choice; 24/28/32 kW are the core ratings, with expansion vessel and hot-water rate stepping by rating.',[('Heating pressure','Maximum system working pressure 0.3 MPa — check building height and pressurisation when selecting.'),('Temperature ranges','Radiators 30–80 °C, underfloor 30–60 °C, domestic hot water 30–60 °C.'),('Gas and power','12T natural gas, rated 2000 Pa, applicable 1500–3000 Pa; 220 V/50 Hz/110 W, IPX4, Class I.')],'Thermal efficiency 108%. Expansion vessel and hot-water rate for 20/36/40 kW confirmed per configuration.'),
 'ru':('Q01 · ТЕХНИЧЕСКИЕ ХАРАКТЕРИСТИКИ','Сравнение основных мощностей','Q01 — конденсационный котёл полного смешения с пластинчатым теплообменником, 20–40 кВт; основные мощности 24/28/32 кВт, бак и производительность ГВС зависят от мощности.',[('Давление отопления','Макс. рабочее давление 0,3 МПа — сверяйте высоту здания и подпитку.'),('Температуры','Радиаторы 30–80 °C, тёплый пол 30–60 °C, ГВС 30–60 °C.'),('Газ и питание','Природный газ 12T, номинально 2000 Па, диапазон 1500–3000 Па; 220 В/50 Гц/110 Вт, IPX4, класс I.')],'Тепловой КПД 108%. Бак и ГВС для 20/36/40 кВт — по конфигурации.')})
C['f3']=(['products/c7.html'],None,'f3',False,{
 'zh':('F3 · 全功率规格','二次冷凝平台的完整档位','F3二次冷凝板换平台覆盖20–40kW，机身高度740mm、深度300mm，宽度随功率从430mm增至560mm。',[('低温输出','50/30°C工况下20–28kW最大输出20.3–28.5kW，适合低温末端。'),('重量分档','净重40–50kg，搬运与挂墙固定按档位核对。'),('适用条件','采暖水压0.1–0.3MPa，12T天然气2000Pa，220V/50Hz/110W，IPX4。')],'热效率104%。32kW以上最大输出按配置确认，表中以—标注。'),
 'en':('F3 · FULL-RANGE SPECIFICATIONS','Complete ratings of the secondary-condensing platform','The F3 secondary-condensing plate platform spans 20–40 kW at 740 mm height and 300 mm depth, width stepping from 430 to 560 mm by power.',[('Low-temperature output','At 50/30 °C, 20–28 kW models deliver 20.3–28.5 kW — suited to low-temperature emitters.'),('Weight by rating','Net weight 40–50 kg; check handling and wall fixing per rating.'),('Operating conditions','Heating pressure 0.1–0.3 MPa, 12T gas at 2000 Pa, 220 V/50 Hz/110 W, IPX4.')],'Thermal efficiency 104%. Maximum output above 32 kW confirmed per configuration, shown as —.'),
 'ru':('F3 · ХАРАКТЕРИСТИКИ ВСЕХ МОЩНОСТЕЙ','Полный ряд платформы вторичной конденсации','Платформа F3 с вторичной конденсацией и пластинчатым теплообменником: 20–40 кВт, высота 740 мм, глубина 300 мм, ширина от 430 до 560 мм по мощности.',[('Низкотемпературная мощность','При 50/30 °C модели 20–28 кВт дают 20,3–28,5 кВт для низкотемпературных приборов.'),('Масса по мощностям','Нетто 40–50 кг; транспортировка и крепление — по мощности.'),('Условия работы','Давление 0,1–0,3 МПа, газ 12T 2000 Па, 220 В/50 Гц/110 Вт, IPX4.')],'Тепловой КПД 104%. Макс. мощность выше 32 кВт — по конфигурации, в таблице —.')})
C['classic']=(['products/a-series.html','products/as19.html'],None,'classic',True,{
 'zh':('PLATFORM MATRIX · 经典平台','AS01 / AS19 / AS16 同平台选型','三个系列共用经典平台参数，外观与换热配置不同；板换版本以AS01B/AS19B/AS16B等完整型号区分。机身：AS01小功率740×400×300mm，AS19/AS16为740×410×300mm，32/36kW统一740×460×320mm，40kW为780×540×345mm。',[('同参数、异外观','热工参数一致，渠道可按终端陈列与价格带选系列。'),('板换后缀','订货时以完整型号区分板换与套管，避免配置错配。'),('适用条件','采暖水压0.1–0.3MPa，散热器30–80°C、地暖30–60°C，生活热水30–60°C。')],'热效率95%。'),
 'en':('PLATFORM MATRIX · CLASSIC PLATFORM','AS01 / AS19 / AS16 on one platform','Three series share classic-platform parameters with different appearance and exchange configurations; plate versions are distinguished by full model codes such as AS01B/AS19B/AS16B. Cabinets: AS01 small powers 740×400×300 mm, AS19/AS16 740×410×300 mm, 32/36 kW 740×460×320 mm, 40 kW 780×540×345 mm.',[('Same parameters, different looks','Identical thermal data; channels choose the series by display and price band.'),('Plate suffix','Order by full model code to separate plate and coaxial versions and avoid mismatch.'),('Operating conditions','Heating pressure 0.1–0.3 MPa, radiators 30–80 °C, underfloor 30–60 °C, hot water 30–60 °C.')],'Thermal efficiency 95%.'),
 'ru':('МАТРИЦА ПЛАТФОРМЫ · КЛАССИКА','AS01 / AS19 / AS16 на одной платформе','Три серии с общими параметрами классической платформы, разным внешним видом и теплообменом; пластинчатые версии обозначаются полными кодами AS01B/AS19B/AS16B. Корпуса: AS01 младшие 740×400×300 мм, AS19/AS16 740×410×300 мм, 32/36 кВт 740×460×320 мм, 40 кВт 780×540×345 мм.',[('Параметры одни, вид разный','Тепловые данные одинаковы; серия выбирается по витрине и ценовому уровню.'),('Суффикс пластинчатой версии','Заказ по полному коду отделяет пластинчатую версию от коаксиальной.'),('Условия работы','Давление 0,1–0,3 МПа, радиаторы 30–80 °C, тёплый пол 30–60 °C, ГВС 30–60 °C.')],'Тепловой КПД 95%.')})
C['supply']=(['dealers.html'],'warehouse-stock.svg',None,False,{
 'zh':('SUPPLY & DELIVERY · 供货交付','从样机确认到批量交付的节奏','奥岚瑞把选型、配置、生产排期与成品备货放在同一条对接线上：客户确认配置后，订单按系列与功率组织生产，交付时同步产品资料。',[('选品空间','多系列、多功率、多配置，渠道与工程各取所需。'),('供货支撑','制造排期、检验衔接与成品库存共同支撑交付节奏。'),('合作配套','技术资料、产品培训与服务沟通随订单配套。')],'合作形式：标准产品采购、工程配套、渠道供货、OEM/ODM。交期按订单配置与排产确认。'),
 'en':('SUPPLY & DELIVERY','From sample approval to batch delivery','Aolary keeps selection, configuration, production scheduling and finished-goods stock on one coordination line: once configuration is confirmed, orders are organised by series and power, with product documentation delivered alongside.',[('Choice of range','Multiple series, powers and configurations for channels and projects.'),('Supply support','Manufacturing schedule, inspection hand-off and finished stock support the delivery rhythm.'),('Partnership package','Technical documentation, product training and service communication accompany orders.')],'Cooperation forms: standard product purchase, project matching, channel supply, OEM/ODM. Lead time confirmed per order configuration and schedule.'),
 'ru':('ПОСТАВКИ И ДОСТАВКА','От утверждения образца до партийной поставки','Aolary ведёт подбор, конфигурацию, производственный график и склад готовой продукции в одной линии координации: после подтверждения конфигурации заказ организуется по сериям и мощностям, документация поставляется вместе с продукцией.',[('Выбор ассортимента','Несколько серий, мощностей и конфигураций для каналов и проектов.'),('Поддержка поставок','График производства, контроль и склад готовой продукции поддерживают ритм поставок.'),('Пакет партнёрства','Техническая документация, обучение и сервисная коммуникация сопровождают заказы.')],'Формы сотрудничества: стандартная закупка, проектные поставки, канальные поставки, OEM/ODM. Срок — по конфигурации и графику.')})
C['dual']=(['solutions.html'],'dual-mode-homes.svg',None,False,{
 'zh':('HEATING & HOT WATER · 一机两用','采暖与生活热水，两种模式分开看','同一台两用壁挂炉在采暖模式下向地暖或散热器闭式循环供热，在热水模式下经板式换热器加热生活水，两路水不混合。',[('采暖模式','热量在闭式回路中循环，地暖与散热器按各自水温运行。'),('热水模式','生活冷水隔板吸热送往沐浴与厨房，热水优先逻辑按型号设定。'),('混合系统','地暖与散热器混装需匹配水温与水力条件，分区控制与零冷水回路按方案选配。')],'具体功能与配套按型号及设计方案确认。'),
 'en':('HEATING & HOT WATER','Heating and domestic hot water, two modes explained','One combi boiler heats a closed underfloor or radiator circuit in heating mode, and heats domestic water through a plate exchanger in hot-water mode — the two circuits never mix.',[('Heating mode','Heat circulates in the closed loop; underfloor and radiators run at their own temperatures.'),('Hot-water mode','Cold domestic water absorbs heat through the plates for shower and kitchen; hot-water priority per model settings.'),('Mixed systems','Combined underfloor and radiators need matched temperatures and hydraulics; zoning and zero-cold-water loops are optional packages.')],'Functions and packages confirmed per model and design.'),
 'ru':('ОТОПЛЕНИЕ И ГВС','Отопление и горячая вода: два режима','Один двухконтурный котёл в режиме отопления греет закрытый контур тёплого пола или радиаторов, а в режиме ГВС нагревает бытовую воду через пластинчатый теплообменник; контуры не смешиваются.',[('Режим отопления','Тепло циркулирует в закрытом контуре; тёплый пол и радиаторы — при своих температурах.'),('Режим ГВС','Холодная вода нагревается через пластины для душа и кухни; приоритет ГВС — по настройкам модели.'),('Смешанные системы','Тёплый пол с радиаторами требуют согласованных температур и гидравлики; зонирование и контур без холодной воды — опции.')],'Функции и пакеты — по модели и проекту.')})
C['service']=(['support.html'],'service-team.svg',None,False,{
 'zh':('SERVICE & SUPPORT · 服务支持','交付之后的支持流程','奥岚瑞服务覆盖选型、安装调试与故障诊断：先受理需求并收集现场信息，再沟通诊断、执行方案并跟踪反馈。',[('选型支持','从气源、末端到功率与控制，协助梳理采购需求。'),('安装调试','产品培训、安装调试与使用指导衔接投用。'),('诊断与配件','技术诊断与配件支持协同定位问题、持续跟进。')],'流程：需求受理 → 信息收集 → 诊断沟通 → 方案执行 → 处理反馈。服务与保修安排以最新政策及合作约定为准。'),
 'en':('SERVICE & SUPPORT','Support process after delivery','Aolary service covers selection, installation and commissioning, and fault diagnosis: requests are received and site information collected, then diagnosis, solution execution and feedback follow-up.',[('Selection support','From gas source and emitters to power and control, we help structure purchasing needs.'),('Installation & commissioning','Product training, installation, commissioning and user guidance through to operation.'),('Diagnosis & parts','Technical diagnosis and spare-parts support locate issues and follow through.')],'Process: request intake → information collection → diagnosis → solution execution → feedback. Service and warranty per latest policy and cooperation agreement.'),
 'ru':('СЕРВИС И ПОДДЕРЖКА','Поддержка после поставки','Сервис Aolary охватывает подбор, монтаж и пусконаладку, диагностику неисправностей: приём запроса и сбор информации, затем диагностика, выполнение решения и контроль результата.',[('Помощь в подборе','От источника газа и приборов до мощности и управления — структурируем потребности закупки.'),('Монтаж и пусконаладка','Обучение, монтаж, пусконаладка и инструктаж до ввода в эксплуатацию.'),('Диагностика и запчасти','Техническая диагностика и поддержка запчастями до решения вопроса.')],'Процесс: приём запроса → сбор информации → диагностика → выполнение → обратная связь. Сервис и гарантия — по актуальной политике и договору.')})
C['partner']=(['dealers.html'],'partner-meeting.svg',None,True,{
 'zh':('PARTNERSHIP · 合作','与奥岚瑞一起做渠道与工程','合作基础是产品矩阵、制造配套与服务协同：多技术路线与多功率选择，研发制造与批量供货，技术支持长期跟进。',[('渠道合作','多系列多功率配置，配产品资料与培训支持市场开拓。'),('工程配套','围绕热负荷、末端与现场条件衔接供货与技术配合。'),('品牌定制','OEM/ODM连接品牌需求，协同评估外观、功能与样机。'),('长期制造支撑','样机、配置与订单衔接，面向长期合作。')],'路径：携手选品 → 配置共创 → 样机确认 → 批量供货。定制范围与供货配置按双方确认方案执行。'),
 'en':('PARTNERSHIP','Build channels and projects with Aolary','Partnership rests on product range, manufacturing matching and service coordination: multiple technology routes and powers, R&D-manufacturing with batch supply, and long-term technical support.',[('Channel cooperation','Multi-series, multi-power configurations with documentation and training for market development.'),('Project matching','Supply and technical coordination around heat load, emitters and site conditions.'),('Brand customisation','OEM/ODM connecting brand needs with joint evaluation of appearance, functions and samples.'),('Long-term manufacturing','Samples, configuration and orders linked for long-term cooperation.')],'Path: joint selection → configuration co-creation → sample approval → batch supply. Customisation scope and supply configuration per mutually confirmed plan.'),
 'ru':('ПАРТНЁРСТВО','Каналы и проекты вместе с Aolary','Основа партнёрства — ассортимент, производственное обеспечение и сервисная координация: несколько технологических маршрутов и мощностей, разработка и производство с партийными поставками, долгосрочная техническая поддержка.',[('Канальное сотрудничество','Несколько серий и мощностей с документацией и обучением для развития рынка.'),('Проектное обеспечение','Поставки и техническая координация по тепловой нагрузке, приборам и условиям объекта.'),('Кастомизация бренда','OEM/ODM: совместная оценка внешнего вида, функций и образцов.'),('Долгосрочное производство','Образцы, конфигурация и заказы связаны для долгого сотрудничества.')],'Путь: совместный подбор → конфигурация → утверждение образца → партийные поставки. Объём кастомизации — по согласованному плану.')})
for key,(targets,img,tkey,dark,langs) in C.items():
    for lang in LANGS:
        e,h,lead,items,note=langs[lang]
        for rel in targets:
            insert(lang,rel,f'v20-{key}',section(lang,rel,f'v20-{key}',e,h,lead,img,items,note,tbl(tkey,lang) if tkey else '',dark))
open('/tmp/v20-changed.txt','w').write('\n'.join(sorted(changed)))
print('changed',len(changed));[print(c) for c in sorted(changed)]
