#!/usr/bin/env python3
# v79 cooperation section in Savannah's layout: partnership photo, 3 pillars, 01-04
import re
DATA={
 'index.html':dict(p='',link='dealers.html',h='Grow the Warmth Business with Aolary',
   pillars=[('Product Matrix','Multiple technology routes · wide power range'),
            ('Manufacturing Support','R&D and production · volume supply'),
            ('Service Coordination','Technical support · long-term partnership')],
   items=[('01','Channel Partnership, Rich Selection','From multiple product series to wide power configurations, we support market development with products, materials and training.'),
          ('02','Project Coordination, Moving Together','Around heat load, terminals and site conditions, we connect product supply with technical matching.'),
          ('03','Brand Customization, Shared Value','OEM / ODM cooperation connects brand needs — appearance, functions and samples assessed together.'),
          ('04','Manufacturing Support, Built for the Long Term','Samples, configurations and orders connected, with manufacturing and service supporting long-term cooperation.')]),
 'zh/index.html':dict(p='../',link='../zh/dealers.html',h='携手奥岚瑞，共拓温暖事业',
   pillars=[('产品矩阵','多技术路线 · 多功率选择'),
            ('制造配套','研发制造 · 批量供货'),
            ('服务协同','技术支持 · 长期合作')],
   items=[('01','渠道合作，丰富选品','从多系列产品到多功率配置，以产品、资料与培训支持市场开拓。'),
          ('02','工程配套，协同推进','围绕热负荷、末端及现场条件，衔接产品供货与技术配合。'),
          ('03','品牌定制，共创价值','以 OEM / ODM 合作连接品牌需求，协同评估外观、功能与样机。'),
          ('04','制造支撑，面向长期','把样机、配置与订单衔接起来，以制造与服务支持长期合作。')]),
 'ru/index.html':dict(p='../',link='../ru/dealers.html',h='Развивайте тепловой бизнес вместе с Aolary',
   pillars=[('Продуктовая матрица','Несколько технологий · широкий диапазон мощности'),
            ('Производственная поддержка','Разработка и производство · серийные поставки'),
            ('Сервисная координация','Техническая поддержка · долгосрочное партнёрство')],
   items=[('01','Канальное партнёрство, богатый выбор','От нескольких серий до широкого диапазона мощности — поддерживаем развитие рынка продукцией, материалами и обучением.'),
          ('02','Проектная координация, движение вместе','С учётом тепловой нагрузки, терминалов и условий объекта соединяем поставки с техническим подбором.'),
          ('03','Брендовая кастомизация, общая ценность','OEM / ODM соединяет потребности бренда — внешний вид, функции и образцы оцениваем вместе.'),
          ('04','Производственная поддержка на долгую перспективу','Образцы, конфигурации и заказы связаны, производство и сервис поддерживают долгое сотрудничество.')]),
}
for path,d in DATA.items():
    s=open(path,encoding='utf-8').read()
    pillars=''.join(f'<div class="partner-pillar"><h3>{t}</h3><p>{x}</p></div>' for t,x in d['pillars'])
    items=''.join(f'<a class="partner-item" href="{d['link']}"><span class="partner-num">{n}</span><div><h3>{t}</h3><p>{x}</p></div></a>' for n,t,x in d['items'])
    sec=(f'<section class="sec alt partner-sec"><div class="wrap">'
         f'<div class="eyebrow">PARTNERSHIP</div><h2>{d["h"]}</h2>'
         f'<img class="partner-photo" src="{d["p"]}assets/img/scene-gen/partnership.svg" alt="{d["h"]}" loading="lazy">'
         f'<div class="partner-pillars">{pillars}</div>'
         f'<div class="partner-grid">{items}</div>'
         f'</div></section>')
    # replace cooperation section: sec alt containing cooperation.svg main figure
    pat=r'<section class="sec alt"><div class="wrap"><h2>[^<]*(?:Commercial partnerships|商业合作|Коммерческое сотрудничество)</h2>.*?</section>'
    s2,n=re.subn(pat,lambda m:sec,s,count=1,flags=re.S)
    assert n==1,(path,n)
    s=s2.replace('styles.css?v=78','styles.css?v=79')
    open(path,'w',encoding='utf-8').write(s)
    print(path,'partner-sec',s.count('partner-sec'),'pillars',s.count('partner-pillar'),'items',s.count('partner-item'))
css=open('assets/css/styles.css',encoding='utf-8').read()
if 'v79 partnership layout' not in css:
    css+="""
/* v79 partnership layout */
.partner-sec .eyebrow{color:#004986;letter-spacing:.18em;font-weight:600}
.partner-photo{width:100%;display:block;border-radius:16px;margin:22px 0 8px}
.partner-pillars{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;padding:26px 0;border-bottom:1px solid #DCE3E9}
.partner-pillar h3{color:#004986;font-size:26px;margin:0 0 8px}
.partner-pillar p{color:#475569;margin:0}
.partner-grid{display:grid;grid-template-columns:1fr 1fr;gap:34px 48px;padding-top:34px}
.partner-item{display:flex;gap:20px;text-decoration:none;color:inherit}
.partner-num{color:#004986;font-size:30px;font-weight:700;line-height:1.1}
.partner-item h3{margin:2px 0 10px;font-size:21px}
.partner-item p{color:#475569;margin:0;line-height:1.65}
@media(max-width:700px){.partner-pillars,.partner-grid{grid-template-columns:1fr}.partner-pillar h3{font-size:22px}}
"""
    open('assets/css/styles.css','w',encoding='utf-8').write(css); print('css v79')
