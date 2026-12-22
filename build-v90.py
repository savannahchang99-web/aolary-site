#!/usr/bin/env python3
# v90 catalog-corresponding product sections (Fosiera 2026 catalog P17-P22 -> Aolary, brand blue)
import re

css = open('assets/css/clean.css', encoding='utf-8').read()
if 'v90 catalog' not in css:
    css += """
/* v90 catalog product section */
.cat-sec{max-width:1180px;margin:0 auto;padding:56px 24px 8px}
.cat-grid{display:grid;grid-template-columns:1.05fr .95fr;gap:56px;align-items:center}
.cat-grid figure{margin:0;text-align:center}
.cat-grid figure img{max-height:560px;width:auto;max-width:100%;margin:0 auto;object-fit:contain}
.cat-intro .eyebrow{color:#004986;letter-spacing:.14em;font-weight:700;font-size:13px}
.cat-intro h2{font-size:56px;margin:6px 0 2px}
.cat-sub{color:#004986;font-weight:700;margin:0 0 26px}
.cat-item{display:grid;grid-template-columns:44px 1fr;gap:6px;padding:14px 0;border-top:1px solid #EEF2F6}
.cat-item b.num{color:#004986;font-size:15px;padding-top:3px}
.cat-item h3{margin:0 0 4px;font-size:19px}
.cat-item p{margin:0;color:#64748B;line-height:1.65}
.cat-power{display:grid;grid-template-columns:280px 1fr;gap:32px;align-items:center;background:#EEF4F9;border-radius:14px;padding:26px 32px;margin:40px 0 8px}
.cat-power b{font-size:44px;color:#004986;display:block;line-height:1.05}
.cat-power span{color:#64748B;font-size:14px}
.cat-power p{margin:0;color:#334155;line-height:1.7}
.cat-spec{margin-top:18px}
.cat-spec tr.cat-head td{background:#004986;color:#fff;font-weight:700}
.cat-note{color:#64748B;font-size:13px;max-width:1120px;margin:10px auto 0}
.cat-h{font-size:26px;margin:36px 0 0}
@media(max-width:800px){.cat-grid{grid-template-columns:1fr;gap:28px}.cat-power{grid-template-columns:1fr;gap:10px}.cat-intro h2{font-size:42px}}
"""
    open('assets/css/clean.css', 'w', encoding='utf-8').write(css)
    print('css v90')

