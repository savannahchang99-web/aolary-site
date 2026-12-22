import re,glob,base64,io,os
from PIL import Image
changed=[]
def write(p,s):
    old=open(p).read()
    if old!=s: open(p,'w').write(s); changed.append(p)

# 1) cropped internal image without cut-off side labels
src=open('assets/img/boiler-internal-unit.svg').read()
m=re.search(r'data:image/(\w+);base64,([A-Za-z0-9+/=]+)',src)
im=Image.open(io.BytesIO(base64.b64decode(m.group(2)))).convert('RGB')
w,h=im.size; im2=im.crop((int(w*0.145),0,int(w*0.985),h))
buf=io.BytesIO(); im2.save(buf,'WEBP',quality=88)
b64=base64.b64encode(buf.getvalue()).decode()
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{im2.width}" height="{im2.height}" viewBox="0 0 {im2.width} {im2.height}"><image width="{im2.width}" height="{im2.height}" href="data:image/webp;base64,{b64}"/></svg>'
open('assets/img/boiler-internal-unit-v2.svg','w').write(svg); changed.append('assets/img/boiler-internal-unit-v2.svg')
im2.save('shots-v44/internal-v2.jpg',quality=88)

# 2) quiet module redo en/zh/ru
data={
 'products/c9-pro.html':('../','Designed for Quiet Operation.','Low-noise fan','Fan acoustics, stable full-premix combustion, a smooth-running GRUNDFOS circulation pump and casing isolation are engineered together, so night heating and early-morning hot water stay unobtrusive. Whole-appliance noise is published per model with its test conditions — never as an unverified headline figure.',['Fan acoustics','Stable combustion','GRUNDFOS pump','Casing isolation']),
 'zh/products/c9-pro.html':('../../','为安静运行而设计。','低噪风机','风机声学、稳定的全预混燃烧、平稳运行的格兰富循环水泵与机身隔振协同设计，夜间采暖、清晨热水都不扰人。整机噪音按型号连同测试条件发布，不用未核实的宣传数字。',['风机声学','稳定燃烧','格兰富水泵','机身隔振']),
 'ru/products/c9-pro.html':('../../','Спроектирован для тихой работы.','Малошумный вентилятор','Акустика вентилятора, стабильное горение полного предварительного смешения, плавная работа циркуляционного насоса GRUNDFOS и изоляция корпуса прорабатываются вместе: ночное отопление и утренняя горячая вода не беспокоят. Шум всего аппарата публикуется по модели с условиями испытаний — без непроверенных рекламных цифр.',['Акустика вентилятора','Стабильное горение','Насос GRUNDFOS','Изоляция корпуса']),
}
for path,(pre,title,cap,text,chips) in data.items():
    s=open(path).read()
    chips_html=''.join(f'<div class="feat"><b>{c}</b></div>' for c in chips)
    new=(f'<section class="sec" id="quiet"><div class="wrap article"><h2>{title}</h2>'
         f'<figure class="secfig"><img class="round" src="{pre}assets/img/mac-hd/fan.svg" alt="{cap}" loading="lazy" '
         f'style="width:100%;max-width:560px;border-radius:14px;display:block;margin:18px auto;background:#F4F6F8">'
         f'<figcaption class="sub" style="text-align:center">{cap}</figcaption></figure>'
         f'<p>{text}</p><div class="loop">{chips_html}</div></div></section>')
    s2=re.sub(r'<section class="sec" id="quiet">.*?</section>',new,s,count=1,flags=re.S)
    assert s2!=s,path; write(path,s2)

# 3) same-class fixes
for f in glob.glob('**/*.html',recursive=True):
    s=open(f,errors='ignore').read(); o=s
    # internal image cut labels -> cropped v2 everywhere
    s=s.replace('boiler-internal-unit.svg','boiler-internal-unit-v2.svg')
    # living-room sofa image on noise/acoustics pages -> fan
    if 'combustion-acoustics' in f or 'troubleshooting/noise' in f:
        s=s.replace('assets/img/scene/living-warm.svg','assets/img/mac-hd/fan.svg')
        s=s.replace('Diagram: quiet combustion and pump for undisturbed nights.','Low-noise fan — the first source of boiler sound, engineered down.')
        s=s.replace('图解：低噪燃烧与水泵运行，夜间采暖不扰眠。','低噪风机——壁挂炉噪音的第一来源，从源头降噪。')
        s=s.replace('Схема: тихое горение и насос для спокойных ночей.','Малошумный вентилятор — первый источник шума котла, снижен конструктивно.')
    # Chinese-labelled plate diagram on en/ru pages -> clean plate exchanger
    if not f.startswith('zh/'):
        s=s.replace('assets/img/plate-hx-render.svg','assets/img/components-codex/plate-exchanger.svg')
    # messy floor photo of exchangers on dealers -> clean core components
    s=s.replace('assets/img/heat-exchangers.svg','assets/img/core-components-v2.svg')
    if s!=o: write(f,s)

print(len(changed),'changed')
open('/tmp/v44-paths.txt','w').write('\n'.join(changed))
