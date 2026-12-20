(function(){var S=SX,G=S.G,link='',P={url:'',cam:'',con:'',ter:''},
net=function(v){return /\{\{.*\}\}|\{[a-z_]+\}/i.test(v)?v.trim():v.trim().toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[\s]+/g,'_').replace(/[^a-z0-9_.\-]/g,'').replace(/_+/g,'_')},
enc=function(v){return encodeURIComponent(v).replace(/%7B/g,'{').replace(/%7D/g,'}')},
up=function(){var u=S.t('url'),n=[],o=G('sxOut'),b=G('sxCopia'),err='';link='';
if(u&&!/^[a-z][a-z0-9+.\-]*:\/\//i.test(u))u='https://'+u;
if(!S.t('url'))err='Scrivi l\u2019indirizzo della pagina.';else{try{var z=new URL(u);if(!/^https?:$/.test(z.protocol)||z.hostname.indexOf('.')<0||/\s/.test(u))err='Controlla l\u2019indirizzo: sembra incompleto.'}catch(e){err='Controlla l\u2019indirizzo: sembra incompleto.'}}
var L=[['utm_source','src'],['utm_medium','med'],['utm_campaign','cam'],['utm_content','con'],['utm_term','ter']].map(function(x){return[x[0],net(S.t(x[1])),S.t(x[1])]});
if(!err&&!(L[0][1]&&L[1][1]))err='Servono sorgente e mezzo.';else if(!err&&!L[2][1])err='Manca il nome della campagna.';
if(!err){var h=u.indexOf('#'),f=h<0?'':u.slice(h),r=h<0?u:u.slice(0,h),q=r.indexOf('?'),base=q<0?r:r.slice(0,q),old=q<0?[]:r.slice(q+1).split('&').filter(function(x){return x}),k=old.filter(function(x){return!/^utm_(source|medium|campaign|content|term)=/i.test(x)});
link=base+'?'+k.concat(L.filter(function(x){return x[1]}).map(function(x){return x[0]+'='+enc(x[1])})).join('&')+f;
if(k.length<old.length)n.push('Nell\u2019indirizzo c\u2019erano gi\u00e0 degli UTM: li abbiamo sostituiti.');
if(/^http:/i.test(u))n.push('L\u2019indirizzo inizia con http. Se il sito ha la versione https, usa quella.');
if(L.some(function(x){return x[1]!==x[2]}))n.push('Abbiamo sistemato i nomi: minuscole, niente spazi n\u00e9 accenti.');
if(L[0][1]==='google'&&L[1][1]==='cpc')n.push('Se Google Ads \u00e8 gi\u00e0 collegato ad Analytics con la codifica automatica, questo link non ti serve.');
if(L.some(function(x){return /@/.test(x[2])||/\d{9,}/.test(x[2])}))n.push('Sembra che ci sia un\u2019email o un telefono: non mettere dati personali nel link.');
n.push('Apri il link una volta prima di pubblicarlo.')}
o.textContent=link||err;S.w('sm',(L[0][1]||'\u2013')+' / '+(L[1][1]||'\u2013'));S.w('cm',L[2][1]||'\u2013');b.disabled=!link;S.note(n)};
S.scelta('sxCan',function(v){v=v.split('|');G('sti-src').value=v[0];G('sti-med').value=v[1];up()});
S.copia(G('sxCopia'),function(){return link});
G('sxPul').addEventListener('click',function(){['url','cam','con','ter'].forEach(function(k){G('sti-'+k).value=''});up();G('sti-url').focus()});
S.lega(up)})();
