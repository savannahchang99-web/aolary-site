#!/usr/bin/env python3
# v75: recommended-product images per application (not all Q01)
# home-heating Q01 keep; hot-water F3; radiators AS18; commercial M6 large unit; cold-climate 6HP heat pump
import os
CHANGES = {
 'hot-water': ('catalog-hd/f3.svg', {
   '': ('Q01 24/28/32 kW: 10/11.8/13.4 kg/min at ΔT30K',
        'F3 secondary-condensing combi boiler — heating and domestic hot water in one unit'),
   'zh/': ('Q01 24/28/32kW产热水10/11.8/13.4 kg/min（ΔT30K）',
           'F3 二次冷凝双功能机，采暖与生活热水一体'),
   'ru/': ('Q01 24/28/32 кВт: 10/11,8/13,4 кг/мин при ΔT30K',
           'F3 — вторичная конденсация, двухконтурный котёл: отопление и горячая вода в одном агрегате')}),
 'radiators': ('catalog-hd/max-as18.svg', {
   '': ('A Series / C7 / Q01, thermostatic radiator valves for zoning',
        'AS16 / AS18 wall-hung boilers, thermostatic radiator valves for zoning'),
   'zh/': ('A系列 / C7 / Q01均可，恒温阀分区',
           'AS16 / AS18 壁挂炉，恒温阀分区控制'),
   'ru/': ('Серия A / C7 / Q01, термостатические клапаны по зонам',
           'Настенные котлы AS16 / AS18, термостатические клапаны по зонам')}),
 'commercial': ('catalog-hd/as01-a.svg', {}),  # M6 large commercial unit image (same as M6 product page)
 'cold-climate': ('heat-pump/hp-6-v2.svg', {}),  # 6HP inverter heat pump
}
paths=[]
for page,(img,texts) in CHANGES.items():
    for lang in ['','zh/','ru/']:
        p=f'{lang}solutions/{page}.html'
        s=open(p,encoding='utf-8').read(); orig=s
        assert 'catalog-hd/q01.svg' in s, p
        s=s.replace('catalog-hd/q01.svg', img)
        if lang in texts:
            old,new=texts[lang]
            assert old in s, (p,old)
            s=s.replace(old,new)
        assert s!=orig and 'catalog-hd/q01.svg' not in s
        open(p,'w',encoding='utf-8').write(s)
        paths.append(p); print(p,'->',img)
open('/tmp/v75-paths.txt','wb').write(b'\0'.join(x.encode() for x in paths+[ 'build-v75.py']))
print(len(paths),'files')
