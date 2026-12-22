#!/usr/bin/env python3
# V9 per SPEC-V2: three scenes, Q01 flagship depth, engineering tools,
# technology atlas, market pages, components centre. EN/RU/ZH. Idempotent.
import os, re
ROOT = os.path.dirname(os.path.abspath(__file__))
WA = "https://wa.me/8618923280374"; MAIL = "savannah.chang@aolarytech.com"

L = {
'en': dict(dir='', lang='en', nav_tools='Tools', nav_markets='Markets', nav_comp='Components',
  tools_t='Engineering tools', tools_s='Preliminary calculations for distributors and project engineers. Every tool states its basis and limits — none replaces project design.',
  atlas_t='Technology atlas', atlas_s='Combustion, heat transfer, hydraulics, control and safety — one connected engineering system. Follow the links between topics, products and components.',
  comp_t='Components centre', comp_s='Core heating components by system — combustion, heat transfer, hydraulics and control. Compatibility is confirmed per model before supply; unverified matches are never recommended.',
  markets_t='Markets', q01_t='Q01 flagship engineering',
  calc=[('Modulation ratio','Maximum output (kW)','Ratio 1 :','Minimum output','Theoretical minimum = maximum ÷ ratio. Actual minimum depends on stable combustion at low load — confirm per model test data.'),
        ('Domestic hot water flow','Effective output (kW)','Cold water in (°C) / Hot water out (°C)','Continuous flow','L/min = P × 60 ÷ (4.186 × ΔT). Ignores control limits, heat-exchanger losses and water pressure. Winter inlet temperature strongly affects real DHW capacity.'),
        ('Heating water flow','Heat power (kW)','Supply–return ΔT (K)','Circulation flow','Flow (m³/h) = P ÷ (1.163 × ΔT) for water. Pump selection must also overcome system resistance — flow alone is not enough.'),
        ('Gas consumption estimate','Effective output (kW)','Efficiency LHV (%) / Gas LHV (kWh/m³)','Gas use','m³/h = P ÷ (efficiency × LHV), both on lower-heating-value basis. Steady-state estimate only — not a household gas bill.')],
  compare='Compare series', comp_cols=['Series','Type','Power','Efficiency','NOx','Pump','Control'],
  compare_rows=[['A Series','Conventional','20–40 kW','95%','—','—','—'],
                ['C7 (F3)','Secondary condensing','20–40 kW','104% (LHV)','—','GRUNDFOS','±0.5°C'],
                ['C9 Pro (Q01)','Fully premixed condensing','24–32 kW','108% (LHV)','≤30','GRUNDFOS','±0.5°C'],
                ['M6','Project','50–65 kW','95%','—','Twin pump','—']],
  compare_note='Efficiency above 100% is stated on lower-heating-value (LHV) basis. “—” means not published here — ask us for the model datasheet rather than assuming a value.',
  q01=[('1 · Precision Combustion','Gas and air are premixed before the burner, so flame shape and air–gas ratio stay controlled across the load range — the basis for stable low-load running and NOx ≤30 on Q01.'),
       ('2 · Recover More Heat','Condensing heat recovery returns flue-gas latent heat to the heating circuit. The lower the return-water temperature, the more condensation — underfloor and low-temperature radiator systems gain most. Efficiency up to 108% is stated on LHV basis.'),
       ('3 · Intelligent Control','Temperature sensing, load response and Wi-Fi control hold water temperature to ±0.5°C on Q01, with a GRUNDFOS circulation pump matching flow to the system.'),
       ('4 · Consistent Comfort','Stable combustion plus condensing recovery become steady room temperature and continuous domestic hot water — comfort the end user feels every day, and fewer callbacks for the installer.')],
  demo_t='Intelligent modulation — interactive demo', demo_load='Building heat-load demand', demo_out='Simulated output',
  demo_note='Demonstration assumes a 24 kW unit with 1:10 modulation (theoretical minimum 2.4 kW). Actual output, control response and flame behaviour follow model test data.',
  atlas=[('Combustion','Premixed and atmospheric combustion, wide-range modulation, low-NOx flame organisation, ignition reliability, gas adaptability and combustion safety.','products/c9-pro.html','components/burner.html'),
         ('Heat transfer','Copper fin, stainless condensing and plate heat exchangers; material, area, flow path, fouling and corrosion decide lifetime.','products/c7.html','components/heat-exchanger.html'),
         ('Hydraulics','Pump curve meets system resistance at the working point. Head at real flow — not headline head — decides circulation.','tools.html','components/pump.html'),
         ('Control','Temperature sensing, proportional gas control, fan and pump modulation, fault diagnostics and Wi-Fi on Q01.','products/c9-pro.html','components/control.html'),
         ('Safety','Flame supervision, overheat, low-water, flue and abnormal-combustion protection. Safety devices are serviced by qualified professionals only.','support.html','components/gas-valve.html')],
  formulas=[('Q = U · A · ΔTlm','Heat transferred grows with overall coefficient U, effective area A and log-mean temperature difference — why exchanger area and return temperature matter.'),
            ('Q = ṁ · cp · ΔT','Power equals mass flow × specific heat × temperature rise — the basis of the flow and hot-water calculators.'),
            ('η = Quseful ÷ Qinput','Efficiency is useful heat over energy input; above 100% only on LHV basis for condensing boilers, with test conditions stated.')],
  pump_note='Principle diagram: pump curve (falling) and system resistance curve (rising) cross at the working point. Not a specific pump model.',
  comps=[('burner','Burners & fire rows','Combustion system','Fire-hole structure, material, flame distribution, applicable gas category and heat-load range — confirmed per model.'),
         ('gas-valve','Gas proportional valves','Combustion system','Flow regulation, inlet/outlet pressure, sealing and control signal. Q01 uses an Eko proportional valve.'),
         ('fan','Combustion fans','Combustion system','Air volume, static pressure, speed range and control signal; variable-speed fan on condensing models.'),
         ('heat-exchanger','Heat exchangers','Heat-transfer system','Primary, plate and condensing exchangers: material, area, pressure rating and flow resistance per model.'),
         ('pump','Circulation pumps','Hydraulic system','GRUNDFOS pump on condensing models. Head–flow curve, power, control mode and connections confirmed per model.'),
         ('control','Control systems','Control system','Control boards, sensors and Wi-Fi control on Q01; inputs, outputs and diagnostics per configuration.')],
  comp_detail='Engineering details', comp_doc='Documentation & matching',
  comp_doc_s='Tell us the boiler model and the part you need. We confirm compatibility against model data before quotation — unverified compatibility is never recommended. Datasheets are sent with the matching model files.',
  markets=[('russia','Russia','Condensing and conventional boilers, service spare parts and low-temperature heating, with Russian technical documentation.','Certification applicability is confirmed per model and market before quotation.'),
           ('kazakhstan','Kazakhstan','Cold-climate system selection, gas-supply conditions and project supply. Projects are running in Kazakhstan — partners are welcome to visit.','Certification applicability is confirmed per model and market before quotation.'),
           ('uzbekistan','Uzbekistan','Gas-equipment adaptation, domestic hot water under low winter inlet temperatures and supply stability. Projects are running in Uzbekistan — partners are welcome to visit.','Certification applicability is confirmed per model and market before quotation.'),
           ('kyrgyzstan','Kyrgyzstan','Residential heating, spare-parts supply and installation/maintenance support.','Certification applicability is confirmed per model and market before quotation.')],
  market_s='Products, technical conditions to check, documentation language and the procurement contact — in one place.',
  contact_line='Procurement contact', home_modules=('Engineering performance','Modulation, hot-water and flow calculators plus series comparison — try the tools before you specify.','Open engineering tools')),
'ru': dict(dir='ru/', lang='ru', nav_tools='Инструменты', nav_markets='Рынки', nav_comp='Компоненты',
  tools_t='Инженерные инструменты', tools_s='Предварительные расчёты для дистрибьюторов и проектировщиков. У каждого инструмента указаны основа и ограничения — ни один не заменяет проектный расчёт.',
  atlas_t='Технологический атлас', atlas_s='Сгорание, теплообмен, гидравлика, управление и безопасность — одна связанная инженерная система. Переходите между темами, продуктами и компонентами.',
  comp_t='Центр компонентов', comp_s='Ключевые компоненты по системам: сгорание, теплообмен, гидравлика и управление. Совместимость подтверждается по модели до поставки; непроверенные совпадения не рекомендуются.',
  markets_t='Рынки', q01_t='Флагман Q01: инженерия',
  calc=[('Диапазон модуляции','Максимальная мощность (кВт)','Диапазон 1 :','Минимальная мощность','Теоретический минимум = максимум ÷ диапазон. Реальный минимум зависит от устойчивого горения на малой нагрузке — уточняйте по данным испытаний модели.'),
        ('Расход горячей воды','Эффективная мощность (кВт)','Холодная вода (°C) / Горячая вода (°C)','Непрерывный расход','л/мин = P × 60 ÷ (4,186 × ΔT). Без учёта ограничений автоматики, потерь теплообменника и давления воды. Зимняя температура входа сильно влияет на реальную производительность ГВС.'),
        ('Расход теплоносителя','Тепловая мощность (кВт)','ΔT подача–обратка (K)','Циркуляционный расход','Расход (м³/ч) = P ÷ (1,163 × ΔT) для воды. Насос также должен преодолевать сопротивление системы — одного расхода недостаточно.'),
        ('Оценка расхода газа','Эффективная мощность (кВт)','КПД по LHV (%) / LHV газа (кВт·ч/м³)','Расход газа','м³/ч = P ÷ (КПД × LHV), оба значения по низшей теплоте сгорания. Только установившаяся оценка — не счёт за газ.')],
  compare='Сравнение серий', comp_cols=['Серия','Тип','Мощность','КПД','NOx','Насос','Управление'],
  compare_rows=[['A Series','Обычный','20–40 кВт','95%','—','—','—'],
                ['C7 (F3)','Вторичная конденсация','20–40 кВт','104% (LHV)','—','GRUNDFOS','±0,5°C'],
                ['C9 Pro (Q01)','Полное предварительное смешение','24–32 кВт','108% (LHV)','≤30','GRUNDFOS','±0,5°C'],
                ['M6','Проектный','50–65 кВт','95%','—','Два насоса','—']],
  compare_note='КПД выше 100% указан по низшей теплоте сгорания (LHV). «—» означает: здесь не публикуется — запросите паспорт модели, а не предполагайте значение.',
  q01=[('1 · Точное сгорание','Газ и воздух смешиваются до горелки, поэтому форма пламени и соотношение воздух–газ контролируются во всём диапазоне нагрузки — основа устойчивой работы на малой нагрузке и NOx ≤30 у Q01.'),
       ('2 · Больше тепла из дымовых газов','Конденсационная утилизация возвращает скрытое тепло дымовых газов в контур отопления. Чем ниже температура обратки, тем больше конденсации — тёплый пол и низкотемпературные радиаторы выигрывают больше всех. КПД до 108% указан по LHV.'),
       ('3 · Интеллектуальное управление','Датчики температуры, реакция на нагрузку и Wi-Fi удерживают температуру воды ±0,5°C у Q01, а насос GRUNDFOS согласует расход с системой.'),
       ('4 · Стабильный комфорт','Стабильное сгорание и конденсация превращаются в ровную температуру в доме и непрерывную горячую воду — комфорт каждый день и меньше повторных вызовов для монтажника.')],
  demo_t='Интеллектуальная модуляция — интерактивная демонстрация', demo_load='Потребность здания в тепле', demo_out='Моделируемая мощность',
  demo_note='Демонстрация предполагает котёл 24 кВт с модуляцией 1:10 (теоретический минимум 2,4 кВт). Реальная мощность, реакция управления и поведение пламени — по данным испытаний модели.',
  atlas=[('Сгорание','Предварительное смешение и атмосферное сгорание, широкая модуляция, низкие NOx, надёжность розжига, адаптация к газу и безопасность сгорания.','products/c9-pro.html','components/burner.html'),
         ('Теплообмен','Медные ребристые, нержавеющие конденсационные и пластинчатые теплообменники; материал, площадь, тракт, загрязнение и коррозия определяют срок службы.','products/c7.html','components/heat-exchanger.html'),
         ('Гидравлика','Кривая насоса встречается с сопротивлением системы в рабочей точке. Напор при реальном расходе, а не паспортный максимум, определяет циркуляцию.','tools.html','components/pump.html'),
         ('Управление','Датчики температуры, пропорциональное управление газом, модуляция вентилятора и насоса, диагностика и Wi-Fi у Q01.','products/c9-pro.html','components/control.html'),
         ('Безопасность','Контроль пламени, перегрев, низкий уровень воды, дымоход и аномальное сгорание. Устройства безопасности обслуживают только квалифицированные специалисты.','support.html','components/gas-valve.html')],
  formulas=[('Q = U · A · ΔTlm','Теплопередача растёт с коэффициентом U, эффективной площадью A и среднелогарифмической разностью температур — поэтому важны площадь теплообменника и температура обратки.'),
            ('Q = ṁ · cp · ΔT','Мощность равна массовому расходу × теплоёмкость × нагрев — основа калькуляторов расхода и горячей воды.'),
            ('η = Qполезн ÷ Qвход','КПД — полезное тепло к затраченной энергии; выше 100% только по LHV для конденсационных котлов, с указанием условий испытаний.')],
  pump_note='Принципиальная схема: кривая насоса (падающая) и кривая сопротивления системы (растущая) пересекаются в рабочей точке. Не конкретная модель насоса.',
  comps=[('burner','Горелки и огневые ряды','Система сгорания','Структура огневых отверстий, материал, распределение пламени, категория газа и диапазон тепловой нагрузки — по модели.'),
         ('gas-valve','Пропорциональные газовые клапаны','Система сгорания','Регулирование расхода, давление на входе/выходе, герметичность и управляющий сигнал. В Q01 — пропорциональный клапан Eko.'),
         ('fan','Вентиляторы сгорания','Система сгорания','Расход воздуха, статическое давление, диапазон оборотов и управляющий сигнал; вентилятор с регулируемой скоростью на конденсационных моделях.'),
         ('heat-exchanger','Теплообменники','Система теплообмена','Первичные, пластинчатые и конденсационные: материал, площадь, давление и сопротивление потоку по модели.'),
         ('pump','Циркуляционные насосы','Гидравлическая система','Насос GRUNDFOS на конденсационных моделях. Кривая напор–расход, мощность, режим управления и подключения по модели.'),
         ('control','Системы управления','Система управления','Платы управления, датчики и Wi-Fi у Q01; входы, выходы и диагностика по конфигурации.')],
  comp_detail='Инженерные детали', comp_doc='Документация и подбор',
  comp_doc_s='Назовите модель котла и нужную деталь. Совместимость подтверждаем по данным модели до предложения цены — непроверенная совместимость не рекомендуется. Паспорта отправляем с файлами соответствующей модели.',
  markets=[('russia','Россия','Конденсационные и обычные котлы, сервисные запчасти и низкотемпературное отопление, техническая документация на русском языке.','Применимость сертификации подтверждается по модели и рынку до предложения цены.'),
           ('kazakhstan','Казахстан','Подбор систем для холодного климата, условия газоснабжения и проектные поставки. В Казахстане действуют проекты — приглашаем партнёров посетить.','Применимость сертификации подтверждается по модели и рынку до предложения цены.'),
           ('uzbekistan','Узбекистан','Адаптация газового оборудования, горячее водоснабжение при низкой зимней температуре входа и стабильность поставок. В Узбекистане действуют проекты — приглашаем партнёров посетить.','Применимость сертификации подтверждается по модели и рынку до предложения цены.'),
           ('kyrgyzstan','Кыргызстан','Отопление жилых домов, поставки запчастей и поддержка монтажа и обслуживания.','Применимость сертификации подтверждается по модели и рынку до предложения цены.')],
  market_s='Продукты, технические условия для проверки, язык документации и контакт закупок — в одном месте.',
  contact_line='Контакт закупок', home_modules=('Инженерная производительность','Калькуляторы модуляции, горячей воды и расхода плюс сравнение серий — попробуйте инструменты до выбора.','Открыть инженерные инструменты')),
'zh': dict(dir='zh/', lang='zh', nav_tools='工程工具', nav_markets='市场', nav_comp='配件中心',
  tools_t='工程选型工具', tools_s='供经销商与工程商的初步计算。每个工具都注明依据与限制——不能替代正式工程设计。',
  atlas_t='技术图谱', atlas_s='燃烧、换热、水力、控制与安全——一套互联的工程系统。在专题、产品与配件之间跳转。',
  comp_t='配件中心', comp_s='按系统分类的核心配件：燃烧、换热、水力与控制。适配关系供货前按型号确认，未验证的适配不推荐。',
  markets_t='国家市场', q01_t='Q01旗舰工程解析',
  calc=[('功率调节比计算','最大输出功率（kW）','调节比 1 :','最小输出功率','理论最小值 = 最大值 ÷ 调节比。实际最小值取决于低负荷稳定燃烧——以型号测试数据为准。'),
        ('生活热水流量计算','有效热输出（kW）','冷水入口（°C）/ 热水出口（°C）','连续热水流量','L/min = P × 60 ÷ (4.186 × ΔT)。未考虑控制限制、换热损失与水压。冬季冷水温度显著影响实际热水能力。'),
        ('采暖水流量计算','热功率（kW）','供回水温差（K）','循环流量','流量（m³/h）= P ÷ (1.163 × ΔT)，按水计算。水泵选型还须克服系统阻力——只有流量不够。'),
        ('燃气消耗估算','有效热输出（kW）','热效率LHV（%）/ 燃气LHV（kWh/m³）','燃气消耗','m³/h = P ÷（效率 × LHV），均为低位发热量口径。仅为稳态估算，不代表家庭燃气账单。')],
  compare='多型号参数对比', comp_cols=['系列','类型','功率','效率','NOx','水泵','控制'],
  compare_rows=[['A Series','常规','20–40 kW','95%','—','—','—'],
                ['C7 (F3)','二次冷凝','20–40 kW','104% (LHV)','—','GRUNDFOS','±0.5°C'],
                ['C9 Pro (Q01)','全预混冷凝','24–32 kW','108% (LHV)','≤30','GRUNDFOS','±0.5°C'],
                ['M6','工程机','50–65 kW','95%','—','双水泵','—']],
  compare_note='效率超过100%为低位发热量（LHV）口径。“—”表示此处未发布——请索取型号参数表，不要假设数值。',
  q01=[('1 · Precision Combustion 精准燃烧','燃气与空气在燃烧前预混，火焰形态与空燃比在全负荷范围受控——这是低负荷稳定运行与Q01 NOx ≤30的基础。'),
       ('2 · Recover More Heat 回收更多热量','冷凝回收把烟气潜热送回采暖回路。回水温度越低，冷凝越多——地暖与低温散热器系统收益最大。效率最高108%为LHV口径。'),
       ('3 · Intelligent Control 智能控制','温度检测、负荷响应与Wi-Fi智控使Q01水温波动±0.5°C，格兰富水泵让流量与系统匹配。'),
       ('4 · Consistent Comfort 稳定舒适','稳定燃烧加冷凝回收，变成稳定的室温与连续的生活热水——用户每天感受到的舒适，也是安装商更少的返修。')],
  demo_t='动态功率调节演示', demo_load='建筑热负荷需求', demo_out='模拟输出功率',
  demo_note='演示假设24kW、1:10调节比的理想设备（理论最小2.4kW）。实际功率、控制响应与火焰形态以型号测试数据为准。',
  atlas=[('燃烧','全预混与大气式燃烧、宽幅调节、低氮火焰组织、点火可靠性、燃气适应性与燃烧安全。','products/c9-pro.html','components/burner.html'),
         ('换热','铜管翅片、不锈钢冷凝与板式换热器；材料、面积、流道、结垢与腐蚀决定寿命。','products/c7.html','components/heat-exchanger.html'),
         ('水力','水泵曲线与系统阻力曲线交于工作点。真实流量下的扬程——不是宣传扬程——决定循环。','tools.html','components/pump.html'),
         ('控制','温度检测、燃气比例调节、风机水泵调速、故障诊断与Q01的Wi-Fi智控。','products/c9-pro.html','components/control.html'),
         ('安全','火焰监测、过热、缺水、排烟与异常燃烧保护。安全装置仅由具备资质的专业人员维护。','support.html','components/gas-valve.html')],
  formulas=[('Q = U · A · ΔTlm','换热量随传热系数U、有效面积A与对数平均温差增大——这就是换热面积与回水温度重要的原因。'),
            ('Q = ṁ · cp · ΔT','功率等于质量流量×比热×温升——流量与热水计算器的依据。'),
            ('η = Quseful ÷ Qinput','效率是有效热量与输入能量之比；超过100%仅为冷凝机LHV口径，并注明测试条件。')],
  pump_note='原理示意图：水泵曲线（下降）与系统阻力曲线（上升）交于工作点。不代表具体水泵型号。',
  comps=[('burner','火排及燃烧器','燃烧系统','火孔结构、材料、火焰分布、适用燃气类别与热负荷范围——按型号确认。'),
         ('gas-valve','燃气比例阀','燃烧系统','流量调节、进出口压力、密封性能与控制信号。Q01采用艾柯比例阀。'),
         ('fan','燃烧风机','燃烧系统','风量、静压、转速范围与控制信号；冷凝机型为变频风机。'),
         ('heat-exchanger','换热器','换热系统','主换热器、板式与冷凝换热器：材料、面积、耐压与流阻按型号确认。'),
         ('pump','循环水泵','水力系统','冷凝机型配格兰富水泵。扬程流量曲线、功率、控制模式与接口按型号确认。'),
         ('control','控制系统','控制系统','控制板、传感器与Q01的Wi-Fi智控；输入输出与诊断按配置确认。')],
  comp_detail='工程细节', comp_doc='资料与适配确认',
  comp_doc_s='告诉我们整机型号与所需配件。报价前按型号数据确认适配——未验证的适配关系不推荐。参数表随对应型号文件发送。',
  markets=[('russia','俄罗斯','冷凝与常规设备、维修配件与低温采暖，俄语技术文件。','认证适用性报价前按型号与市场确认。'),
           ('kazakhstan','哈萨克斯坦','寒冷地区系统选型、供气条件与工程配套。哈萨克斯坦有项目运行，欢迎合作伙伴参观。','认证适用性报价前按型号与市场确认。'),
           ('uzbekistan','乌兹别克斯坦','燃气设备适配、冬季低冷水温度下的生活热水与供气稳定性。乌兹别克斯坦有项目运行，欢迎合作伙伴参观。','认证适用性报价前按型号与市场确认。'),
           ('kyrgyzstan','吉尔吉斯斯坦','住宅采暖、配件供应与安装维护支持。','认证适用性报价前按型号与市场确认。')],
  market_s='可供应产品、需核查的技术条件、资料语言与采购联系入口——一处看清。',
  contact_line='采购联系', home_modules=('工程性能','调节比、热水与流量计算器加系列对比——选型前先试工具。','打开工程工具')),
}

