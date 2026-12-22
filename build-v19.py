#!/usr/bin/env python3
# V19: 10 catalogue pages -> sections, Aolary branding, existing component imgs, desktop premix exchanger
import os,re,base64,io
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SRC='/home/hatch/workspace/user/media_library/image/'
changed=set(['build-v19.py'])
os.makedirs('assets/img/catalog-pages',exist_ok=True)
CROPS={
 'qc-testing':('image-7048a6cf.png',(0,.125,.68,.515)),
 'north-warmth':('image-0089a57d.png',(0,.205,1,.635)),
 'premix-internal':('image-f9654193.png',(.395,.195,.935,.785)),
 'condensing-section':('image-4aa7d1c7.png',(.10,.215,.90,.585)),
 'secondary-internal':('image-57c19136.png',(.415,.175,.925,.785)),
 'plate-exploded':('e538a0f0-196c-4644-812d-6914e2da721a.png',(.04,.195,.96,.585)),
 'control-safety':('image.jpg',(.04,.165,.96,.565)),
}
for name,(f,box) in CROPS.items():
    im=Image.open(SRC+f).convert('RGB');w,h=im.size
    im=im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h)))
    im.thumbnail((1400,1400))
    buf=io.BytesIO();im.save(buf,'WEBP',quality=84)
    b64=base64.b64encode(buf.getvalue()).decode()
    p=f'assets/img/catalog-pages/{name}.svg'
    open(p,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" href="data:image/webp;base64,{b64}"/></svg>')
    changed.add(p)
LANGS={'en':'','ru':'ru/','zh':'zh/'}
def prefix(lang,rel):
    depth=rel.count('/')+(1 if lang!='en' else 0)
    return '../'*depth
def insert(lang,rel,marker,html):
    path=LANGS[lang]+rel
    if not os.path.exists(path): print('missing',path);return
    s=open(path,encoding='utf-8').read()
    if marker in s: return
    s=s.replace('</main>',html+'</main>',1)
    open(path,'w',encoding='utf-8').write(s);changed.add(path)
def sec(lang,rel,marker,eyebrow,h,lead,img,items,note=''):
    p=prefix(lang,rel)
    lis=''.join(f'<div><strong style="color:#004986">{i+1:02d}</strong><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(items))
    fig=f'<img src="{p}assets/img/{img}" alt="{h}" style="width:100%;border-radius:14px;margin:28px 0">' if img else ''
    return (f'<section class="sec" id="{marker}"><div class="wrap"><div class="eyebrow">{eyebrow}</div><h2>{h}</h2>'
            f'<p class="lead">{lead}</p>{fig}<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:24px">{lis}</div>'
            + (f'<p class="note">{note}</p>' if note else '')+'</div></section>')
# content: key -> (targets, img, {lang:(eyebrow,h,lead,items,note)})
C={}
C['qc']=(['factory.html'],'catalog-pages/qc-testing.svg',{
 'zh':('QUALITY CONTROL · 品质控制','出厂前的认真，为长久安心','把品质做进每一道工序：用户感受到的可靠，来自制造过程中的每一次把关。从部件检查到整机测试，以工序管理与检验配合，守护产品交付品质。',
   [('来料把关','把规格与质量要求前移到关键部件。'),('过程检验','关注装配、连接与关键工序的一致性。'),('整机测试','检视运行状态与功能，衔接出厂放行。'),('电气安全','接地、耐压、泄漏电流等项目有序开展。'),('交付确认','核对标识、附件与包装，交付更完整。')],
   '每一次把关，都为温暖多一份保障。具体检验项目与判定要求按对应型号执行。'),
 'en':('QUALITY CONTROL','Care before dispatch, for lasting peace of mind','Quality built into every process step: the reliability users feel comes from every check in manufacturing — from component inspection to whole-unit testing, process management and inspection together guard delivery quality.',
   [('Incoming inspection','Specifications and quality requirements moved upstream to key components.'),('In-process inspection','Consistency of assembly, connections and critical operations.'),('Whole-unit testing','Operating state and functions verified before release.'),('Electrical safety','Earthing, withstand voltage and leakage current checked in order.'),('Delivery confirmation','Markings, accessories and packaging verified for complete delivery.')],
   'Every check adds assurance to warmth. Specific test items and acceptance criteria follow the model concerned.'),
 'ru':('КОНТРОЛЬ КАЧЕСТВА','Тщательность перед отгрузкой — для долгого спокойствия','Качество в каждой операции: надёжность, которую чувствует пользователь, рождается из каждой проверки в производстве — от контроля компонентов до испытаний готового котла.',
   [('Входной контроль','Требования к спецификациям и качеству перенесены на ключевые компоненты.'),('Межоперационный контроль','Согласованность сборки, соединений и критических операций.'),('Испытания котла','Рабочее состояние и функции проверяются перед выпуском.'),('Электробезопасность','Заземление, прочность изоляции и ток утечки — по порядку.'),('Подтверждение поставки','Маркировка, принадлежности и упаковка сверены для полной поставки.')],
   'Каждая проверка — дополнительная гарантия тепла. Конкретные испытания и критерии — по соответствующей модели.')})
C['north']=(['solutions/cold-climate.html'],'catalog-pages/north-warmth.svg',{
 'zh':('WARMTH FOR NORTHERN HOMES · 北方采暖','向北而行，为温暖而来','服务北方清洁采暖，让更多家庭从容过冬。从新疆、青海的寒冷气候，到河北、山东的清洁取暖需求，奥岚瑞持续积累区域采暖与工程配套经验，把产品制造、选型支持和项目供货连接起来，让专业能力服务每一份温暖期待。',
   [('温暖家庭','回应采暖与生活热水需求。'),('助力工程','衔接选型、配置与批量供货。'),('携手渠道','以产品与技术支持市场服务。')],''),
 'en':('WARMTH FOR NORTHERN HOMES','Northward, for warmth','Serving clean heating in northern regions so more families winter with ease. From the cold climates of Xinjiang and Qinghai to clean-heating demand in Hebei and Shandong, Aolary keeps building regional heating and project-matching experience — connecting manufacturing, selection support and project supply so professional capability serves every expectation of warmth.',
   [('Warm homes','Answering space-heating and domestic hot-water needs.'),('Engineering support','Linking selection, configuration and batch supply.'),('Channel partnership','Product and technical support for market service.')],''),
 'ru':('ТЕПЛО ДЛЯ СЕВЕРНЫХ ДОМОВ','На север — за теплом','Чистое отопление северных регионов, чтобы больше семей спокойно переживали зиму. От холодного климата Синьцзяна и Цинхая до спроса на чистое отопление в Хэбэе и Шаньдуне Aolary накапливает опыт регионального отопления и проектных поставок, соединяя производство, помощь в подборе и поставки под проекты.',
   [('Тёплые дома','Отопление и горячее водоснабжение.'),('Поддержка проектов','Подбор, конфигурация и партийные поставки.'),('Партнёрство с каналами','Продукция и техническая поддержка для рынка.')],'')})
C['premix']=(['technology/full-premix.html'],'catalog-pages/premix-internal.svg',{
 'zh':('FULL PREMIX COMBUSTION · 全预混','全预混，让温暖更进一步','从燃空预混到冷凝回收，把更多可利用的热量留给生活。一套系统，协同供热：预混 → 燃烧 → 冷凝换热 → 水循环。',
   [('燃空协同，燃烧有序','送风与供气协同，空气和燃气先混合、后燃烧，为稳定供热打好基础。'),('热量回收，温暖加分','燃烧释放热量，冷凝换热继续利用烟气余热，让能源更充分地参与供暖。'),('循环输热，暖达末端','水泵推动热量送往采暖末端，膨胀罐缓冲水路压力变化，支持系统运行。'),('按需调节，从容掌控','控制器感知温度与运行状态，协调燃烧和循环，让采暖与热水按需响应。')],
   '整机运行原理示意；实际结构、配置及接口以对应型号为准。'),
 'en':('FULL PREMIX COMBUSTION','Full premix takes warmth further','From gas–air premixing to condensing recovery, more usable heat stays with your home. One system working together: premix → combustion → condensing exchange → water circulation.',
   [('Gas–air in step, orderly combustion','Fan and gas supply work together — air and gas mix first, then burn, laying the foundation for stable heating.'),('Heat recovery adds warmth','Combustion releases heat; condensing exchange keeps using flue-gas waste heat so energy works harder for heating.'),('Circulation carries heat to the ends','The pump pushes heat to the emitters; the expansion vessel buffers pressure changes and supports system operation.'),('On-demand control, calm command','The controller senses temperature and operating state, coordinating combustion and circulation so heating and hot water respond on demand.')],
   'Whole-unit operating principle; actual structure, configuration and connections follow the model concerned.'),
 'ru':('ПОЛНОЕ ПРЕДВАРИТЕЛЬНОЕ СМЕШЕНИЕ','Полное смешение — тепло на шаг дальше','От смешения газа с воздухом до конденсационной рекуперации — больше полезного тепла остаётся дому. Одна система: смешение → горение → конденсационный теплообмен → циркуляция воды.',
   [('Газ и воздух в такт','Вентилятор и подача газа работают согласованно: воздух и газ сначала смешиваются, затем горят — основа стабильного отопления.'),('Рекуперация добавляет тепла','Горение выделяет тепло; конденсационный теплообмен продолжает использовать тепло дымовых газов.'),('Циркуляция несёт тепло к приборам','Насос подаёт тепло к отопительным приборам; расширительный бак сглаживает колебания давления.'),('Управление по потребности','Контроллер отслеживает температуру и состояние, координируя горение и циркуляцию.')],
   'Принцип работы котла; фактическая конструкция, конфигурация и подключения — по соответствующей модели.')})
C['condensing']=(['technology/condensing.html'],'catalog-pages/condensing-section.svg',{
 'zh':('CONDENSING HEAT EXCHANGER · 冷凝换热','冷凝换热，把余热变成暖意','回收烟气中可利用的热量，让每一份能源更有价值。烟气与水侧各行其道，冷凝水经专用排水导出。',
   [('预混燃烧，释放热量','预混气在燃烧区释放热量，燃烧与换热紧密衔接，为采暖和热水提供热源。'),('金属换热，高效传递','金属换热面把热量传给循环水，烟气与水各行其道，热量交换有序完成。'),('低温回水，回收潜热','回水温度降低，有利于进一步冷却烟气；达到冷凝条件时，释放更多可用热量。'),('专用排水，稳定配合','冷凝水经专用排水与水封组件导出，让热回收与排水形成完整配合。')],
   '换热原理示意；冷凝效果与回水温度、负荷及系统匹配有关。'),
 'en':('CONDENSING HEAT EXCHANGER','Condensing exchange turns waste heat into warmth','Recovering usable heat from flue gas makes every unit of energy worth more. Flue gas and water each take their own path; condensate leaves through dedicated drainage.',
   [('Premixed combustion releases heat','Premixed gas releases heat in the combustion zone; combustion and exchange connect closely to serve heating and hot water.'),('Metal exchange, efficient transfer','Metal heat-transfer surfaces pass heat to circulating water — flue gas and water stay separate, exchange stays orderly.'),('Low return temperature recovers latent heat','Cooler return water cools flue gas further; when condensing conditions are met, more usable heat is released.'),('Dedicated drainage, stable pairing','Condensate leaves via dedicated drainage and trap components, completing heat recovery with drainage.')],
   'Exchange principle illustration; condensing effect depends on return temperature, load and system matching.'),
 'ru':('КОНДЕНСАЦИОННЫЙ ТЕПЛООБМЕННИК','Конденсационный теплообмен превращает отходящее тепло в уют','Рекуперация полезного тепла дымовых газов делает каждую единицу энергии ценнее. Дымовые газы и вода идут своими путями; конденсат уходит через специальный дренаж.',
   [('Смешанное горение выделяет тепло','Предварительно смешанный газ выделяет тепло в зоне горения для отопления и горячей воды.'),('Металлический теплообмен','Металлические поверхности передают тепло циркуляционной воде; газы и вода разделены.'),('Низкая обратка возвращает скрытую теплоту','Более холодная обратная вода сильнее охлаждает дымовые газы; при конденсации выделяется больше полезного тепла.'),('Специальный дренаж','Конденсат уходит через дренаж и сифон, завершая рекуперацию.')],
   'Схема принципа теплообмена; эффект конденсации зависит от температуры обратки, нагрузки и согласования системы.')})
C['secondary']=(['technology/secondary-condensing.html'],'catalog-pages/secondary-internal.svg',{
 'zh':('SECONDARY CONDENSING / F3 · 二次冷凝','二次冷凝，多一道热量回收','在主换热之后继续利用烟气余热，让温暖不止于一次换热。烟气路径：主换热 → 二次冷凝器 → 排烟。',
   [('二次冷凝器','主换热后的烟气进入冷凝器，再把可用热量传给水侧，减少余热直接排走。'),('大气式燃烧与主换热','主换热承担基础供热，二次冷凝接续热回收，两道换热共同服务日常采暖。'),('循环水路与水泵','水泵推动回水吸热并送往末端，让回收的热量继续温暖居家空间。'),('排烟与冷凝排水','排烟与凝结排水各循专用通路，配合整机换热，支持稳定运行。')],
   '多一道热回收，多一份能源利用。F3整机运行原理示意；热回收效果与回水温度、负荷及水路匹配有关。'),
 'en':('SECONDARY CONDENSING / F3','Secondary condensing: one more stage of heat recovery','After the main exchanger, flue-gas waste heat is used again — warmth beyond a single exchange. Flue path: main exchange → secondary condenser → exhaust.',
   [('Secondary condenser','Flue gas after main exchange enters the condenser and passes usable heat to the water side, cutting waste heat lost to exhaust.'),('Atmospheric combustion and main exchange','The main exchanger carries base heating; secondary condensing continues recovery — two exchanges serving everyday heating.'),('Circulation circuit and pump','The pump drives return water to absorb heat and deliver it to the emitters.'),('Exhaust and condensate drainage','Exhaust and condensate each follow dedicated paths, supporting stable whole-unit operation.')],
   'One more recovery stage, more energy used. F3 operating principle; recovery depends on return temperature, load and water-circuit matching.'),
 'ru':('ВТОРИЧНАЯ КОНДЕНСАЦИЯ / F3','Вторичная конденсация: ещё одна ступень рекуперации','После основного теплообменника тепло дымовых газов используется снова. Путь газов: основной теплообмен → вторичный конденсатор → выброс.',
   [('Вторичный конденсатор','Дымовые газы после основного теплообмена отдают полезное тепло воде, уменьшая потери с выбросом.'),('Атмосферное горение и основной теплообмен','Основной теплообменник несёт базовую нагрузку; вторичная конденсация продолжает рекуперацию.'),('Циркуляция и насос','Насос гонит обратную воду за теплом и к отопительным приборам.'),('Выброс и дренаж конденсата','Выброс и конденсат идут отдельными путями для стабильной работы.')],
   'Ещё одна ступень рекуперации — больше использованной энергии. Принцип работы F3; эффект зависит от обратки, нагрузки и гидравлики.')})
C['plate']=(['technology/plate-heat-exchange.html','components/plate-exchanger.html'],'catalog-pages/plate-exploded.svg',{
 'zh':('PLATE HEAT EXCHANGE · 板式换热','板式换热，让热水更懂生活','两路水分隔，一份舒适相连。让采暖与生活热水各得其所。一次侧循环水通道与生活水侧通道隔板传热。',
   [('水路分隔，热量相连','采暖循环水与生活水各走独立流道，通过金属板片交换热量，两路水不直接混合。'),('紧凑板片，强化换热','波纹板片增加换热界面并组织水流，在紧凑结构中完成热量传递。'),('温暖热水，回应日常','开启热水需求，生活冷水隔板吸热，温暖随水流送往沐浴与厨房。'),('舒适升级，按需选配','热水能力按流量与温升匹配；选配零冷水预热，可结合回水管路、循环与控制减少等待。')],
   '板换原理示意；适用于Q01、F3及相应AS板换型号，零冷水功能按配套方案选配。'),
 'en':('PLATE HEAT EXCHANGE','Plate exchange: hot water that understands daily life','Two water circuits separated, one comfort connected — heating and domestic hot water each in place. Primary circulation and domestic side exchange heat through the plates.',
   [('Circuits separated, heat connected','Heating water and domestic water take independent channels and exchange heat through metal plates without mixing.'),('Compact plates, stronger exchange','Corrugated plates enlarge the exchange surface and organise flow, completing transfer in a compact structure.'),('Warm water answers daily life','On hot-water demand, cold domestic water absorbs heat through the plates and flows warm to shower and kitchen.'),('Comfort upgrade, optional','Hot-water capacity matches flow and temperature rise; optional zero-cold-water preheating with return pipework, circulation and control cuts waiting.')],
   'Plate-exchange principle; applies to Q01, F3 and corresponding AS plate models. Zero-cold-water function by matching package.'),
 'ru':('ПЛАСТИНЧАТЫЙ ТЕПЛООБМЕН','Пластинчатый теплообмен: горячая вода для повседневной жизни','Два контура разделены, комфорт соединён: отопление и горячая вода каждое на своём месте. Первичный контур и контур ГВС обмениваются теплом через пластины.',
   [('Контуры разделены, тепло соединено','Отопительная и бытовая вода идут независимыми каналами и обмениваются теплом через металлические пластины без смешения.'),('Компактные пластины','Гофрированные пластины увеличивают поверхность и организуют поток в компактной конструкции.'),('Тёплая вода каждый день','При запросе горячей воды холодная вода нагревается через пластины и идёт в душ и кухню.'),('Опция комфорта','Производительность ГВС по расходу и нагреву; опция предварительного подогрева с обратным трубопроводом сокращает ожидание.')],
   'Принцип пластинчатого теплообмена; для Q01, F3 и соответствующих моделей AS с пластинчатым теплообменником.')})
C['control']=(['technology/combustion-safety.html','components/control.html'],'catalog-pages/control-safety.svg',{
 'zh':('PREMIX CONTROL & SAFETY · 控制与安全','多重守护，让温暖更安心','从火焰到水温，从水路到控制，安全保护融入整机运行。',
   [('点火与火焰检测','点火建立热源，火焰检测持续反馈状态，让供气与异常保护有据可循。'),('燃气比例调节阀','随燃烧需求调节供气，配合风机组织燃空输入，在控制指令下执行开闭。'),('温度探头','感知水温变化，支持温度调节与限温保护，让舒适有温度，也有边界。'),('水压与水路监测','关注水压与水路状态，配合缺水、水流及泄压保护，让水循环得到持续守护。'),('电子控制器','协调燃烧、水泵与模式切换；按型号选配Wi-Fi远控、分区联控，拓展日常便利。'),('整机保护协同','燃烧、排烟、水路与电气保护协同响应，为日常使用建立多层防护。')],
   '控制与保护原理示意；防冻须满足规定的供电、供气及水路条件，具体保护按型号说明书。'),
 'en':('PREMIX CONTROL & SAFETY','Layered protection for warmer peace of mind','From flame to water temperature, from water circuit to control — safety protection is built into whole-unit operation.',
   [('Ignition and flame detection','Ignition establishes the heat source; flame detection continuously reports state so gas supply and fault protection act on evidence.'),('Gas proportional valve','Modulates gas supply with combustion demand, working with the fan to organise gas–air input and open/close on control command.'),('Temperature sensors','Sense water-temperature change for regulation and high-limit protection — comfort with boundaries.'),('Pressure and circuit monitoring','Watches pressure and circuit state with low-water, flow and relief protection guarding circulation.'),('Electronic controller','Coordinates combustion, pump and mode switching; Wi-Fi remote and zone control optional by model.'),('Whole-unit protection in concert','Combustion, exhaust, water-circuit and electrical protection respond together in multiple layers.')],
   'Control and protection principle; frost protection requires specified power, gas and water-circuit conditions — see the model manual.'),
 'ru':('УПРАВЛЕНИЕ И БЕЗОПАСНОСТЬ','Многоуровневая защита для тёплого спокойствия','От пламени до температуры воды, от водяного контура до управления — защита встроена в работу котла.',
   [('Розжиг и контроль пламени','Розжиг создаёт источник тепла; контроль пламени постоянно сообщает состояние для подачи газа и защиты.'),('Газовый пропорциональный клапан','Регулирует подачу газа по потребности горения вместе с вентилятором по командам управления.'),('Датчики температуры','Отслеживают температуру воды для регулирования и ограничения — комфорт с границами.'),('Давление и контур','Контроль давления и состояния контура с защитой от недостатка воды, потока и сброса давления.'),('Электронный контроллер','Координирует горение, насос и режимы; Wi-Fi и зональное управление — опция по модели.'),('Защита в комплексе','Горение, выброс, водяной контур и электрическая защита реагируют вместе.')],
   'Принцип управления и защиты; защита от замерзания требует заданных условий питания, газа и контура — см. инструкцию модели.')})
for key,(targets,img,langs) in C.items():
    for lang in LANGS:
        e,h,lead,items,note=langs[lang]
        for rel in targets:
            insert(lang,rel,f'v19-{key}',sec(lang,rel,f'v19-{key}',e,h,lead,img,items,note))
# core components: existing images grid on components.html
COMP=[('fan','燃烧风机','Combustion fan','Вентилятор горения','组织燃烧所需气流，与供气和主控协同，让稳定燃烧从气流开始。','Organises combustion airflow with gas supply and main control — stable combustion starts with airflow.','Организует поток воздуха для горения вместе с подачей газа и управлением.'),
('condensing-exchanger','全预混冷凝热交换器','Fully premixed condensing heat exchanger','Конденсационный теплообменник полного смешения','预混燃烧与冷凝换热一体，回收烟气余热。','Premixed combustion and condensing exchange in one unit, recovering flue-gas heat.','Горение полного смешения и конденсационный теплообмен в одном узле.'),
('pump','循环水泵','Circulation pump','Циркуляционный насос','推动热水克服管路阻力，把热量送到末端；匹配流量与扬程，让循环更从容。','Pushes hot water against circuit resistance to the emitters; matched flow and head for calm circulation.','Преодолевает сопротивление контура и несёт тепло к приборам; расход и напор согласованы.'),
('expansion-vessel','膨胀罐','Expansion vessel','Расширительный бак','以弹性容积缓冲循环水受热膨胀，帮助水路应对温度变化带来的压力波动。','Elastic volume buffers thermal expansion of circulating water against pressure swings.','Упругий объём компенсирует тепловое расширение воды и колебания давления.'),
('gas-valve','燃气比例阀','Gas proportional valve','Газовый пропорциональный клапан','随燃烧需求调节供气，配合风机组织燃空输入。','Modulates gas with combustion demand, organising gas–air input with the fan.','Регулирует газ по потребности горения вместе с вентилятором.'),
('burner','燃烧器火排','Burner','Горелка','均匀布火、稳定燃烧，是常规机型的热源核心。','Even flame distribution and stable combustion — the heat-source core of conventional models.','Равномерное пламя и стабильное горение — ядро обычных моделей.')]
for lang in LANGS:
    p=prefix(lang,'components.html'); li={'zh':1,'en':2,'ru':3}[lang]; di={'zh':4,'en':5,'ru':6}[lang]
    head={'zh':('CORE COMPONENT TECHNOLOGY · 核心部件','精于部件，成就整机品质','送风、预混、循环与控制环环相扣，为长久舒适打好基础。部件功能与外形示意；具体品牌、规格及连接方式以实际供货配置为准。'),
          'en':('CORE COMPONENT TECHNOLOGY','Mastery of components makes whole-unit quality','Air supply, premixing, circulation and control interlock for lasting comfort. Component function and appearance illustrated; brand, specification and connections follow actual supply configuration.'),
          'ru':('ТЕХНОЛОГИЯ КЛЮЧЕВЫХ КОМПОНЕНТОВ','Мастерство компонентов — качество котла','Подача воздуха, смешение, циркуляция и управление взаимосвязаны для долгого комфорта. Функция и внешний вид показаны схематично; бренд, спецификация и подключения — по фактической поставке.')}[lang]
    cards=''.join(f'<div><img src="{p}assets/img/components-codex/{c[0]}.svg" alt="{c[li]}" style="width:100%;border-radius:12px;background:#F4F6F8"><h3>{i+1:02d} {c[li]}</h3><p>{c[di]}</p></div>' for i,c in enumerate(COMP))
    html=(f'<section class="sec" id="v19-core"><div class="wrap"><div class="eyebrow">{head[0]}</div><h2>{head[1]}</h2><p class="lead">{head[2]}</p>'
          f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:24px;margin-top:28px">{cards}</div></div></section>')
    insert(lang,'components.html','v19-core',html)
# desktop premix exchanger on component page
for lang in LANGS:
    rel='components/condensing-exchanger.html';p=prefix(lang,rel)
    t={'zh':('全预混冷凝热交换器','桌面实拍图：不锈钢波纹管束与铸造端盖，燃烧室接口、进出水口与冷凝水排水口齐全。预混燃烧释放的热量经金属换热面传给循环水，低温回水进一步回收烟气潜热。'),
       'en':('Fully premixed condensing heat exchanger','Desktop photo: stainless corrugated tube bundle with cast end covers — combustion-chamber port, water in/out and condensate drain. Heat from premixed combustion passes through metal surfaces to circulating water; low return temperature recovers latent flue-gas heat.'),
       'ru':('Конденсационный теплообменник полного смешения','Фото с рабочего стола: пучок гофрированных труб из нержавеющей стали с литыми крышками — порт камеры сгорания, вход/выход воды и дренаж конденсата. Тепло горения передаётся воде; низкая обратка возвращает скрытую теплоту.')}[lang]
    html=(f'<section class="sec" id="v19-desktop-exchanger"><div class="wrap"><h2>{t[0]}</h2><p class="lead">{t[1]}</p>'
          f'<img src="{p}assets/img/components-codex/condensing-exchanger.svg" alt="{t[0]}" style="width:100%;max-width:720px;border-radius:14px;margin-top:24px"></div></section>')
    insert(lang,rel,'v19-desktop-exchanger',html)
# product params F3 / premix 40kW
def table(rows):
    return '<table class="spec">'+''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a,b in rows)+'</table>'
PARAMS={
 'products/c7.html':{
  'zh':('F3 二次冷凝 · 实力参数，一目了然','二次冷凝换热：主换热之后继续回收烟气热量，为采暖增添一道热回收环节。采暖热水，一机兼顾：板式换热连接采暖与生活热水，分路传热，温暖各有所需。多档功率，灵活配套：20–40kW覆盖选择。40kW高功率配置可选，搭配10L膨胀水箱，为较高热负荷项目提供更宽的选择。',
    [('供货功率','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('换热方案','大气式燃烧 + 二次冷凝 + 板换'),('24/28kW冷凝热输出','24.8 / 28.5 kW（50/30°C）'),('24/28kW热水能力','10 / 11.7 kg/min，ΔT25K'),('40kW膨胀水箱','10 L'),('40kW机身尺寸','740×560×300 mm（原厂平台）'),('热效率','104%')]),
  'en':('F3 secondary condensing · Specifications at a glance','Secondary condensing exchange recovers flue-gas heat after main exchange. Heating and hot water in one unit: plate exchange links heating and domestic water with separated heat paths. Multiple powers, flexible matching: 20–40 kW. The 40 kW high-power option with 10 L expansion vessel widens choice for higher heat loads.',
    [('Available powers','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('Exchange scheme','Atmospheric combustion + secondary condensing + plate exchange'),('24/28 kW condensing output','24.8 / 28.5 kW (50/30 °C)'),('24/28 kW hot-water capacity','10 / 11.7 kg/min, ΔT25K'),('40 kW expansion vessel','10 L'),('40 kW dimensions','740×560×300 mm (factory platform)'),('Thermal efficiency','104%')]),
  'ru':('F3 вторичная конденсация · Характеристики','Вторичная конденсация возвращает тепло дымовых газов после основного теплообмена. Отопление и горячая вода в одном котле через пластинчатый теплообменник. Мощности 20–40 кВт. Вариант 40 кВт с расширительным баком 10 л — для больших нагрузок.',
    [('Доступные мощности','20 / 24 / 26 / 28 / 32 / 36 / 40 кВт'),('Схема теплообмена','Атмосферное горение + вторичная конденсация + пластинчатый теплообменник'),('Конденсационная мощность 24/28 кВт','24,8 / 28,5 кВт (50/30 °C)'),('ГВС 24/28 кВт','10 / 11,7 кг/мин, ΔT25K'),('Расширительный бак 40 кВт','10 л'),('Габариты 40 кВт','740×560×300 мм (заводская платформа)'),('Тепловой КПД','104%')])},
 'products/c9-pro.html':{
  'zh':('Q01 全预混冷凝 · 实力参数，一目了然','全预混冷凝：预混燃烧与冷凝回收协同，把更多可用热量留给居家生活。热水舒适，分路传热：循环水与生活水隔板传热，让采暖、沐浴与厨房共享温暖。温度与运行，轻松掌握：温度、燃烧与保护协同工作，一体面板让日常操作更直观。40kW高功率选择，承接更高采暖负荷。',
    [('供货功率','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('换热方案','全预混冷凝 + 板式生活热水'),('24/28/32kW热水率','10 / 11.8 / 13.4 kg/min，ΔT30K'),('24/28/32kW膨胀箱','5 / 5 / 7 L'),('采暖温度','散热器30–80°C；地暖30–60°C'),('最高采暖水压','0.3 MPa'),('热效率','108%')]),
  'en':('Q01 fully premixed condensing · Specifications at a glance','Full premix condensing: premixed combustion and condensing recovery keep more usable heat at home. Comfortable hot water with separated paths: circulation and domestic water exchange through plates for heating, shower and kitchen. Temperature and operation in hand: temperature, combustion and protection work together behind one panel. The 40 kW option carries higher heating loads.',
    [('Available powers','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('Exchange scheme','Fully premixed condensing + plate domestic hot water'),('24/28/32 kW hot-water rate','10 / 11.8 / 13.4 kg/min, ΔT30K'),('24/28/32 kW expansion vessel','5 / 5 / 7 L'),('Heating temperature','Radiators 30–80 °C; underfloor 30–60 °C'),('Max heating pressure','0.3 MPa'),('Thermal efficiency','108%')]),
  'ru':('Q01 полное смешение · Характеристики','Конденсация полного смешения: горение и рекуперация сохраняют больше тепла дома. Комфортное ГВС с разделёнными контурами через пластины. Температура и работа под контролем одной панели. Вариант 40 кВт для больших нагрузок.',
    [('Доступные мощности','20 / 24 / 26 / 28 / 32 / 36 / 40 кВт'),('Схема теплообмена','Конденсация полного смешения + пластинчатое ГВС'),('ГВС 24/28/32 кВт','10 / 11,8 / 13,4 кг/мин, ΔT30K'),('Расширительный бак 24/28/32 кВт','5 / 5 / 7 л'),('Температура отопления','Радиаторы 30–80 °C; тёплый пол 30–60 °C'),('Макс. давление отопления','0,3 МПа'),('Тепловой КПД','108%')])}}
for rel,langs in PARAMS.items():
    for lang in LANGS:
        h,lead,rows=langs[lang]
        html=f'<section class="sec" id="v19-params"><div class="wrap"><h2>{h}</h2><p class="lead">{lead}</p>{table(rows)}</div></section>'
        insert(lang,rel,'v19-params',html)
open('/tmp/v19-changed.txt','w').write('\n'.join(sorted(changed)))
print('changed',len(changed))
for c in sorted(changed): print(c)
