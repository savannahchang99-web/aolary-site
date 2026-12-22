import os,re,json
B=os.path.expanduser('~/workspace/business/aolary-site-new')
L={
'en':dict(dir='',pre='',title='Inquiry',hl='Heat-load estimator',pf='Parts finder'),
'zh':dict(dir='zh/',pre='../',title='询盘',hl='热负荷估算',pf='配件适配查询'),
'ru':dict(dir='ru/',pre='../',title='Запрос',hl='Расчёт тепловой нагрузки',pf='Подбор запчастей')}
# texts
T={
'en':dict(inq_h='Send an inquiry',inq_s='Tell us country, model, quantity and timeline. Your inquiry is scored for priority, saved on this device, and sent by email or WhatsApp — no account needed.',
heat_h='Heat-load estimator',heat_s='Preliminary sizing from heated area, insulation and climate. Engineering estimate only — final selection needs project design.',
parts_h='Parts compatibility finder',parts_s='Select series, power and component. Only verified part numbers are shown; unverified fitment is never recommended — send the nameplate photo to confirm.',
area='Heated area (m²)',height='Ceiling height (m)',ins='Insulation / building type',climate='Design outdoor temp. (°C)',indoor='Indoor temp. (°C)',dhw='Hot-water points',calc='Estimated heat load',rec='Recommended range',note='Basis: area × specific load adjusted for ceiling height and temperature difference, plus hot-water allowance. Not a substitute for a room-by-room heat-loss calculation.',
series='Series',power='Power (kW)',comp='Component',result='Result',confirm='Confirm by nameplate photo before ordering.',
name='Name',company='Company',country='Country / city',email='Email',wa='WhatsApp',qty='Quantity (units)',model='Model of interest',msg='Message',send_mail='Send by email',send_wa='Send by WhatsApp',score='Priority score',saved='Saved inquiries on this device',export='Export CSV'),
'zh':dict(inq_h='发送询盘',inq_s='填写国家、型号、数量和时间。询盘自动评分、保存在本机，并通过邮件或WhatsApp发送——无需注册。',
heat_h='热负荷估算',heat_s='按采暖面积、保温和气候初步选型。仅为工程估算——最终选型需正式设计。',
parts_h='配件适配查询',parts_s='选系列、功率和部件。只显示已核实型号；未核实适配绝不推荐——发铭牌照片确认。',
area='采暖面积（㎡）',height='层高（m）',ins='保温/建筑类型',climate='室外设计温度（°C）',indoor='室内温度（°C）',dhw='热水点数量',calc='估算热负荷',rec='推荐功率段',note='依据：面积×单位热指标，按层高和温差修正，加热水余量。不能替代逐室热负荷计算。',
series='系列',power='功率（kW）',comp='部件',result='结果',confirm='订货前发铭牌照片确认。',
name='姓名',company='公司',country='国家/城市',email='邮箱',wa='WhatsApp',qty='数量（台）',model='意向型号',msg='留言',send_mail='邮件发送',send_wa='WhatsApp发送',score='优先级评分',saved='本机已保存询盘',export='导出CSV'),
'ru':dict(inq_h='Отправить запрос',inq_s='Укажите страну, модель, количество и сроки. Запрос оценивается, сохраняется на устройстве и отправляется по email или WhatsApp.',
heat_h='Расчёт тепловой нагрузки',heat_s='Предварительный подбор по площади, утеплению и климату. Только оценка — окончательный выбор требует проекта.',
parts_h='Подбор запчастей',parts_s='Выберите серию, мощность и узел. Показываются только проверенные артикулы; непроверенная совместимость не рекомендуется — пришлите фото шильдика.',
area='Отапливаемая площадь (м²)',height='Высота потолка (м)',ins='Утепление / тип здания',climate='Расчётная наружная темп. (°C)',indoor='Внутренняя темп. (°C)',dhw='Точек горячей воды',calc='Расчётная нагрузка',rec='Рекомендуемый диапазон',note='Основа: площадь × удельная нагрузка с поправкой на высоту и перепад температур плюс запас на ГВС. Не заменяет по-комнатный расчёт теплопотерь.',
series='Серия',power='Мощность (кВт)',comp='Узел',result='Результат',confirm='Перед заказом подтвердите фото шильдика.',
name='Имя',company='Компания',country='Страна / город',email='Email',wa='WhatsApp',qty='Количество (шт.)',model='Интересующая модель',msg='Сообщение',send_mail='Отправить по email',send_wa='Отправить в WhatsApp',score='Приоритет',saved='Сохранённые запросы',export='Экспорт CSV')}
def page(lang,slug,title,main):
 d=L[lang]; src=open(f"{B}/{d['dir']}tools.html").read()
 head=src[:src.find('<main')]; foot=src[src.find('</main>'):]
 head=re.sub(r'<title>[^<]*</title>',f'<title>{title} | Aolary</title>',head)
 head=re.sub(r'href="https://aolarytech.com/[^"]*"',f'href="https://aolarytech.com/{d["dir"]}{slug}"',head)
 open(f"{B}/{d['dir']}{slug}",'w').write(head+main+foot)
 return f"{d['dir']}{slug}"