CSS = """
/* V9 SPEC-V2 three scenes */
.scene-product{background:#F5F7FA}.scene-lab{background:#0C1C30;color:#fff}
.scene-lab h2,.scene-lab h3{color:#fff}.scene-lab .sub,.scene-lab .feat p{color:#b9c6d6}
.scene-lab .feat{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12)}
.scene-living{background:#f7f1e8}.scene-living .model{background:#fff}
.asym{display:grid;grid-template-columns:2fr 1fr 1fr;gap:20px}
.asym .feat:first-child{background:#0C1C30;color:#fff}.asym .feat:first-child p{color:#b9c6d6}
.calc{background:#fff;border:1px solid #e2e8f0;border-radius:6px;padding:28px}
.calc label{display:block;font-size:14px;font-weight:600;margin:14px 0 6px}
.calc input,.calc select{width:100%;border:1px solid #d7dee8;border-radius:6px;padding:12px 14px;font-size:16px;font-family:inherit}
.calc .out{font-size:34px;font-weight:700;color:#004986;margin:18px 0 4px}
.calc .note,.note{font-size:14px;color:#64748B;line-height:1.6}
input[type=range]{width:100%;accent-color:#004986;height:36px}
.atlas{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}
.atlas .feat a{color:#004986;font-weight:600;display:block;margin-top:10px}
.scene-lab .atlas .feat a{color:#7db8e8}
.formula{font-size:26px;font-weight:700;color:#004986;margin-bottom:10px}
table.compare{width:100%;border-collapse:collapse;font-size:15px;background:#fff}
table.compare th,table.compare td{padding:14px 12px;border-bottom:1px solid #e2e8f0;text-align:left}
table.compare th{color:#64748B;font-weight:600}
.q01steps{display:grid;grid-template-columns:1fr 1fr;gap:20px}
@media(max-width:900px){.asym,.atlas,.q01steps{grid-template-columns:1fr}}
"""

