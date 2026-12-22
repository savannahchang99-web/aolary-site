#!/usr/bin/env python3
# V22: production line everywhere (replace single-unit assembly photo) + core components composite
import os,base64,io,re
from PIL import Image,ImageFilter,ImageEnhance
os.chdir(os.path.dirname(os.path.abspath(__file__)))
changed=set(['build-v22.py'])
os.makedirs('shots-v22',exist_ok=True)
def save_svg(path,im,quality=86):
    buf=io.BytesIO();im.save(buf,'WEBP',quality=quality)
    open(path,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" href="data:image/webp;base64,{base64.b64encode(buf.getvalue()).decode()}"/></svg>')
    changed.add(path)
def load_svg(path):
    t=open(path).read();m=re.search(r'base64,([A-Za-z0-9+/=]+)',t)
    return Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert('RGB')
def upscale(im,w=1600):
    im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    im=im.filter(ImageFilter.UnsharpMask(radius=2,percent=80,threshold=2))
    return ImageEnhance.Color(im).enhance(1.04)

# 1. Real production-line panoramas from Mac 02_自动化产线
line1=upscale(Image.open('/home/hatch/uploads/BBA7A99A-FF69-458B-9609-00464A775E90/1726193433606.jpg').convert('RGB'))
line2=upscale(Image.open('/home/hatch/uploads/8317A233-D793-4864-BA34-6EB96646EA7C/1726193398176.jpg').convert('RGB'))
save_svg('assets/img/production-line-v2.svg',line1)
save_svg('assets/img/production-line-close-v2.svg',line2)
line1.save('shots-v22/production-line-v2.jpg',quality=90)
line2.save('shots-v22/production-line-close-v2.jpg',quality=90)

# 2. Core components composite: heat exchanger / pump / gas valve / fan / plate / condensing exchanger
parts=['heat-exchanger','pump','gas-valve','fan','plate-exchanger','condensing-exchanger']
cell=560; canvas=Image.new('RGB',(cell*3,cell*2),(255,255,255))
for i,name in enumerate(parts):
    im=Image.open(f'assets/img/components-codex/{name}.jpg').convert('RGB')
    im.thumbnail((cell-24,cell-24))
    x=(i%3)*cell+(cell-im.width)//2; y=(i//3)*cell+(cell-im.height)//2
    canvas.paste(im,(x,y))
save_svg('assets/img/core-components-v2.svg',canvas)
canvas.save('shots-v22/core-components-v2.jpg',quality=90)

# 3. Replace single-unit assembly photo everywhere + captions
CAP={
 '佛山工厂壁挂炉装配':'佛山工厂壁挂炉流水线',
 'Boiler assembly in our Foshan factory':'Boiler production line in our Foshan factory',
 'Сборка котлов на нашем заводе в Фошане':'Конвейер сборки котлов на заводе в Фошане',
 'Kesselmontage in unserem Werk in Foshan':'Kessel-Produktionslinie in unserem Werk in Foshan',
}
for root,dirs,files in os.walk('.'):
    if 'shots' in root: continue
    for fn in files:
        if fn.endswith('.html'):
            p=os.path.join(root,fn);s=open(p,encoding='utf-8').read();o=s
            s=s.replace('assets/img/line-assembly.svg','assets/img/production-line-v2.svg')
            for a,b in CAP.items(): s=s.replace(a,b)
            if s!=o: open(p,'w',encoding='utf-8').write(s);changed.add(p[2:])

# 4. Core-components card: home pillar + products category (burner-only -> composite)
for f in ['index.html','ru/index.html','zh/index.html']:
    s=open(f,encoding='utf-8').read();o=s
    s=s.replace('assets/img/mac-hd/burner.svg','assets/img/core-components-v2.svg')
    if s!=o: open(f,'w',encoding='utf-8').write(s);changed.add(f)
for f in ['products.html','ru/products.html','zh/products.html']:
    s=open(f,encoding='utf-8').read();o=s
    s=s.replace('assets/img/components-codex/burner.svg','assets/img/core-components-v2.svg',1)
    if s!=o: open(f,'w',encoding='utf-8').write(s);changed.add(f)

# 5. Production-line showcase section: home / products / dealers (en/ru/zh), factory already has gallery+strength
SEC={
 'en':('PRODUCTION LINE','Built on the line, tested one by one.','Wall-hung boilers move down the Foshan assembly line station by station — heat exchanger, burner, fan, pump and controls fitted in sequence, then every unit is tested before packing.','production-line-close-v2.svg','Aolary boiler production line in Foshan','factory.html','See the factory →'),
 'ru':('ПРОИЗВОДСТВЕННАЯ ЛИНИЯ','Собирается на конвейере, проверяется каждый котёл.','Настенные котлы проходят по конвейеру в Фошане от станции к станции: теплообменник, горелка, вентилятор, насос и управление устанавливаются по очереди, затем каждый котёл проверяется перед упаковкой.','production-line-close-v2.svg','Конвейер сборки котлов Aolary в Фошане','factory.html','Смотреть завод →'),
 'zh':('流水线生产','流水线装配，逐台检测。','壁挂炉在佛山工厂流水线上逐站装配——换热器、火排、风机、水泵、控制器依次装入，出厂前逐台检测再包装。','production-line-close-v2.svg','奥岚瑞佛山工厂壁挂炉流水线','factory.html','查看工厂 →'),
}
def section(lang,prefix):
    eyebrow,h2,p,img,alt,href,more=SEC[lang]
    return (f'<section class="sec" id="v22-line"><div class="wrap split"><div><div class="eyebrow">{eyebrow}</div>'
            f'<h2>{h2}</h2><p class="sub">{p}</p><a class="btn ghost" href="{prefix}{href}">{more}</a></div>'
            f'<img class="round" src="{prefix}assets/img/{img}" alt="{alt}" loading="lazy" style="width:100%;border-radius:14px"></div></section>')
for lang,prefix,files in [('en','',['index.html','products.html','dealers.html']),
                          ('ru','../',['ru/index.html','ru/products.html','ru/dealers.html']),
                          ('zh','../',['zh/index.html','zh/products.html','zh/dealers.html'])]:
    for f in files:
        s=open(f,encoding='utf-8').read()
        if 'id="v22-line"' in s: continue
        sec=section(lang,prefix)
        # insert before inquiry band if present, else before </main>
        if '<section class="band">' in s:
            s=s.replace('<section class="band">',sec+'<section class="band">',1)
        else:
            s=s.replace('</main>',sec+'</main>',1)
        open(f,'w',encoding='utf-8').write(s);changed.add(f)
print('\n'.join(sorted(changed)))
