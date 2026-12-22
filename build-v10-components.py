#!/usr/bin/env python3
"""V10: Codex accessory promo images from Mac 阿里巴巴 folder -> components centre.
Selected (clean no-text originals from each 1688 accessory folder):
 burner, gas-valve PCV-B01, pump, main heat exchanger, plate exchanger,
 condensing exchanger, fan YS-BBGL35D, expansion vessel 6L (label blurred).
Chinese-text posters not used on en/ru/zh (text would mismatch language);
clean product originals used instead. No invented parameters.
"""
import base64, io, os, re
from PIL import Image, ImageFilter

ROOT = os.path.expanduser('~/workspace/business/aolary-site-new')
HOME = os.path.expanduser('~')
SRC = {
 'burner': 'uploads/319D7701-96EA-43E4-9D85-4DA99EF2F7ED/hero.png',
 'gas-valve': 'uploads/0BA3D3A2-0E60-426C-8E8F-6FD5E0ECF2D3/front.jpg',
 'pump': 'uploads/2A6793BF-008D-492C-B8AB-F89FCC4F9E37/hero.png',
 'heat-exchanger': 'uploads/D89F0B7E-3D23-4455-A3AE-0189C96257C2/base-01.png',
 'plate-exchanger': 'uploads/92585621-5B8D-4505-95DC-84E005CBAF9E/hero.png',
 'condensing-exchanger': 'uploads/13C42F8D-CDD6-4E40-97E7-DDF29D8E6EF0/hero.png',
 'fan': 'uploads/1AD0C682-3F25-49CF-B04F-D748034A31A6/front.jpg',
 'expansion-vessel': 'uploads/562A4D76-8521-46B7-BDCF-515E3FE548A2/product.jpg',
}
# label blur boxes (relative coords) - remove third-party brand on nameplate
BLUR = {
 'expansion-vessel': [(0.42, 0.16, 0.60, 0.24)],   # HUILI nameplate
 'fan': [(0.405, 0.12, 0.505, 0.235)],
 'gas-valve': [(0.60, 0.28, 0.72, 0.50)],
}
outdir = os.path.join(ROOT, 'assets/img/components-codex')
os.makedirs(outdir, exist_ok=True)
for slug, rel in SRC.items():
    im = Image.open(os.path.join(HOME, rel)).convert('RGB')
    w, h = im.size
    for (x0, y0, x1, y1) in BLUR.get(slug, []):
        box = (int(w*x0), int(h*y0), int(w*x1), int(h*y1))
        im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(18)), box)
    # square centre crop for uniform cards, keep product
    s = min(w, h)
    im = im.crop(((w-s)//2, (h-s)//2, (w+s)//2, (h+s)//2)).resize((1000, 1000), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'WEBP', quality=82)
    b64 = base64.b64encode(buf.getvalue()).decode()
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000" viewBox="0 0 1000 1000">'
           f'<image width="1000" height="1000" href="data:image/webp;base64,{b64}"/></svg>')
    open(os.path.join(outdir, slug + '.svg'), 'w').write(svg)
    im.save(os.path.join(outdir, slug + '.jpg'), quality=88)
    print(slug, len(svg)//1024, 'KB svg')

# slug, system, name, desc per language
COMPS = {
 'en': ('', [
  ('burner','Combustion system','Burners & fire rows','Multi-row fire-hole structure, material, flame distribution, applicable gas category and heat-load range — confirmed per model.'),
  ('gas-valve','Combustion system','Gas proportional valves','PCV-B01 proportional control valve assembly. Flow regulation, inlet/outlet pressure, sealing and control signal confirmed per model.'),
  ('fan','Combustion system','Combustion fans','YS-BBGL35D centrifugal blower assembly. Air volume, static pressure, speed range and control signal; variable-speed fan on condensing models.'),
  ('heat-exchanger','Heat-transfer system','Main heat exchangers','Fin-tube primary exchangers: material, heat-transfer area, pressure rating, connections and flow resistance per model.'),
  ('plate-exchanger','Heat-transfer system','Plate heat exchangers','Brazed plate exchangers for domestic hot water: plate count, material, connections, capacity and pressure drop per model.'),
  ('condensing-exchanger','Heat-transfer system','Condensing heat exchangers','Full-premix condensing exchanger modules: structure, material, corrosion resistance and matching boiler model confirmed before supply.'),
  ('pump','Hydraulic system','Circulation pumps','Circulation pump assemblies, two styles available. Head–flow curve, power, control mode and connections confirmed per model.'),
  ('expansion-vessel','Hydraulic system','Expansion vessels','6 L round expansion vessel for heating-system pressure buffering. Pre-charge pressure, connection and dimensions confirmed per model.'),
  ('control','Control system','Control systems','Control boards, sensors and Wi-Fi control on Q01; inputs, outputs and diagnostics per configuration.'),
 ]),
 'ru': ('ru/', [
  ('burner','Система сгорания','Горелки и огневые ряды','Многорядная структура огневых отверстий, материал, распределение пламени, категория газа и диапазон тепловой нагрузки — по модели.'),
  ('gas-valve','Система сгорания','Газовые пропорциональные клапаны','Пропорциональный клапан PCV-B01. Регулирование расхода, давление, герметичность и управляющий сигнал — по модели.'),
  ('fan','Система сгорания','Вентиляторы сгорания','Центробежный вентилятор YS-BBGL35D. Расход воздуха, статическое давление, обороты и управляющий сигнал; на конденсационных моделях — с регулируемой скоростью.'),
  ('heat-exchanger','Система теплообмена','Основные теплообменники','Первичные теплообменники с оребрением: материал, площадь теплообмена, давление, подключения и сопротивление потоку по модели.'),
  ('plate-exchanger','Система теплообмена','Пластинчатые теплообменники','Паяные пластинчатые теплообменники ГВС: число пластин, материал, подключения, мощность и перепад давления по модели.'),
  ('condensing-exchanger','Система теплообмена','Конденсационные теплообменники','Модули для котлов с полным предварительным смешением: конструкция, материал, коррозионная стойкость и модель котла подтверждаются до поставки.'),
  ('pump','Гидравлическая система','Циркуляционные насосы','Циркуляционные насосы, два исполнения. Кривая напор–расход, мощность, управление и подключения — по модели.'),
  ('expansion-vessel','Гидравлическая система','Расширительные баки','Круглый расширительный бак 6 л для компенсации давления в системе отопления. Давление предварительной зарядки, подключение и размеры — по модели.'),
  ('control','Система управления','Системы управления','Платы управления, датчики и Wi-Fi на Q01; входы, выходы и диагностика по конфигурации.'),
 ]),
 'zh': ('zh/', [
  ('burner','燃烧系统','燃烧器与火排','多排火孔结构、材料、火焰分布、适用燃气类别与热负荷范围——按型号确认。'),
  ('gas-valve','燃烧系统','燃气比例阀','PCV-B01 比例控制阀总成。流量调节、进出口压力、密封与控制信号按型号确认。'),
  ('fan','燃烧系统','燃烧风机','YS-BBGL35D 离心风机总成。风量、静压、转速范围与控制信号；冷凝机型为变频风机。'),
  ('heat-exchanger','换热系统','主换热器','翅片管式主换热器：材料、换热面积、耐压、接口与流阻按型号确认。'),
  ('plate-exchanger','换热系统','板式换热器','生活热水钎焊板式换热器：板片数量、材料、接口、换热能力与压降按型号确认。'),
  ('condensing-exchanger','换热系统','冷凝热交换器','全预混冷凝热交换模块：结构、材料、耐腐蚀性与适配整机型号供货前确认。'),
  ('pump','水力系统','循环水泵','循环水泵总成，两种款式可选。扬程—流量曲线、功率、控制方式与接口按型号确认。'),
  ('expansion-vessel','水力系统','膨胀水箱','6L 圆形膨胀水箱，用于采暖系统压力缓冲。预充压力、接口与尺寸按型号确认。'),
  ('control','控制系统','控制系统','控制板、传感器与 Q01 的 Wi-Fi 控制；输入、输出与诊断按配置确认。'),
 ]),
}
IMG = {s: f'components-codex/{s}.svg' for s in SRC}
IMG['control'] = 'mac-hd/inspection.svg'

for lang, (d, comps) in COMPS.items():
    pre = '../' if d else ''
    # components centre: replace cards grid
    p = os.path.join(ROOT, d, 'components.html'); h = open(p).read()
    cards = ''.join(
        f'<a class="card" href="components/{s}.html"><div class="ph"><img src="{pre}assets/img/{IMG[s]}" alt="Aolary {n}" loading="lazy"></div>'
        f'<div class="bd"><div class="tag">{sys}</div><h3>{n}</h3><p>{desc}</p><span class="more">→</span></div></a>'
        for s, sys, n, desc in comps)
    h2 = re.sub(r'<div class="cards three">.*?</div></div></section>', f'<div class="cards three">{cards}</div></div></section>', h, count=1, flags=re.S)
    pass  # idempotent
    open(p, 'w').write(h2)
    # detail pages: update existing image + title/desc; create new from heat-exchanger template
    tmpl = open(os.path.join(ROOT, d, 'components/heat-exchanger.html')).read()
    for s, sys, n, desc in comps:
        dp = os.path.join(ROOT, d, f'components/{s}.html')
        if os.path.exists(dp):
            dh = open(dp).read()
            dh = re.sub(r'<div class="pimg"><img src="[^"]*" alt="[^"]*"></div>',
                        f'<div class="pimg"><img src="{pre}../assets/img/{IMG[s]}" alt="Aolary {n}"></div>', dh, count=1)
            dh = re.sub(r'<div class="tag">[^<]*</div><h1 class="h1">[^<]*</h1><p class="sub">[^<]*</p>',
                        f'<div class="tag">{sys}</div><h1 class="h1">{n}</h1><p class="sub">{desc}</p>', dh, count=1)
            dh = re.sub(r'(<h3>[^<]*</h3><p class="note">)[^<]*(</p>)', rf'\g<1>{desc}\g<2>', dh, count=1)
            dh = re.sub(r'<title>[^<]*</title>', f'<title>{n} | Aolary</title>', dh, count=1)
        else:
            dh = tmpl
            dh = re.sub(r'<div class="pimg"><img src="[^"]*" alt="[^"]*"></div>',
                        f'<div class="pimg"><img src="{pre}../assets/img/{IMG[s]}" alt="Aolary {n}"></div>', dh, count=1)
            dh = re.sub(r'<div class="tag">[^<]*</div><h1 class="h1">[^<]*</h1><p class="sub">[^<]*</p>',
                        f'<div class="tag">{sys}</div><h1 class="h1">{n}</h1><p class="sub">{desc}</p>', dh, count=1)
            dh = re.sub(r'(<h3>[^<]*</h3><p class="note">)[^<]*(</p>)', rf'\g<1>{desc}\g<2>', dh, count=1)
            dh = re.sub(r'<title>[^<]*</title>', f'<title>{n} | Aolary</title>', dh, count=1)
            dh = re.sub(r'subject=[^"]*"', f'subject={n}"', dh, count=1)
        open(dp, 'w').write(dh)
    print(lang, 'components updated', len(comps))

# sitemap: add new component urls
sp = os.path.join(ROOT, 'sitemap.xml'); sm = open(sp).read()
for d in ['', 'ru/', 'zh/']:
    for s in ['plate-exchanger', 'condensing-exchanger', 'expansion-vessel']:
        url = f'https://aolarytech.com/{d}components/{s}.html'
        if url not in sm:
            sm = sm.replace('</urlset>', f'<url><loc>{url}</loc></url>\n</urlset>')
open(sp, 'w').write(sm)
print('sitemap ok')
