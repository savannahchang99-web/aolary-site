#!/usr/bin/env python3
# v84 P11-P16 placement with dedupe (replace same-kind, don't stack)
import re
CAP={
 '':dict(q01='Q01 full-premix unit in operation — premix gas path, combustion and condensing exchange, circulation and control.',
   f3='F3 secondary-condensing unit — secondary condenser, atmospheric combustion and main exchange, circulation pump.',
   core='Full-premix condensing core — premix combustion, heat exchange and recovery, flue and condensate discharge.',
   cond='Condensing heat exchanger — burner heat source, separated heat-transfer surface, low return temperature, condensate drainage.',
   f3int='F3 unit internals — secondary condensing exchange, combustion and main exchange zone, control system, circulation pump.',
   two='Two-stage heat recovery — main heat exchanger and secondary condensing part; flue path and heating circuit.',
   six='Six core components — combustion fan, premix duct, circulation pump, expansion vessel, condensate trap, control box.',
   plate='Plate heat exchange — primary circuit and domestic-water channels alternate; heat through plates, waters separated.',
   ctrl='Control and safety — ignition and flame detection, gas proportional valve, temperature probe, pressure monitoring, electronic controller.'),
 'zh/':dict(q01='Q01 全预混整机运行——预混气路、燃烧与冷凝换热、循环与压力管理、控制与状态反馈。',
   f3='F3 二次冷凝整机——二次冷凝器、大气式燃烧与主换热、循环水路与水泵、排烟与冷凝排水。',
   core='全预混冷凝核心——预混燃烧、换热与热回收、烟气与冷凝排放。',
   cond='冷凝热交换器——燃烧器建立热源、换热面分隔传热、低温回水利于冷凝、凝结排水独立处理。',
   f3int='F3 整机内部——二次冷凝换热、燃烧与主换热区、控制系统、循环水泵。',
   two='两级换热——主换热器与二次冷凝换热部件；烟气路径与采暖水路分开。',
   six='六大核心部件——燃烧风机、预混连接通道、循环水泵、膨胀罐、冷凝水封组件、控制盒与控制核心。',
   plate='板式换热——一次侧循环水通道与生活水侧通道交替，隔板传热、两路水保持分隔。',
   ctrl='控制与安全——点火与火焰检测、燃气比例调节阀、温度探头、水压与水路监测、电子控制器。'),
 'ru/':dict(q01='Котёл Q01 с полным смешением в работе — газовый тракт, горение и конденсационный теплообмен, циркуляция и управление.',
   f3='Котёл F3 с вторичной конденсацией — вторичный конденсатор, атмосферное горение и основной теплообмен, циркуляционный насос.',
   core='Ядро полного смешения и конденсации — горение, теплообмен и возврат тепла, отвод дымовых газов и конденсата.',
   cond='Конденсационный теплообменник — горелка, разделённая поверхность теплообмена, низкая обратка, отвод конденсата.',
   f3int='Внутреннее устройство F3 — вторичная конденсация, зона горения и основного теплообмена, управление, насос.',
   two='Двухступенчатый возврат тепла — основной теплообменник и вторичный конденсационный узел; пути дымовых газов и отопления разделены.',
   six='Шесть ключевых компонентов — вентилятор горения, канал смешения, циркуляционный насос, расширительный бак, конденсатный затвор, блок управления.',
   plate='Пластинчатый теплообмен — каналы первичного контура и горячей воды чередуются; тепло через пластины, воды разделены.',
   ctrl='Управление и безопасность — розжиг и контроль пламени, газовый клапан, датчик температуры, контроль давления, электронный контроллер.'),
}
def fig(pre,img,cap,maxw=860):
    return f'<figure class="premix-hero-fig"><img src="{pre}assets/img/tech/{img}" alt="{cap}" loading="lazy" style="max-width:{maxw}px;margin:0 auto"><figcaption>{cap}</figcaption></figure>'
def insert_before_end(s,f):
    if '</main>' in s: return s.replace('</main>',f+'</main>',1)
    return s.replace('<footer',f+'<footer',1)
def remove_fig(s,needle):
    m=re.search(r'<figure[^>]*>(?:(?!</figure>).)*'+re.escape(needle)+r'(?:(?!</figure>).)*</figure>',s,re.S)
    return (s[:m.start()]+s[m.end():]) if m else s

paths=[]
for lang,cap in CAP.items():
  pre='../' if lang=='' else '../../'
  jobs=[
   # (page, add_fig_or_None, remove_needle_or_None, replace_pair_or_None)
   ('products/c9-pro.html', fig(pre,'q01-unit-operation.svg',cap['q01'],560), 'premix-operation-annotated', None),
   ('products/c7.html', fig(pre,'f3-unit-operation.svg',cap['f3'],560)+fig(pre,'two-stage-parts.svg',cap['two']), 'boiler-living', None),
   ('technology/full-premix.html', fig(pre,'premix-core-exploded.svg',cap['core'],760), 'exchanger-exploded', None),
   ('technology/condensing.html', None, 'p11-premix-core', ('exchanger-exploded.svg','condensing-exchanger-annotated.svg')),
   ('technology/secondary-condensing.html', fig(pre,'f3-unit-internal.svg',cap['f3int'],560), 'boiler-render-internal', None),
   ('components.html', fig('' if lang=='' else '../','core-components-six.svg',cap['six'],760), None, None),
   ('components/plate-exchanger.html', None, None, ('plate-exploded.svg','plate-exchange-annotated.svg')),
   ('components/control.html', fig(pre,'control-safety-annotated.svg',cap['ctrl']), None, None),
  ]
  for page,add,remove,replace in jobs:
    p=lang+page; s=open(p,encoding='utf-8').read(); orig=s
    if replace and replace[0] in s:
        s=s.replace(replace[0],replace[1])
        # update caption/alt of replaced fig roughly: leave, captions already describe principle
    if remove: s=remove_fig(s,remove)
    if add and add.split('src="')[1].split('"')[0].split('/')[-1] not in s:
        s=insert_before_end(s,add)
    s=re.sub(r'styles\.css\?v=\d+','styles.css?v=79',s)
    if s!=orig:
        open(p,'w',encoding='utf-8').write(s); paths.append(p); print(p,'updated')
    else:
        print(p,'no change')
open('/tmp/v84-paths.txt','wb').write(b'\0'.join(x.encode() for x in paths+[
 'assets/img/tech/q01-unit-operation.svg','assets/img/tech/f3-unit-operation.svg',
 'assets/img/tech/condensing-exchanger-annotated.svg','assets/img/tech/core-components-six.svg',
 'assets/img/tech/plate-exchange-annotated.svg','assets/img/tech/control-safety-annotated.svg',
 'assets/img/tech/premix-core-exploded.svg','assets/img/tech/f3-unit-internal.svg',
 'assets/img/tech/two-stage-parts.svg','build-v84.py'])+b'\0')
