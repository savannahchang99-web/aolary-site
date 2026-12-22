#!/usr/bin/env python3
"""V13: pillar-card image blending, heat-pump card image, professional wall-hung component pages EN/RU/ZH."""
import glob, os, re
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
changed=set()

# CSS: blend white product backgrounds into card colour, unify matrix
css=open('assets/css/styles.css').read()
add="""
/* V13 image harmony: white product backgrounds blend into card */
.matrix .mcard{background:#F4F6F8;border-color:#e8edf2}
.matrix .mcard:first-child{background:#F4F6F8;color:#0C1C30}
.matrix .mcard:first-child p{color:#64748B}
.matrix .mcard:first-child .more{color:#004986}
.matrix .mcard img{height:280px;object-fit:contain;mix-blend-mode:multiply;margin:22px 0 18px}
.card .ph img,.model img,.pimg img{mix-blend-mode:multiply}
.card,.model{background:#F4F6F8}
.sec.alt .card{background:#F4F6F8}
.pimg{background:#F4F6F8;border-radius:6px}
.comp-sec{max-width:860px}.comp-sec h3{margin:30px 0 10px}.comp-sec p,.comp-sec li{color:#475569;line-height:1.7}
"""
if 'V13 image harmony' not in css:
    open('assets/css/styles.css','w').write(css+add); changed.add('assets/css/styles.css')

# homepage heat-pump card: boiler image -> heat pump unit (all langs with matrix)
for f in ['index.html','ru/index.html','zh/index.html']:
    if os.path.exists(f):
        s=open(f,encoding='utf-8').read(); o=s
        s=s.replace('assets/img/catalog-hd/as01.svg" alt="Aolary Heat Pumps"','assets/img/heat-pump/hp-5.svg" alt="Aolary Heat Pumps"')
        s=s.replace('assets/img/catalog-hd/as01.svg" alt="Aolary Тепловые насосы"','assets/img/heat-pump/hp-5.svg" alt="Aolary Тепловые насосы"')
        s=s.replace('assets/img/catalog-hd/as01.svg" alt="Aolary 热泵"','assets/img/heat-pump/hp-5.svg" alt="Aolary 热泵"')
        if s!=o: open(f,'w',encoding='utf-8').write(s); changed.add(f)

