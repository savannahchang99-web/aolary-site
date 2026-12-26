// Load with defer after navigation has rendered. Only model IDs enter the URL.
(()=>{
const models={'c9-pro':'Q01',q01:'Q01',c7:'F3',f3:'F3','a-series':'AS01','max-as18':'MAX-AS18',...Object.fromEntries('AS16 AS19 BH1 AS06 H06 H06B M6 EQD'.split(' ').map(n=>[n.toLowerCase(),n])),...Object.fromEntries([5,6,8,10,12,15,25,30,40,50,60].map(n=>['heat-pump-'+n+'hp',n+' HP']))};
const id=location.pathname.split('/').pop().replace(/\.html$/,'');
const m=Object.hasOwn(models,id)?models[id]:null;
if(!m)return;
function link(a){
 const u=new URL(a.href,location.href);
 if(u.origin!==location.origin||!u.pathname.endsWith('/inquiry.html'))return;
 u.searchParams.set('model',m);
 const lang=document.documentElement.lang.split('-')[0];
 if(['en','ru','zh'].includes(lang))u.searchParams.set('lang',lang);
 a.href=u.href;
}
document.querySelectorAll('a[href]').forEach(link);
document.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(a)link(a)},true);
})();
