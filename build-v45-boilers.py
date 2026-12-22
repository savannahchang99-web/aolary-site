import re
models=[('Q01','q01','c9-pro','premix','24–32 kW','108%'),
('F3','f3','c7','secondary','20–40 kW','104%'),
('MAX-AS18','max-as18','a-series','conv','18–40 kW','95%'),
('BH1','bh1','a-series','conv','18–40 kW','95%'),
('AS01','as01','a-series','conv','18–40 kW','95%'),
('AS16','as16','a-series','conv','18–40 kW','95%'),
('AS19','as19','as19','conv','18–40 kW','95%'),
('AS06','as06','a-series','conv','18–40 kW','95%'),
('H06','h06','a-series','conv','26–60 kW','95%'),
('H06B','h06b','a-series','conv','26–60 kW','95%'),
('AS01-A','as01-a','m6','high','50–65 kW','95%')]
L={
'en':dict(file='products.html',out='products/boilers.html',pre='../',title='Gas Boilers',sub='All 11 wall-hung gas boilers — pick a model to see full specifications, internals and options.',types={'premix':'Full-premix condensing','secondary':'Secondary condensing','conv':'Conventional','high':'High-power'},eff='Efficiency (LHV)',view='View details →',crumb='Products › Gas Boilers'),
'zh':dict(file='zh/products.html',out='zh/products/boilers.html',pre='../../',title='燃气壁挂炉',sub='全部 11 款壁挂炉——点任意一款看完整参数、内部结构与配置。',types={'premix':'全预混冷凝','secondary':'二次冷凝','conv':'常规机','high':'大功率'},eff='热效率（LHV）',view='查看详情 →',crumb='产品中心 › 燃气壁挂炉'),
'ru':dict(file='ru/products.html',out='ru/products/boilers.html',pre='../../',title='Газовые котлы',sub='Все 11 настенных газовых котлов — выберите модель, чтобы увидеть характеристики, внутреннее устройство и опции.',types={'premix':'Полное предварительное смешение, конденсационный','secondary':'Вторичная конденсация','conv':'Обычный','high':'Большая мощность'},eff='КПД (LHV)',view='Подробнее →',crumb='Продукция › Газовые котлы'),
'de':dict(file='de/products.html',out='de/products/boilers.html',pre='../../',title='Gas-Brennwertkessel',sub='Alle 11 Gas-Wandkessel — Modell wählen für Daten, Innenleben und Optionen.',types={'premix':'Vollvormischung, Brennwert','secondary':'Sekundäre Kondensation','conv':'Konventionell','high':'Große Leistung'},eff='Wirkungsgrad (LHV)',view='Details →',crumb='Produkte › Gas-Brennwertkessel'),
}
changed=[]
for lang,d in L.items():
    s=open(d['file']).read()
    head=s[:s.find('<main>')]; foot=s[s.find('</main>'):]
    # fix relative links in head/foot for one level deeper (products/boilers.html)
    if lang=='en':
        head=head.replace('href="assets/','href="../assets/').replace('src="assets/','src="../assets/')
        head=re.sub(r'href="(?!https?://|#|\.\./)([^"]+\.html)"',r'href="../\1"',head)
        head=head.replace('value="products.html"','value="boilers.html"')
        for lg in ['zh','ru','de','tr','ar','es','fr','it','pl','uk','kk','uz','ky']:
            head=head.replace(f'value="{lg}/products.html"',f'value="../{lg}/products.html"')
        foot=re.sub(r'href="(?!https?://|#|\.\./)([^"]+\.html)"',r'href="../\1"',foot)
        foot=foot.replace('src="assets/','src="../assets/')
    else:
        head=head.replace('href="../','href="../../').replace('src="../','src="../../').replace('value="../','value="../../')
        head=head.replace('value="products.html"','value="boilers.html"')
        foot=foot.replace('href="../','href="../../').replace('src="../','src="../../')
    head=re.sub(r'<title>.*?</title>',f"<title>{d['title']} | Aolary</title>",head)
    cards=''
    for name,img,detail,typ,power,eff in models:
        cards+=(f'<a class="card" href="{detail}.html"><div class="ph"><img src="{d["pre"]}assets/img/catalog-hd/{img}.svg" alt="Aolary {name}" loading="lazy"></div>'
                f'<div class="bd"><h3>{name}</h3><p>{d["types"][typ]} · {power}<br>{d["eff"]} {eff}</p><span class="more">{d["view"]}</span></div></a>')
    main=(f'<main><section class="sec top"><div class="wrap"><div class="eyebrow">{d["crumb"]}</div>'
          f'<h1 class="h1">{d["title"]}</h1><p class="sub">{d["sub"]}</p>'
          f'<div class="cards three" style="margin-top:28px">{cards}</div></div></section>')
    open(d['out'],'w').write(head+main+foot); changed.append(d['out'])
    print(d['out'],'ok')

# point category cards to list page
fixes=[('products.html','href="products/c9-pro.html"><div class="ph"><img src="assets/img/catalog-hd/q01.svg"','href="products/boilers.html"><div class="ph"><img src="assets/img/catalog-hd/q01.svg"'),
('zh/products.html','href="../zh/products/c9-pro.html"><div class="ph">','href="../zh/products/boilers.html"><div class="ph">'),
('ru/products.html','href="../ru/products/c9-pro.html"><div class="ph">','href="../ru/products/boilers.html"><div class="ph">'),
('index.html','<a class="mcard" href="products.html"><h3>Gas Boilers</h3>','<a class="mcard" href="products/boilers.html"><h3>Gas Boilers</h3>'),
('zh/index.html','<a class="mcard" href="../zh/products.html"><h3>燃气壁挂炉</h3>','<a class="mcard" href="../zh/products/boilers.html"><h3>燃气壁挂炉</h3>'),
('ru/index.html','<a class="mcard" href="../ru/products.html"><h3>Газовые котлы</h3>','<a class="mcard" href="../ru/products/boilers.html"><h3>Газовые котлы</h3>')]
for f,a,b in fixes:
    s=open(f).read(); assert a in s,f; open(f,'w').write(s.replace(a,b,1)); changed.append(f)
# de products boiler card
s=open('de/products.html').read()
m=re.search(r'<a class="card" href="([^"]*)"><div class="ph"><img src="\.\./assets/img/catalog-hd/q01\.svg"',s)
print('de card',m.group(1) if m else None)
if m and 'boilers' not in m.group(1):
    open('de/products.html','w').write(s.replace(f'<a class="card" href="{m.group(1)}"><div class="ph"><img src="../assets/img/catalog-hd/q01.svg"','<a class="card" href="../de/products/boilers.html"><div class="ph"><img src="../assets/img/catalog-hd/q01.svg"',1)); changed.append('de/products.html')
open('/tmp/v45-paths.txt','w').write('\n'.join(changed)); print(changed)
