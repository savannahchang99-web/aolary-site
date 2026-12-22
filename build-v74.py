#!/usr/bin/env python3
# v74: carousel to top + enlarged; factory-strength gallery; core-tech cards with images;
# cooperation main image fixed EN/RU. Includes undeployed v73 (hero-bright + cooperation).
import re, sys

DATA = {
 'index.html': dict(p='', lang='en',
   factory_h='Factory Strength You Can See',
   factory_sub='Manufacturing in Foshan since 2013 · 10,000+ m² factory · hundreds of thousands of units a year · every unit tested before dispatch.',
   caps=['Assembly line — boilers built station by station','Quality control — every unit tested','Warehouse, packing & container loading','Our Foshan factory'],
   aux=['Full-premix condensing · unit & internals','Condensing exchanger internals','Secondary condensing · unit & internals'],
   core_h='Core Technology',
   core_sub='Combustion, heat transfer, hydraulics and intelligent control — tap a card to see how it works, with real internal images.',
   core=[('technology/full-premix.html','assets/img/tech/premix-principle.svg','Combustion','Full-premix: gas and air mix before burning, for cleaner, steadier flame.'),
         ('technology/condensing.html','assets/img/premix-exchanger-internal.svg','Heat Transfer','Condensing recovery captures latent heat from flue gas.'),
         ('technology.html','assets/img/annotated/hydraulic-en-real-v2.svg','Hydraulics','GRUNDFOS pump and hydraulic system for stable circulation.'),
         ('technology.html','assets/img/control-real.svg','Intelligent Control','Precise temperature control to ±0.5°C, simple to use.')]),
 'zh/index.html': dict(p='../', lang='zh',
   factory_h='工厂实力，看得见',
   factory_sub='2013 年起佛山制造 · 10,000+㎡厂房 · 年产几十万台 · 每台出厂前逐台检测。',
   caps=['流水线全景——逐站装配','品质控制——逐台检测','仓库包装与装柜','佛山工厂'],
   aux=['全预混冷凝 · 整机与内部','冷凝换热器内部','二次冷凝 · 整机与内部'],
   core_h='核心技术',
   core_sub='燃烧、热传递、水力与智能控制——点卡片看工作原理与真实内部图。',
   core=[('technology/full-premix.html','../assets/img/tech/premix-principle.svg','燃烧','全预混燃烧：燃气与空气先混合再燃烧，火焰更稳更干净。'),
         ('technology/condensing.html','../assets/img/premix-exchanger-internal.svg','热传递','冷凝回收烟气潜热，把热量用足。'),
         ('technology.html','../assets/img/annotated/hydraulic-zh-real-v2.svg','水力','格兰富水泵与水力系统，循环稳定。'),
         ('technology.html','../assets/img/control-real.svg','智能控制','精准控温 ±0.5°C，操作简单。')]),
 'ru/index.html': dict(p='../', lang='ru',
   factory_h='Сила завода — наглядно',
   factory_sub='Производство в Фошане с 2013 года · завод 10 000+ м² · сотни тысяч котлов в год · каждый котёл проверяется перед отгрузкой.',
   caps=['Конвейер — сборка по станциям','Контроль качества — проверка каждого котла','Склад, упаковка и загрузка контейнеров','Наш завод в Фошане'],
   aux=['Полное смешение · котёл и начинка','Внутри конденсационного теплообменника','Вторичная конденсация · котёл и начинка'],
   core_h='Ключевые технологии',
   core_sub='Горение, теплопередача, гидравлика и интеллектуальное управление — нажмите карточку, чтобы увидеть принцип и реальную начинку.',
   core=[('technology/full-premix.html','../assets/img/tech/premix-principle.svg','Горение','Полное предварительное смешение газа и воздуха — чистое и стабильное пламя.'),
         ('technology/condensing.html','../assets/img/premix-exchanger-internal.svg','Теплопередача','Конденсация возвращает скрытую теплоту дымовых газов.'),
         ('technology.html','../assets/img/annotated/hydraulic-ru-real-v2.svg','Гидравлика','Насос GRUNDFOS и гидравлика для стабильной циркуляции.'),
         ('technology.html','../assets/img/control-real.svg','Управление','Точность температуры ±0,5°C, простое управление.')]),
}

def factory_section(d):
    p=d['p']; c=d['caps']; a=d['aux']
    main=[('factory.html',f'{p}assets/img/production-line-v2.svg',c[0],'factory-main'),
          ('factory.html',f'{p}assets/img/catalog-pages/qc-testing.svg',c[1],''),
          ('factory.html',f'{p}assets/img/warehouse-packaging-v2.svg',c[2],''),
          ('factory.html',f'{p}assets/img/factory-aolary.svg',c[3],'')]
    aux=[('technology/full-premix.html',f'{p}assets/img/catalog-pages/premix-whole-internal.svg',a[0]),
         ('technology/condensing.html',f'{p}assets/img/premix-exchanger-internal.svg',a[1]),
         ('technology/condensing.html',f'{p}assets/img/catalog-pages/secondary-whole-internal.svg',a[2])]
    figs=''.join(f'<a class="factory-fig {cls}" href="{h}"><figure><img src="{src}" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></figure></a>' for h,src,cap,cls in main)
    auxfigs=''.join(f'<a class="factory-fig aux" href="{h}"><figure><img src="{src}" alt="{cap}" loading="lazy"><figcaption>{cap}</figcaption></figure></a>' for h,src,cap in aux)
    return (f'<section class="sec catalog-gallery-v37"><div class="wrap">'
            f'<h2>{d["factory_h"]}</h2><p class="sub">{d["factory_sub"]}</p>'
            f'<div class="factory-grid">{figs}</div>'
            f'<div class="factory-aux">{auxfigs}</div>'
            f'</div></section>')

