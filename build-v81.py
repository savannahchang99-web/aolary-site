#!/usr/bin/env python3
# v81 F3 secondary-condensing content (rewritten from Savannah's pages, no CCC/cert numbers, no Fosiera)
import re
DATA={
 '':dict(h='F3 Secondary Condensing — One More Heat-Exchange Stage, Recovering Waste Heat',
   p='On an atmospheric combustion base, a secondary condensing exchanger keeps using recoverable heat from the flue gas; the plate-exchanger domestic hot water structure lets one unit serve both daily needs.',
   stats='24 / 28 kW rated heat input · 10 / 11.7 kg/min domestic hot water at ΔT25K',
   feats=[('Flue-gas heat reuse','Recovered waste heat; effect depends on operating conditions.'),
          ('Plate-exchanger hot water','Two separated water circuits transfer heat for domestic hot water.'),
          ('Controls to order','ECO / Wi-Fi options confirmed by configuration.')],
   home_h='One Unit, Connected to Home Comfort',
   home_p='Heating circuit: boiler supply → underfloor / radiators → boiler return. Domestic hot water: mains → plate exchanger → tap. Match heat load first, confirm installation conditions, then commission professionally.',
   cap1='Secondary condensing core detail',cap2='Heat source, underfloor / radiators and domestic hot water in one home'),
 'zh/':dict(h='F3 二次冷凝——多一道换热，回收余热',
   p='在大气式燃烧基础上增加二次冷凝换热，继续利用烟气中的可回收热量；板换式生活热水结构，让一台设备服务两类日常需求。',
   stats='24 / 28 kW 额定热输入 · 生活热水 10 / 11.7 kg/min（ΔT25K）',
   feats=[('烟气余热再利用','回收烟气余热，效果与运行工况相关。'),
          ('板换式生活热水','两侧水路分隔传热，为生活热水提供热量。'),
          ('控制按需求选择','ECO、Wi-Fi 功能按配置确认。')],
   home_h='一台设备，连接家庭舒适',
   home_p='两类水路分开理解——采暖循环：锅炉供水 → 地暖/散热器 → 锅炉回水；生活热水：自来水 → 板换生活热水侧 → 用水点。先匹配热需求，再确认安装条件，最后完成专业调试。',
   cap1='二次冷凝部件核心细节',cap2='热源设备、地暖/散热器与生活热水在同一家庭空间'),
 'ru/':dict(h='F3, вторичная конденсация — ещё одна ступень теплообмена, возврат тепла',
   p='На базе атмосферного горения вторичный конденсационный теплообменник продолжает использовать тепло дымовых газов; пластинчатый теплообменник горячей воды позволяет одному агрегату закрывать обе повседневные задачи.',
   stats='24 / 28 кВт номинальная тепловая мощность · горячая вода 10 / 11,7 кг/мин при ΔT25K',
   feats=[('Возврат тепла дымовых газов','Эффект зависит от условий эксплуатации.'),
          ('Горячая вода через пластинчатый теплообменник','Два разделённых контура передают тепло для горячей воды.'),
          ('Управление по заказу','Опции ECO / Wi-Fi подтверждаются по конфигурации.')],
   home_h='Один агрегат — комфорт всего дома',
   home_p='Контур отопления: подача котла → тёплый пол / радиаторы → обратка котла. Горячая вода: водопровод → пластинчатый теплообменник → точка водоразбора. Сначала тепловая нагрузка, затем условия монтажа и профессиональный пусконаладочный контроль.',
   cap1='Ключевая деталь вторичной конденсации',cap2='Источник тепла, тёплый пол / радиаторы и горячая вода в одном доме'),
}
paths=[]
for lang,d in DATA.items():
  for page in ['technology/secondary-condensing.html','products/c7.html']:
    p=lang+page; s=open(p,encoding='utf-8').read()
    if 'f3-secondary-core' in s: print(p,'already'); continue
    pre='../' if lang=='' else '../../'
    feats=''.join(f'<div class="partner-pillar"><h3>{t}</h3><p>{x}</p></div>' for t,x in d['feats'])
    sec=(f'<section class="sec f3-secondary"><div class="wrap">'
         f'<h2>{d["h"]}</h2><p class="sub">{d["p"]}</p><p class="sub"><b>{d["stats"]}</b></p>'
         f'<figure class="premix-hero-fig"><img src="{pre}assets/img/tech/f3-secondary-core.svg" alt="{d["cap1"]}" loading="lazy" style="max-width:420px;margin:0 auto"><figcaption>{d["cap1"]}</figcaption></figure>'
         f'<div class="partner-pillars">{feats}</div>'
         f'<h2 style="margin-top:44px">{d["home_h"]}</h2><p class="sub">{d["home_p"]}</p>'
         f'<figure class="premix-hero-fig"><img src="{pre}assets/img/scene/home-comfort-cutaway.svg" alt="{d["cap2"]}" loading="lazy"><figcaption>{d["cap2"]}</figcaption></figure>'
         f'</div></section>')
    if '</main>' in s: s=s.replace('</main>',sec+'</main>',1)
    elif '<footer' in s: s=s.replace('<footer',sec+'<footer',1)
    else: raise AssertionError(p)
    # ensure css v79 (partner-pillars styles) on these pages
    s=re.sub(r'styles\.css\?v=\d+','styles.css?v=79',s)
    open(p,'w',encoding='utf-8').write(s); paths.append(p); print(p,'inserted')
open('/tmp/v81-paths.txt','wb').write(b'\0'.join(x.encode() for x in paths+['assets/img/tech/f3-secondary-core.svg','assets/img/scene/home-comfort-cutaway.svg','build-v81.py'])+b'\0')
