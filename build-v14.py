#!/usr/bin/env python3
"""V14: no AI images in product/component pages (real/catalog/Codex originals), catalog params from 2026 vertical brochure, hero blend."""
import base64, glob, io, os, re
from PIL import Image
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
changed=set()

def svg_embed(im, out, quality=84):
    buf=io.BytesIO(); im.convert('RGB').save(buf,'WEBP',quality=quality)
    b64=base64.b64encode(buf.getvalue()).decode()
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" href="data:image/webp;base64,{b64}"/></svg>'
    open(out,'w').write(svg); changed.add(out); print(out,len(svg)//1024,'KB')

# Control system real image: crop Q01 real display/control area from catalog extraction
q=Image.open('assets/img/catalog-hd/q01.webp').convert('RGB')
W,H=q.size
crop=q.crop((int(W*0.18),int(H*0.62),int(W*0.82),int(H*0.92)))
svg_embed(crop,'assets/img/control-display.svg')

css=open('assets/css/styles.css').read()
if 'V14 hero blend' not in css:
    open('assets/css/styles.css','w').write(css+"\n/* V14 hero blend */\n.hero-visual img,.hero-product{mix-blend-mode:multiply}\n")
    changed.add('assets/css/styles.css')

# Replace AI-looking images in product/component/support contexts with real/catalog/Codex
for f in glob.glob('**/*.html',recursive=True):
    if f.startswith('shots'): continue
    s=open(f,encoding='utf-8',errors='ignore').read(); o=s
    s=s.replace('assets/img/control-board.svg','assets/img/control-display.svg')
    if 'support' in f:
        s=s.replace('assets/img/internal-layout.svg','assets/img/mac-hd/burner.svg')
        s=s.replace('assets/img/internal-condensing.svg','assets/img/mac-hd/exchanger.svg')
        s=s.replace('assets/img/components.svg','assets/img/mac-hd/pump.svg')
    if s!=o: open(f,'w',encoding='utf-8').write(s); changed.add(f)

# Catalog parameters (2026 vertical brochure / product-params-from-catalog.md), efficiency per agreed figures
PARAMS={
'a-series':{
'en':[('Models','L1PB20 / 24 / 26 / 28 / 32 / 36 / 40'),('Rated heat input','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('Min heat input','7.2 / 7.4 / 8.4 / 9.6 / 10.8 / 12 kW (by model)'),('Max heating output','17.9 / 21.1 / 22.2 / 24.7 / 28.2 / 31.7 / 35.2 kW'),('Thermal efficiency','95%'),('Reference heating area','80–100 / 100–130 / 130–160 / 160–190 / 190–240 / 240–300 / 300–350 m²'),('Expansion vessel','6 / 6 / 6 / 8 / 8 / 10 L (by model)'),('DHW rate ΔT30K','8.3 / 10 / 11 / 11.7 / 13.3 / 15 / 17.7 kg/min'),('Dimensions','740×400×300 mm (20–28 kW); 740×460×320 (32/36); 780×540×345 (40)'),('Net weight','33–47 kg by model'),('Heating / DHW temperature','Radiators 30–80 °C, underfloor 30–60 °C; DHW 30–60 °C'),('Power / protection','AC220V/50Hz/110W · IPX4 · Class I'),('Connections','Heating 3/4 · DHW 1/2 · Gas 3/4'),('Standard','GB25034-2020')],
'ru':[('Модели','L1PB20 / 24 / 26 / 28 / 32 / 36 / 40'),('Номинальная тепловая нагрузка','20 / 24 / 26 / 28 / 32 / 36 / 40 кВт'),('Мин. тепловая нагрузка','7,2 / 7,4 / 8,4 / 9,6 / 10,8 / 12 кВт (по модели)'),('Макс. теплопроизводительность','17,9 / 21,1 / 22,2 / 24,7 / 28,2 / 31,7 / 35,2 кВт'),('Тепловой КПД','95%'),('Справочная площадь отопления','80–100 / 100–130 / 130–160 / 160–190 / 190–240 / 240–300 / 300–350 м²'),('Расширительный бак','6 / 6 / 6 / 8 / 8 / 10 л (по модели)'),('Производительность ГВС ΔT30K','8,3 / 10 / 11 / 11,7 / 13,3 / 15 / 17,7 кг/мин'),('Габариты','740×400×300 мм (20–28 кВт); 740×460×320 (32/36); 780×540×345 (40)'),('Масса','33–47 кг по модели'),('Температура отопления / ГВС','Радиаторы 30–80 °C, тёплый пол 30–60 °C; ГВС 30–60 °C'),('Питание / защита','AC220V/50Hz/110W · IPX4 · класс I'),('Подключения','Отопление 3/4 · ГВС 1/2 · Газ 3/4'),('Стандарт','GB25034-2020')],
'zh':[('型号','L1PB20 / 24 / 26 / 28 / 32 / 36 / 40'),('额定热输入','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('最小热输入','7.2 / 7.4 / 8.4 / 9.6 / 10.8 / 12 kW（按型号）'),('最高供暖热输出','17.9 / 21.1 / 22.2 / 24.7 / 28.2 / 31.7 / 35.2 kW'),('热效率','95%'),('参考供暖面积','80–100 / 100–130 / 130–160 / 160–190 / 190–240 / 240–300 / 300–350 ㎡'),('膨胀水箱','6 / 6 / 6 / 8 / 8 / 10 L（按型号）'),('产热水率 ΔT30K','8.3 / 10 / 11 / 11.7 / 13.3 / 15 / 17.7 kg/min'),('外形尺寸','740×400×300 mm（20–28kW）；740×460×320（32/36）；780×540×345（40）'),('净重','33–47 kg（按型号）'),('采暖/热水温度','暖气片30–80℃、地暖30–60℃；热水30–60℃'),('电源/防护','AC220V/50Hz/110W · IPX4 · I级'),('接口','采暖3/4 · 热水1/2 · 燃气3/4'),('执行标准','GB25034-2020')]},
'c7':{
'en':[('Models','LL1PBD20 / 24 / 26 / 28 / 32 / 36 / 40'),('Rated heat input','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('Min heat input','6 / 7.2 / 7.6 / 8 / 9.6 / 10.2 / 11 kW'),('Heating output 80/60 °C','19.5 / 23.5 / 24.8 / 27.6 / 28.2 / 29.6 / 33.4 kW (max)'),('Heating output 50/30 °C','20.3 / 24.8 / 25.2 / 28.5 / 29.2 / 30.8 / 34.8 kW (max)'),('Thermal efficiency','104% (LHV, condensing)'),('Reference heating area','80–100 to 300–350 m² by model'),('Expansion vessel','6 / 6 / 6 / 6 / 8 / 8 / 10 L'),('DHW rate ΔT30K','9 / 10 / 11 / 13.3 / 14.5 / 16.8 kg/min (by model)'),('Dimensions','740×430×300 mm (20–28 kW) to 740×560×300 (40)'),('Net weight','40–50 kg by model'),('Power / protection','AC220V/50Hz/110W · IPX4 · Class I'),('Connections','Heating 3/4 · DHW 1/2 · Gas 3/4'),('Standard','GB25034-2020')],
'ru':[('Модели','LL1PBD20 / 24 / 26 / 28 / 32 / 36 / 40'),('Номинальная тепловая нагрузка','20 / 24 / 26 / 28 / 32 / 36 / 40 кВт'),('Мин. тепловая нагрузка','6 / 7,2 / 7,6 / 8 / 9,6 / 10,2 / 11 кВт'),('Теплопроизводительность 80/60 °C','19,5 / 23,5 / 24,8 / 27,6 / 28,2 / 29,6 / 33,4 кВт (макс.)'),('Теплопроизводительность 50/30 °C','20,3 / 24,8 / 25,2 / 28,5 / 29,2 / 30,8 / 34,8 кВт (макс.)'),('Тепловой КПД','104% (по низшей теплоте, конденсационный)'),('Справочная площадь отопления','от 80–100 до 300–350 м² по модели'),('Расширительный бак','6 / 6 / 6 / 6 / 8 / 8 / 10 л'),('Производительность ГВС ΔT30K','9 / 10 / 11 / 13,3 / 14,5 / 16,8 кг/мин (по модели)'),('Габариты','740×430×300 мм (20–28 кВт) до 740×560×300 (40)'),('Масса','40–50 кг по модели'),('Питание / защита','AC220V/50Hz/110W · IPX4 · класс I'),('Подключения','Отопление 3/4 · ГВС 1/2 · Газ 3/4'),('Стандарт','GB25034-2020')],
'zh':[('型号','LL1PBD20 / 24 / 26 / 28 / 32 / 36 / 40'),('额定热输入','20 / 24 / 26 / 28 / 32 / 36 / 40 kW'),('最小热输入','6 / 7.2 / 7.6 / 8 / 9.6 / 10.2 / 11 kW'),('供暖热输出 80/60℃','19.5 / 23.5 / 24.8 / 27.6 / 28.2 / 29.6 / 33.4 kW（最高）'),('供暖热输出 50/30℃','20.3 / 24.8 / 25.2 / 28.5 / 29.2 / 30.8 / 34.8 kW（最高）'),('热效率','104%（低位发热量，冷凝）'),('参考供暖面积','80–100至300–350 ㎡（按型号）'),('膨胀水箱','6 / 6 / 6 / 6 / 8 / 8 / 10 L'),('产热水率 ΔT30K','9 / 10 / 11 / 13.3 / 14.5 / 16.8 kg/min（按型号）'),('外形尺寸','740×430×300 mm（20–28kW）至740×560×300（40）'),('净重','40–50 kg（按型号）'),('电源/防护','AC220V/50Hz/110W · IPX4 · I级'),('接口','采暖3/4 · 热水1/2 · 燃气3/4'),('执行标准','GB25034-2020')]},
'c9-pro':{
'en':[('Models','LL1GBQ24 / LL1GBQ28 / LL1GBQ32'),('Rated heat input','24 / 28 / 32 kW'),('Thermal efficiency','108% (LHV, full-premix condensing)'),('Reference heating area','80–150 / 150–190 / 190–230 m²'),('Expansion vessel','5 / 5 / 7 L'),('DHW rate ΔT30K','10 / 11.8 / 13.4 kg/min'),('Heating / DHW temperature','Radiators 30–80 °C, underfloor 30–60 °C; DHW 30–60 °C'),('Gas pressure','Natural gas 1500–3000 Pa'),('Max heating pressure','0.3 MPa'),('DHW pressure','0.02–0.6 MPa'),('Power / protection','AC220V/50Hz/110W · IPX4 · Class I'),('Connections','Heating 3/4 · DHW 1/2 · Gas 3/4'),('Key components','Plate exchanger · proportional gas valve · variable-speed fan · GRUNDFOS pump · NOx class 5 · Wi-Fi control'),('Standard','GB25034-2020')],
'ru':[('Модели','LL1GBQ24 / LL1GBQ28 / LL1GBQ32'),('Номинальная тепловая нагрузка','24 / 28 / 32 кВт'),('Тепловой КПД','108% (по низшей теплоте, полное предварительное смешение)'),('Справочная площадь отопления','80–150 / 150–190 / 190–230 м²'),('Расширительный бак','5 / 5 / 7 л'),('Производительность ГВС ΔT30K','10 / 11,8 / 13,4 кг/мин'),('Температура отопления / ГВС','Радиаторы 30–80 °C, тёплый пол 30–60 °C; ГВС 30–60 °C'),('Давление газа','Природный газ 1500–3000 Па'),('Макс. давление отопления','0,3 МПа'),('Давление ГВС','0,02–0,6 МПа'),('Питание / защита','AC220V/50Hz/110W · IPX4 · класс I'),('Подключения','Отопление 3/4 · ГВС 1/2 · Газ 3/4'),('Ключевые компоненты','Пластинчатый теплообменник · пропорциональный газовый клапан · вентилятор с регулируемой скоростью · насос GRUNDFOS · класс NOx 5 · управление Wi-Fi'),('Стандарт','GB25034-2020')],
'zh':[('型号','LL1GBQ24 / LL1GBQ28 / LL1GBQ32'),('额定热输入','24 / 28 / 32 kW'),('热效率','108%（低位发热量，全预混冷凝）'),('参考供暖面积','80–150 / 150–190 / 190–230 ㎡'),('膨胀水箱','5 / 5 / 7 L'),('产热水率 ΔT30K','10 / 11.8 / 13.4 kg/min'),('采暖/热水温度','暖气片30–80℃、地暖30–60℃；热水30–60℃'),('燃气压力','天然气1500–3000 Pa'),('采暖最高水压','0.3 MPa'),('生活热水水压','0.02–0.6 MPa'),('电源/防护','AC220V/50Hz/110W · IPX4 · I级'),('接口','采暖3/4 · 热水1/2 · 燃气3/4'),('核心配置','板式换热器 · 比例阀 · 变频风机 · 格兰富水泵 · 5级NOx · Wi-Fi智控'),('执行标准','GB25034-2020')]},
'm6':{
'en':[('Models','L1PB50 / L1PB60 / L1PB65'),('Rated heat input','50 / 60 / 65 kW'),('Min heat input','15 / 17.8 / 19.1 kW'),('Max heating output','44.5 / 53 / 56 kW'),('Thermal efficiency','95%'),('Reference heating area','350–400 / 400–450 / 450–500 m²'),('Expansion vessel','12 L'),('DHW rate ΔT30K','19.5 / 22 / 23 kg/min'),('Dimensions','800×650×365 mm (50); 800×750×365 (60/65)'),('Net weight','65 / 72 / 72 kg'),('Power / protection','AC220V/50Hz/300W · IPX4 · Class I'),('Configuration','Dual circulation pumps · dual fans')],
'ru':[('Модели','L1PB50 / L1PB60 / L1PB65'),('Номинальная тепловая нагрузка','50 / 60 / 65 кВт'),('Мин. тепловая нагрузка','15 / 17,8 / 19,1 кВт'),('Макс. теплопроизводительность','44,5 / 53 / 56 кВт'),('Тепловой КПД','95%'),('Справочная площадь отопления','350–400 / 400–450 / 450–500 м²'),('Расширительный бак','12 л'),('Производительность ГВС ΔT30K','19,5 / 22 / 23 кг/мин'),('Габариты','800×650×365 мм (50); 800×750×365 (60/65)'),('Масса','65 / 72 / 72 кг'),('Питание / защита','AC220V/50Hz/300W · IPX4 · класс I'),('Конфигурация','Два циркуляционных насоса · два вентилятора')],
'zh':[('型号','L1PB50 / L1PB60 / L1PB65'),('额定热输入','50 / 60 / 65 kW'),('最小热输入','15 / 17.8 / 19.1 kW'),('最高供暖热输出','44.5 / 53 / 56 kW'),('热效率','95%'),('参考供暖面积','350–400 / 400–450 / 450–500 ㎡'),('膨胀水箱','12 L'),('产热水率 ΔT30K','19.5 / 22 / 23 kg/min'),('外形尺寸','800×650×365 mm（50）；800×750×365（60/65）'),('净重','65 / 72 / 72 kg'),('电源/防护','AC220V/50Hz/300W · IPX4 · I级'),('配置','双水泵 · 双风机')]},
}
PARAMS['as19']=PARAMS['a-series']
TITLE={'en':'Catalogue parameters (2026 vertical brochure)','ru':'Параметры по каталогу (вертикальный буклет 2026)','zh':'图册参数（2026竖版宣传手册）'}
for slug,langs in PARAMS.items():
    for lang,prefix in [('en',''),('ru','ru/'),('zh','zh/')]:
        f=f'{prefix}products/{slug}.html'
        if not os.path.exists(f): print('missing',f); continue
        s=open(f,encoding='utf-8').read()
        if 'catalogue-params' in s: continue
        rows=''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k,v in langs[lang])
        block=f'<section class="sec catalogue-params"><div class="wrap"><h2>{TITLE[lang]}</h2><table class="spec">{rows}</table></div></section>'
        # insert before inquiry section or footer
        if '<section class="sec" id="inquiry">' in s:
            s=s.replace('<section class="sec" id="inquiry">',block+'<section class="sec" id="inquiry">',1)
        elif '</main>' in s:
            s=s.replace('</main>',block+'</main>',1)
        open(f,'w',encoding='utf-8').write(s); changed.add(f)
open('/tmp/v14-changed.txt','wb').write(('\0'.join(sorted(changed))+'\0').encode())
print(len(changed)); print('\n'.join(sorted(changed)))
