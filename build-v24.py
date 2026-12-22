#!/usr/bin/env python3
# V24: clear warehouse/packaging image, cartons lying flat (815x520x430), replace blurry warehouse-stock
import os,base64,io
from PIL import Image,ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
im=Image.open('/home/hatch/workspace/your_files/packaging-v8.jpg').convert('RGB')
im=im.filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=2))
buf=io.BytesIO();im.save(buf,'WEBP',quality=88)
open('assets/img/warehouse-packaging-v2.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{im.width}" height="{im.height}" viewBox="0 0 {im.width} {im.height}"><image width="{im.width}" height="{im.height}" href="data:image/webp;base64,{base64.b64encode(buf.getvalue()).decode()}"/></svg>')
changed={'build-v24.py','assets/img/warehouse-packaging-v2.svg'}
for root,dirs,files in os.walk('.'):
    if 'shots' in root: continue
    for fn in files:
        if fn.endswith('.html'):
            p=os.path.join(root,fn);s=open(p,encoding='utf-8').read();o=s
            s=s.replace('assets/img/catalog-pages/warehouse-stock.svg','assets/img/warehouse-packaging-v2.svg')
            s=s.replace('assets/img/packaging.svg','assets/img/warehouse-packaging-v2.svg')
            if s!=o: open(p,'w',encoding='utf-8').write(s);changed.add(p[2:])
print('\n'.join(sorted(changed)))
