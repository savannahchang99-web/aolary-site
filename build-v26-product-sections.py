#!/usr/bin/env python3
# v26: every product-detail section gets an image; specs keep technical table;
# add Installation/Downloads sections where missing.
import os,re
ROOT=os.path.dirname(os.path.abspath(__file__))
PAGES=['a-series','c7','c9-pro','m6','as19','heat-pump-5hp','heat-pump-6hp','heat-pump-60hp']
LANGS=['','zh','ru','de']
KW=[
 (['combust','burn','flame','燃烧','горен','verbrenn','小火','пламя'],'mac-hd/burner.svg'),
 (['heat','recover','condens','热量','冷凝','тепл','конденс','wärme','kondens'],'internal-condensing.svg'),
 (['control','temperature','控制','温控','управлен','температур','regelung'],'control-real.svg'),
 (['hydraulic','pump','water','水力','水压','水温','гидравл','насос','hydraul'],'mac-hd/pump.svg'),
 (['quiet','noise','安静','тих','leise'],'scene/living-warm.svg'),
 (['specif','technical data','参数','规格','характеристик','technische daten','档位','对照'],'core-components-v2.svg'),
 (['install','安装','монтаж','installation','气源','电源'],'boiler-room.svg'),
 (['download','资料','手册','скачат','документ','download'],'factory-aolary.svg'),
 (['feature','特点','особенност','merkmal'],'heat-pump/hp-6-v2.svg'),
 (['quote','询盘','报价','запрос','цен','anfrage','angebot'],'production-line-close-v2.svg'),
 (['platform','选型','外观','条件','платформ','выбор','plattform'],'catalog-hd/as01.svg'),
]
FALLBACK=['internal-real.svg','quality-testing.svg','scene/living-warm.svg','production-line-close-v2.svg','core-components-v2.svg']
ADD={
 '':('Installation','Wall-hung installation with flue, gas, heating and hot-water connections. Clearances, water pressure and venting must follow the model manual and local code.','Downloads','Catalogue, technical data sheet and installation manual are available on request — tell us the model and market and we will send the matching documents.'),
 'zh':('安装要求','壁挂安装，连接烟道、燃气、采暖与生活热水管路。安装间隙、水压与排烟须按机型说明书和当地规范执行。','技术资料下载','图册、技术参数表与安装说明书可索取——告诉我们机型和市场，我们发送对应资料。'),
 'ru':('Монтаж','Настенный монтаж с подключением дымохода, газа, отопления и горячей воды. Зазоры, давление воды и вентиляция — по руководству модели и местным нормам.','Документы','Каталог, технический лист и руководство по монтажу высылаем по запросу — укажите модель и рынок.'),
 'de':('Installation','Wandmontage mit Abgas-, Gas-, Heizungs- und Warmwasseranschlüssen. Abstände, Wasserdruck und Abgasführung nach Modellhandbuch und örtlichen Vorschriften.','Downloads','Katalog, technisches Datenblatt und Installationshandbuch auf Anfrage — Modell und Markt angeben.'),
}
changed=[]
for lang in LANGS:
  for p in PAGES:
    rel=f"{lang+'/' if lang else ''}products/{p}.html"
    path=os.path.join(ROOT,rel)
    if not os.path.exists(path): continue
    s=open(path).read()
    prefix='../../assets/img/' if lang else '../assets/img/'
    # split by h2
    parts=re.split(r'(<h2[^>]*>.*?</h2>)',s,flags=re.S)
    out=[parts[0]]; fi=0; modified=False
    for i in range(1,len(parts),2):
        head=parts[i]; body=parts[i+1] if i+1<len(parts) else ''
        title=re.sub('<[^>]+>','',head).strip()
        # section body until footer/main end already bounded by next h2; but last includes footer imgs
        sec=body.split('</main>')[0]
        if title and '<img' not in sec:
            low=title.lower(); img=None
            for kws,im in KW:
                if any(k in low for k in kws): img=im;break
            if not img: img=FALLBACK[fi%len(FALLBACK)];fi+=1
            if 'heat-pump' in p and 'feature' in low or '特点' in title or 'особенност' in low:
                img='scene/heat-pump-site-v2.svg'
            fig=f'<figure class="secfig"><img class="round" src="{prefix}{img}" alt="{title}" loading="lazy" style="width:100%;max-width:860px;border-radius:14px;display:block;margin:18px auto"></figure>'
            body=fig+body; modified=True
        out.append(head); out.append(body)
    s=''.join(out)
    # add installation/downloads if missing
    low=s.lower()
    ih,it,dh,dt=ADD[lang]
    add=''
    if not any(k in low for k in ['installation','安装','монтаж']):
        add+=f'<section class="sec"><div class="wrap"><h2>{ih}</h2><figure class="secfig"><img class="round" src="{prefix}boiler-room.svg" alt="{ih}" loading="lazy" style="width:100%;max-width:860px;border-radius:14px;display:block;margin:18px auto"></figure><p class="sub">{it}</p></div></section>'
    if not any(k in low for k in ['download','技术资料','документ','downloads']):
        add+=f'<section class="sec"><div class="wrap"><h2>{dh}</h2><figure class="secfig"><img class="round" src="{prefix}factory-aolary.svg" alt="{dh}" loading="lazy" style="width:100%;max-width:860px;border-radius:14px;display:block;margin:18px auto"></figure><p class="sub">{dt}</p><p><a href="mailto:savannah.chang@aolarytech.com">savannah.chang@aolarytech.com</a> · <a href="https://wa.me/8618923280374">WhatsApp +86 189 2328 0374</a></p></div></section>'
    if add and '</main>' in s:
        s=s.replace('</main>',add+'</main>',1); modified=True
    if modified:
        open(path,'w').write(s); changed.append(rel)
print(len(changed),'product pages updated'); print(changed)