# lang: zh/en/ru ; each product: page, model, img, tagline, items[(t,p)x3], power(b,span,text), specs[(lab,val)], note
P = {
'q01': dict(page='products/c9-pro.html', model='Q01', img='catalog-hd/q01.svg',
 zh=dict(tag='真暖 Q01 · 全预混冷凝 · 采暖 / 生活热水',
  items=[('全预混冷凝','预混燃烧与冷凝回收协同，把更多可用热量留给居家生活。'),
         ('热水舒适，分路传热','循环水与生活水隔板传热，让采暖、沐浴与厨房共享温暖。'),
         ('温度与运行，轻松掌握','温度、燃烧与保护协同工作，一体面板让日常操作更直观。')],
  power=('40 kW','高功率配置可选','40kW 高功率选择，承接更高采暖负荷。全预混冷凝与生活热水两用，拓展品质住宅的选配空间。'),
  specs=[('供货功率','20 / 24 / 28 / 32 / 36 / 40 kW'),('换热方案','全预混冷凝 + 板式生活热水'),
         ('24/28/32kW 热水率','10 / 11.8 / 13.4 kg/min，ΔT30K'),('24/28/32kW 膨胀箱','5 / 5 / 7 L'),
         ('采暖温度','散热器 30–80℃；地暖 30–60℃'),('最高采暖水压','0.3 MPa')],
  note='40kW 为额定热输入档位；20/36/40kW 专属热水率、尺寸和重量按对应供货技术表确认。'),
 en=dict(tag='Q01 · Full-Premix Condensing · Heating / Hot Water',
  items=[('Full-premix condensing','Premix combustion and condensing recovery work together, keeping more usable heat for home life.'),
         ('Comfortable hot water, separated circuits','Heating water and domestic water exchange heat across a plate — heating, bathing and kitchen share the warmth.'),
         ('Temperature and operation, in hand','Temperature, combustion and protection work together; the integrated panel makes daily operation intuitive.')],
  power=('40 kW','High-power option','A 40 kW high-power choice for higher heating loads. Full-premix condensing plus domestic hot water widens the options for quality homes.'),
  specs=[('Available power','20 / 24 / 28 / 32 / 36 / 40 kW'),('Heat exchange','Full-premix condensing + plate DHW'),
         ('DHW rate 24/28/32kW','10 / 11.8 / 13.4 kg/min, ΔT30K'),('Expansion vessel 24/28/32kW','5 / 5 / 7 L'),
         ('Heating temperature','Radiators 30–80°C; underfloor 30–60°C'),('Max heating pressure','0.3 MPa')],
  note='40 kW is a rated heat-input grade; DHW rate, dimensions and weight for 20/36/40 kW are confirmed by the corresponding datasheet.'),
 ru=dict(tag='Q01 · Полное смешение, конденсация · Отопление / ГВС',
  items=[('Полное смешение и конденсация','Горение смеси и возврат конденсационного тепла работают вместе — больше полезного тепла дому.'),
         ('Комфортная горячая вода, раздельные контуры','Вода отопления и бытовая вода обмениваются теплом через пластину: отопление, душ и кухня делят тепло.'),
         ('Температура и работа под контролем','Температура, горение и защита работают согласованно; единая панель делает управление наглядным.')],
  power=('40 кВт','Вариант высокой мощности','Вариант 40 кВт для более высокой тепловой нагрузки. Полное смешение, конденсация и горячая вода расширяют выбор для качественного жилья.'),
  specs=[('Доступная мощность','20 / 24 / 28 / 32 / 36 / 40 кВт'),('Теплообмен','Полное смешение + пластинчатый ГВС'),
         ('ГВС 24/28/32 кВт','10 / 11,8 / 13,4 кг/мин, ΔT30K'),('Расширительный бак 24/28/32 кВт','5 / 5 / 7 л'),
         ('Температура отопления','Радиаторы 30–80°C; тёплый пол 30–60°C'),('Макс. давление отопления','0,3 МПа')],
  note='40 кВт — ступень номинальной тепловой мощности; ГВС, размеры и вес для 20/36/40 кВт подтверждаются соответствующим паспортом.')),
'f3': dict(page='products/c7.html', model='F3', img='catalog-hd/f3.svg',
 zh=dict(tag='F3 · 二次冷凝板换系列 · 采暖 / 生活热水',
  items=[('二次冷凝换热','主换热之后继续回收烟气热量，为采暖增添一道热回收环节。'),
         ('采暖热水，一机兼顾','板式换热连接采暖与生活热水，分路传热，温暖各有所需。'),
         ('多档功率，灵活配套','20–40kW 延展选择，让不同住宅与工程需求找到对应配置。')],
  power=('40 kW','高功率配置可选','40kW 搭配 10L 膨胀水箱，为较高热负荷项目提供更宽的选择；二次冷凝继续回收烟气余热。'),
  specs=[('供货功率','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('换热方案','大气式燃烧 + 二次冷凝 + 板换'),
         ('24/28kW 冷凝热输出','24.8 / 28.5 kW（50/30℃）'),('24/28kW 热水能力','10 / 11.7 kg/min，ΔT25K'),
         ('40kW 膨胀水箱','10 L'),('40kW 机身尺寸','740×560×300 mm')],
  note='热输出对应 50/30℃ 工况，热水率对应 ΔT25K；详细配置以对应型号技术表为准。'),
 en=dict(tag='F3 · Secondary Condensing Plate Series · Heating / Hot Water',
  items=[('Secondary condensing exchange','After the main exchange, flue-gas heat keeps being recovered — one more heat-recovery stage for heating.'),
         ('Heating and hot water in one','Plate exchange links heating and domestic hot water in separated circuits, each served as needed.'),
         ('Many power grades, flexible matching','20–40 kW of extended choice, so different homes and projects find their configuration.')],
  power=('40 kW','High-power option','40 kW with a 10 L expansion vessel gives higher-load projects a wider choice; secondary condensing keeps recovering flue-gas heat.'),
  specs=[('Available power','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('Heat exchange','Atmospheric combustion + secondary condensing + plate'),
         ('Condensing output 24/28kW','24.8 / 28.5 kW (50/30°C)'),('DHW capacity 24/28kW','10 / 11.7 kg/min, ΔT25K'),
         ('Expansion vessel 40kW','10 L'),('Dimensions 40kW','740×560×300 mm')],
  note='Heat output at 50/30°C conditions, DHW rate at ΔT25K; detailed configuration per model datasheet.'),
 ru=dict(tag='F3 · Вторичная конденсация, пластинчатый · Отопление / ГВС',
  items=[('Вторичный конденсационный теплообмен','После основного теплообмена тепло дымовых газов продолжает возвращаться — ещё одна ступень рекуперации.'),
         ('Отопление и горячая вода в одном','Пластинчатый теплообмен связывает отопление и ГВС раздельными контурами.'),
         ('Много ступеней мощности','Выбор 20–40 кВт — разные дома и проекты находят свою конфигурацию.')],
  power=('40 кВт','Вариант высокой мощности','40 кВт с расширительным баком 10 л даёт проектам с высокой нагрузкой более широкий выбор; вторичная конденсация продолжает возвращать тепло.'),
  specs=[('Доступная мощность','20 / 24 / 26 / 28 / 32 / 36 / 40 кВт'),('Теплообмен','Атмосферное горение + вторичная конденсация + пластина'),
         ('Конденсационная мощность 24/28 кВт','24,8 / 28,5 кВт (50/30°C)'),('ГВС 24/28 кВт','10 / 11,7 кг/мин, ΔT25K'),
         ('Расширительный бак 40 кВт','10 л'),('Размеры 40 кВт','740×560×300 мм')],
  note='Тепловая мощность при 50/30°C, ГВС при ΔT25K; подробная конфигурация — по паспорту модели.')),
'as01': dict(page='products/a-series.html', model='AS01', img='catalog-hd/as01.svg',
 zh=dict(tag='AS01 · 经典两用系列 · 采暖 / 生活热水',
  items=[('多种换热，按需选择','板换与套管版本可选，为渠道供货和项目配置提供灵活空间。'),
         ('功率齐备，配套从容','20–40kW 功率覆盖，从家庭采暖到项目采购，都有多档选择。'),
         ('分档机身，匹配空间','机身随功率分档配置，让设备选择与安装空间同步规划。')],
  power=('40 kW','高功率配置可选','40kW 版本可提供 35.2kW 最大供暖热输出，搭配 10L 膨胀水箱，承接更高供热需求。'),
  specs=[('供货功率','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('40kW 最大供暖热输出','35.2 kW'),
         ('40kW 最小热输入','12 kW'),('40kW 膨胀水箱','10 L'),
         ('20/24/28kW 机身尺寸','740×400×300 mm'),('40kW 机身尺寸','780×540×345 mm')],
  note='功率为额定热输入；板换、套管及控制版本按完整型号确认。'),
 en=dict(tag='AS01 · Classic Combi Series · Heating / Hot Water',
  items=[('Exchange options to choose','Plate or coaxial versions give channel supply and project configuration flexible room.'),
         ('Full power range, easy matching','20–40 kW coverage — from home heating to project purchasing, grades for every need.'),
         ('Graded body sizes','Body size steps with power, so equipment choice and installation space are planned together.')],
  power=('40 kW','High-power option','The 40 kW version delivers 35.2 kW maximum heating output with a 10 L expansion vessel for higher heating demand.'),
  specs=[('Available power','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('Max heating output 40kW','35.2 kW'),
         ('Min heat input 40kW','12 kW'),('Expansion vessel 40kW','10 L'),
         ('Dimensions 20/24/28kW','740×400×300 mm'),('Dimensions 40kW','780×540×345 mm')],
  note='Power is rated heat input; plate, coaxial and control versions are confirmed by full model.'),
 ru=dict(tag='AS01 · Классическая двухконтурная серия · Отопление / ГВС',
  items=[('Варианты теплообмена на выбор','Пластинчатая или коаксиальная версия — гибкость для каналов и проектов.'),
         ('Полный ряд мощности','Покрытие 20–40 кВт — от домашнего отопления до проектных закупок.'),
         ('Корпуса по ступеням','Размер корпуса меняется со ступенью мощности — оборудование и место установки планируются вместе.')],
  power=('40 кВт','Вариант высокой мощности','Версия 40 кВт даёт максимальную мощность отопления 35,2 кВт с расширительным баком 10 л.'),
  specs=[('Доступная мощность','20 / 24 / 26 / 28 / 32 / 36 / 40 кВт'),('Макс. мощность отопления 40 кВт','35,2 кВт'),
         ('Мин. тепловая мощность 40 кВт','12 кВт'),('Расширительный бак 40 кВт','10 л'),
         ('Размеры 20/24/28 кВт','740×400×300 мм'),('Размеры 40 кВт','780×540×345 мм')],
  note='Мощность — номинальная тепловая; пластинчатая, коаксиальная и управляющая версии подтверждаются по полной модели.')),
'as19': dict(page='products/as19.html', model='AS19', img='catalog-hd/as19.svg',
 zh=dict(tag='AS19 · 横屏两用系列 · 采暖 / 生活热水',
  items=[('横屏显示，清晰直观','黑色横屏集中呈现温度与状态，日常查看更清楚。'),
         ('采暖热水两用','一台设备承接供暖与日常热水，让温暖贯穿居家生活。'),
         ('简洁外观，灵活配套','简洁白色机身配合多档功率，兼顾居家搭配与渠道选品。')],
  power=('40 kW','高功率配置可选','40kW 版本可提供 35.2kW 最大供暖热输出，搭配 10L 膨胀水箱，兼顾大负荷选择与直观操作。'),
  specs=[('供货功率','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('40kW 最大供暖热输出','35.2 kW'),
         ('40kW 最小热输入','12 kW'),('40kW 膨胀水箱','10 L'),
         ('20/24/28kW 机身尺寸','740×410×300 mm'),('40kW 机身尺寸','780×540×345 mm')],
  note='功率为额定热输入；板换、套管及控制版本按完整型号确认。'),
 en=dict(tag='AS19 · Wide-Screen Combi Series · Heating / Hot Water',
  items=[('Wide-screen display, clear at a glance','The black wide screen presents temperature and status together for clear daily viewing.'),
         ('Heating and hot water in one','One unit carries heating and daily hot water through home life.'),
         ('Clean look, flexible matching','A clean white body with many power grades suits both home styling and channel selection.')],
  power=('40 kW','High-power option','The 40 kW version delivers 35.2 kW maximum heating output with a 10 L expansion vessel — high load with intuitive operation.'),
  specs=[('Available power','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('Max heating output 40kW','35.2 kW'),
         ('Min heat input 40kW','12 kW'),('Expansion vessel 40kW','10 L'),
         ('Dimensions 20/24/28kW','740×410×300 mm'),('Dimensions 40kW','780×540×345 mm')],
  note='Power is rated heat input; plate, coaxial and control versions are confirmed by full model.'),
 ru=dict(tag='AS19 · Двухконтурная серия с широким экраном · Отопление / ГВС',
  items=[('Широкий экран, всё наглядно','Чёрный широкий экран показывает температуру и состояние вместе.'),
         ('Отопление и горячая вода в одном','Один котёл несёт отопление и повседневную горячую воду.'),
         ('Чистый вид, гибкий подбор','Чистый белый корпус и много ступеней мощности — для дома и для каналов.')],
  power=('40 кВт','Вариант высокой мощности','Версия 40 кВт даёт 35,2 кВт максимальной мощности отопления с баком 10 л — высокая нагрузка и наглядное управление.'),
  specs=[('Доступная мощность','20 / 24 / 26 / 28 / 32 / 36 / 40 кВт'),('Макс. мощность отопления 40 кВт','35,2 кВт'),
         ('Мин. тепловая мощность 40 кВт','12 кВт'),('Расширительный бак 40 кВт','10 л'),
         ('Размеры 20/24/28 кВт','740×410×300 мм'),('Размеры 40 кВт','780×540×345 мм')],
  note='Мощность — номинальная тепловая; версии подтверждаются по полной модели.')),
'as16': dict(page='products/as16.html', model='AS16', img='catalog-hd/as16.svg',
 zh=dict(tag='AS16 · 舒适两用系列 · 采暖 / 生活热水',
  items=[('清晰界面，操作从容','温度与功能集中呈现，减少查看与调节的繁琐。'),
         ('多样配置，适配需求','板换、套管与控制配置按需选择，衔接不同用户与采购需求。'),
         ('居家温暖，工程之选','住宅供暖、标准供货与项目配套，共享成熟两用平台的选择。')],
  power=('40 kW','高功率配置可选','40kW 版本可提供 35.2kW 最大供暖热输出，搭配 10L 膨胀水箱，为住宅及项目扩展选配空间。'),
  specs=[('供货功率','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('40kW 最大供暖热输出','35.2 kW'),
         ('40kW 最小热输入','12 kW'),('40kW 膨胀水箱','10 L'),
         ('20/24/28kW 机身尺寸','740×410×300 mm'),('40kW 机身尺寸','780×540×345 mm')],
  note='功率为额定热输入；板换、套管及控制版本按完整型号确认。'),
 en=dict(tag='AS16 · Comfort Combi Series · Heating / Hot Water',
  items=[('Clear interface, calm operation','Temperature and functions presented together, less fuss in viewing and adjusting.'),
         ('Varied configurations','Plate, coaxial and control configurations chosen to need, for different users and purchasing.'),
         ('Home warmth, project choice','Home heating, standard supply and project matching share one mature combi platform.')],
  power=('40 kW','High-power option','The 40 kW version delivers 35.2 kW maximum heating output with a 10 L expansion vessel, widening choice for homes and projects.'),
  specs=[('Available power','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('Max heating output 40kW','35.2 kW'),
         ('Min heat input 40kW','12 kW'),('Expansion vessel 40kW','10 L'),
         ('Dimensions 20/24/28kW','740×410×300 mm'),('Dimensions 40kW','780×540×345 mm')],
  note='Power is rated heat input; plate, coaxial and control versions are confirmed by full model.'),
 ru=dict(tag='AS16 · Комфортная двухконтурная серия · Отопление / ГВС',
  items=[('Понятный интерфейс','Температура и функции показаны вместе — меньше суеты при просмотре и настройке.'),
         ('Разнообразие конфигураций','Пластинчатая, коаксиальная и управляющая конфигурации по потребности.'),
         ('Тепло дома, выбор проектов','Домашнее отопление, стандартные поставки и проекты на одной зрелой платформе.')],
  power=('40 кВт','Вариант высокой мощности','Версия 40 кВт даёт 35,2 кВт максимальной мощности отопления с баком 10 л.'),
  specs=[('Доступная мощность','20 / 24 / 26 / 28 / 32 / 36 / 40 кВт'),('Макс. мощность отопления 40 кВт','35,2 кВт'),
         ('Мин. тепловая мощность 40 кВт','12 кВт'),('Расширительный бак 40 кВт','10 л'),
         ('Размеры 20/24/28 кВт','740×410×300 мм'),('Размеры 40 кВт','780×540×345 мм')],
  note='Мощность — номинальная тепловая; версии подтверждаются по полной модели.')),
'as01a': dict(page='products/m6.html', model='AS01-A', img='catalog-hd/as01-a.svg',
 zh=dict(tag='AS01-A · 大功率系列 · 50 / 60 / 65 kW · 双水泵 · 大出水口 · 12L 膨胀水箱',
  items=[('双水泵配置','双水泵服务大功率循环需求，让更高热负荷系统有力运转。'),
         ('大出水口设计','围绕较大供热需求组织水路，衔接机组与系统的流量配套。'),
         ('12L 膨胀水箱','50/60/65kW 均配 12L 膨胀水箱，为更高供热需求提供压力缓冲。')],
  power=('65 kW','额定热输入','最大供暖热输出 56kW；产热水率 23kg/min（ΔT30K）。'),
  specs=[('额定热输入','50 / 60 / 65 kW'),('最小热输入','15 / 17.8 / 19.1 kW'),
         ('最大供暖热输出','44.5 / 53 / 56 kW'),('最小供暖热输出','12.2 / 14.7 / 16.2 kW'),
         ('膨胀水箱容积','12 / 12 / 12 L'),('产热水率 ΔT30K','19.5 / 22 / 23 kg/min')],
  note='机身尺寸：50kW 为 800×650×365 mm；60/65kW 为 800×750×365 mm。65kW 为额定热输入，对应 56kW 供暖热输出。'),
 en=dict(tag='AS01-A · High Power Series · 50 / 60 / 65 kW · Dual Pump · Large Outlet · 12 L Vessel',
  items=[('Dual circulation pumps','Dual pumps serve high-power circulation, keeping higher-load systems running strongly.'),
         ('Large water outlet','Waterways organised around larger heating demand, matching unit and system flow.'),
         ('12 L expansion vessel','All 50/60/65 kW grades carry a 12 L vessel for pressure buffering at higher demand.')],
  power=('65 kW','Rated heat input','Maximum heating output 56 kW; DHW rate 23 kg/min (ΔT30K).'),
  specs=[('Rated heat input','50 / 60 / 65 kW'),('Min heat input','15 / 17.8 / 19.1 kW'),
         ('Max heating output','44.5 / 53 / 56 kW'),('Min heating output','12.2 / 14.7 / 16.2 kW'),
         ('Expansion vessel','12 / 12 / 12 L'),('DHW rate ΔT30K','19.5 / 22 / 23 kg/min')],
  note='Dimensions: 50 kW 800×650×365 mm; 60/65 kW 800×750×365 mm. 65 kW is rated heat input, 56 kW heating output.'),
 ru=dict(tag='AS01-A · Серия высокой мощности · 50 / 60 / 65 кВт · Два насоса · Большой выход · Бак 12 л',
  items=[('Два циркуляционных насоса','Два насоса обслуживают циркуляцию высокой мощности.'),
         ('Большой выход воды','Водяные тракты организованы под больший спрос на тепло.'),
         ('Расширительный бак 12 л','Все ступени 50/60/65 кВт — с баком 12 л для буфера давления.')],
  power=('65 кВт','Номинальная тепловая мощность','Максимальная мощность отопления 56 кВт; ГВС 23 кг/мин (ΔT30K).'),
  specs=[('Номинальная мощность','50 / 60 / 65 кВт'),('Мин. тепловая мощность','15 / 17,8 / 19,1 кВт'),
         ('Макс. мощность отопления','44,5 / 53 / 56 кВт'),('Мин. мощность отопления','12,2 / 14,7 / 16,2 кВт'),
         ('Расширительный бак','12 / 12 / 12 л'),('ГВС ΔT30K','19,5 / 22 / 23 кг/мин')],
  note='Размеры: 50 кВт 800×650×365 мм; 60/65 кВт 800×750×365 мм. 65 кВт — номинальная мощность, 56 кВт — отопление.')),
}

HEAD = {'zh': ('实力参数，一目了然', '技术项目', '配置 / 参数', '咨询报价'),
        'en': ('Key specifications at a glance', 'Item', 'Configuration / Parameter', 'Ask for a quote'),
        'ru': ('Ключевые параметры одним взглядом', 'Позиция', 'Конфигурация / Параметр', 'Запросить цену')}
LANGS = [('zh', 'zh/'), ('en', ''), ('ru', 'ru/')]

def section(prod, lang, pre):
    d = prod[lang]; h, c1, c2, cta = HEAD[lang]
    items = ''.join(f'<div class="cat-item"><b class="num">0{i+1}</b><div><h3>{t}</h3><p>{p}</p></div></div>'
                    for i, (t, p) in enumerate(d['items']))
    trs = []
    sp = d['specs']
    for i in range(0, len(sp), 2):
        a = sp[i]; b = sp[i+1] if i+1 < len(sp) else ('', '')
        trs.append(f'<tr><td class="lab">{a[0]}</td><td class="val">{a[1]}</td><td class="lab">{b[0]}</td><td class="val">{b[1]}</td></tr>')
    return (f'<section class="cat-sec"><div class="cat-grid"><div class="cat-intro">'
            f'<div class="eyebrow">PRODUCT SERIES</div><h2>{prod["model"]}</h2><p class="cat-sub">{d["tag"]}</p>{items}'
            f'<a class="btn" href="https://wa.me/8618923280374">{cta} · WhatsApp +86 189 2328 0374</a>'
            f'<a class="btn ghost" style="border-color:#004986;color:#004986" href="mailto:savannah.chang@aolarytech.com">savannah.chang@aolarytech.com</a></div>'
            f'<figure><img src="{pre}assets/img/{prod["img"]}" alt="Aolary {prod["model"]}"></figure></div>'
            f'<div class="cat-power"><div><b>{d["power"][0]}</b><span>{d["power"][1]}</span></div><p>{d["power"][2]}</p></div>'
            f'<h3 class="cat-h">{h}</h3><table class="d-spec-wide cat-spec"><tr class="cat-head"><td colspan="2">{c1}</td><td colspan="2">{c2}</td></tr>'
            + ''.join(trs) + f'</table><p class="cat-note">{d["note"]}</p></section>')

paths = []
for key, prod in P.items():
    for lang, lp in LANGS:
        p = lp + prod['page']
        pre = '../' if lp == '' else '../../'
        sec = section(prod, lang, pre)
        try:
            s = open(p, encoding='utf-8').read()
        except FileNotFoundError:
            # AS16 new page from AS19 shell
            shell = open(lp + 'products/as19.html', encoding='utf-8').read()
            s = shell.replace('AS19', 'AS16').replace('as19.svg', 'as16.svg')
            print(p, 'created from as19 shell')
        orig = s
        if 'cat-sec' in s:
            s = re.sub(r'<section class="cat-sec">.*?</section>', sec, s, count=1, flags=re.S)
        elif key == 'q01':
            # replace hero grid (intro right) with catalog section (intro left, unit right)
            s = re.sub(r'<div class="d-hero-grid">.*?</div></div>', sec, s, count=1, flags=re.S)
            # drop later duplicate spec section (catalog wide table now in cat-sec)
            s = re.sub(r'<section class="d-sec"><h2>[^<]*</h2><table class="d-spec-wide">.*?</table></section>', '', s, count=1, flags=re.S)
        else:
            # insert after detail-hero, drop old vertical spec h2+table
            s = re.sub(r'(<section class="features">)', sec + r'\1', s, count=1)
            s = re.sub(r'<h2 style="text-align:center">[^<]*</h2><table>.*?</table>', '', s, count=1, flags=re.S)
        s = re.sub(r'clean\.css\?v=\d+', 'clean.css?v=90', s)
        if s != orig or 'cat-sec' not in orig:
            open(p, 'w', encoding='utf-8').write(s); paths.append(p); print(p, 'catalog section')

# link AS16 from conventional listing (3 langs)
for lang, lp in LANGS:
    p = lp + 'products/conventional.html'
    s = open(p, encoding='utf-8').read(); orig = s
    if 'as16.html' not in s:
        pre = '../' if lp == '' else '../../'
        card = f'<a class="card" href="as16.html"><img src="{pre}assets/img/catalog-hd/as16.svg" alt="AS16"><div><h3>AS16</h3></div></a>'
        s = s.replace('</div></div></section>', card + '</div></div></section>', 1)
    s = re.sub(r'clean\.css\?v=\d+', 'clean.css?v=90', s)
    if s != orig:
        open(p, 'w', encoding='utf-8').write(s); paths.append(p); print(p, 'AS16 card')

cl = open('CHECKLIST-2026-12-22-night.md', encoding='utf-8').read()
note = '- [x] v90：按富仕雅2026图册P17–P22对应内容上站（Q01/F3/AS01/AS19/AS16/AS01-A），左01/02/03简介右整机、功率条、宽参数表，Fosiera改Aolary、绿色改品牌蓝#004986；AS16补建页并挂常规类\n'
if 'v90' not in cl:
    open('CHECKLIST-2026-12-22-night.md', 'w', encoding='utf-8').write(cl + note)

paths = list(dict.fromkeys(paths))
open('/tmp/v90-paths.txt', 'wb').write(b'\0'.join(x.encode() for x in paths +
    ['assets/css/clean.css', 'build-v90.py', 'CHECKLIST-2026-12-22-night.md']) + b'\0')
print(len(paths), 'files')
