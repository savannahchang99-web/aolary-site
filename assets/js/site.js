
(function(){
 var h=document.querySelector('header.site');
 addEventListener('scroll',function(){if(h)h.classList.toggle('shrunk',scrollY>40)},{passive:true});
 // Mega menu built from stylesheet path (prefix) + html lang
 var link=document.querySelector('link[rel=stylesheet]');
 var pre=link?link.getAttribute('href').replace('assets/css/styles.css',''):'';
 var lang=document.documentElement.lang||'en';
 var L={en:{gb:'Gas Boilers',cond:'Condensing boilers',conv:'Conventional boilers',comm:'Commercial / project',hp:'Heat Pumps',as:'Air source heat pumps',comp:'Components',comb:'Combustion systems',hx:'Heat exchangers',hyd:'Hydraulic systems',ctl:'Control systems',all:'All products →'},
 ru:{gb:'Газовые котлы',cond:'Конденсационные котлы',conv:'Обычные котлы',comm:'Коммерческие / проектные',hp:'Тепловые насосы',as:'Воздушные тепловые насосы',comp:'Компоненты',comb:'Системы сгорания',hx:'Теплообменники',hyd:'Гидравлические системы',ctl:'Системы управления',all:'Вся продукция →'},
 zh:{gb:'燃气壁挂炉',cond:'冷凝壁挂炉',conv:'常规壁挂炉',comm:'商用/工程机',hp:'热泵',as:'空气源热泵',comp:'核心配件',comb:'燃烧系统',hx:'换热器',hyd:'水力系统',ctl:'控制系统',all:'全部产品 →'}}[lang]||{};
 var d=(lang==='en'?'':lang+'/');
 var drop=document.querySelector('nav.main .hasdrop .drop');
 if(drop&&L.gb){drop.classList.add('mega');drop.innerHTML=
  '<div><h4>'+L.gb+'</h4><a href="'+pre+d+'products/c9-pro.html">'+L.cond+'<small>C9 Pro Q01 · 24–32 kW · 108%</small></a>'+
  '<a href="'+pre+d+'products/c7.html">'+L.cond+'<small>C7 · 20–40 kW · 104%</small></a>'+
  '<a href="'+pre+d+'products/a-series.html">'+L.conv+'<small>A Series · 20–40 kW · 95%</small></a>'+
  '<a href="'+pre+d+'products/as19.html">'+L.conv+'<small>AS19</small></a>'+
  '<a href="'+pre+d+'products/m6.html">'+L.comm+'<small>M6 · 50–65 kW</small></a></div>'+
  '<div><h4>'+L.hp+'</h4><a href="'+pre+d+'products/heat-pumps.html">'+L.as+'</a></div>'+
  '<div><h4>'+L.comp+'</h4><a href="'+pre+d+'components/burner.html">'+L.comb+'</a>'+
  '<a href="'+pre+d+'components/heat-exchanger.html">'+L.hx+'</a>'+
  '<a href="'+pre+d+'components/pump.html">'+L.hyd+'</a>'+
  '<a href="'+pre+d+'components/control.html">'+L.ctl+'</a>'+
  '<a href="'+pre+d+'products.html">'+L.all+'</a></div>';}
 // mega menu hover intent: keep open while moving into menu, delay close
 var hdEl=document.querySelector('nav.main .hasdrop');
 if(hdEl){var mt=null;
  hdEl.addEventListener('mouseenter',function(){clearTimeout(mt);hdEl.classList.add('open')});
  hdEl.addEventListener('mouseleave',function(){mt=setTimeout(function(){hdEl.classList.remove('open')},350)});}
 // drawer: close on link click; mega toggle on mobile
 document.querySelectorAll('nav.main a').forEach(function(a){a.addEventListener('click',function(){
   document.querySelector('nav.main').classList.remove('open')})});
 var hd=document.querySelector('nav.main .hasdrop > a');
 if(hd)hd.addEventListener('click',function(e){if(innerWidth<=768&&!hd.parentElement.classList.contains('open')){
   e.preventDefault();hd.parentElement.classList.add('open')}});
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
