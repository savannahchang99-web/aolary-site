import os,io,base64,re
from PIL import Image,ImageDraw,ImageFilter
SRC='/home/hatch/workspace/user/media_library/image/'
OUT='assets/img/v48'; os.makedirs(OUT,exist_ok=True); os.makedirs('shots-v48',exist_ok=True)
changed=[]
def W(p,s):
    if not os.path.exists(p) or open(p).read()!=s:
        os.makedirs(os.path.dirname(p) or '.',exist_ok=True);open(p,'w').write(s);changed.append(p)
def logo(color):
    im=Image.open(f'assets/img/aolary-wordmark-{color}.png').convert('RGBA');return im.crop(im.getbbox())
BLUE,WHITE=logo('blue'),logo('white')
def paste_logo(im,box,color='blue'):
    lg=(BLUE if color=='blue' else WHITE).copy();w=box[2]-box[0];h=int(lg.height*w/lg.width)
    if h>box[3]-box[1]: h=box[3]-box[1];w=int(lg.width*h/lg.height)
    lg=lg.resize((w,h),Image.LANCZOS);im.paste(lg,(box[0]+(box[2]-box[0]-w)//2,box[1]+(box[3]-box[1]-h)//2),lg)
def save_svg(im,name,maxw=1200):
    if im.width>maxw: im=im.resize((maxw,int(im.height*maxw/im.width)),Image.LANCZOS)
    b=io.BytesIO();im.convert('RGB').save(b,'WEBP',quality=82,method=6)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" href="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}"/></svg>'
    W(f'{OUT}/{name}.svg',s); im.save(f'shots-v48/{name}.jpg',quality=85); return name
def cover(im,box,fill):
    ImageDraw.Draw(im).rectangle(box,fill=fill)
# 1 P11-13 another version visual crops
im=Image.open(SRC+'upload-1d769e48.jpg').convert('RGB')
for name,box in [('p11-premix-core',(250,330,715,845)),('p12-f3-whole',(1030,350,1400,895)),('p13-two-stage',(1505,360,2190,645))]:
    c=im.crop(box); paste_logo(c,(12,10,150,48),'white') if name!='p12-f3-whole' else paste_logo(c,(110,18,260,52),'blue'); save_svg(c,name)
# 2 F1/F3 xray body logo
im=Image.open(SRC+'upload-51d39b9e.jpg').convert('RGB')
c=im.crop((355,395,775,1100)); cover(c,(175,42,270,78),(245,247,248)); paste_logo(c,(180,45,265,75),'blue'); save_svg(c,'f1-whole-xray')
c=im.crop((1225,380,1710,1125)); cover(c,(165,50,320,90),(245,247,248)); paste_logo(c,(178,55,292,85),'blue'); save_svg(c,'f3-whole-xray')
# 5/6 whole internals
save_svg(Image.open(SRC+'new_whole.png').convert('RGB'),'new-whole-internal',900)
save_svg(Image.open(SRC+'whole_f3.png').convert('RGB'),'whole-f3-internal',900)
# 7 delivery warehouse: blur prominent Fosler areas + Aolary on foreground boxes
im=Image.open(SRC+'delivery.png').convert('RGB')
boxes=[(55,500,250,545),(285,495,430,535),(95,610,285,655),(320,640,430,675),(120,760,300,810),(650,525,790,560),(655,620,780,650),(660,725,790,755),(855,545,950,575),(190,420,280,445),(450,450,540,475),(560,480,640,505)]
boxes+= [(430,540,560,575),(850,500,980,530),(980,480,1100,510),(250,560,380,595),(560,570,680,600),(760,560,880,590),(1050,520,1180,550),(120,650,260,690)]
for b in boxes:
    patch=im.crop(b).filter(ImageFilter.GaussianBlur(14)); im.paste(patch,b)
for b in [(70,502,235,540),(665,527,785,558),(110,612,270,650)]:
    paste_logo(im,b,'blue')
save_svg(im,'warehouse-delivery',1100)
# 8/9/11/12/13/14 simple
save_svg(Image.open(SRC+'manufacturing.png').convert('RGB'),'production-line-v48',1400)
save_svg(Image.open(SRC+'northern_heating.png').convert('RGB'),'northern-heating',1400)
save_svg(Image.open(SRC+'control_safety.png').convert('RGB'),'control-safety-light',1200)
save_svg(Image.open(SRC+'04.png').convert('RGB'),'control-safety-dark',1200)
save_svg(Image.open(SRC+'plate_exchange.png').convert('RGB'),'plate-exchange-v48',1200)
# 10 quality crop clothes text bottom-right: crop right/bottom
im=Image.open(SRC+'quality.png').convert('RGB'); save_svg(im.crop((0,0,int(im.width*0.86),int(im.height*0.84))),'quality-testing-v48',1400)
# cooperation body logo upper 1/6
im=Image.open(SRC+'cooperation.png').convert('RGB'); paste_logo(im,(330,185,470,228),'blue'); save_svg(im,'cooperation-aolary',1400)
# run modes two boilers
im=Image.open(SRC+'run_modes.png').convert('RGB')
# boiler approx left x655-725 y500-620 (1774x887), right x1560-1630
paste_logo(im,(652,505,731,548),'blue'); paste_logo(im,(1557,505,1636,548),'blue'); save_svg(im,'run-modes-aolary',1400)
# Q01 dark Fosiera->Aolary top band
im=Image.open(SRC+'01_Q01.png').convert('RGB'); cover(im,(330,55,700,125),(176,182,188)); paste_logo(im,(390,62,640,118),'blue'); save_svg(im,'q01-dark-internal',900)
# P11-17 pages header/footer replace
for n in range(11,18):
    im=Image.open(SRC+f'-{n}.png').convert('RGB')
    cover(im,(0,0,im.width,205),(7,24,36)); paste_logo(im,(105,62,430,145),'white')
    if n==17:
        im=im.crop((0,0,im.width,1680))
        # body logo approx x1240-1310 y760-785 in original
        cover(im,(1060,725,1300,785),(190,195,198)); paste_logo(im,(1110,735,1250,775),'blue')
    else:
        cover(im,(0,1985,im.width,im.height),(7,24,36))
    if n==11:
        cover(im,(760,700,900,740),(235,240,242)); paste_logo(im,(768,705,892,735),'blue')
    if n==13:
        cover(im,(930,700,1090,745),(235,240,242)); paste_logo(im,(940,705,1080,740),'blue')
    save_svg(im,f'catalog-p{n}-aolary',900)
# P13 F3
im=Image.open(SRC+'P13_F3.png').convert('RGB')
cover(im,(0,0,im.width,190),(7,24,36)); paste_logo(im,(105,55,430,140),'white')
cover(im,(0,im.height-110,im.width,im.height),(7,24,36))
# body logo approx proportional
w,h=im.size; cover(im,(int(w*.52),int(h*.285),int(w*.68),int(h*.315)),(240,244,246)); paste_logo(im,(int(w*.535),int(h*.29),int(w*.665),int(h*.31)),'blue')
save_svg(im,'p13-f3-xray',900)

# HTML sections
def sec(id_,title,body,imgs,pre):
    figs=''.join(f'<figure class="secfig"><img class="round" src="{pre}assets/img/v48/{i}.svg" alt="{title}" loading="lazy" style="width:100%;max-width:900px;border-radius:14px;display:block;margin:18px auto"></figure>' for i in imgs)
    return f'<section class="sec" id="{id_}"><div class="wrap"><h2>{title}</h2><p class="sub">{body}</p>{figs}</div></section>'
def add(p,s,mark):
    if os.path.exists(p):
        t=open(p).read()
        if mark not in t: W(p,t.replace('</main>',s+'</main>'))
LANGS=[('en','','../'),('zh','zh/','../../'),('ru','ru/','../../')]
T={
'en':dict(premix=('Full premix core — mix first, then burn','Gas and air are premixed before the burner; condensing exchange recovers usable flue heat and the circulation loop carries it to the emitters.'),
sec=('Secondary condensing — whole-appliance view','Atmospheric combustion and the main exchanger come first; the secondary condensing stage then recovers more flue heat, with condensate drained separately.'),
two=('Two-stage heat recovery','Main exchanger plus secondary condensing exchanger: flue path and heating-water path stay separate while heat is recovered in two stages.'),
whole=('Whole-appliance internal layout','Premix fan and mixing path, condensing exchanger, expansion vessel, circulation pump and control box in one appliance — each part matched as a system.'),
f3whole=('F3 whole-appliance internal layout','Main exchanger and burner, secondary condensing exchanger, circulation pump and control panel in one appliance.'),
ware=('Warehouse & delivery','Finished units packed flat, stacked by batch and ready for loading — configuration and quantity confirmed before dispatch.'),
line=('Production line','Assembly stations for water, gas, electrical and combustion systems, built in sequence on the line.'),
north=('Northern heating, warm indoors','Snow outside, steady warmth inside: correctly sized condensing boilers and heat pumps for cold-climate homes.'),
qual=('End-of-line quality testing','Every unit is tested on the bench before packing; test status is recorded by batch.'),
ctrl=('Control & safety','Ignition and flame sensing, gas proportional valve, temperature and pressure sensing coordinated by the controller — combustion runs in order, with protection.'),
coop=('Cooperation, sized to the project','From a single house to a residential block: model, configuration and quantity confirmed with the partner before production.'),
plate=('Plate heat exchange — two water circuits','Primary heating water and domestic hot water exchange heat through brazed plates and never mix.'),
modes=('One boiler, heating + hot water','Heating circuit to radiators and underfloor; domestic hot water to kitchen and shower — one appliance, two duties.'),
q01dark=('Q01 internal — full premix condensing','Premix combustion, condensing recovery, plate exchange for hot water and touch control in one complete heating system.'),
cat=('Technical pages P11–P17','Full premix, condensing exchanger, secondary condensing, core components, plate exchange, control & safety and Q01 — the complete technical story.')),
'zh':dict(premix=('全预混核心——先混合，再燃烧','燃气与空气在燃烧前预混，冷凝换热回收烟气余热，循环水路把热量送往末端。'),
sec=('二次冷凝——整机运行透视','大气式燃烧与主换热在先，二次冷凝继续回收烟气余热，冷凝水独立排出。'),
two=('两级换热，热量继续被利用','主换热器加二次冷凝换热部件：烟气路径与采暖水路分开，热量两级回收。'),
whole=('整机内部布局','预混风机与混合通道、冷凝换热器、膨胀水箱、循环水泵与控制盒在一台整机内系统匹配。'),
f3whole=('F3 整机内部布局','主换热与燃烧、二次冷凝换热、循环水泵与控制面板在一台整机内协同运行。'),
ware=('仓储与交付','成品平躺包装、按批次码放待装车，发货前确认配置与数量。'),
line=('流水线生产','水路、气路、电气与燃烧系统按工位在流水线上完成装配。'),
north=('向北而行，室内温暖','窗外雪、室内暖：为寒冷地区住宅正确选型的冷凝壁挂炉与热泵。'),
qual=('整机上台质检','每台上台检测后才包装，检测状态按批次记录。'),
ctrl=('控制与安全','点火与火焰检测、燃气比例阀、温度与水压监测由控制器协调，燃烧有序运行并带保护。'),
coop=('合作，按项目选型','从独栋住宅到住宅小区：型号、配置与数量与合作伙伴确认后再生产。'),
plate=('板式换热——两路水各行其道','一次采暖水与生活热水隔板传热，两路水不混合。'),
modes=('一机两用：采暖+热水','采暖回路到散热器与地暖，生活热水到厨房与淋浴——一台设备，两种日常。'),
q01dark=('Q01 内部——全预混冷凝','预混燃烧、冷凝回收、板换生活热水与触控，一套完整的供热系统。'),
cat=('技术页 P11–P17','全预混、冷凝热交换器、二次冷凝、核心部件、板式换热、控制与安全、Q01——完整技术故事。')),
'ru':dict(premix=('Полное смешение — сначала смешать, затем сжечь','Газ и воздух смешиваются до горелки; конденсационный теплообмен возвращает тепло дымовых газов, циркуляция несёт его к приборам.'),
sec=('Вторичная конденсация — котёл целиком','Атмосферное горение и основной теплообменник — сначала, затем вторичная конденсация возвращает ещё тепла; конденсат отводится отдельно.'),
two=('Двухступенчатая рекуперация','Основной теплообменник плюс вторичный конденсационный: дымовой тракт и водяной контур разделены, тепло возвращается в две ступени.'),
whole=('Внутренняя компоновка котла','Вентилятор смешения, конденсационный теплообменник, расширительный бак, насос и блок управления в одном котле как система.'),
f3whole=('Внутренняя компоновка F3','Основной теплообменник и горелка, вторичный конденсационный теплообменник, насос и панель управления в одном котле.'),
ware=('Склад и отгрузка','Готовые котлы упакованы лёжа, складированы по партиям и готовы к погрузке; конфигурация и количество подтверждаются до отгрузки.'),
line=('Конвейерная сборка','Водяной, газовый, электрический и горелочный узлы собираются по постам на линии.'),
north=('Северное отопление — тепло в доме','Снег снаружи, ровное тепло внутри: правильно подобранные конденсационные котлы и тепловые насосы для холодного климата.'),
qual=('Контроль качества на стенде','Каждый котёл испытывается на стенде перед упаковкой; результаты фиксируются по партиям.'),
ctrl=('Управление и безопасность','Розжиг и контроль пламени, газовый клапан, датчики температуры и давления координирует контроллер — горение идёт по порядку и с защитой.'),
coop=('Сотрудничество под проект','От частного дома до жилого квартала: модель, конфигурация и количество согласуются с партнёром до производства.'),
plate=('Пластинчатый теплообмен — два контура','Первичная вода отопления и горячая вода обмениваются теплом через паяные пластины и не смешиваются.'),
modes=('Один котёл: отопление + горячая вода','Контур отопления — к радиаторам и тёплому полу; горячая вода — на кухню и в душ.'),
q01dark=('Q01 внутри — полное смешение и конденсация','Предварительное смешение, конденсационная рекуперация, пластинчатый теплообменник ГВС и сенсорное управление.'),
cat=('Технические страницы P11–P17','Полное смешение, конденсационный теплообменник, вторичная конденсация, ключевые узлы, пластинчатый теплообмен, управление и безопасность, Q01.'))}
PLACEMENTS=[
 ('technology/full-premix.html','v48-premix','premix',['p11-premix-core','f1-whole-xray']),
 ('technology/condensing.html','v48-cond','two',['p13-two-stage','p11-premix-core']),
 ('technology/secondary-condensing.html','v48-sec','sec',['p12-f3-whole','f3-whole-xray','p13-f3-xray']),
 ('products/c9-pro.html','v48-q01whole','whole',['new-whole-internal','q01-dark-internal','f1-whole-xray']),
 ('technology/full-premix.html','v48-whole','whole',['new-whole-internal','q01-dark-internal']),
 ('products/c7.html','v48-f3whole','f3whole',['whole-f3-internal','f3-whole-xray']),
 ('technology/secondary-condensing.html','v48-f3whole2','f3whole',['whole-f3-internal']),
 ('factory.html','v48-ware','ware',['warehouse-delivery']),
 ('dealers.html','v48-ware','ware',['warehouse-delivery']),
 ('factory.html','v48-line','line',['production-line-v48']),
 ('dealers.html','v48-coop','coop',['cooperation-aolary']),
 ('solutions/cold-climate.html','v48-north','north',['northern-heating']),
 ('solutions.html','v48-north','north',['northern-heating']),
 ('factory.html','v48-qual','qual',['quality-testing-v48']),
 ('technology/combustion-safety.html','v48-ctrl','ctrl',['control-safety-dark','control-safety-light']),
 ('components/control.html','v48-ctrl','ctrl',['control-safety-light','control-safety-dark']),
 ('components/plate-exchanger.html','v48-plate','plate',['plate-exchange-v48']),
 ('technology/plate-heat-exchange.html','v48-plate','plate',['plate-exchange-v48']),
 ('solutions/home-heating.html','v48-modes','modes',['run-modes-aolary']),
 ('solutions/hot-water.html','v48-modes','modes',['run-modes-aolary']),
 ('technology.html','v48-cat','cat',[f'catalog-p{n}-aolary' for n in range(11,18)]),
]
for lang,dirp,pre in LANGS:
    for path,id_,key,imgs in PLACEMENTS:
        title,body=T[lang][key]
        add(dirp+path,sec(id_,title,body,imgs,pre),f'id="{id_}"')
# F3 spec C7 (no CCC numbers)
F3ROWS=[('DHW exchange','Plate exchanger','Пластинчатый','板换式'),('Combustion / exchange','Atmospheric + secondary condensing','Атмосферное + вторичная конденсация','大气式 / 二次冷凝'),
('Rated heating input','24 kW','28 kW',None),('Min heating input','7.2 kW','8 kW',None),('Rated heating output','23.5 kW','27.6 kW',None),
('Min heating output','6.4 kW','7.8 kW',None),('Rated condensing output','24.8 kW','28.5 kW',None),('Min condensing output','7.2 kW','8.1 kW',None),
('DHW capacity ΔT25K','10 kg/min','11.7 kg/min',None),('Heating water pressure','0.1–0.3 MPa','0.1–0.3 MPa',None),
('DHW pressure','0.05–0.8 MPa','0.05–0.8 MPa',None),('Protection','IPX4 / Class I','IPX4 / класс I','IPX4 / I类')]
def table(headers,rows):
    h=''.join(f'<th>{x}</th>' for x in headers);r=''
    for row in rows: r+='<tr>'+''.join(f'<td>{x}</td>' if i else f'<th>{x}</th>' for i,x in enumerate(row))+'</tr>'
    return f'<div style="overflow-x:auto;max-width:860px;margin:26px auto"><table class="spec"><tr>{h}</tr>{r}</table></div>'
for lang,dirp,pre in LANGS:
    if lang=='zh': rows=[(r[0],r[3] or r[1],r[3] or r[2]) if r[3] else (r[0],r[1],r[2]) for r in F3ROWS]; title='F3 技术规格（24 / 28 kW）'; note='二次冷凝·板换两用；尺寸 740×430×300 mm；天然气 12T / 2000 Pa / AC220V；Wi-Fi、零冷水与 ECO 按配置确认；热效率 104%（LHV）。'
    elif lang=='ru': rows=[(r[0],r[1],r[2]) for r in F3ROWS]; title='F3 — технические характеристики (24 / 28 kW)'; note='Вторичная конденсация, пластинчатый ГВС; размеры 740×430×300 мм; газ 12T / 2000 Па / AC220V; Wi-Fi и ECO — по конфигурации; КПД 104% (LHV).'
    else: rows=[(r[0],r[1],r[2]) for r in F3ROWS]; title='F3 technical specifications (24 / 28 kW)'; note='Secondary condensing, plate DHW; dimensions 740×430×300 mm; natural gas 12T / 2000 Pa / AC220V; Wi-Fi / zero-cold-water / ECO by configuration; efficiency 104% (LHV).'
    s=f'<section class="sec" id="v48-f3spec"><div class="wrap"><h2>{title}</h2>{table(["","LL1PBD24-F3","LL1PBD28-F3"],rows)}<p class="note">{note}</p></div></section>'
    add(dirp+'products/c7.html',s,'id="v48-f3spec"')
# Q01 spec C9 (no CCC)
QROWS=[('Rated heat input','24 kW','28 kW','32 kW'),('DHW capacity ΔT30°C','10 kg/min','11.8 kg/min','13.4 kg/min'),
('Expansion vessel','5 L','5 L','7 L'),('Power supply','220 V / 50 Hz','220 V / 50 Hz','220 V / 50 Hz'),('Rated power','110 W','110 W','110 W'),
('Gas pressure range','1500–3000 Pa','1500–3000 Pa','1500–3000 Pa'),('Max heating pressure','0.3 MPa','0.3 MPa','0.3 MPa'),
('Radiator temperature','30–80 °C','30–80 °C','30–80 °C'),('Underfloor temperature','30–60 °C','30–60 °C','30–60 °C'),
('DHW temperature','30–60 °C','30–60 °C','30–60 °C'),('DHW pressure','0.02–0.6 MPa','0.02–0.6 MPa','0.02–0.6 MPa'),
('Gas type / rated pressure','12T / 2000 Pa','12T / 2000 Pa','12T / 2000 Pa'),('Protection','IPX4 / Class I','IPX4 / Class I','IPX4 / Class I')]
for lang,dirp,pre in LANGS:
    title={'en':'Q01 technical specifications (24 / 28 / 32 kW)','zh':'Q01 技术规格（24 / 28 / 32 kW）','ru':'Q01 — технические характеристики (24 / 28 / 32 кВт)'}[lang]
    note={'en':'Full premix condensing, plate DHW; pulse ignition; standard GB 25034-2020; efficiency 108% (LHV); dimensions, weight and connection layout confirmed per model.',
    'zh':'全预混冷凝、板换式生活热水；脉冲自动点火；执行标准 GB 25034-2020；热效率 108%（LHV）；尺寸、重量与接口定位按型号确认。',
    'ru':'Полное смешение, конденсация, пластинчатый ГВС; импульсный розжиг; стандарт GB 25034-2020; КПД 108% (LHV); размеры, масса и подключения — по модели.'}[lang]
    s=f'<section class="sec" id="v48-q01spec"><div class="wrap"><h2>{title}</h2>{table(["","24 kW","28 kW","32 kW"],QROWS)}<p class="note">{note}</p></div></section>'
    add(dirp+'products/c9-pro.html',s,'id="v48-q01spec"')
print(len(changed));open('/tmp/v48-paths.txt','w').write('\n'.join(changed))