made=[]
for lang in L:
 t=T[lang]; pre=L[lang]['pre']
 # heat load
 main=f'''<main><section class="sec top"><div class="wrap"><h1 class="h1">{t['heat_h']}</h1><p class="sub">{t['heat_s']}</p>
<div class="calc" style="max-width:860px;margin:24px auto"><label>{t['area']}</label><input id="hl-a" type="number" value="120" min="10">
<label>{t['height']}</label><input id="hl-h" type="number" value="2.8" step="0.1">
<label>{t['ins']}</label><select id="hl-i"><option value="45">New / well insulated · 45 W/m²</option><option value="65" selected>Standard · 65 W/m²</option><option value="90">Old / poor insulation · 90 W/m²</option><option value="120">Very cold / uninsulated · 120 W/m²</option></select>
<label>{t['climate']}</label><input id="hl-o" type="number" value="-15"><label>{t['indoor']}</label><input id="hl-n" type="number" value="21">
<label>{t['dhw']}</label><input id="hl-d" type="number" value="1" min="0">
<div class="out" id="hl-out">—</div><div id="hl-rec"></div><p class="note">{t['note']}</p>
<p><a class="btn" href="inquiry.html" id="hl-inq">{t['inq_h']} →</a></p></div></div></section>
<script>function hl(){{var a=+document.getElementById('hl-a').value||0,h=+document.getElementById('hl-h').value||2.8,i=+document.getElementById('hl-i').value,o=+document.getElementById('hl-o').value,n=+document.getElementById('hl-n').value,d=+document.getElementById('hl-d').value||0;
var kw=a*i/1000*(h/2.8)*Math.max(.6,(n-o)/36)+d*2;kw=Math.round(kw*10)/10;
var rec=kw<=20?'20 kW · A / C7':kw<=24?'24 kW · A / C7 / C9 Pro':kw<=28?'28 kW · A / C7 / C9 Pro':kw<=32?'32 kW · A / C7 / C9 Pro':kw<=40?'40 kW · A / C7':'50–65 kW · M6 / cascade';
document.getElementById('hl-out').textContent='{t['calc']}: '+kw+' kW';document.getElementById('hl-rec').textContent='{t['rec']}: '+rec;
document.getElementById('hl-inq').href='inquiry.html?model='+encodeURIComponent(rec)+'&note='+encodeURIComponent('{t['calc']} '+kw+' kW, '+a+' m²');}}
document.querySelectorAll('input,select').forEach(e=>e.addEventListener('input',hl));hl();</script></main>'''
 made.append(page(lang,'heat-load.html',t['heat_h'],main))
 # parts
 main=f'''<main><section class="sec top"><div class="wrap"><h1 class="h1">{t['parts_h']}</h1><p class="sub">{t['parts_s']}</p>
<div class="calc" style="max-width:860px;margin:24px auto"><label>{t['series']}</label><select id="pf-s"><option>A Series</option><option>C7 (F3)</option><option>C9 Pro (Q01)</option><option>M6</option><option>AS19</option></select>
<label>{t['power']}</label><select id="pf-p"><option>20</option><option selected>24</option><option>28</option><option>32</option><option>40</option><option>50</option><option>65</option></select>
<label>{t['comp']}</label><select id="pf-c"><option value="valve">Gas proportional valve</option><option value="fan">Fan</option><option value="vessel">Expansion vessel</option><option value="pump">Circulation pump</option><option value="plate">Plate heat exchanger</option><option value="main">Main heat exchanger</option><option value="burner">Burner</option><option value="control">Control system</option></select>
<div class="out" id="pf-out">—</div><p class="note">{t['confirm']}</p><p><a class="btn" id="pf-inq" href="inquiry.html">{t['inq_h']} →</a></p></div></div></section>
<script>var KNOWN={{valve:'PCV-B01 (verified model on file)',fan:'YS-BBGL35D (verified model on file)',vessel:'6 L (verified size on file)',pump:'GRUNDFOS (brand verified; exact model by nameplate)'}};
function pf(){{var s=document.getElementById('pf-s').value,p=document.getElementById('pf-p').value,c=document.getElementById('pf-c').value;
var r=KNOWN[c]||'No verified part number on file — do not order by guess. Send nameplate + part photo.';
document.getElementById('pf-out').textContent=s+' '+p+' kW · '+r;
document.getElementById('pf-inq').href='inquiry.html?model='+encodeURIComponent(s+' '+p+'kW '+c)+'&note='+encodeURIComponent(r);}}
document.querySelectorAll('select').forEach(e=>e.addEventListener('change',pf));pf();</script></main>'''
 made.append(page(lang,'parts-finder.html',t['parts_h'],main))
 # inquiry
 main=f'''<main><section class="sec top"><div class="wrap"><h1 class="h1">{t['inq_h']}</h1><p class="sub">{t['inq_s']}</p>
<div class="calc" style="max-width:860px;margin:24px auto">
<label>{t['name']}</label><input id="q-name"><label>{t['company']}</label><input id="q-company">
<label>{t['country']}</label><input id="q-country"><label>{t['email']}</label><input id="q-email" type="email">
<label>{t['wa']}</label><input id="q-wa"><label>{t['model']}</label><input id="q-model">
<label>{t['qty']}</label><input id="q-qty" type="number" min="1"><label>{t['msg']}</label><textarea id="q-msg" rows="4" style="width:100%"></textarea>
<div class="out" id="q-score">{t['score']}: —</div>
<p><button class="btn" onclick="sendQ('mail')">{t['send_mail']}</button> <button class="btn" onclick="sendQ('wa')">{t['send_wa']}</button> <button class="btn" onclick="exportQ()">{t['export']}</button></p>
<p class="note">savannah.chang@aolarytech.com · WhatsApp +86 18923280374</p><div id="q-list"></div></div></div></section>
<script>var P=new URLSearchParams(location.search);if(P.get('model'))document.getElementById('q-model').value=P.get('model');if(P.get('note'))document.getElementById('q-msg').value=P.get('note');
function val(id){{return document.getElementById(id).value.trim()}}
function score(){{var s=0;if(val('q-country'))s+=20;if(val('q-model'))s+=20;var q=+val('q-qty');if(q>=100)s+=30;else if(q>=10)s+=20;else if(q>0)s+=10;if(val('q-company'))s+=15;if(val('q-email')||val('q-wa'))s+=15;document.getElementById('q-score').textContent='{t['score']}: '+s+'/100';return s}}
document.querySelectorAll('input,textarea').forEach(e=>e.addEventListener('input',score));score();
function sendQ(ch){{var d={{time:new Date().toISOString(),name:val('q-name'),company:val('q-company'),country:val('q-country'),email:val('q-email'),wa:val('q-wa'),model:val('q-model'),qty:val('q-qty'),msg:val('q-msg'),score:score(),source:location.href}};
var all=JSON.parse(localStorage.getItem('aolary-leads')||'[]');all.push(d);localStorage.setItem('aolary-leads',JSON.stringify(all));listQ();
var body=Object.entries(d).map(e=>e[0]+': '+e[1]).join('\\n');
if(ch=='mail')location.href='mailto:savannah.chang@aolarytech.com?subject='+encodeURIComponent('Aolary inquiry '+(d.model||''))+'&body='+encodeURIComponent(body);
else open('https://wa.me/8618923280374?text='+encodeURIComponent(body));}}
function listQ(){{var all=JSON.parse(localStorage.getItem('aolary-leads')||'[]');document.getElementById('q-list').innerHTML='<p class="note">{t['saved']}: '+all.length+'</p>'}}
function exportQ(){{var all=JSON.parse(localStorage.getItem('aolary-leads')||'[]');if(!all.length)return;var csv=Object.keys(all[0]).join(',')+'\\n'+all.map(r=>Object.values(r).map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\\n');
var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{{type:'text/csv'}}));a.download='aolary-leads.csv';a.click()}}listQ();</script></main>'''
 made.append(page(lang,'inquiry.html',t['inq_h'],main))
 # link cards into tools + components
 for f,links in [(f"{L[lang]['dir']}tools.html",[('heat-load.html',t['heat_h']),('parts-finder.html',t['parts_h']),('inquiry.html',t['inq_h'])]),
                 (f"{L[lang]['dir']}components.html",[('parts-finder.html',t['parts_h'])])]:
  p=f"{B}/{f}"
  if os.path.exists(p):
   s=open(p).read()
   add=''.join(f'<p><a class="more" href="{u}">{n} →</a></p>' for u,n in links if u not in s)
   if add: open(p,'w').write(s.replace('</main>',add+'</main>')); made.append(f)
# sitemap
sm=f"{B}/sitemap.xml"; s=open(sm).read()
for m in made:
 if m.endswith('.html') and m not in s: s=s.replace('</urlset>',f'<url><loc>https://aolarytech.com/{m}</loc></url></urlset>')
open(sm,'w').write(s); made.append('sitemap.xml')
print('\n'.join(sorted(set(made))))
