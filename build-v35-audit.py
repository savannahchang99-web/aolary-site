#!/usr/bin/env python3
# v35 audit: secfig image must match its heading; unmatched generic images removed
import os,re,glob
KW=[
 (['premix','全预混','предварительн','vormisch','low-nox','低氮','nox','ignition','点火','зажиган'],'premix-exchanger-internal.svg'),
 (['condens','冷凝','конденс','kondens'],'boiler-render-internal.svg'),
 (['plate','板式','板换','пластинчат'],'plate-hx-render.svg'),
 (['heat exchang','换热','теплообмен','wärmetausch','copper','翅片','corrosion','腐蚀','结垢'],'main-hx-render.svg'),
 (['pump','水泵','насос','hydraulic','水力','гидравл','circulat','循环'],'grundfos-pump-render.svg'),
 (['gas valve','比例阀','燃气阀','клапан','modulat','调制','调气'],'gas-valve-render.svg'),
 (['control','控制','управлен','regelung','temperature','温度','温控','remote','远程','diagnost','故障','overheat','过热'],'control-real.svg'),
 (['heat pump','热泵','тепловой насос','wärmepumpe','inverter','变频','defrost','除霜','cop','scop','refrigeration','制冷'],'scene/heat-pump-site-v2.svg'),
 (['factory','工厂','завод','manufactur','制造','production','生产','流水线','assembly','装配','批量'],'production-line-close-v2.svg'),
 (['quality','质检','质量','检测','качеств','испытан','test'],'quality-testing.svg'),
 (['packag','包装','warehouse','仓库','ship','运输','装柜','упаков','склад'],'warehouse-packaging-v2.svg'),
 (['install','安装','монтаж','boiler room','锅炉房'],'boiler-room.svg'),
 (['partner','合作','经销','партнёр','dealer','oem'],'factory-aolary.svg'),
 (['home','温暖','warm','living','家','дом','comfort','舒适','quiet','安静','noise','噪音'],'scene/living-warm.svg'),
 (['snow','寒冷','严寒','frost','防冻','winter','冬','weather','气候','low-ambient','低温'],'scene/house-snow.svg'),
 (['internal','内部','внутри','inside','structure','结构','конструкц'],'boiler-internal-unit.svg'),
 (['component','配件','零部件','компонент','core','核心部件'],'core-components-v2.svg'),
 (['product','产品','boiler','壁挂炉','продукц','котёл','kessel'],'catalog-hd/q01.svg'),
]
removed=0; remapped=0; pages=0
for f in glob.glob('**/*.html',recursive=True):
    if f.startswith(('backup','shots')): continue
    s=open(f,errors='ignore').read()
    # process h2 + following secfig pairs
    def repl(m):
        global removed,remapped
        head,fig=m.group(1),m.group(2)
        if 'figcaption' in fig: return m.group(0)
        title=re.sub('<[^>]+>','',head).lower()
        img=None
        for kws,im in KW:
            if any(k in title for k in kws): img=im;break
        if not img:
            removed+=1; return head
        newfig=re.sub(r'src="([^"]*assets/img/)[^"]+"',r'src="\g<1>'+img+'"',fig)
        if newfig!=fig: remapped+=1
        return head+newfig
    new=re.sub(r'(<h2[^>]*>.*?</h2>)\s*(?:<p class="sub techsub">.*?</p>)?\s*(<figure class="secfig">.*?</figure>)',
               lambda m: repl(type('M',(),{'group':lambda self,i,m=m: m.group(1) if i==1 else m.group(2)})()),s,flags=re.S)
    # NOTE techsub paragraph dropped by pattern above; restore by simpler approach below if lost
    if new!=s:
        # check techsub count loss
        if new.count('techsub')<s.count('techsub'):
            # redo preserving techsub
            def repl2(m):
                global removed,remapped
                head,sub,fig=m.group(1),m.group(2) or '',m.group(3)
                if 'figcaption' in fig: return m.group(0)
                title=re.sub('<[^>]+>','',head).lower(); img=None
                for kws,im in KW:
                    if any(k in title for k in kws): img=im;break
                if not img: return head+sub
                return head+sub+re.sub(r'src="([^"]*assets/img/)[^"]+"',r'src="\g<1>'+img+'"',fig)
            new=re.sub(r'(<h2[^>]*>.*?</h2>)\s*(<p class="sub techsub">.*?</p>)?\s*(<figure class="secfig">.*?</figure>)',repl2,s,flags=re.S)
        open(f,'w').write(new); pages+=1
print(pages,'pages audited; generic secfig removed',removed,'remapped',remapped)