def core_section(d):
    cards=''.join(
      f'<a class="feat core-card" href="{h}"><img src="{src}" alt="{t}" loading="lazy"><h3>{t} →</h3><p>{desc}</p></a>'
      for h,src,t,desc in d['core'])
    return (f'<section class="sec core-tech"><div class="wrap">'
            f'<h2>{d["core_h"]}</h2><p class="sub">{d["core_sub"]}</p>'
            f'<div class="core-grid">{cards}</div></div></section>')

for path,d in DATA.items():
    s=open(path,encoding='utf-8').read()
    orig=s
    # 1) cooperation main image EN / RU (before factory section reuses warehouse img)
    s=s.replace('src="assets/img/warehouse-packaging-v2.svg" alt="Commercial partnerships"',
                'src="assets/img/scene-gen/cooperation.svg" alt="Commercial partnerships"')
    if 'Коммерческое сотрудничество</h2><p' in s:
        s=s.replace('Коммерческое сотрудничество</h2><p',
          'Коммерческое сотрудничество</h2><figure class="secfig"><img class="round" src="../assets/img/scene-gen/cooperation.svg" alt="Коммерческое сотрудничество" loading="lazy" style="width:100%;max-width:860px;border-radius:14px;display:block;margin:18px auto"></figure><p',1)
    # 2) factory gallery replace
    s2,n=re.subn(r'<section class="sec catalog-gallery-v37">.*?</section>', lambda m: factory_section(d), s, count=1, flags=re.S)
    assert n==1, (path,'factory',n); s=s2
    # 3) core tech replace: section containing core heading
    pat=r'<section class="sec"><div class="wrap"><h2>'+re.escape(d['core_h'])+r'</h2>.*?</section>'
    s2,n=re.subn(pat, lambda m: core_section(d), s, count=1, flags=re.S)
    assert n==1, (path,'core',n); s=s2
    # 4) swap hero and carousel -> carousel first under nav
    mh=re.search(r'<section class="hero scene-product">.*?</section>',s,re.S)
    mc=re.search(r'<section class="warm-carousel".*?</section>',s,re.S)
    assert mh and mc and mh.start()<mc.start(), (path,'order')
    s=s[:mh.start()]+mc.group(0)+mh.group(0)+s[mc.end():]
    # 5) css version bump
    s=s.replace('styles.css?v=73','styles.css?v=74')
    assert s!=orig
    open(path,'w',encoding='utf-8').write(s)
    print(path,'ok carousel<hero:',s.find('warm-carousel')<s.find('hero scene-product'),
          'cooperation:',s.count('cooperation.svg'),'core-card:',s.count('core-card'),
          'factory-main:',s.count('factory-main'),'hero-bright:',s.count('hero-bright'))

css=open('assets/css/styles.css',encoding='utf-8').read()
if 'v74 carousel top' not in css:
    css+="""
/* v74 carousel top + enlarged; factory strength; core tech cards */
.warm-carousel{width:min(1320px,calc(100% - 32px));max-width:1320px;margin:18px auto 10px}
.warm-carousel .slide img{height:560px!important}
.hero{padding-top:44px!important}
.factory-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:22px}
.factory-fig{display:block;text-decoration:none}
.factory-fig figure{margin:0}
.factory-fig img{width:100%;height:230px;object-fit:cover;border-radius:14px;display:block;background:#F4F6F8}
.factory-fig.factory-main{grid-column:span 3}
.factory-fig.factory-main img{height:440px}
.factory-fig figcaption{color:#64748B;font-size:15px;text-align:center;margin-top:8px}
.factory-aux{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:18px}
.factory-aux .factory-fig img{height:170px;object-fit:contain}
.core-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;margin-top:22px}
.core-tech .core-card{display:block;text-decoration:none;padding:0!important;background:transparent!important}
.core-tech .core-card img{width:100%;height:200px!important;object-fit:cover!important;border-radius:14px;display:block;background:#F4F6F8;margin-bottom:12px}
.core-tech .core-card h3{margin:0 0 6px}
.core-tech .core-card p{color:#64748B;margin:0;line-height:1.55}
@media(max-width:900px){.core-grid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:700px){.warm-carousel{width:calc(100% - 24px);margin:12px auto 6px}.warm-carousel .slide img{height:340px!important}.factory-grid,.factory-aux{grid-template-columns:1fr}.factory-fig.factory-main{grid-column:span 1}.factory-fig.factory-main img{height:280px}.factory-fig img{height:210px}.core-grid{grid-template-columns:1fr}.core-tech .core-card img{height:190px!important}}
"""
    open('assets/css/styles.css','w',encoding='utf-8').write(css)
    print('css v74 appended')
else:
    print('css v74 already present')