# Component content: wall-hung boiler specific. (principle, structure, fields, selection, scope)
C={
'plate-exchanger':{
'en':("In a combi wall-hung boiler the brazed plate heat exchanger is the DHW (domestic hot water) exchanger: primary heating water from the main exchanger heats mains cold water in counter-flow through alternating corrugated channels, so hot water is produced instantaneously without a storage cylinder. The three-way valve diverts primary flow through the plate pack whenever a hot-water tap opens.",
"Vacuum copper-brazed stainless-steel corrugated plates form a sealed pack with no gaskets. Chevron corrugations create turbulence at low flow, giving high heat-transfer coefficients in a compact volume; four ports connect primary flow/return and DHW in/out, usually with clip or threaded fittings and O-ring seals on the hydraulic block.",
['Plate count (matched to boiler DHW output)','Plate material and brazing','Port size, centre distance and fitting type','Primary / DHW pressure drop at rated flow','Max working pressure and temperature','DHW capacity at ΔT 25/30/35 K'],
"Select by boiler power and required DHW flow first, then check port geometry against the hydraulic block — plate packs are not interchangeable by plate count alone. In hard-water areas, scaling narrows the channels and raises pressure drop; a magnetic/particle filter and periodic descaling protect DHW performance.",
"Combi wall-hung boilers with instantaneous DHW (conventional and condensing ranges, typically 20–40 kW class). Exact plate count and fitting are confirmed against the boiler model and production version before quotation."),
'ru':("В двухконтурном настенном котле паяный пластинчатый теплообменник — это теплообменник ГВС: первичный теплоноситель от основного теплообменника нагревает холодную воду в противотоке через чередующиеся гофрированные каналы, поэтому горячая вода готовится мгновенно, без накопительного бака. Трёхходовой клапан направляет первичный поток через пакет пластин при открытии крана ГВС.",
"Пластины из нержавеющей стали с гофрированием, паянные медью в вакууме, образуют герметичный пакет без прокладок. Шевронное гофрирование создаёт турбулентность при малых расходах и высокий коэффициент теплопередачи в компактном объёме; четыре патрубка подключают подачу/обратку первичного контура и вход/выход ГВС.",
['Число пластин (по мощности ГВС котла)','Материал пластин и припой','Размер патрубков, межцентровое расстояние, тип присоединения','Перепад давления первичного контура / ГВС при номинальном расходе','Макс. рабочее давление и температура','Производительность ГВС при ΔT 25/30/35 K'],
"Подбор — сначала по мощности котла и требуемому расходу ГВС, затем проверка геометрии патрубков по гидроблоку: пакеты не взаимозаменяемы только по числу пластин. При жёсткой воде накипь сужает каналы и повышает перепад давления; фильтр и периодическая промывка защищают ГВС.",
"Двухконтурные настенные котлы с мгновенным ГВС (обычные и конденсационные, как правило класс 20–40 кВт). Точное число пластин и присоединение подтверждаются по модели котла и версии производства до предложения цены."),
'zh':("在双功能壁挂炉中，钎焊板式换热器是生活热水（DHW）换热器：主换热器出来的一次采暖水与自来冷水在交替的波纹通道中逆流换热，无需储水罐即可即热产出生活热水。打开热水龙头时，三通阀将一次水流切换经板换加热。",
"不锈钢波纹板片真空铜钎焊成无垫片密封板组。人字形波纹在低流量下即形成湍流，体积紧凑而传热系数高；四个接口分别连接一次供/回水与生活热水进/出，通常与水路组件以卡扣或螺纹加O型圈密封连接。",
['板片数量（与整机生活热水功率匹配）','板片材料与钎焊方式','接口尺寸、中心距与连接形式','额定流量下一次侧/生活热水侧压降','最高工作压力与温度','ΔT 25/30/35K生活热水产率'],
"先按整机功率与所需热水流量选型，再核对接口几何与水路组件是否匹配——板换不能只看板片数互换。硬水地区结垢会缩小通道、增大压降；加装过滤并定期除垢可保护热水性能。",
"即热式生活热水双功能壁挂炉（常规与冷凝系列，通常20–40kW级）。具体板片数与接口报价前按整机型号与生产版本确认。")},
'heat-exchanger':{
'en':("The primary (main) heat exchanger sits directly above the burner in a conventional wall-hung boiler and transfers combustion heat to the heating water. Flue gases pass over finned tubes while system water circulates inside, so fin area, tube layout and water-side flow distribution decide efficiency, flue-gas temperature and resistance to local boiling (kettling).",
"Typically copper tube with aluminium or copper fins in a finned battery, with turbulators inside the tubes to improve water-side transfer, and an anti-corrosion coating on the fin pack. Inlet/outlet pipes connect to the hydraulic block; an overheat thermostat and flow/return NTC sensors mount on or near the exchanger.",
['Boiler power class and tube rows / passes','Tube and fin material, coating','Overall dimensions and connection positions','Water-side pressure drop at rated flow','Max working pressure and temperature','Flue-side resistance / fin spacing'],
"Match by boiler model and power class, not by outer dimensions alone: connection positions, sensor bosses and combustion-chamber fit differ between versions. Water quality matters — sludge and scale insulate the tubes, raise flue temperature and can cause noise and overheating trips.",
"Conventional (non-condensing) wall-hung boilers, typically 18–40 kW class, heating-only and combi versions. Exact variant confirmed against model, power and production version before quotation."),
'ru':("Основной теплообменник расположен непосредственно над горелкой обычного настенного котла и передаёт тепло сгорания теплоносителю. Дымовые газы проходят через оребрённые трубы, а вода циркулирует внутри, поэтому площадь оребрения, схема труб и распределение потока определяют КПД, температуру уходящих газов и стойкость к локальному кипению (шуму).",
"Как правило, медная труба с алюминиевым или медным оребрением в виде батареи, с турбулизаторами внутри труб для улучшения теплопередачи и антикоррозионным покрытием пакета. Патрубки подключаются к гидроблоку; рядом устанавливаются термостат перегрева и датчики NTC подачи/обратки.",
['Класс мощности котла, число рядов / ходов труб','Материал труб и рёбер, покрытие','Габариты и положение подключений','Перепад давления по воде при номинальном расходе','Макс. рабочее давление и температура','Сопротивление по дымовым газам / шаг рёбер'],
"Подбор по модели и классу мощности, а не только по габаритам: положение подключений, посадочные места датчиков и посадка в камере сгорания различаются по версиям. Качество воды важно — шлам и накипь изолируют трубы, повышают температуру дымовых газов и вызывают шум и срабатывание защиты от перегрева.",
"Обычные (неконденсационные) настенные котлы, как правило класс 18–40 кВт, одноконтурные и двухконтурные. Точный вариант подтверждается по модели, мощности и версии производства до предложения цены."),
'zh':("主换热器位于常规壁挂炉燃烧器正上方，将燃烧热量传递给采暖水。烟气流经翅片管外、水在管内循环，翅片面积、管路布置与水侧流量分配决定效率、排烟温度以及抗局部沸腾（水垢噪音）能力。",
"通常为铜管加铝翅片或铜翅片组成的翅片管束，管内设扰流片强化水侧传热，翅片组带防腐涂层。进出水管连接水路组件；过热温控与供/回水NTC传感器安装在换热器上或附近。",
['整机功率级与管排数/流程','管材、翅片材料与涂层','外形尺寸与接口位置','额定流量下水侧压降','最高工作压力与温度','烟气侧阻力/翅片间距'],
"按整机型号与功率级匹配，不能只看外形尺寸：接口位置、传感器安装位与燃烧室配合因版本而异。水质很关键——污泥与水垢会隔热、抬高排烟温度，引起噪音与过热保护跳停。",
"常规（非冷凝）壁挂炉，通常18–40kW级，单采暖与双功能版本。具体规格报价前按型号、功率与生产版本确认。")},
'condensing-exchanger':{
'en':("In a full-premix condensing boiler the condensing heat exchanger recovers both sensible heat and latent heat: when return water is cool enough, water vapour in the flue gas condenses on the exchanger surface and releases its latent heat to the heating water. This is what lifts seasonal efficiency above conventional boilers, and why low-temperature systems (underfloor heating, oversized radiators) gain most.",
"Condensing exchangers for wall-hung boilers are typically stainless-steel coil or cast aluminium-silicon designs built to resist acidic condensate (pH roughly 3–5), with a condensate trap and drain connection. The premix burner, fan and gas valve form one combustion module with the exchanger, so geometry and sealing are model-specific.",
['Boiler model and power class','Exchanger material and construction','Water-side pressure drop and flow range','Max working pressure / temperature','Condensate connection and trap type','Burner/fan interface and sealing kit'],
"Select strictly by boiler model: condensing modules are not generic spares. Confirm return-temperature regime of the system — sustained high return temperatures prevent condensation and remove the efficiency advantage. Condensate must drain to a suitable point; in freezing locations the drain needs frost protection.",
"Full-premix condensing wall-hung boilers (Q01 class, 20–32 kW) and secondary-condensing models. Exact module, seals and trap confirmed against model and production version before quotation."),
'ru':("В конденсационном котле с полным предварительным смешением теплообменник утилизирует и явную, и скрытую теплоту: когда обратная вода достаточно холодная, водяной пар дымовых газов конденсируется на поверхности и отдаёт скрытую теплоту теплоносителю. Именно это поднимает сезонный КПД выше обычных котлов, и поэтому низкотемпературные системы (тёплый пол, увеличенные радиаторы) выигрывают больше всего.",
"Конденсационные теплообменники настенных котлов — как правило, змеевик из нержавеющей стали или литой алюминиево-кремниевый, стойкие к кислому конденсату (pH примерно 3–5), с сифоном и подключением дренажа. Горелка предварительного смешения, вентилятор и газовый клапан образуют с теплообменником единый модуль сгорания, поэтому геометрия и уплотнения специфичны для модели.",
['Модель котла и класс мощности','Материал и конструкция теплообменника','Перепад давления по воде и диапазон расхода','Макс. рабочее давление / температура','Подключение конденсата и тип сифона','Интерфейс горелки/вентилятора и комплект уплотнений'],
"Подбор строго по модели котла: конденсационные модули не являются универсальными запчастями. Уточняйте температурный режим обратки — устойчиво высокая температура обратки предотвращает конденсацию и убирает преимущество в КПД. Конденсат должен отводиться в подходящую точку; в холодных местах дренаж нуждается в защите от замерзания.",
"Конденсационные настенные котлы с полным предварительным смешением (класс Q01, 20–32 кВт) и модели с вторичной конденсацией. Точный модуль, уплотнения и сифон подтверждаются по модели и версии производства до предложения цены."),
'zh':("在全预混冷凝壁挂炉中，冷凝热交换器同时回收显热与潜热：当回水温度足够低时，烟气中的水蒸气在换热面凝结，释放潜热给采暖水。这正是冷凝炉季节效率高于常规炉的原因，也是低温系统（地暖、大散热器）收益最大的原因。",
"壁挂炉冷凝换热器通常为不锈钢盘管或铸铝硅结构，耐酸性冷凝水（pH约3–5），带冷凝水存水弯与排水接口。全预混燃烧器、风机与燃气阀与换热器构成一个燃烧模块，几何与密封均为型号专用。",
['整机型号与功率级','换热器材料与结构','水侧压降与流量范围','最高工作压力/温度','冷凝水接口与存水弯形式','燃烧器/风机接口与密封套件'],
"严格按整机型号选型：冷凝模块不是通用配件。确认系统回水温度工况——回水长期偏高则不冷凝、效率优势消失。冷凝水须排至合适位置，寒冷地区排水管需防冻。",
"全预混冷凝壁挂炉（Q01级，20–32kW）与二次冷凝机型。具体模块、密封件与存水弯报价前按型号与生产版本确认。")},
'burner':{
'en':("The burner distributes gas evenly across the combustion chamber of a conventional wall-hung boiler. In atmospheric multi-row (fire-row) burners, gas jets entrain primary air in venturi tubes and burn at rows of small ports; flame shape and port loading decide combustion stability, CO/NOx formation and noise across the modulation range.",
"Stamped stainless-steel or aluminised-steel burner rows (ramps) mounted on a manifold with calibrated injectors per gas type. Ignition and ionisation (flame-sensing) electrodes sit at defined rows; the number of rows scales with boiler power. Full-premix models instead use a surface burner fed by fan and gas valve as one module.",
['Number of rows / ramps and boiler power class','Injector size per gas category (NG / LPG)','Burner material and port geometry','Manifold connection and mounting pitch','Ignition / ionisation electrode positions','Heat-load range and modulation behaviour'],
"Match row count, injector calibration and electrode positions to the exact boiler model and gas type — a burner for natural gas must not be fitted to LPG without the correct injector set and settings. Blocked ports, dust and condensate corrosion cause lifting, yellow flames and ignition failure; cleaning is part of annual service.",
"Conventional atmospheric wall-hung boilers, typically 18–40 kW class (export fire-row supply also available for OEM/repair channels). Exact row count and injector set confirmed against model, gas type and production version."),
'ru':("Горелка равномерно распределяет газ по камере сгорания обычного настенного котла. В атмосферных многорядных горелках струи газа увлекают первичный воздух в трубках Вентури и сгорают у рядов мелких отверстий; форма пламени и нагрузка на отверстия определяют стабильность горения, образование CO/NOx и шум во всём диапазоне модуляции.",
"Штампованные ряды (рампы) из нержавеющей или алюминированной стали на коллекторе с калиброванными форсунками под тип газа. Электроды розжига и ионизации (контроля пламени) стоят у определённых рядов; число рядов растёт с мощностью котла. В моделях с полным предварительным смешением вместо этого поверхностная горелка, питаемая вентилятором и газовым клапаном как единый модуль.",
['Число рядов / рамп и класс мощности котла','Размер форсунок по категории газа (природный / сжиженный)','Материал горелки и геометрия отверстий','Подключение коллектора и монтажный шаг','Положения электродов розжига / ионизации','Диапазон тепловой нагрузки и поведение модуляции'],
"Сопоставляйте число рядов, калибровку форсунок и положения электродов с точной моделью котла и типом газа — горелку для природного газа нельзя ставить на сжиженный без правильного комплекта форсунок и настроек. Засорение отверстий, пыль и коррозия от конденсата вызывают отрыв и жёлтое пламя и сбои розжига; очистка входит в ежегодное обслуживание.",
"Обычные атмосферные настенные котлы, как правило класс 18–40 кВт (экспортная поставка огневых рядов также для OEM/ремонтных каналов). Точное число рядов и комплект форсунок подтверждаются по модели, типу газа и версии производства."),
'zh':("燃烧器（火排）将燃气均匀分布到常规壁挂炉燃烧室。大气式多排火排中，燃气射流在文丘里管内引射一次空气，在一排排小火孔处燃烧；火焰形状与火孔热强度决定全调节范围内的燃烧稳定性、CO/NOx生成与噪音。",
"不锈钢或渗铝钢冲压火排安装在带校准喷嘴的分配管上，喷嘴按燃气类别选配。点火与离子感应（火焰检测）电极位于指定火排处；火排数量随整机功率增加。全预混机型则采用风机与燃气阀一体供气的表面燃烧器模块。",
['火排排数与整机功率级','按燃气类别（天然气/液化气）的喷嘴规格','火排材料与火孔几何','分配管接口与安装孔距','点火/离子电极位置','热负荷范围与调节特性'],
"排数、喷嘴校准与电极位置须与整机型号和燃气类别严格匹配——天然气火排未经正确喷嘴套件与设定不得用于液化气。火孔堵塞、积尘与冷凝腐蚀会引起离焰、黄焰与点火失败；清洁是年度保养项目。",
"常规大气式壁挂炉，通常18–40kW级（火排亦供外贸OEM/维修渠道）。具体排数与喷嘴套件按型号、燃气类别与生产版本确认。")},
'gas-valve':{
'en':("The modulating gas valve (PCV-B01 assembly) meters gas to the burner of a wall-hung boiler in proportion to heat demand. Two safety shut-off valves in series close the gas path on any fault, while a proportional regulator — driven by the control board — sets burner pressure for smooth modulation between minimum and maximum output.",
"Die-cast valve body with inlet filter, pressure test points (inlet and burner pressure), modulation coil/stepper drive and electrical connector matched to the boiler harness. Gas category, inlet pressure range and flow capacity are calibrated per boiler power class; settings are factory-sealed and must only be adjusted by qualified service with a manometer and flue-gas analyser.",
['Model PCV-B01 and boiler power class','Gas category (NG / LPG) and inlet pressure range','Flow capacity / burner-pressure range','Modulation drive type and connector','Inlet/outlet connection size and orientation','Safety shut-off class and sealing'],
"Confirm boiler model, gas type and connector before ordering — visually similar valves differ in calibration and drive signal. Never substitute by thread size alone, and never adjust sealed settings to compensate for wrong injectors or supply pressure; combustion must be verified after any gas-valve replacement.",
"Modulating conventional and condensing wall-hung boilers in the 20–40 kW class using the PCV-B01 assembly. Exact calibration confirmed against model, gas type and production version before quotation."),
'ru':("Модулирующий газовый клапан (узел PCV-B01) дозирует газ к горелке настенного котла пропорционально потребности в тепле. Два предохранительных запорных клапана последовательно перекрывают газовый тракт при любой неисправности, а пропорциональный регулятор под управлением платы задаёт давление на горелке для плавной модуляции между минимальной и максимальной мощностью.",
"Литой корпус с входным фильтром, точками измерения давления (входного и на горелке), катушкой модуляции/шаговым приводом и электрическим разъёмом под жгут котла. Категория газа, диапазон входного давления и пропускная способность калибруются по классу мощности; настройки опломбированы на заводе и регулируются только квалифицированным сервисом с манометром и газоанализатором.",
['Модель PCV-B01 и класс мощности котла','Категория газа (природный / сжиженный) и диапазон входного давления','Пропускная способность / диапазон давления на горелке','Тип привода модуляции и разъём','Размер и ориентация входного/выходного подключения','Класс предохранительного отключения и уплотнение'],
"Перед заказом подтверждайте модель котла, тип газа и разъём — внешне похожие клапаны различаются калибровкой и сигналом управления. Нельзя заменять только по размеру резьбы и нельзя крутить опломбированные настройки, компенсируя неверные форсунки или давление подачи; после замены газового клапана горение обязательно проверяется.",
"Модулирующие обычные и конденсационные настенные котлы класса 20–40 кВт с узлом PCV-B01. Точная калибровка подтверждается по модели, типу газа и версии производства до предложения цены."),
'zh':("燃气比例阀（PCV-B01总成）按热需求比例向壁挂炉燃烧器计量供气。两道串联安全切断阀在任何故障时关闭气路，比例调节机构由控制板驱动，设定燃烧器压力，实现最小至最大功率的平滑调节。",
"压铸阀体带入口过滤、测压点（入口压力与燃烧器压力）、比例线圈/步进驱动及与整机线束匹配的电气接插件。燃气类别、入口压力范围与流量能力按整机功率级校准；设定出厂铅封，只能由合格售后用压力计与烟气分析仪调整。",
['型号PCV-B01与整机功率级','燃气类别（天然气/液化气）与入口压力范围','流量能力/燃烧器压力范围','比例驱动形式与接插件','进出口接口尺寸与方向','安全切断等级与密封'],
"订货前确认整机型号、燃气类别与接插件——外观相似的阀校准与驱动信号并不相同。不能只按螺纹尺寸替代，更不能用调铅封设定来补偿喷嘴或供气压力错误；更换燃气阀后必须复测燃烧。",
"采用PCV-B01总成的20–40kW级比例调节常规与冷凝壁挂炉。具体校准报价前按型号、燃气类别与生产版本确认。")},
'fan':{
'en':("The combustion fan (YS-BBGL35D assembly) supplies combustion air and evacuates flue gas in room-sealed wall-hung boilers. In conventional models it is typically a fixed-speed induced-draught fan supervised by a differential air-pressure switch; in full-premix condensing models a variable-speed fan meters air in proportion to gas flow, which sets the modulation range and air/gas ratio.",
"Centrifugal impeller in a volute housing with shaded-pole or electronically commutated (EC) motor, mounting flange matched to the combustion chamber or premix unit, and connector matched to the boiler harness. Air volume, static pressure and speed signal (where fitted) are calibrated per boiler power and flue configuration.",
['Model YS-BBGL35D and boiler power class','Fixed-speed or variable-speed (premix) duty','Air volume and static-pressure curve','Motor type, voltage and connector','Flange geometry and rotation direction','Pressure-switch / speed-feedback interface'],
"Match by boiler model and combustion type: a fixed-speed flue fan and a premix fan are not interchangeable. Long or restricted flues raise required static pressure — confirm flue length and diameter against the boiler manual. Dust build-up on the impeller and bearing wear are the common failure causes; noise change is an early warning.",
"Room-sealed conventional wall-hung boilers (fixed-speed duty) and full-premix condensing models (variable-speed duty), 20–40 kW class. Exact variant confirmed against model and production version before quotation."),
'ru':("Вентилятор сгорания (узел YS-BBGL35D) подаёт воздух для горения и удаляет дымовые газы в настенных котлах с закрытой камерой. В обычных моделях это, как правило, вытяжной вентилятор с фиксированной скоростью под контролем дифференциального реле давления воздуха; в конденсационных моделях с полным предварительным смешением вентилятор с регулируемой скоростью дозирует воздух пропорционально расходу газа, что задаёт диапазон модуляции и соотношение воздух/газ.",
"Центробежное колесо в улитке с экранированным или электронно-коммутируемым (EC) двигателем, монтажный фланец под камеру сгорания или узел предварительного смешения и разъём под жгут котла. Расход воздуха, статическое давление и сигнал скорости (при наличии) калибруются по мощности котла и конфигурации дымохода.",
['Модель YS-BBGL35D и класс мощности котла','Фиксированная или регулируемая скорость (предварительное смешение)','Расход воздуха и кривая статического давления','Тип двигателя, напряжение и разъём','Геометрия фланца и направление вращения','Интерфейс реле давления / обратной связи по скорости'],
"Подбор по модели котла и типу сгорания: вытяжной вентилятор с фиксированной скоростью и вентилятор предварительного смешения не взаимозаменяемы. Длинный или зауженный дымоход повышает требуемое статическое давление — проверяйте длину и диаметр по руководству котла. Пыль на колесе и износ подшипников — частые причины отказа; изменение шума — ранний признак.",
"Настенные котлы с закрытой камерой обычного типа (фиксированная скорость) и конденсационные с полным предварительным смешением (регулируемая скорость), класс 20–40 кВт. Точный вариант подтверждается по модели и версии производства до предложения цены."),
'zh':("燃烧风机（YS-BBGL35D总成）为密闭式壁挂炉供应燃烧空气并排出烟气。常规机型通常为定速引风机，由压差风压开关监督；全预混冷凝机型为变频风机，按燃气流量比例计量空气，决定调节比与空燃比。",
"离心叶轮配蜗壳，罩极或电子换向（EC）电机，安装法兰与燃烧室或预混单元匹配，接插件与整机线束匹配。风量、静压与转速信号（如有）按整机功率与烟道配置校准。",
['型号YS-BBGL35D与整机功率级','定速或变频（全预混）工况','风量与静压曲线','电机形式、电压与接插件','法兰几何与旋转方向','风压开关/转速反馈接口'],
"按整机型号与燃烧方式匹配：定速排烟风机与全预混风机不可互换。烟道过长或受限会提高所需静压——按整机说明书核对烟道长度与直径。叶轮积尘与轴承磨损是常见故障，噪音变化是早期征兆。",
"密闭式常规壁挂炉（定速工况）与全预混冷凝机型（变频工况），20–40kW级。具体规格报价前按型号与生产版本确认。")},
'pump':{
'en':("The circulation pump drives heating water through the boiler primary circuit and the heating system. In wall-hung boilers it is usually a wet-rotor circulator integrated into the hydraulic block, often with an automatic air vent, anti-seizure (anti-blocking) function and speed selection; high-efficiency models modulate speed to system demand.",
"Wet-rotor motor with ceramic shaft/bearings, composite or cast-iron volute, and union or flange connections matched to the hydraulic block. What matters is not maximum head alone but the head–flow (Q–H) curve: available head at the system's actual flow rate after boiler internal resistance.",
['Head–flow (Q–H) curve and speed settings','Max head class and rated flow','Motor type (fixed / high-efficiency modulating) and power','Connection type, size and centre distance','Voltage, connector and control signal','Air vent and anti-seizure functions'],
"Select from the Q–H curve at the design flow (from heat load and flow/return ΔT), then subtract boiler internal pressure drop to get residual head for the system. Confirm connection geometry against the hydraulic block — pumps of the same head class differ in port position and connector. GRUNDFOS and equivalent configurations are confirmed per model.",
"Wall-hung boilers 18–65 kW class, integrated hydraulic-block duty; two styles available. Exact pump, curve and connector confirmed against boiler model and production version before quotation."),
'ru':("Циркуляционный насос прокачивает теплоноситель через первичный контур котла и систему отопления. В настенных котлах это обычно насос с мокрым ротором, встроенный в гидроблок, часто с автоматическим воздухоотводчиком, функцией антиблокировки и выбором скорости; высокоэффективные модели регулируют скорость по потребности системы.",
"Двигатель с мокрым ротором, керамический вал/подшипники, улитка из композита или чугуна, накидные или фланцевые подключения под гидроблок. Важен не только максимальный напор, а кривая напор–расход (Q–H): доступный напор при фактическом расходе системы после внутреннего сопротивления котла.",
['Кривая напор–расход (Q–H) и настройки скорости','Класс максимального напора и номинальный расход','Тип двигателя (фиксированный / высокоэффективный регулируемый) и мощность','Тип подключения, размер и межцентровое расстояние','Напряжение, разъём и сигнал управления','Воздухоотводчик и антиблокировка'],
"Подбор по кривой Q–H при расчётном расходе (из тепловой нагрузки и ΔT подачи/обратки), затем вычитается внутреннее падение давления котла — получается остаточный напор для системы. Проверяйте геометрию подключений по гидроблоку: насосы одного класса напора различаются положением патрубков и разъёмом. Конфигурации GRUNDFOS и эквиваленты подтверждаются по модели.",
"Настенные котлы класса 18–65 кВт, встроенный гидроблок; доступны два исполнения. Точный насос, кривая и разъём подтверждаются по модели котла и версии производства до предложения цены."),
'zh':("循环水泵驱动采暖水流经壁挂炉一次回路与采暖系统。壁挂炉中通常为集成在水路组件上的湿转子循环泵，常带自动排气、防抱死（防卡滞）功能与档位选择；高效机型按系统需求调速。",
"湿转子电机、陶瓷轴/轴承、复合材料或铸铁泵壳，活接或法兰接口与水路组件匹配。关键不是最大扬程，而是扬程—流量（Q–H）曲线：扣除整机内部阻力后，在系统实际流量下可用的扬程。",
['扬程—流量（Q–H）曲线与档位','最大扬程等级与额定流量','电机形式（定速/高效调速）与功率','接口形式、尺寸与中心距','电压、接插件与控制信号','自动排气与防抱死功能'],
"按设计流量（由热负荷与供回水温差算出）在Q–H曲线上选型，再减去整机内部压降，得到系统可用剩余扬程。核对接口几何与水路组件是否匹配——同扬程等级的水泵接口位置与接插件并不相同。GRUNDFOS及同等配置按型号确认。",
"18–65kW级壁挂炉集成水路组件工况；两种款式可选。具体水泵、曲线与接插件报价前按整机型号与生产版本确认。")},
'expansion-vessel':{
'en':("The expansion vessel absorbs the thermal expansion of heating water in a sealed wall-hung boiler system. As water heats and expands, the diaphragm compresses the gas cushion; as it cools, the cushion pushes water back — keeping system pressure within the working band and preventing the safety valve from discharging on every heat-up.",
"Steel vessel (round or flat rectangular to fit behind/inside the boiler casing) with a butyl/EPDM diaphragm, Schrader-type pre-charge valve and threaded water connection. The 6 L round vessel is a common wall-hung size; usable acceptance volume depends on pre-charge pressure versus system static and maximum pressure.",
['Nominal volume (6 L round type)','Pre-charge pressure (set to system static head)','Max working pressure and temperature','Diaphragm material','Connection size and position','Overall dimensions and mounting'],
"Size by system water volume, temperature range and pressure band — an undersized vessel causes pressure swings and safety-valve discharge; oversizing is harmless. Pre-charge must be checked with the system depressurised and set slightly below cold fill pressure. A waterlogged vessel (failed diaphragm) shows as rapid pressure rise on heating.",
"Sealed heating systems served by wall-hung boilers, typically 20–40 kW class with the 6 L vessel; larger systems may need an additional external vessel. Exact type confirmed against boiler model and system volume before quotation."),
'ru':("Расширительный бак компенсирует тепловое расширение теплоносителя в закрытой системе настенного котла. При нагреве мембрана сжимает газовую подушку, при остывании подушка возвращает воду — давление системы остаётся в рабочем диапазоне, а предохранительный клапан не срабатывает при каждом нагреве.",
"Стальной бак (круглый или плоский прямоугольный под корпус котла) с мембраной из бутила/EPDM, клапаном предварительной зарядки типа Schrader и резьбовым подключением воды. Круглый бак 6 л — распространённый размер для настенных котлов; полезный объём приёма зависит от давления предварительной зарядки относительно статического и максимального давления системы.",
['Номинальный объём (круглый тип 6 л)','Давление предварительной зарядки (по статическому напору системы)','Макс. рабочее давление и температура','Материал мембраны','Размер и положение подключения','Габариты и крепление'],
"Подбор по объёму воды системы, диапазону температур и давлений: заниженный бак даёт скачки давления и срабатывание предохранительного клапана, завышенный безвреден. Предварительную зарядку проверяют при сброшенном давлении системы и устанавливают чуть ниже давления холодной подпитки. Заполненный водой бак (разрушенная мембрана) проявляется быстрым ростом давления при нагреве.",
"Закрытые системы отопления с настенными котлами, как правило класс 20–40 кВт с баком 6 л; большим системам может понадобиться дополнительный внешний бак. Точный тип подтверждается по модели котла и объёму системы до предложения цены."),
'zh':("膨胀水箱吸收密闭式壁挂炉采暖系统中水的热膨胀。水受热膨胀时隔膜压缩气垫，冷却时气垫将水推回——使系统压力保持在工作区间，避免安全阀每次加热都泄压排水。",
"钢制罐体（圆形或贴合机身的扁平矩形），丁基/EPDM隔膜，气门芯式预充阀与螺纹水接口。6L圆形水箱是壁挂炉常用规格；有效容纳量取决于预充压力与系统静压、最高压力的关系。",
['公称容积（6L圆形）','预充压力（按系统静压设定）','最高工作压力与温度','隔膜材料','接口尺寸与位置','外形尺寸与安装方式'],
"按系统水容量、温度范围与压力区间选型：容积偏小会引起压力大幅波动与安全阀泄压，偏大无害。预充压力须在系统泄压后检查，设定略低于冷态补水压力。水箱进水失效（隔膜破裂）的表现是加热时压力迅速上升。",
"壁挂炉密闭采暖系统，通常20–40kW级配6L水箱；大系统可能需另加外置水箱。具体规格报价前按整机型号与系统水容量确认。")},
'control':{
'en':("The control system is the boiler's electronic brain: the main PCB sequences ignition, supervises flame via ionisation sensing, modulates gas valve and fan, drives pump and three-way valve, and enforces safety limits (overheat, low water pressure, flue/air proving, frost protection). NTC temperature sensors, pressure sensor/switch, flow sensor and ignition/flame electrodes feed it; Q01 adds Wi-Fi control.",
"Main control board with harness-matched connectors, display/user interface board, and sensor set specified per boiler model and firmware version. Inputs (NTC, pressure, flow, room thermostat/OpenTherm-type interfaces where fitted) and outputs (gas valve, fan, pump, diverter, ignition) must match the appliance configuration exactly — boards are not interchangeable between models by size or connector count.",
['Boiler model, firmware and board revision','Inputs: NTC / pressure / flow / thermostat interface','Outputs: gas valve, fan, pump, three-way valve, ignition','Display type and user interface','Wi-Fi / remote-control provision (Q01)','Sensor types, resistance curves and connectors'],
"Order by boiler model, production version and board revision, and confirm the sensor set — a wrong NTC curve or pressure-sensor range causes false lockouts even if the board fits. After board replacement, parameters (gas type, power range, pump/fan settings) must be set per the service manual and combustion verified.",
"Conventional and condensing wall-hung boilers 18–65 kW class, model-specific boards and sensors; Wi-Fi control on Q01. Exact board, firmware and sensor set confirmed against model and serial/production version before quotation."),
'ru':("Система управления — электронный «мозг» котла: основная плата выполняет последовательность розжига, контролирует пламя по ионизации, модулирует газовый клапан и вентилятор, управляет насосом и трёхходовым клапаном и обеспечивает защитные ограничения (перегрев, низкое давление воды, контроль тяги/воздуха, защита от замерзания). Её питают датчики температуры NTC, датчик/реле давления, датчик протока и электроды розжига/пламени; у Q01 добавлено управление по Wi-Fi.",
"Основная плата управления с разъёмами под жгут, плата дисплея/интерфейса и комплект датчиков по модели котла и версии прошивки. Входы (NTC, давление, проток, комнатный термостат/интерфейсы типа OpenTherm при наличии) и выходы (газовый клапан, вентилятор, насос, трёхходовой клапан, розжиг) должны точно соответствовать конфигурации аппарата — платы не взаимозаменяемы между моделями по размеру или числу разъёмов.",
['Модель котла, прошивка и ревизия платы','Входы: NTC / давление / проток / интерфейс термостата','Выходы: газовый клапан, вентилятор, насос, трёхходовой клапан, розжиг','Тип дисплея и пользовательский интерфейс','Wi-Fi / дистанционное управление (Q01)','Типы датчиков, кривые сопротивления и разъёмы'],
"Заказ по модели котла, версии производства и ревизии платы с подтверждением комплекта датчиков: неверная кривая NTC или диапазон датчика давления вызывают ложные блокировки, даже если плата физически подходит. После замены платы параметры (тип газа, диапазон мощности, настройки насоса/вентилятора) устанавливаются по сервисному руководству, а горение проверяется.",
"Обычные и конденсационные настенные котлы класса 18–65 кВт, платы и датчики по модели; управление по Wi-Fi у Q01. Точная плата, прошивка и комплект датчиков подтверждаются по модели и версии производства до предложения цены."),
'zh':("控制系统是壁挂炉的电子大脑：主控制板执行点火时序、离子感应火焰监督、比例调节燃气阀与风机、驱动水泵与三通阀，并执行安全限值（过热、低水压、烟道/风压证明、防冻保护）。NTC温度传感器、压力传感器/开关、流量传感器与点火/感应电极向其反馈；Q01另带Wi-Fi控制。",
"主控制板接插件与整机线束匹配，配显示/操作界面板，传感器套件按整机型号与固件版本指定。输入（NTC、压力、流量、室温器/OpenTherm类接口如有）与输出（燃气阀、风机、水泵、三通阀、点火）必须与整机配置完全一致——控制板不能按尺寸或接插件数量跨型号互换。",
['整机型号、固件与板卡版本','输入：NTC/压力/流量/室温器接口','输出：燃气阀、风机、水泵、三通阀、点火','显示形式与操作界面','Wi-Fi/远程控制配置（Q01）','传感器类型、阻值曲线与接插件'],
"按整机型号、生产版本与板卡版本订货并确认传感器套件：NTC曲线或压力传感器量程不对，即使板卡能装上也会误报锁定。换板后须按售后手册设定参数（燃气类别、功率范围、水泵/风机设定）并复测燃烧。",
"18–65kW级常规与冷凝壁挂炉，型号专用控制板与传感器；Q01带Wi-Fi控制。具体板卡、固件与传感器套件报价前按型号与生产版本确认。")},
}
H={'en':('How it works','Structure & materials','Key specification fields','Selection notes','Application scope','Values confirmed per model before quotation — unverified compatibility is never recommended.'),
'ru':('Принцип работы','Конструкция и материалы','Ключевые параметры','Подбор','Область применения','Значения подтверждаются по модели до предложения цены — непроверенная совместимость не рекомендуется.'),
'zh':('工作原理','结构与材料','关键参数字段','选型要点','适用范围','数值报价前按型号确认——未验证的适配关系不推荐。')}

