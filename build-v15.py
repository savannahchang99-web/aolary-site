#!/usr/bin/env python3
"""V15: warm scene images from 2027 catalogue, real control photo, Fosiera->Aolary scan, R3 spec matrix."""
import base64, glob, io, os
from PIL import Image
ROOT=os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT); changed=set()
def embed(im,out,q=82):
    buf=io.BytesIO(); im.convert('RGB').save(buf,'WEBP',quality=q)
    b=base64.b64encode(buf.getvalue()).decode()
    open(out,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" href="data:image/webp;base64,{b}"/></svg>')
    changed.add(out); print(out,im.size)
def crop(page,box,out,maxw=1400):
    im=Image.open(page).convert('RGB'); W,H=im.size
    c=im.crop((int(W*box[0]),int(H*box[1]),int(W*box[2]),int(H*box[3])))
    if c.width>maxw: c=c.resize((maxw,int(c.height*maxw/c.width)))
    embed(c,out)
os.makedirs('assets/img/scene',exist_ok=True)
crop('/tmp/cat2027hi/p2-02.jpg',(0,0.235,1,0.50),'assets/img/scene/living-warm.svg')
crop('/tmp/cat2027hi/p26-26.jpg',(0,0.42,1,0.65),'assets/img/scene/living-evening.svg')
crop('/tmp/cat2027hi/p28-28.jpg',(0,0,1,0.42),'assets/img/scene/house-snow.svg')
crop('/tmp/cat2027hi/p1-01.jpg',(0,0.40,0.66,0.84),'assets/img/scene/house-winter.svg')
crop('/tmp/cat2027hi/p15-15.jpg',(0.035,0.235,0.63,0.50),'assets/img/control-real.svg',1100)
crop('/tmp/cat2027hi/p23-23.jpg',(0.08,0.60,0.92,0.79),'assets/img/scene/heat-pump-site.svg',1200)

for f in glob.glob('**/*.html',recursive=True):
    if f.startswith('shots'): continue
    s=open(f,encoding='utf-8',errors='ignore').read(); o=s
    s=s.replace('assets/img/control-display.svg','assets/img/control-real.svg')
    for a,b in [('Fosiera','Aolary'),('FOSIERA','AOLARY'),('富仕雅','奥岚瑞')]:
        s=s.replace(a,b)
    if s!=o: open(f,'w',encoding='utf-8').write(s); changed.add(f)

SCENE={
'en':('Warmth you can feel at home','Cold outside, warm inside. Radiator and underfloor heating with reliable domestic hot water — comfort for living rooms, bathrooms and family evenings.','Warm living room heating','Winter home with warm windows'),
'ru':('Тепло, которое чувствуется дома','Снаружи холодно — внутри тепло. Радиаторное отопление и тёплый пол с надёжным горячим водоснабжением: комфорт для гостиной, ванной и семейных вечеров.','Тёплая гостиная','Зимний дом с тёплыми окнами'),
'zh':('在家感受到的温暖','室外寒冷，室内温暖。暖气片与地暖采暖、可靠生活热水——让客厅、浴室和一家人的夜晚都舒适。','温暖客厅采暖','冬日暖窗之家')}
for lang,prefix in [('en',''),('ru','ru/'),('zh','zh/')]:
    t,d,a1,a2=SCENE[lang]
    rel='../' if prefix else ''
    block=(f'<section class="sec warm-scene"><div class="wrap"><h2>{t}</h2><p class="lead">{d}</p>'
           f'<div class="grid g2"><img src="{rel}assets/img/scene/living-warm.svg" alt="{a1}" style="width:100%;border-radius:18px">'
           f'<img src="{rel}assets/img/scene/house-snow.svg" alt="{a2}" style="width:100%;border-radius:18px"></div></div></section>')
    for page in ['index.html','solutions.html','products.html']:
        f=prefix+page
        if not os.path.exists(f): continue
        s=open(f,encoding='utf-8').read()
        if 'warm-scene' in s: continue
        if '<section class="sec" id="inquiry">' in s:
            s=s.replace('<section class="sec" id="inquiry">',block+'<section class="sec" id="inquiry">',1)
        elif '</main>' in s:
            s=s.replace('</main>',block+'</main>',1)
        open(f,'w',encoding='utf-8').write(s); changed.add(f)
open('/tmp/v15-changed.txt','wb').write(('\0'.join(sorted(changed))+'\0').encode())
print(len(changed)); print('\n'.join(sorted(changed)))
