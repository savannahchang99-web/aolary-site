#!/usr/bin/env python3
"""V12: fix broken jpg refs (svg-embed), heat pump models from Ducati folder, image/text mismatch fixes."""
import base64, glob, io, os, re
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
changed = set()

def svg_embed(src_path, out_path, max_w=1200, quality=82):
    im = Image.open(src_path).convert('RGB')
    if im.width > max_w:
        im = im.resize((max_w, int(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'WEBP', quality=quality)
    b64 = base64.b64encode(buf.getvalue()).decode()
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" '
           f'viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" '
           f'href="data:image/webp;base64,{b64}"/></svg>')
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    open(out_path, 'w').write(svg)
    changed.add(out_path)
    print(out_path, len(svg)//1024, 'KB')
    return out_path

# 1) Broken jpg refs -> svg embeds
broken = ['internal-real','line-assembly','factory-day','testing-bench','heat-exchangers',
 'flue-gas-test','packaging','container-loading','quality-testing','boiler-room',
 'internal-layout','internal-condensing','components','control-board','production-clean']
for name in broken:
    svg_embed(f'assets/img/{name}.jpg', f'assets/img/{name}.svg')

# 2) Heat pump images from Ducati folder, Aolary logo upper 1/6 centred
os.makedirs('assets/img/heat-pump', exist_ok=True)
home = os.path.expanduser('~')
srcs = {
 'hp-5': glob.glob(home+'/uploads/*/白底图_杜卡迪5匹*.png')[0],
 'hp-6': glob.glob(home+'/uploads/*/6匹商品白底图*.png')[0],
 'hp-60': glob.glob(home+'/uploads/*/60匹商品白底图*.png')[0],
}
blue = Image.open('assets/img/aolary-wordmark-blue.png').convert('RGBA')
white = Image.open('assets/img/aolary-wordmark-white.png').convert('RGBA')
# trim transparent margins
def trim(im):
    bbox = im.split()[3].getbbox()
    return im.crop(bbox) if bbox else im
blue, white = trim(blue), trim(white)

# unit bounding boxes (fractions) measured from source images
BBOX = {'hp-5': (0.22,0.21,0.81,0.85), 'hp-6': (0.24,0.03,0.81,0.97), 'hp-60': (0.18,0.08,0.85,0.92)}
for slug, src in srcs.items():
    im = Image.open(src).convert('RGB')
    W, H = im.size
    if slug == 'hp-6':
        d = ImageDraw.Draw(im)
        panel = im.getpixel((int(W*0.72), int(H*0.60)))
        d.rectangle([int(W*0.64), int(H*0.08), int(W*0.805), int(H*0.52)], fill=panel)
    x0,y0,x1,y1 = [int(a*b) for a,b in zip(BBOX[slug],(W,H,W,H))]
    logo = white  # dark fan/coil/panel backgrounds at upper sixth
    lw = int((x1-x0) * 0.34)
    lh = int(logo.height * lw / logo.width)
    lg = logo.resize((lw, lh), Image.LANCZOS)
    cx = (x0+x1)//2 if slug != 'hp-5' else int(W*0.43)
    y = y0 + (y1-y0)//6 - lh//2
    im.paste(lg, (cx-lw//2, y), lg)
    tmp = f'/tmp/{slug}.jpg'; im.save(tmp, quality=92)
    svg_embed(tmp, f'assets/img/heat-pump/{slug}.svg', max_w=1000)
    im.save(f'shots-v11/{slug}-audit.jpg', quality=88)

# 3) Rewrite html refs + mismatch fixes
for f in glob.glob('**/*.html', recursive=True):
    if f.startswith('shots'):
        continue
    s = open(f, encoding='utf-8', errors='ignore').read()
    orig = s
    for name in broken:
        s = s.replace(f'assets/img/{name}.jpg', f'assets/img/{name}.svg')
    # homepage manufacturing: flue-gas analyser close-up -> production/testing panorama
    if os.path.basename(f) == 'index.html':
        s = s.replace('assets/img/mac-hd/inspection.svg" alt="Aolary quality testing"',
                      'assets/img/quality-testing.svg" alt="Aolary manufacturing and quality testing"')
        # heat pump card used a boiler image
        s = s.replace('assets/img/catalog-hd/as01.svg" alt="Heat Pumps"',
                      'assets/img/heat-pump/hp-5.svg" alt="Heat Pumps"')
    # control systems card/detail: analyser -> control board
    s = s.replace('assets/img/mac-hd/inspection.svg" alt="Aolary Control systems"',
                  'assets/img/control-board.svg" alt="Aolary Control systems"')
    s = s.replace('assets/img/mac-hd/inspection.svg" alt="Aolary 控制系统"',
                  'assets/img/control-board.svg" alt="Aolary 控制系统"')
    s = s.replace('assets/img/mac-hd/inspection.svg" alt="Aolary Системы управления"',
                  'assets/img/control-board.svg" alt="Aolary Системы управления"')
    # Q01 gallery view 2: analyser -> factory testing panorama
    s = s.replace('assets/img/mac-hd/inspection.svg" alt="Q01 view 2"',
                  'assets/img/quality-testing.svg" alt="Q01 view 2"')
    s = s.replace('data-src="../assets/img/mac-hd/inspection.svg"',
                  'data-src="../assets/img/quality-testing.svg"')
    s = s.replace('data-src="../../assets/img/mac-hd/inspection.svg"',
                  'data-src="../../assets/img/quality-testing.svg"')
    if s != orig:
        open(f, 'w', encoding='utf-8').write(s)
        changed.add(f)

# 4) Heat pump pages: real models + 5HP params from Ducati file (no COP invented)
HP = {
 'products/heat-pumps.html': ('../', 'en'),
 'ru/products/heat-pumps.html': ('../../', 'ru'),
 'zh/products/heat-pumps.html': ('../../', 'zh'),
}
T = {
 'en': dict(h='Air Source Heat Pumps', sub='Commercial air-source heat pump water heaters and inverter heat pumps. Parameters below are from model documentation; COP is only published with air/water temperature conditions.',
   m5='5 HP Commercial Heat Pump Water Heater', m5d='Circulating type for central hot water — hotels, schools, dormitories, bath centres.',
   m6='6 HP Inverter Heat Pump', m6d='Inverter model. Full parameter table confirmed per configuration before quotation.',
   m60='60 HP Commercial Heat Pump', m60d='Commercial engineering model. Full parameter table confirmed per project before quotation.',
   spec='5 HP technical data (from model documentation)', note='Reference water output is at rated conditions, not constant all-weather output. This is a normal-temperature circulating model (ambient −7 to 43 °C); cold-climate projects need model re-confirmation.',
   rows=[('Rated heating capacity','19.5 kW'),('Rated input power','4.6 kW'),('Max input power / current','6.8 kW / 10.8 A'),('Power supply','380V 3N~ / 50Hz'),('Reference water output','≈420 L/h (rated conditions)'),('Water temperature range','15–60 °C'),('Recommended circulation flow','≥4 m³/h'),('Refrigerant','R410A'),('Ambient range','−7 to 43 °C'),('Circulation connection','DN25 internal thread'),('Noise','≤58 dB(A)'),('Protection','IPX4'),('Dimensions','750×750×1100 mm'),('Net weight','≈130 kg'),('COP','— (published only with test conditions)')]),
 'ru': dict(h='Воздушные тепловые насосы', sub='Коммерческие воздушные тепловые насосы для горячего водоснабжения и инверторные модели. Параметры — из документации модели; COP публикуется только с условиями испытаний.',
   m5='Коммерческий тепловой насос 5 HP для ГВС', m5d='Циркуляционный тип для централизованного горячего водоснабжения — отели, школы, общежития, банные комплексы.',
   m6='Инверторный тепловой насос 6 HP', m6d='Инверторная модель. Полная таблица параметров подтверждается по конфигурации до предложения цены.',
   m60='Коммерческий тепловой насос 60 HP', m60d='Коммерческая инженерная модель. Полная таблица параметров подтверждается по проекту до предложения цены.',
   spec='Технические данные 5 HP (из документации модели)', note='Справочная производительность — при номинальных условиях, а не постоянная во всех режимах. Модель циркуляционная для умеренного климата (−7…43 °C); для холодного климата модель подтверждается отдельно.',
   rows=[('Номинальная теплопроизводительность','19,5 кВт'),('Номинальная потребляемая мощность','4,6 кВт'),('Макс. мощность / ток','6,8 кВт / 10,8 А'),('Электропитание','380V 3N~ / 50Hz'),('Справочная производительность по воде','≈420 л/ч (номинальные условия)'),('Диапазон температуры воды','15–60 °C'),('Рекомендуемый расход циркуляции','≥4 м³/ч'),('Хладагент','R410A'),('Диапазон наружной температуры','−7…43 °C'),('Подключение циркуляции','DN25, внутренняя резьба'),('Шум','≤58 дБ(A)'),('Защита','IPX4'),('Габариты','750×750×1100 мм'),('Масса','≈130 кг'),('COP','— (публикуется только с условиями испытаний)')]),
 'zh': dict(h='空气源热泵', sub='商用空气源热泵热水机与变频热泵。以下参数来自型号资料；COP仅在注明空气/水温工况时发布。',
   m5='5匹商用空气能热水机', m5d='循环式集中热水主机——酒店、学校、工厂宿舍、洗浴中心。',
   m6='6匹变频热泵', m6d='变频机型。完整参数表报价前按配置确认。',
   m60='60匹商用热泵', m60d='商用工程机型。完整参数表报价前按项目确认。',
   spec='5匹技术参数（来自型号资料）', note='参考产水量为额定工况值，非全天候恒定产水。本机为南方常温循环机（环境温度-7～43℃），严寒地区需重新确认低温机型。',
   rows=[('额定制热量','19.5 kW'),('额定输入功率','4.6 kW'),('最大输入功率/电流','6.8 kW / 10.8 A'),('电源规格','380V 3N~ / 50Hz'),('参考产水量','约420 L/h（额定工况）'),('出水温度范围','15–60℃'),('建议循环水流量','≥4 m³/h'),('制冷剂','R410A'),('适用环境温度','-7～43℃'),('循环接口','DN25内丝'),('噪声','≤58 dB(A)'),('防水等级','IPX4'),('外形尺寸','750×750×1100 mm'),('机组净重','约130 kg'),('COP','—（注明测试工况后发布）')]),
}
for path, (pre, lang) in HP.items():
    if not os.path.exists(path):
        print('missing', path); continue
    s = open(path, encoding='utf-8').read()
    t = T[lang]
    cards = ''.join(
        f'<div class="card"><div class="ph"><img src="{pre}assets/img/heat-pump/{slug}.svg" alt="Aolary {name}" loading="lazy"></div>'
        f'<div class="bd"><h3>{name}</h3><p>{desc}</p></div></div>'
        for slug, name, desc in [('hp-5', t['m5'], t['m5d']), ('hp-6', t['m6'], t['m6d']), ('hp-60', t['m60'], t['m60d'])])
    rows = ''.join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k, v in t['rows'])
    block = (f'<section class="sec top scene-product"><div class="wrap"><div class="eyebrow">AOLARY HEAT PUMP TECHNOLOGY</div>'
             f'<h1 class="h1">{t["h"]}</h1><p class="sub">{t["sub"]}</p>'
             f'<div class="cards three">{cards}</div>'
             f'<h2 style="margin-top:56px">{t["spec"]}</h2><table class="spec">{rows}</table>'
             f'<p class="note">{t["note"]}</p>'
             f'<div class="cta left"><a class="btn" href="#inquiry">Request a Quote</a></div></div></section>')
    s2 = re.sub(r'<section class="sec top scene-product">.*?</section>', block, s, count=1, flags=re.S)
    if s2 != s:
        open(path, 'w', encoding='utf-8').write(s2)
        changed.add(path)
        print('heat pump page', path)

open('/tmp/v12-changed.txt', 'w').write('\n'.join(sorted(changed)))
print('changed files:', len(changed))
