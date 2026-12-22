#!/usr/bin/env python3
# v27: every h2 heading site-wide gets small technical text + image below it
import os,re,glob
ROOT=os.path.dirname(os.path.abspath(__file__))
SUB={
'en':'Engineering basis: measured parameters, verified components and model-specific conditions — details confirmed before quotation.',
'zh':'技术依据：实测参数、核实部件与具体机型工况，报价前逐项确认。',
'ru':'Инженерная основа: измеренные параметры, проверенные компоненты и условия конкретной модели — уточняется перед предложением.',
'de':'Technische Grundlage: gemessene Parameter, geprüfte Komponenten und modellspezifische Bedingungen — vor Angebot bestätigt.',
'tr':'Mühendislik temeli: ölçülen parametreler, doğrulanmış bileşenler ve modele özel koşullar — teklif öncesi teyit edilir.',
'ar':'الأساس الهندسي: معلمات مقاسة ومكونات موثقة وظروف خاصة بالطراز — تُؤكد قبل عرض السعر.',
'es':'Base de ingeniería: parámetros medidos, componentes verificados y condiciones por modelo, confirmados antes de cotizar.',
'fr':"Base technique : paramètres mesurés, composants vérifiés et conditions par modèle, confirmés avant devis.",
'it':'Base ingegneristica: parametri misurati, componenti verificati e condizioni per modello, confermati prima del preventivo.',
'pl':'Podstawa inżynieryjna: zmierzone parametry, zweryfikowane komponenty i warunki modelu — potwierdzane przed wyceną.',
'uk':"Інженерна основа: виміряні параметри, перевірені компоненти та умови моделі — підтверджується перед пропозицією.",
'kk':'Инженерлік негіз: өлшенген параметрлер, тексерілген компоненттер және модель шарттары — ұсыныс алдында расталады.',
'uz':'Muhandislik asosi: o‘lchangan parametrlar, tekshirilgan komponentlar va model shartlari — taklifdan oldin tasdiqlanadi.',
'ky':'Инженердик негиз: өлчөнгөн параметрлер, текшерилген компоненттер жана модель шарттары — сунуш алдында ырасталат.',
}
KW=[
 (['combust','burn','flame','燃烧','火排','горен','verbrenn','yanma','احتراق','combustión','combustion','spalan','горіння','жану','yonish','күйүү'],'mac-hd/burner.svg'),
 (['condens','heat exch','冷凝','换热','конденс','теплообмен','kondens','yoğuş','تكثيف','condensación','scamb','wymien','теплообмін','жылу алмаш','issiqlik almash','жылуулук алмаш'],'internal-condensing.svg'),
 (['pump','hydraulic','水泵','水力','насос','гидравл','pompa','مضخ','bomba','pompe','hydraul','сорғы','nasos'],'mac-hd/pump.svg'),
 (['control','温度','控制','управлен','regelung','kontrol','تحكم','control','régulation','controllo','sterowan','керуван','басқар','boshqar','башкар'],'control-real.svg'),
 (['factory','manufactur','production','工厂','制造','生产','流水线','завод','производ','fabrik','üretim','مصنع','fábrica','usine','stabilimento','zakład','завод','зауыт','zavod'],'production-line-close-v2.svg'),
 (['quality','test','质检','质量','检测','качеств','испытан','qualität','kalite','جودة','calidad','qualité','qualità','jakoś','якіст','сапа','sifat','сапат'],'quality-testing.svg'),
 (['packag','ship','warehouse','包装','仓库','运输','装柜','упаков','склад','verpack','ambalaj','تغليف','embalaje','emballage','imballaggio','opakowan','пакуван','қаптама','qadoq','каптоо'],'warehouse-packaging-v2.svg'),
 (['heat pump','热泵','тепловой насос','wärmepumpe','ısı pompası','مضخة حرارية','bomba de calor','pompe à chaleur','pompa di calore','pompa ciepła','тепловий насос','жылу сорғы','issiqlik nasosi','жылуулук насосу'],'scene/heat-pump-site-v2.svg'),
 (['home','warm','living','温暖','家','дом','тепло','zuhause','evde','منزل','hogar','maison','casa','domu','вдома','үйде','uyda','үйдө'],'scene/living-warm.svg'),
 (['partner','dealer','合作','经销','партнёр','дистриб','partner','ortak','شراك','socio','partenaire','partner','partnerstw','партнер','серіктес','hamkor','өнөктөш'],'factory-aolary.svg'),
 (['product','boiler','产品','壁挂炉','продукц','котёл','produkt','kessel','ürün','kombi','منتج','غلاية','producto','caldera','produit','chaudière','prodotto','caldaia','produkt','kocioł','продукція','котел','өнім','қазан','mahsulot','qozon','продукция','казан'],'catalog-hd/q01.svg'),
 (['component','配件','零部件','компонент','komponente','bileşen','مكون','componente','composant','componente','komponent','компонент','компонент','komponent','компонент'],'core-components-v2.svg'),
 (['install','安装','монтаж','installation','montaj','تركيب','instalación','installation','installazione','montaż','монтаж','орнату','o‘rnatish','орнотуу'],'boiler-room.svg'),
 (['specif','参数','规格','характеристик','technische daten','teknik','مواصفات','especificaciones','caractéristiques','specifiche','specyfikacja','характеристики','сипаттама','xususiyat','мүнөздөмө'],'core-components-v2.svg'),
]
FALLBACK=['internal-real.svg','scene/living-warm.svg','production-line-close-v2.svg','core-components-v2.svg','quality-testing.svg','factory-aolary.svg']
files=[]
for dp,dn,fn in os.walk(ROOT):
    dn[:]=[d for d in dn if not d.startswith(('backup','shots')) and d!='assets']
    for f in fn:
        if f.endswith('.html'): files.append(os.path.relpath(os.path.join(dp,f),ROOT))
total=0; pages=0
for rel in sorted(files):
    path=os.path.join(ROOT,rel); s=open(path,encoding='utf-8',errors='ignore').read()
    if '<h2' not in s: continue
    parts0=rel.split('/'); lang=parts0[0] if parts0[0] in SUB else 'en'
    depth=len(parts0)-1
    prefix='../'*depth+'assets/img/'
    parts=re.split(r'(<h2[^>]*>.*?</h2>)',s,flags=re.S)
    out=[parts[0]]; fi=0; modified=False
    for i in range(1,len(parts),2):
        head=parts[i]; body=parts[i+1] if i+1<len(parts) else ''
        title=re.sub('<[^>]+>','',head).strip()
        sec=body.split('</main>')[0]
        if title and len(title)>1:
            insert=''
            if '<p' not in sec[:700]:
                insert+=f'<p class="sub techsub">{SUB[lang]}</p>'
            if '<img' not in sec:
                low=title.lower(); img=None
                for kws,im in KW:
                    if any(k in low for k in kws): img=im;break
                if not img: img=FALLBACK[fi%len(FALLBACK)];fi+=1
                insert+=f'<figure class="secfig"><img class="round" src="{prefix}{img}" alt="{title}" loading="lazy" style="width:100%;max-width:860px;border-radius:14px;display:block;margin:18px auto"></figure>'
            if insert:
                body=insert+body; modified=True; total+=1
        out.append(head); out.append(body)
    if modified:
        open(path,'w').write(''.join(out)); pages+=1
print(pages,'pages,',total,'headings supplemented')
