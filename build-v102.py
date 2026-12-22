#!/usr/bin/env python3
"""v102: brand story full text on About (factory) page zh/en/ru.
Source: workspace/user/files/aolary-brand-story-claude-v2-2026-12-09.md (zh/en verbatim, ru translated)."""
import os
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)

ZH = ('品牌故事', '温暖由“芯”，智启未来', [
 ('来路', '奥岚瑞 Aolary 在佛山高明工业区，是一家做热能设备的制造企业。2013 年起，我们从燃气壁挂炉做起，后来产品线延伸到电壁挂炉和空气源热泵。研发、制造、品质管理放在同一个体系里完成。这样的出身，决定了我们做事的顺序：先把东西做好，再谈别的。'),
 ('做法', '奥岚瑞信奉“品质立企、效率致远”，走的是“制造＋创新”两条腿。一条腿是制造：不断优化生产流程，提升产品一致性，用成熟产线和专业质检，把年产几十万台整机的能力做得稳。另一条腿是创新：在全预混冷凝、低氮燃烧、恒温控制这些方向上做产品。对我们来说，制造不只是生产，更是对产品性能、工艺细节和用户体验的把控。品牌商、贸易商、工程公司来找我们做 OEM/ODM，我们给出的是稳定、高质、可定制的合作。稳扎稳打，是我们认定的底子。'),
 ('相信什么', '奥岚瑞相信“极简·科技·绿色”。一台炉子不必靠复杂来显得高级，少一点多余，反而更踏实，所以我们说：少即是温暖。我们选科技蓝作为品牌的颜色，它代表科技、环保、专业与信赖。外表是冷静的蓝，温暖在“芯”里：在燃烧的效率里，在温度的稳定里，在每一处工艺细节里。'),
 ('去向', '今天，奥岚瑞的产品已远销中亚、中东及欧美市场。我们的使命，是用先进科技与绿色能源，驱动全球家庭与建筑实现高效节能的热能解决方案，构建舒适、安全、可持续的未来生活方式。我们的愿景，是成为引领全球热能家电行业高端化、智能化、绿色化转型的先锋品牌。路还很长，我们一步一步做。'),
], '让温暖，更有未来。温暖由“芯”，智启未来。')
EN = ('Brand Story', 'Smart Warmth, Future Ready.', [
 ('Where we come from', 'Aolary is based in the Gaoming industrial district of Foshan, and we make thermal equipment. We began with gas wall-hung boilers in 2013, and the range has since grown to include electric wall-hung boilers and air-source heat pumps. R&amp;D, manufacturing and quality control run inside one system. That origin shapes how we work: get the product right first, and talk about the rest afterwards.'),
 ('How we work', 'Our guiding principle is “quality builds the company, efficiency takes it far”, and we pursue it through two drivers: manufacturing and innovation. On the manufacturing side, we keep refining our production processes and improving consistency, so that a mature production line and professional quality inspection can deliver hundreds of thousands of complete units a year reliably. On the innovation side, we develop products around fully premixed condensing, low-NOx combustion and precise temperature control. For us, manufacturing is more than production. It is close control over performance, craftsmanship and the user’s experience. Brands, traders and engineering contractors come to us for OEM and ODM work, and what we offer them is stable, high-quality, customizable cooperation. Steady, careful progress is the foundation we trust.'),
 ('What we believe', 'Aolary believes in “minimal, smart, green”. A boiler doesn’t need complexity to feel premium; take away what is unnecessary and it becomes more dependable. That is why we say: less is warmth. Our brand color is a tech blue, standing for technology, environmental care, professionalism and trust. The exterior is a calm, cool blue, and the warmth sits at the core: in combustion efficiency, in temperature stability, in every detail of the build.'),
 ('Where we are heading', 'Aolary products are now sold in Central Asia, the Middle East, Europe and North America. Our mission is to empower global homes and buildings with smart, energy-efficient thermal solutions, creating a future that is comfortable, safe and sustainable. Our vision is to become a global leader in premium, intelligent and eco-conscious thermal appliances. The road is long, and we take it one step at a time.'),
], 'Let warmth have a future. Smart Warmth, Future Ready.')
RU = ('История бренда', 'Тепло изнутри, умное будущее.', [
 ('Откуда мы', 'Aolary находится в промышленном районе Гаомин города Фошань и производит тепловое оборудование. Мы начали с газовых настенных котлов в 2013 году, позже линейка расширилась электрическими настенными котлами и воздушными тепловыми насосами. Разработка, производство и контроль качества работают в одной системе. Такое происхождение определяет наш порядок работы: сначала сделать продукт хорошо, потом говорить об остальном.'),
 ('Как мы работаем', 'Наш принцип — «качество строит компанию, эффективность ведёт далеко», и мы идём двумя путями: производство и инновации. В производстве мы постоянно совершенствуем процессы и повышаем стабильность, чтобы зрелая производственная линия и профессиональный контроль качества надёжно давали сотни тысяч готовых изделий в год. В инновациях мы развиваем продукты в направлениях полного предварительного смешения и конденсации, низкоэмиссионного горения и точного контроля температуры. Для нас производство — это больше, чем выпуск продукции. Это тщательный контроль характеристик, деталей工藝 и опыта пользователя. Бренды, торговые компании и инженерные подрядчики обращаются к нам за OEM и ODM, и мы предлагаем стабильное, качественное и настраиваемое сотрудничество. Уверенное, аккуратное движение — основа, которой мы доверяем.'),
 ('Во что мы верим', 'Aolary верит в «минимализм, технологии, экологичность». Котлу не нужна сложность, чтобы выглядеть премиально; уберите лишнее — и он станет надёжнее. Поэтому мы говорим: меньше — значит теплее. Наш фирменный цвет — технологичный синий, символ технологий, заботы об окружающей среде, профессионализма и доверия. Снаружи — спокойный холодный синий, а тепло — внутри: в эффективности горения, в стабильности температуры, в каждой детали изготовления.'),
 ('Куда мы идём', 'Сегодня продукция Aolary продаётся в Центральной Азии, на Ближнем Востоке, в Европе и Северной Америке. Наша миссия — давать домам и зданиям по всему миру умные, энергоэффективные тепловые решения и создавать комфортное, безопасное и устойчивое будущее. Наше видение — стать мировым лидером в премиальной, интеллектуальной и экологичной тепловой технике. Дорога длинная, и мы идём по ней шаг за шагом.'),
], 'Пусть у тепла будет будущее. Тепло изнутри, умное будущее.')
# fix stray characters
RU = (RU[0], RU[1], [(h, t.replace('деталей工藝', 'деталей изготовления')) for h, t in RU[2]], RU[3])

for path, (title, slogan, secs, ending) in [('zh/factory.html', ZH), ('factory.html', EN), ('ru/factory.html', RU)]:
    s = open(path).read()
    if 'brand-story' in s:
        print(path, 'already'); continue
    body = ''.join(f'<h3>{h}</h3><p>{t}</p>' for h, t in secs)
    section = (f'<section class="brand-story"><div class="wrap"><h2>{title}</h2>'
               f'<p class="sub"><b>{slogan}</b></p>{body}<p><b>{ending}</b></p></div></section>')
    s = s.replace('<footer>', section + '<footer>', 1)
    open(path, 'w').write(s); print(path, len(s))
