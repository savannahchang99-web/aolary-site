#!/usr/bin/env python3
# V23: factory Production / Quality control / Packaging & transport as image-text cards; remove gallery below
import os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
changed=set(['build-v23.py'])
IMGS=['production-line-close-v2.svg','quality-testing.svg','packaging.svg']
RENAME={'质量检验':'质量控制','包装发货':'包装运输','Packing & shipping':'Packaging & transport'}
for f,prefix in [('factory.html',''),('ru/factory.html','../'),('zh/factory.html','../'),('de/factory.html','../')]:
    s=open(f,encoding='utf-8').read();o=s
    m=re.search(r'<div class="feat">(.*?)</div>\s*<div class="split" style="margin-top:64px">.*?</div>\s*</div></section><section class="sec"><div class="wrap"><h2>[^<]+</h2><div class="gallery">.*?</div></div></section>',s,re.S)
    assert m,f
    items=re.findall(r'<h3>([^<]+)</h3><p>([^<]+)</p>',m.group(1))
    assert len(items)==3,(f,items)
    cards=''
    for (h,p),img in zip(items,IMGS):
        h=RENAME.get(h,h)
        cards+=(f'<article class="card" style="overflow:hidden"><img src="{prefix}assets/img/{img}" alt="{h}" loading="lazy" '
                f'style="width:100%;height:260px;object-fit:cover;display:block"><div class="bd"><h3>{h}</h3><p>{p}</p></div></article>')
    block=f'<div class="cards three" id="v23-cards" style="margin-top:48px">{cards}</div></div></section>'
    s=s[:m.start()]+block+s[m.end():]
    if s!=o: open(f,'w',encoding='utf-8').write(s);changed.add(f)
print('\n'.join(sorted(changed)))
