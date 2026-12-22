import re
css=open('assets/css/styles.css').read()
if '.comp6' not in css:
 open('assets/css/styles.css','a').write('\n.comp6{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.comp6 .card img{width:100%;height:220px;object-fit:cover;display:block}.comp6 .bd{padding:18px}@media(max-width:900px){.comp6{grid-template-columns:1fr 1fr}}@media(max-width:560px){.comp6{grid-template-columns:1fr}}\n')
items=[
 ('heat-exchanger','assets/img/components-codex/heat-exchanger.svg',{'en':('Main Heat Exchanger','Copper fin-tube exchanger transfers burner heat to the heating circuit.'),'zh':('主换热器','铜翅片管换热器，把燃烧热量传给采暖回路。'),'ru':('Главный теплообменник','Медный ребристый теплообменник передаёт тепло в контур отопления.')}),
 ('pump','assets/img/components-codex/pump.svg',{'en':('Circulation Pump','GRUNDFOS pump drives heating water through radiators and underfloor loops.'),'zh':('循环水泵','格兰富水泵驱动采暖水流经暖气片与地暖回路。'),'ru':('Циркуляционный насос','Насос GRUNDFOS гонит воду через радиаторы и тёплый пол.')}),
 ('gas-valve','assets/img/components-codex/gas-valve.svg',{'en':('Gas Proportional Valve','Meters gas in proportion to load for stable, low-NOx combustion.'),'zh':('燃气比例阀','按负荷比例计量燃气，燃烧稳定、低氮。'),'ru':('Газовый пропорциональный клапан','Дозирует газ по нагрузке для стабильного горения с низким NOx.')}),
 ('fan','assets/img/components-codex/fan.svg',{'en':('Fan','Variable-speed fan supplies combustion air and clears flue gas safely.'),'zh':('风机','变频风机供给燃烧空气，安全排出烟气。'),'ru':('Вентилятор','Вентилятор с регулируемой скоростью подаёт воздух и удаляет дымовые газы.')}),
 ('plate-exchanger','assets/img/components-codex/plate-exchanger.svg',{'en':('Plate Heat Exchanger','Instant domestic hot water, separated from the heating circuit.'),'zh':('板式换热器','即时生活热水，与采暖回路分离。'),'ru':('Пластинчатый теплообменник','Мгновенная горячая вода, отделённая от контура отопления.')}),
 ('condensing-exchanger','assets/img/premix-exchanger-internal.svg',{'en':('Condensing Heat Exchanger','Recovers latent heat from flue gas for up to 108% LHV efficiency.'),'zh':('冷凝换热器','回收烟气潜热，热效率达 108%（LHV）。'),'ru':('Конденсационный теплообменник','Возвращает скрытую теплоту дымовых газов — до 108% LHV.')}),
]
heads={'en':('Precision in Every Component.','Measured data · verified components · model-specific conditions — every figure checked before we quote.','View →'),
'zh':('每一个部件，都精密。','实测参数 · 核实部件 · 按机型工况确认——报价前逐项核对，所见即所得。','查看 →'),
'ru':('Точность в каждом компоненте.','Измеренные данные · проверенные компоненты · условия конкретной модели — каждая цифра проверяется перед предложением.','Смотреть →')}
for path,pre,lang in [('index.html','','en'),('zh/index.html','../','zh'),('ru/index.html','../','ru')]:
 s=open(path).read(); h,sub,view=heads[lang]
 cards=''.join(f'<a class="card" href="{pre}{lang+"/" if lang!="en" else ""}components/{slug}.html"><img src="{pre}{img}" alt="{t[lang][0]}" loading="lazy"><div class="bd"><h3>{t[lang][0]}</h3><p>{t[lang][1]}</p><span class="more">{view}</span></div></a>' for slug,img,t in items)
 new=f'<section class="sec alt"><div class="wrap"><h2>{h}</h2><p class="sub techsub">{sub}</p><div class="comp6">{cards}</div></div></section>'
 s2=re.sub(r'<section class="sec alt"><div class="wrap"><h2>(?:Precision in Every Component\.|每一个配件，都精密。|Точность в каждом компоненте\.)</h2>.*?</section>',new,s,count=1,flags=re.S)
 assert s2!=s,path
 open(path,'w').write(s2); print(path)
