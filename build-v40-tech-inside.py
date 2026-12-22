import re
# CSS for card images
css_path='assets/css/site.css'
import glob
css_files=glob.glob('assets/css/*.css')
print(css_files)
for cf in css_files:
    s=open(cf).read()
    if 'tech4 .feat img' not in s:
        s+='\n.tech4 .feat img{width:100%;height:150px;object-fit:cover;border-radius:6px;margin-bottom:14px;display:block;background:#0C1C30}\n'
        open(cf,'w').write(s); print('css',cf)

data={
 'index.html':('','en','Technology Inside. Performance Outside.',
  'Four engineered systems, one boiler: precise combustion, efficient heat transfer, balanced hydraulics and intelligent control — designed together, tested as a whole.',
  [('01','Combustion','Full-premix and atmospheric platforms with air–gas ratio control across the modulation range: stable flame, low NOx (≤30 on full-premix), clean ignition at part load.','technology/full-premix.html','assets/img/premix-exchanger-internal.svg','Full-premix condensing heat exchanger with blue flame'),
   ('02','Heat Transfer','Condensing, plate and fin-tube exchangers recover flue-gas latent heat instead of sending it up the flue — up to 108% LHV on Q01 full-premix, 104% on F3 secondary condensing.','technology/condensing.html','assets/img/components-codex/condensing-exchanger.svg','Stainless condensing heat exchanger'),
   ('03','Hydraulics','GRUNDFOS circulation, plate-exchanger hot water and balanced flow paths: pump head matched to system resistance so radiators and underfloor loops heat evenly.','technology.html','assets/img/grundfos-pump-render.svg','GRUNDFOS circulation pump'),
   ('04','Intelligent Control','±0.5°C temperature control, load-following modulation, flame supervision and layered safety protection — diagnostics that installers can actually read.','technology.html','assets/img/control-real.svg','Boiler main control board')]),
 'zh/index.html':('../','zh','内在科技，外在性能。',
  '四个工程系统，一台壁挂炉：精准燃烧、高效传热、平衡水力、智能控制——整体设计，整机测试。',
  [('01','燃烧','全预混与大气燃烧双平台，调节范围内空燃比全程受控：火焰稳定、全预混 NOx ≤30，部分负荷点火干净利落。','technology/full-premix.html','../assets/img/premix-exchanger-internal.svg','全预混冷凝换热器蓝焰燃烧'),
   ('02','热传递','冷凝、板式与翅片管换热器回收烟气潜热，不让热量从烟囱跑掉——Q01 全预混热效率达 108%（LHV），F3 二次冷凝 104%。','technology/condensing.html','../assets/img/components-codex/condensing-exchanger.svg','不锈钢冷凝换热器'),
   ('03','水力','格兰富循环水泵、板换生活热水与平衡流道：水泵扬程与系统阻力匹配，暖气片与地暖回路均匀受热。','technology.html','../assets/img/grundfos-pump-render.svg','格兰富循环水泵'),
   ('04','智能控制','±0.5°C 恒温控制、负荷跟随调节、火焰监测与分层安全保护——安装商看得懂的故障诊断。','technology.html','../assets/img/control-real.svg','壁挂炉主控制板')]),
 'ru/index.html':('../','ru','Технологии внутри. Производительность снаружи.',
  'Четыре инженерные системы в одном котле: точное горение, эффективная теплопередача, сбалансированная гидравлика и интеллектуальное управление — спроектированы вместе, испытаны как единое целое.',
  [('01','Горение','Полностью предварительное смешение и атмосферные платформы с контролем соотношения воздух–газ во всём диапазоне модуляции: стабильное пламя, низкий NOx (≤30), чистый розжиг на частичной нагрузке.','technology/full-premix.html','../assets/img/premix-exchanger-internal.svg','Конденсационный теплообменник полного предварительного смешения'),
   ('02','Теплопередача','Конденсационные, пластинчатые и ребристые теплообменники возвращают скрытую теплоту дымовых газов — до 108% LHV у Q01, 104% у F3 вторичной конденсации.','technology/condensing.html','../assets/img/components-codex/condensing-exchanger.svg','Нержавеющий конденсационный теплообменник'),
   ('03','Гидравлика','Циркуляция GRUNDFOS, горячая вода через пластинчатый теплообменник и сбалансированные контуры: напор насоса согласован с сопротивлением системы.','technology.html','../assets/img/grundfos-pump-render.svg','Циркуляционный насос GRUNDFOS'),
   ('04','Интеллектуальное управление','Контроль температуры ±0,5°C, модуляция по нагрузке, контроль пламени и многоуровневая защита — диагностика, понятная монтажнику.','technology.html','../assets/img/control-real.svg','Главная плата управления котла')]),
}
view={'en':'View →','zh':'查看 →','ru':'Смотреть →'}
for path,(pre,lang,title,sub,cards) in data.items():
    s=open(path).read()
    cards_html=''.join(f'<div class="feat"><img src="{img}" alt="{alt}" loading="lazy"><div class="num">{n}</div><h3>{h}</h3><p>{p}</p><a href="{pre}{href}">{view[lang]}</a></div>' for n,h,p,href,img,alt in cards)
    new=f'<section class="sec scene-lab"><div class="wrap"><div class="eyebrow">AOLARY ENGINEERING</div><h2>{title}</h2><figure class="secfig"><img class="round" src="{pre}assets/img/annotated/premix-{lang}-real-v2.svg" alt="{title}" loading="lazy" style="width:100%;max-width:1100px;border-radius:14px;display:block;margin:18px auto"></figure><p class="sub">{sub}</p><div class="tech4">{cards_html}</div></div></section>'
    s2=re.sub(r'<section class="sec scene-lab"><div class="wrap"><div class="eyebrow">AOLARY ENGINEERING</div>.*?</section>',new,s,count=1,flags=re.S)
    assert s2!=s,path
    open(path,'w').write(s2); print(path,'ok')