def shell(code, title, body, depth=0):
    t = L[code]
    idx = open(os.path.join(ROOT, t['dir'], 'index.html')).read()
    head, rest = idx.split('<main>', 1)
    foot = '</main>' + rest.split('</main>', 1)[1]
    head = re.sub(r'<title>.*?</title>', f'<title>{title} | Aolary</title>', head, count=1)
    # nav additions before Contact link
    pre = '../' * depth
    extra = (f'<a href="tools.html">{t["nav_tools"]}</a>'
             f'<a href="components.html">{t["nav_comp"]}</a>'
             f'<a href="markets/kazakhstan.html">{t["nav_markets"]}</a>')
    if 'tools.html' not in head:
        head = re.sub(r'(<a href="[^"]*contact\.html">)', extra + r'\1', head, count=1)
    if depth:
        def up(m):
            attr, url = m.group(1), m.group(2)
            if url.startswith(('http', 'mailto:', 'tel:', '#')): return m.group(0)
            return f'{attr}="../{url}"'
        head = re.sub(r'(href|src)="([^"]+)"', up, head)
        foot = re.sub(r'(href|src)="([^"]+)"', up, foot)
    return head + '<main>' + body + foot

def page(code, rel, title, body):
    depth = rel.count('/')
    path = os.path.join(ROOT, L[code]['dir'], rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(shell(code, title, body, depth))

TOOLS_JS = """
<script>
function n(id){return parseFloat(document.getElementById(id).value)||0}
function set(id,v){document.getElementById(id).textContent=v}
function calcAll(){
 set('o-mod',(n('i-mod-max')/Math.max(1,n('i-mod-ratio'))).toFixed(2)+' kW');
 var dt=n('i-dhw-out')-n('i-dhw-in');
 set('o-dhw',dt>0?(n('i-dhw-p')*60/(4.186*dt)).toFixed(1)+' L/min':'—');
 var f=n('i-flow-dt')>0?n('i-flow-p')/(1.163*n('i-flow-dt')):0;
 set('o-flow',f.toFixed(2)+' m³/h · '+(f*1000/60).toFixed(1)+' L/min');
 var g=(n('i-gas-eff')>0&&n('i-gas-lhv')>0)?n('i-gas-p')/((n('i-gas-eff')/100)*n('i-gas-lhv')):0;
 set('o-gas',g.toFixed(2)+' m³/h');
}
document.querySelectorAll('.calc input,.calc select').forEach(function(e){e.addEventListener('input',calcAll)});calcAll();
</script>"""

for code, t in L.items():
    # ---- tools page
    c = t['calc']
    def calc_card(i, title, l1, v1, l2, html2, out_label, out_id, note):
        return (f'<div class="calc"><h3>{title}</h3><label>{l1}</label>'
                f'<input id="i-{i}-a" type="number" value="{v1}">{html2}'
                f'<div class="out" id="{out_id}">—</div><div>{out_label}</div><p class="note">{note}</p></div>')
    cards = ''.join([
      f'<div class="calc"><h3>{c[0][0]}</h3><label>{c[0][1]}</label><input id="i-mod-max" type="number" value="24">'
      f'<label>{c[0][2]}</label><select id="i-mod-ratio"><option>5</option><option>8</option><option selected>10</option></select>'
      f'<div class="out" id="o-mod">—</div><div>{c[0][3]}</div><p class="note">{c[0][4]}</p></div>',
      f'<div class="calc"><h3>{c[1][0]}</h3><label>{c[1][1]}</label><input id="i-dhw-p" type="number" value="24">'
      f'<label>{c[1][2]}</label><input id="i-dhw-in" type="number" value="10"><input id="i-dhw-out" type="number" value="40" style="margin-top:8px">'
      f'<div class="out" id="o-dhw">—</div><div>{c[1][3]}</div><p class="note">{c[1][4]}</p></div>',
      f'<div class="calc"><h3>{c[2][0]}</h3><label>{c[2][1]}</label><input id="i-flow-p" type="number" value="24">'
      f'<label>{c[2][2]}</label><input id="i-flow-dt" type="number" value="20">'
      f'<div class="out" id="o-flow">—</div><div>{c[2][3]}</div><p class="note">{c[2][4]}</p></div>',
      f'<div class="calc"><h3>{c[3][0]}</h3><label>{c[3][1]}</label><input id="i-gas-p" type="number" value="24">'
      f'<label>{c[3][2]}</label><input id="i-gas-eff" type="number" value="108"><input id="i-gas-lhv" type="number" step="0.1" value="9.5" style="margin-top:8px">'
      f'<div class="out" id="o-gas">—</div><div>{c[3][3]}</div><p class="note">{c[3][4]}</p></div>'])
    rows = ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in t['compare_rows'])
    heads = ''.join(f'<th>{x}</th>' for x in t['comp_cols'])
    body = (f'<section class="sec top scene-product"><div class="wrap"><div class="eyebrow">Aolary Engineering</div>'
            f'<h1 class="h1">{t["tools_t"]}</h1><p class="sub">{t["tools_s"]}</p>'
            f'<div class="cards" style="grid-template-columns:1fr 1fr">{cards}</div></div></section>'
            f'<section class="sec"><div class="wrap"><h2>{t["compare"]}</h2>'
            f'<div style="overflow-x:auto"><table class="compare"><tr>{heads}</tr>{rows}</table></div>'
            f'<p class="note" style="margin-top:16px">{t["compare_note"]}</p></div></section>' + TOOLS_JS)
    page(code, 'tools.html', t['tools_t'], body)

    # ---- technology atlas (replace technology.html body)
    pre = '../' if t['dir'] else ''
    atlas = ''.join(f'<div class="feat"><h3>{a}</h3><p>{b}</p><a href="{x}">{t["nav_tools"]} →</a><a href="{y}">{t["nav_comp"]} →</a></div>'
                    for a, b, x, y in t['atlas'])
    forms = ''.join(f'<div class="feat"><div class="formula">{a}</div><p>{b}</p></div>' for a, b in t['formulas'])
    svg = ('<svg viewBox="0 0 560 320" style="width:100%;background:#fff;border-radius:6px" role="img">'
           '<line x1="60" y1="280" x2="520" y2="280" stroke="#94A3B8"/><line x1="60" y1="280" x2="60" y2="30" stroke="#94A3B8"/>'
           '<path d="M60 60 Q300 90 500 250" fill="none" stroke="#004986" stroke-width="3"/>'
           '<path d="M60 280 Q300 260 500 60" fill="none" stroke="#c2703d" stroke-width="3"/>'
           '<circle cx="330" cy="168" r="7" fill="#0C1C30"/>'
           '<text x="345" y="160" font-size="15" fill="#0C1C30">●</text></svg>')
    body = (f'<section class="sec top scene-lab"><div class="wrap"><div class="eyebrow">Engineering Lab</div>'
            f'<h1 class="h1">{t["atlas_t"]}</h1><p class="sub">{t["atlas_s"]}</p>'
            f'<div class="atlas">{atlas}</div></div></section>'
            f'<section class="sec"><div class="wrap"><div class="cards three">{forms}</div>'
            f'<div class="split" style="margin-top:56px"><div>{svg}<p class="note">{t["pump_note"]}</p></div>'
            f'<img class="round" src="{pre}assets/img/internal-real.jpg" alt="Aolary engineering" loading="lazy"></div></div></section>')
    page(code, 'technology.html', t['atlas_t'], body)

    # ---- components centre + details
    imgs = {'burner':'burner','gas-valve':'exchanger','fan':'fan','heat-exchanger':'exchanger','pump':'pump','control':'inspection'}
    cards = ''.join(f'<a class="card" href="components/{s}.html"><div class="ph"><img src="{pre}assets/img/mac-hd/{imgs[s]}.svg" alt="Aolary {n}" loading="lazy"></div>'
                    f'<div class="bd"><div class="tag">{sys}</div><h3>{n}</h3><p>{d}</p><span class="more">→</span></div></a>'
                    for s, n, sys, d in t['comps'])
    body = (f'<section class="sec top scene-product"><div class="wrap"><div class="eyebrow">Aolary Components</div>'
            f'<h1 class="h1">{t["comp_t"]}</h1><p class="sub">{t["comp_s"]}</p><div class="cards three">{cards}</div></div></section>')
    page(code, 'components.html', t['comp_t'], body)
    for s, n, sys, d in t['comps']:
        body = (f'<section class="sec top"><div class="wrap split product">'
                f'<div class="pimg"><img src="{pre}../assets/img/mac-hd/{imgs[s]}.svg" alt="Aolary {n}"></div>'
                f'<div><div class="tag">{sys}</div><h1 class="h1">{n}</h1><p class="sub">{d}</p>'
                f'<h3>{t["comp_detail"]}</h3><p class="note">{d}</p>'
                f'<h3 style="margin-top:28px">{t["comp_doc"]}</h3><p class="note">{t["comp_doc_s"]}</p>'
                f'<div class="cta left"><a class="btn" href="{WA}">WhatsApp</a>'
                f'<a class="btn ghost" href="mailto:{MAIL}?subject={n}">{MAIL}</a></div></div></div></section>')
        # fix double ../ for en (pre='' -> ../assets correct from components/; ru pre='../' -> ../../assets correct)
        page(code, f'components/{s}.html', n, body)

    # ---- market pages
    for slug, name, focus, cert in t['markets']:
        others = ''.join(f'<a class="model" href="{o[0]}.html"><span>{o[1]}</span></a>' for o in t['markets'] if o[0] != slug)
        body = (f'<section class="sec top scene-living"><div class="wrap"><div class="eyebrow">{t["markets_t"]}</div>'
                f'<h1 class="h1">{name}</h1><p class="sub">{t["market_s"]}</p>'
                f'<div class="cards three"><div class="feat"><h3>{name}</h3><p>{focus}</p></div>'
                f'<div class="feat"><h3>20–65 kW</h3><p>{t["compare_note"]}</p></div>'
                f'<div class="feat"><h3>{t["contact_line"]}</h3><p>{cert}</p>'
                f'<p><a href="mailto:{MAIL}">{MAIL}</a><br><a href="{WA}">WhatsApp +86 189 2328 0374</a></p></div></div>'
                f'<div class="models" style="margin-top:40px">{others}</div></div></section>')
        page(code, f'markets/{slug}.html', name, body)

    # ---- homepage scenes + asymmetric grid + engineering module
    p = os.path.join(ROOT, t['dir'], 'index.html'); h = open(p).read()
    if 'V9-MODULE' not in h:
        h = h.replace('<section class="hero">', '<section class="hero scene-product">', 1)
        h = h.replace('<div class="cards three">', '<div class="cards three asym">', 1)
        # core technology section -> engineering lab (second sec alt after matrix)
        h = re.sub(r'(<section class="sec) alt("><div class="wrap"><h2>' + re.escape(t['tech'] if 'tech' in t else '') + ')',
                   r'\1 scene-lab\2', h, count=1) if False else h
        # generic: section containing atlas link target technology heading text from build-v8 tech titles
        for tech_title in ['Core technology', 'Ключевые технологии', '核心技术']:
            h = h.replace(f'<section class="sec alt"><div class="wrap"><h2>{tech_title}</h2>',
                          f'<section class="sec scene-lab"><div class="wrap"><h2>{tech_title}</h2>')
        for sol_title in ['Solutions', 'Решения', '解决方案']:
            h = h.replace(f'<section class="sec"><div class="wrap"><h2>{sol_title}</h2>',
                          f'<section class="sec scene-living"><div class="wrap"><h2>{sol_title}</h2>')
        hm = t['home_modules']
        module = (f'<!--V9-MODULE--><section class="sec scene-lab"><div class="wrap"><h2>{hm[0]}</h2>'
                  f'<p class="sub">{hm[1]}</p><div class="cta left"><a class="btn" href="tools.html">{hm[2]}</a>'
                  f'<a class="btn ghost" href="technology.html">{t["atlas_t"]}</a>'
                  f'<a class="btn ghost" href="components.html">{t["comp_t"]}</a>'
                  f'<a class="btn ghost" href="markets/kazakhstan.html">{t["markets_t"]}</a></div></div></section>')
        h = h.replace('<section class="sec" id="inquiry">', module + '<section class="sec" id="inquiry">', 1)
        open(p, 'w').write(h)

    # ---- Q01 flagship depth on c9-pro
    p = os.path.join(ROOT, t['dir'], 'products', 'c9-pro.html'); h = open(p).read()
    if 'V9-Q01' not in h:
        steps = ''.join(f'<div class="feat"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['q01'])
        demo = (f'<!--V9-Q01--><section class="sec scene-lab"><div class="wrap"><div class="eyebrow">Q01</div>'
                f'<h2>{t["q01_t"]}</h2><div class="q01steps">{steps}</div>'
                f'<h3 style="margin-top:48px">{t["demo_t"]}</h3>'
                f'<label>{t["demo_load"]}: <b id="demo-pct">50%</b></label>'
                f'<input type="range" id="demo-load" min="10" max="100" step="5" value="50">'
                f'<div class="out" id="demo-out" style="font-size:40px;font-weight:700;color:#7db8e8">12.0 kW</div>'
                f'<div>{t["demo_out"]}</div><p class="note" style="color:#b9c6d6">{t["demo_note"]}</p></div></section>'
                '<script>var dl=document.getElementById("demo-load");function demo(){var v=+dl.value;'
                'document.getElementById("demo-pct").textContent=v+"%";'
                'document.getElementById("demo-out").textContent=Math.max(2.4,24*v/100).toFixed(1)+" kW";}'
                'dl.addEventListener("input",demo);demo();</script>')
        h = h.replace('<section class="sec" id="inquiry">', demo + '<section class="sec" id="inquiry">', 1)
        open(p, 'w').write(h)

# CSS append once
css_path = os.path.join(ROOT, 'assets/css/styles.css')
css = open(css_path).read()
if 'V9 SPEC-V2' not in css:
    open(css_path, 'w').write(css + CSS)

# sitemap append
sm_path = os.path.join(ROOT, 'sitemap.xml'); sm = open(sm_path).read()
urls = []
for code, t in L.items():
    for rel in ['tools.html', 'components.html'] + [f'components/{c[0]}.html' for c in t['comps']] + [f'markets/{m[0]}.html' for m in t['markets']]:
        u = f'https://aolarytech.com/{t["dir"]}{rel}'
        if u not in sm: urls.append(u)
if urls:
    add = ''.join(f'<url><loc>{u}</loc></url>' for u in urls)
    sm = sm.replace('</urlset>', add + '</urlset>')
    open(sm_path, 'w').write(sm)
print('v9 built; sitemap added', len(urls))
