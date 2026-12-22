
(function(){
 var h=document.querySelector('header.site');
 addEventListener('scroll',function(){if(h)h.classList.toggle('shrunk',scrollY>40)},{passive:true});
 // Mega menu built from stylesheet path (prefix) + html lang
 var link=document.querySelector('link[rel=stylesheet]');
 var pre=link?link.getAttribute('href').split('?')[0].replace('assets/css/styles.css','').replace('assets/css/clean.css',''):'';
 var lang=document.documentElement.lang||'en';
 var L={en:{gb:'Gas Boilers',cond:'Condensing Wall-Hung Boilers',conv:'Conventional Wall-Hung Boilers',comm:'Commercial Engineering Boilers',hp:'Heat Pumps',as:'Air source heat pumps',comp:'Components',comb:'Combustion systems',hx:'Heat exchangers',hyd:'Hydraulic systems',ctl:'Control systems',all:'All products →'},
 ru:{gb:'Газовые котлы',cond:'Конденсационные настенные котлы',conv:'Обычные настенные котлы',comm:'Коммерческие инженерные котлы',hp:'Тепловые насосы',as:'Воздушные тепловые насосы',comp:'Компоненты',comb:'Системы сгорания',hx:'Теплообменники',hyd:'Гидравлические системы',ctl:'Системы управления',all:'Вся продукция →'},
 zh:{gb:'燃气壁挂炉',cond:'冷凝壁挂炉',conv:'常规壁挂炉',comm:'商用工程机',hp:'热泵',as:'空气源热泵',comp:'核心配件',comb:'燃烧系统',hx:'换热器',hyd:'水力系统',ctl:'控制系统',all:'全部产品 →'}}[lang]||{gb:'Gas Boilers',cond:'Condensing Wall-Hung Boilers',conv:'Conventional Wall-Hung Boilers',comm:'Commercial Engineering Boilers',hp:'Heat Pumps',as:'Air source heat pumps',comp:'Components',comb:'Combustion systems',hx:'Heat exchangers',hyd:'Hydraulic systems',ctl:'Control systems',all:'All products →'};
 var d=(lang==='ru'||lang==='zh')?lang+'/':'';
 var drop=document.querySelector('nav.main .hasdrop .drop');
 if(drop&&L.gb){drop.classList.add('mega');drop.innerHTML=
  '<div><h4>'+L.gb+'</h4><a href="'+pre+d+'products/condensing.html"><strong>'+L.cond+'</strong></a>'+
  '<a href="'+pre+d+'products/c9-pro.html">Q01</a>'+
  '<a href="'+pre+d+'products/c7.html">F3</a>'+
  '<a href="'+pre+d+'products/conventional.html"><strong>'+L.conv+'</strong></a>'+
  '<a href="'+pre+d+'products/a-series.html">AS01</a>'+
  '<a href="'+pre+d+'products/as16.html">AS16</a>'+
  '<a href="'+pre+d+'products/as19.html">AS19</a>'+
  '<a href="'+pre+d+'products/max-as18.html">MAX-AS18</a>'+
  '<a href="'+pre+d+'products/bh1.html">BH1</a>'+
  '<a href="'+pre+d+'products/as06.html">AS06</a>'+
  '<a href="'+pre+d+'products/h06.html">H06</a>'+
  '<a href="'+pre+d+'products/h06b.html">H06B</a>'+
  '<a href="'+pre+d+'products/commercial.html"><strong>'+L.comm+'</strong></a>'+
  '<a href="'+pre+d+'products/m6.html">M6 / AS01-A</a>'+
  '<a href="'+pre+d+'products/eqd.html">EQD</a></div>'+
  '<div><h4>'+L.hp+'</h4><a href="'+pre+d+'products/heat-pumps.html">'+L.as+'</a></div>'+
  '<div><h4>'+L.comp+'</h4><a href="'+pre+d+'components/burner.html">'+L.comb+'</a>'+
  '<a href="'+pre+d+'components/heat-exchanger.html">'+L.hx+'</a>'+
  '<a href="'+pre+d+'components/pump.html">'+L.hyd+'</a>'+
  '<a href="'+pre+d+'components/control.html">'+L.ctl+'</a>'+
  '<a href="'+pre+d+'products.html">'+L.all+'</a></div>';}
 // mega menu: hover opens, click pins open (never jumps), sub-items clickable
 var hdEl=document.querySelector('nav.main .hasdrop');
 var hd=document.querySelector('nav.main .hasdrop > a');
 if(hdEl&&hd){var mt=null,pinned=false;
  hd.setAttribute('aria-haspopup','true');hd.setAttribute('aria-expanded','false');
  function setOpen(v){hdEl.classList.toggle('open',v);hd.setAttribute('aria-expanded',v?'true':'false');}
  hdEl.addEventListener('mouseenter',function(){clearTimeout(mt);setOpen(true)});
  hdEl.addEventListener('mouseleave',function(){if(pinned)return;mt=setTimeout(function(){setOpen(false)},500)});
  hd.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();pinned=!pinned;clearTimeout(mt);setOpen(pinned);});
  document.addEventListener('click',function(e){if(!hdEl.contains(e.target)){pinned=false;setOpen(false);}});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){pinned=false;setOpen(false);}});
  hdEl.querySelectorAll('.drop a').forEach(function(a){a.addEventListener('click',function(){pinned=false;setOpen(false);
   document.querySelector('nav.main').classList.remove('open');});});}
 // drawer: close on ordinary link click (not the mega toggle)
 document.querySelectorAll('nav.main > a').forEach(function(a){a.addEventListener('click',function(){
   document.querySelector('nav.main').classList.remove('open')})});
 // v104 mobile drawer: hamburger toggles full menu, language select cloned in
 var navEl=document.querySelector('nav.main'),menuBtn=document.querySelector('.menu-btn');
 if(navEl&&menuBtn){menuBtn.removeAttribute('onclick');menuBtn.setAttribute('aria-expanded','false');
  var langSel=document.querySelector('header.site .langsel');
  if(langSel&&!navEl.querySelector('.langsel-drawer')){var clone=langSel.cloneNode(true);
   clone.className='langsel-drawer';clone.removeAttribute('onchange');
   clone.addEventListener('change',function(){location.href=this.value;});
   navEl.appendChild(clone);}
  function setDrawer(v){navEl.classList.toggle('open',v);
   menuBtn.setAttribute('aria-expanded',v?'true':'false');menuBtn.textContent=v?'✕':'☰';}
  menuBtn.addEventListener('click',function(e){e.stopPropagation();setDrawer(!navEl.classList.contains('open'));});
  document.addEventListener('click',function(e){if(navEl.classList.contains('open')&&!navEl.contains(e.target)&&e.target!==menuBtn)setDrawer(false);});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')setDrawer(false);});
  navEl.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){
   if(!a.parentElement.classList.contains('hasdrop'))setDrawer(false);});});}
 // chapter nav highlight
 var chap=document.querySelectorAll('.chapnav a');
 if(chap.length){var secs=[].map.call(chap,function(a){return document.querySelector(a.getAttribute('href'))});
  addEventListener('scroll',function(){var idx=0;secs.forEach(function(s,i){if(s&&s.getBoundingClientRect().top<160)idx=i});
   chap.forEach(function(a,i){a.classList.toggle('on',i===idx)})},{passive:true});}
 // gallery
 document.querySelectorAll('.thumbs button').forEach(function(b){b.onclick=function(){
  var main=document.querySelector('.gallery-main img');if(main)main.src=b.dataset.src;
  document.querySelectorAll('.thumbs button').forEach(function(x){x.classList.remove('on')});b.classList.add('on')}});
 // warm carousel auto-play
 var wc=document.querySelector('.warm-carousel');
 if(wc){var sl=wc.querySelector('.slides'),n=sl.children.length,idx=0,timer;
  var dots=wc.querySelectorAll('.dots button');
  function go(i){idx=(i+n)%n;sl.style.transform='translateX(-'+idx*100+'%)';
   dots.forEach(function(d,j){d.classList.toggle('on',j===idx)});}
  function auto(){clearInterval(timer);timer=setInterval(function(){go(idx+1)},4500);}
  wc.querySelector('.prev').onclick=function(){go(idx-1);auto();};
  wc.querySelector('.next').onclick=function(){go(idx+1);auto();};
  dots.forEach(function(d,j){d.onclick=function(){go(j);auto();};});
  wc.addEventListener('mouseenter',function(){clearInterval(timer)});
  wc.addEventListener('mouseleave',auto);auto();}
})();
// v70 scroll reveal (Apple-style, restrained)
(function(){
 if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 var els=document.querySelectorAll('main h1,main h2,main h3,main figure,main .card,main .feat,main .matrix>*');
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
 els.forEach(function(el,i){if(el.closest('.warm-carousel'))return;el.classList.add('reveal');if(el.tagName==='FIGURE')el.classList.add('reveal-img');el.style.transitionDelay=(Math.min(i%4,3)*70)+'ms';io.observe(el);});
})();
