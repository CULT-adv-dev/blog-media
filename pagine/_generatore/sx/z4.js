(function(){var S=SX,G=S.G,link='',svg='',
num=function(){var x=S.t('num'),p=S.t('pre').replace(/\D/g,'').replace(/^0+/,''),n=x.replace(/\D/g,'');if(/^\s*(\+|00)/.test(x))return n.replace(/^00/,'');if(p!=='39')n=n.replace(/^0+/,'');return n?p+n:''},
qr=function(){var q=window.cultQR(0,'M');q.addData(link);q.make();var n=q.getModuleCount(),m=4,s=n+2*m,a='',y,x;for(y=0;y<n;y++)for(x=0;x<n;x++)if(q.isDark(y,x))a+='M'+(x+m)+' '+(y+m)+'h1v1h-1z';svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+s+' '+s+'" width="1000" height="1000" shape-rendering="crispEdges"><path fill="#fff" d="M0 0h'+s+'v'+s+'H0z"/><path fill="#000" d="'+a+'"/></svg>';return{q:q,n:n,m:m,s:s}},
last=null,up=function(){var n=num(),m=G('sti-msg').value,ok=n.length>=8&&n.length<=15&&S.t('pre').replace(/\D/g,''),L=[];
G('sxCar').textContent=m.length;G('sxBol').textContent=m.trim()||'La chat si apre vuota.';
link=ok?'https://wa.me/'+n+(m.trim()?'?text='+encodeURIComponent(m.trim()):''):'';
G('sxOut').textContent=link||(S.t('num')?'Controlla il numero: sembra incompleto.':'Scrivi il numero WhatsApp.');
G('sxCopia').disabled=!link;G('sxQr').classList.toggle('hm-hidden',!link);
if(link){last=qr();G('sxCod').innerHTML=svg;if(last.n>57)L.push('Il messaggio \u00e8 lungo e il QR code diventa fitto. Accorcialo, oppure stampalo pi\u00f9 grande.');L.push('Prova il link e il QR code dal tuo telefono prima di stamparli.')}S.note(L)};
S.scelta('sxEs',function(v){G('sti-msg').value=v;up()});S.copia(G('sxCopia'),function(){return link});
G('sxSvg').addEventListener('click',function(){if(link){var u=URL.createObjectURL(new Blob([svg],{type:'image/svg+xml'}));S.scarica(u,'qr-whatsapp.svg');setTimeout(function(){URL.revokeObjectURL(u)},4000)}});
G('sxPng').addEventListener('click',function(){if(!link)return;var k=Math.ceil(1000/last.s),c=S.d.createElement('canvas'),x=c.getContext('2d'),i,j;c.width=c.height=k*last.s;x.fillStyle='#fff';x.fillRect(0,0,c.width,c.width);x.fillStyle='#000';for(i=0;i<last.n;i++)for(j=0;j<last.n;j++)if(last.q.isDark(i,j))x.fillRect((j+last.m)*k,(i+last.m)*k,k,k);S.scarica(c.toDataURL('image/png'),'qr-whatsapp.png')});
S.lega(up)})();