for slug,langs in C.items():
    for lang,prefix in [('en',''),('ru','ru/'),('zh','zh/')]:
        f=f'{prefix}components/{slug}.html'
        if not os.path.exists(f): print('missing',f); continue
        s=open(f,encoding='utf-8').read()
        principle,structure,fields,selection,scope=langs[lang]
        h=H[lang]
        rows=''.join(f'<tr><th>{x}</th><td>—</td></tr>' for x in fields)
        block=(f'<div class="comp-sec"><h3>{h[0]}</h3><p>{principle}</p>'
               f'<h3>{h[1]}</h3><p>{structure}</p>'
               f'<h3>{h[2]}</h3><table class="spec">{rows}</table><p class="note">{h[5]}</p>'
               f'<h3>{h[3]}</h3><p>{selection}</p>'
               f'<h3>{h[4]}</h3><p>{scope}</p></div>')
        # replace old Engineering details + repeated note block
        s2=re.sub(r'<h3>Engineering details</h3>.*?(?=<h3 style="margin-top:28px">)',block,s,count=1,flags=re.S)
        if s2==s:
            s2=re.sub(r'<h3>[^<]*</h3><p class="note">.*?</p>(?=<h3 style="margin-top:28px">)',block,s,count=1,flags=re.S)
        if s2!=s:
            open(f,'w',encoding='utf-8').write(s2); changed.add(f)
        else:
            print('no replace',f)
open('/tmp/v13-changed.txt','wb').write(('\0'.join(sorted(changed))+'\0').encode())
print(len(changed)); print('\n'.join(sorted(changed)))
