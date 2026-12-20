(function(){
var R=document.getElementById('hm'),NS='http://www.w3.org/2000/svg',RM=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;
function $(r,s){return r.querySelector(s)}
function N(p,h){var g=document.createElementNS(NS,'g');g.innerHTML=h;p.appendChild(g);return g}
function ic(n,x,y,s,c){return '<use href="#gi-'+n+'" x="'+(x-s/2)+'" y="'+(y-s/2)+'" width="'+s+'" height="'+s+'" color="'+(c||'#fff')+'"/>'}
function tx(x,y,t,f,w,c,a){return '<text x="'+x+'" y="'+y+'" font-size="'+f+'" font-weight="'+(w||700)+'" fill="'+(c||'#000')+'" text-anchor="'+(a||'start')+'">'+t+'</text>'}
function rc(x,y,w,h,r,f,e){return '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+r+'" fill="'+f+'" '+(e||'')+'/>'}
function at(g,x,y,e){g.setAttribute('transform','translate('+x+' '+y+')'+(e||''))}
function btn(g,f,l){g.setAttribute('role','button');g.setAttribute('tabindex','0');if(l)g.setAttribute('aria-label',l);g.classList.add('hm-gk');g.addEventListener('click',f);g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();f(e)}})}
function mix(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function festa(s){if(RM)return;var h='',C=['#2cb466','#8ec641','#000','#fff'];for(var i=0;i<26;i++)h+='<rect class="hm-cz" x="'+(60+Math.random()*600)+'" y="'+(40+Math.random()*120)+'" width="'+(12+Math.random()*12)+'" height="10" rx="3" fill="'+C[i%4]+'" style="animation-delay:'+(Math.random()*.4).toFixed(2)+'s;--r:'+Math.round(Math.random()*500-250)+'deg"/>';var g=N(s,h);g.setAttribute('pointer-events','none');setTimeout(function(){g.remove()},2600)}
/* Analytics: visto, iniziato, finito, contatti. Passa da Tag Manager, quindi rispetta il banner dei cookie */
var NOMI={D:'Acchiappa il lead',E:'Il lead sei tu',F:'Trova le coppie',G:'Prendi i lead buoni',H:'Flipper',J:'Conquista la zona',K:'Giro d affari',L:'Gioco dell oca',M:'Cruciverba',N:'Via i perditempo',O:'Labirinto dei lead'};
function conta(e,k){if(window.cultProva)return;try{window.dataLayer=window.dataLayer||[];(function(){dataLayer.push(arguments)})('event',e,{event_category:'Giochi home',event_label:NOMI[k]||k,send_to:'G-ZT983ZFPYV'})}catch(x){}}
/* riquadro finale uguale per tutti i giochi */
function fine(s,tit,righe,again){var B0=$(s,'.hm-gb0')||$(s,'.hm-gd0'),L0=$(s,'.hm-gl');if(B0)B0.style.display='none';L0.style.display='none';var h=rc(56,164,608,600,30,'#fff')+'<circle cx="92" cy="214" r="9" fill="#8ec641"/>'+tx(112,224,s.dataset.g==='E'?'Nuovo lead':'Partita finita',28)+tx(628,224,'adesso',26,500,'#5b6560','end')+tx(88,290,tit,40);
righe.forEach(function(r,i){var y=356+i*56;h+=ic('check',104,y-9,32,'#2cb466')+tx(134,y,r[0],28,500,'#3a403d')+tx(628,y,r[1],28,700,'#000','end')});
var g=N(s,h),a=document.createElementNS(NS,'a');a.setAttribute('href','https://cultadv.com/contatti/');a.setAttribute('class','hm-gk');a.innerHTML=rc(88,548,544,88,44,'#2cb466')+tx(360,603,'Voglio lead così',31,700,'#fff','middle');g.appendChild(a);
var b=N(g,rc(88,650,544,84,42,'#fff','stroke="#000" stroke-width="3"')+tx(360,703,'Gioca ancora',29,700,'#000','middle'));btn(b,function(){g.remove();if(B0)B0.style.display='';L0.style.display='';again()},'Gioca ancora');festa(s);conta('gioco_finito',s.dataset.g);a.addEventListener('click',function(){conta('gioco_contatti',s.dataset.g)});return g}
function dire(s,t){$(s,'.hm-gl').textContent=t}
function punti(s,t){$(s,'.hm-gp').textContent=t}
function visibile(s){var r=s.getBoundingClientRect();return r.width>0&&r.bottom>0&&r.top<innerHeight}

var G={
/* ---- acchiappa il lead */
D:function(s){var F=$(s,'.hm-gf0'),M,B,st,x,t0,tr,lead,k=0,last;
function nuovo(){F.textContent='';k++;tr=0;lead=0;st='fermo';x=360;punti(s,'0 lead');dire(s,'Prendi i verdi: hanno davvero bisogno di te');lab('Gioca');
var T=mix([1,1,1,0,0,0]);B=T.map(function(v,i){var X=112+i*99,g=N(F,'<circle r="45" fill="'+(v?'#2cb466':'#fff')+'" stroke="'+(v?'#2cb466':'#cfd8d3')+'" stroke-width="3"/>'+ic(v?'user-check':'eye',0,0,48,v?'#fff':'#8a948f')+'<path d="M-30-18A36 36 0 0 1-8-35" stroke="#fff" stroke-opacity=".7" stroke-width="6" fill="none" stroke-linecap="round"/>');at(g,X,572);return{v:v,x:X,g:g,on:1}});
M=N(F,'<path class="hm-fu" d="M0-400V-58" stroke="#5b6560" stroke-width="10"/><path d="M-56 42V-4A56 56 0 0 1 56-4V42H23V-2A23 23 0 0 0-23-2V42Z" fill="#000"/><rect x="-56" y="22" width="33" height="22" fill="#8ec641"/><rect x="23" y="22" width="33" height="22" fill="#8ec641"/>');at(M,x,280)}
function lab(t){var b=$(s,'.hm-gb0 text');b.textContent=t}
function gira(q){var me=k;last=0;t0=q||0;requestAnimationFrame(function f(n){if(me!==k||st!=='gira')return;if(last&&visibile(s))t0+=Math.min(50,n-last);last=n;x=360-250*Math.cos(t0/(RM?1500:820)+1.57);at(M,x,280);requestAnimationFrame(f)})}
function va(y0,y1,ms,cb,o){var me=k,a;requestAnimationFrame(function f(n){if(me!==k)return;a=a||n;var p=Math.min(1,(n-a)/ms),e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2,y=y0+(y1-y0)*e;at(M,x,y);if(o)at(o.g,x,y+78);p<1?requestAnimationFrame(f):cb()})}
function premi(){if(st==='fermo'){st='gira';lab('Acchiappa!');dire(s,'Premi quando sei sopra un verde');gira(0)}
else if(st==='gira'){st='giu';tr++;var v=null;B.forEach(function(b){if(b.on&&Math.abs(b.x-x)<50&&(!v||Math.abs(b.x-x)<Math.abs(v.x-x)))v=b});
va(280,494,420,function(){if(v)F.insertBefore(v.g,M);va(494,280,520,function(){if(v){v.on=0;v.g.remove();if(v.v){lead++;dire(s,'Preso! È un contatto buono')}else dire(s,'Solo un curioso. Riprova!')}else dire(s,'A vuoto. Riprova!');punti(s,lead+' lead');
if(tr>=3){st='fine';var me=k;setTimeout(function(){if(me===k)fine(s,lead?lead===3?'Tre su tre, complimenti!':'Ne hai preso'+(lead>1?'i':'')+' '+lead+' su 3':'Non è così facile, vero?',[['Tentativi','3'],['Lead verificati',String(lead)],['Con CULT adv','solo quelli buoni']],nuovo)},900)}else{st='gira';gira(t0)}},v)})}}
btn($(s,'.hm-gb0'),premi);nuovo()},
/* ---- tre domande */
E:function(s){var F=$(s,'.hm-gf0'),Q=[['Che cosa vendi?',[['house','Prodotti per la casa'],['graduation-cap','Corsi e formazione'],['handshake','Servizi']]],['Dove cerchi clienti?',[['map-pin','Nella mia città'],['map','Nella mia regione'],['globe','In tutta Italia']]],['Quando vuoi partire?',[['zap','Subito'],['calendar','Entro un mese'],['lightbulb','Sto valutando']]]],A,n,ok;
function mostra(){ok=1;F.textContent='';punti(s,n*50+' punti');var q=Q[n],h=tx(88,226,'Livello '+(n+1)+' di 3',26,600,'#3a403d')+rc(88,246,544,14,7,'#e4eae7')+rc(88,246,544*(n+1)/3,14,7,'#2cb466')+tx(88,326,q[0],42);N(F,h);
q[1].forEach(function(o,i){var y=360+i*128,g=N(F,rc(88,y,544,108,28,'#fff','stroke="#cfd8d3" stroke-width="3" class="hm-go0"')+'<circle cx="150" cy="'+(y+54)+'" r="35" fill="#e6f5ec"/>'+ic(o[0],150,y+54,38,'#2cb466')+tx(206,y+65,o[1],30));btn(g,function(){if(!ok)return;ok=0;A[n]=o[1];g.classList.add('hm-gsi');dire(s,['Bella scelta: +50 punti','Perfetto: +50 punti','Fatto!'][n]);punti(s,(n+1)*50+' punti');setTimeout(function(){n++;n<3?mostra():fine(s,'Il lead sei tu!',[['Vendi',A[0]],['Zona',A[1].replace('Nella mia città','La tua città').replace('Nella mia regione','La tua regione').replace('In tutta Italia','Tutta Italia')],['Partenza',A[2]]],via)},RM?250:520)},o[1])})}
function via(){A=[];n=0;dire(s,'Rispondi con un tocco');mostra()}via()},
/* ---- trova le coppie */
F:function(s){var F=$(s,'.hm-gf0'),T=[['megaphone','Annuncio'],['gamepad-2','Gioco'],['phone','Contatto'],['trophy','Cliente']],ap,mo,fa,ok;
function via(){F.textContent='';ap=[];mo=0;fa=0;ok=1;punti(s,'0 mosse');dire(s,'Gira due carte e trova le coppie');
T.forEach(function(t,i){var X=136+i*150;if(i)N(F,'<path d="M'+(X-96)+' 700h36" stroke="#cfd8d3" stroke-width="6" stroke-linecap="round" stroke-dasharray="2 14"/>');t.g=N(F,'<circle cx="'+X+'" cy="694" r="38" fill="#e4eae7"/>'+ic(t[0],X,694,40,'#8a948f')+tx(X,758,t[1],24,600,'#5b6560','middle'))});
mix([0,1,2,3,0,1,2,3]).forEach(function(v,i){var X=76+(i%4)*145,Y=190+(i>3?220:0),g=N(F,'<g class="hm-re">'+rc(X,Y,133,200,24,'#2cb466')+'<path transform="translate('+(X+66)+' '+(Y+104)+')" d="M-34 24L-40-20L-17-2L0-32L17-2L40-20L34 24Z" fill="#fff"/></g><g class="hm-fr">'+rc(X,Y,133,200,24,'#fff','stroke="#2cb466" stroke-width="5"')+ic(T[v][0],X+66,Y+100,76,'#2cb466')+'</g>');g.classList.add('hm-ca');
btn(g,function(){if(!ok||g.classList.contains('hm-su'))return;g.classList.add('hm-su');g.setAttribute('aria-label',T[v][1]);ap.push([v,g]);if(ap.length<2)return;mo++;punti(s,mo+(mo===1?' mossa':' mosse'));var a=ap;ap=[];
if(a[0][0]===a[1][0]){fa++;T[v].g.querySelector('circle').setAttribute('fill',v>1?'#8ec641':'#2cb466');T[v].g.querySelector('use').setAttribute('color','#fff');T[v].g.querySelector('text').setAttribute('fill','#000');dire(s,['L’annuncio incuriosisce','Il gioco fa rispondere','La risposta diventa un contatto','Il contatto diventa un cliente'][v]);if(fa===4){ok=0;setTimeout(function(){fine(s,'Percorso completato!',[['Coppie','4 su 4'],['Mosse',String(mo)],['Risultato','un nuovo cliente']],via)},1100)}}
else{ok=0;setTimeout(function(){a.forEach(function(x){x[1].classList.remove('hm-su');x[1].setAttribute('aria-label','Carta coperta')});ok=1},850)}},'Carta coperta')})}via()},
/* ---- prendi i contatti buoni */
G:function(s){var F=$(s,'.hm-gf0'),P,C,L,X,tx0,k=0,st,pt,tm,DUR=20;
function nuovo(){k++;st='fermo';F.textContent='';C=[];pt=0;X=tx0=360;punti(s,'0 lead');dire(s,'Sposta il magnete e prendi i verdi');L=N(F,'');[[170,250,1],[330,340,0],[480,230,1],[580,400,1],[230,440,0]].forEach(function(a){var g=N(L,pal(a[2]));at(g,a[0],a[1])});
P=N(F,'<path d="M-64-40V6A64 64 0 0 0 64 6V-40H27V4A27 27 0 0 1-27 4V-40Z" fill="#000"/><rect x="-64" y="-44" width="37" height="24" fill="#8ec641"/><rect x="27" y="-44" width="37" height="24" fill="#8ec641"/>');at(P,X,560);$(s,'.hm-gb0').style.display='';$(s,'.hm-gb0 text').textContent='Gioca'}
function pal(v){return '<circle r="36" fill="'+(v?'#2cb466':'#fff')+'" stroke="'+(v?'#2cb466':'#cfd8d3')+'" stroke-width="3"/>'+ic(v?'user-check':'eye',0,0,40,v?'#fff':'#8a948f')}
function via(){var me=++k,last=0,pr=0;st='va';L.textContent='';C=[];pt=0;tm=DUR;$(s,'.hm-gb0').style.display='none';requestAnimationFrame(function f(n){if(me!==k)return;if(last&&visibile(s)){var d=Math.min(50,n-last)/1000;tm-=d;pr-=d;if(pr<=0&&tm>1.2){var v=Math.random()<.6?1:0,g=N(L,pal(v));C.push({v:v,g:g,x:100+Math.random()*520,y:150,s:175+Math.random()*90+(DUR-tm)*5});pr=.62}
X+=(tx0-X)*Math.min(1,d*16);at(P,X,560);C=C.filter(function(c){c.y+=c.s*d;at(c.g,c.x,c.y);if(c.y>505&&c.y<585&&Math.abs(c.x-X)<74){pt=Math.max(0,pt+(c.v?1:-1));punti(s,pt+' lead');c.g.remove();return false}if(c.y>650){c.g.remove();return false}return true});dire(s,'Ancora '+Math.max(0,Math.ceil(tm))+' secondi')}
last=n;if(tm<=0){st='fine';L.textContent='';fine(s,pt>9?'Che presa!':pt>4?'Buona partita!':'Serve allenamento!',[['Lead presi',String(pt)],['Curiosi','lasciati fuori'],['Con CULT adv','ogni giorno']],nuovo);return}requestAnimationFrame(f)})}
function dove(e){var m=s.getScreenCTM();if(!m)return;tx0=Math.max(120,Math.min(600,(e.clientX-m.e)/m.a))}
s.addEventListener('pointermove',function(e){if(st==='va')dove(e)});s.addEventListener('pointerdown',function(e){if(st==='va')dove(e)});
s.addEventListener('keydown',function(e){if(st!=='va')return;if(e.key==='ArrowLeft'){tx0=Math.max(120,tx0-70);e.preventDefault()}if(e.key==='ArrowRight'){tx0=Math.min(600,tx0+70);e.preventDefault()}});
btn($(s,'.hm-gb0'),function(){if(st==='fermo'){via();s.setAttribute('tabindex','-1');s.focus({preventScroll:true})}});nuovo()}};
/* ---- funzioni comuni ai giochi da tavolo */
function dado(x,y,n,f,d){var P={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]}[n]||[],h=rc(x,y,76,76,18,f,'stroke="#cfd8d3" stroke-width="2"');P.forEach(function(i){h+='<circle cx="'+(x+20+(i%3)*18)+'" cy="'+(y+20+Math.floor(i/3)*18)+'" r="7.500" fill="'+d+'"/>'});return h}
function d6(){return 1+Math.floor(Math.random()*6)}
function pedina(){return '<ellipse cx="0" cy="3" rx="24" ry="7" opacity=".2"/><path d="M-22 0C-22-12-12-16-10-30C-12-35-11-39-7-41A18 18 0 1 1 7-41C11-39 12-35 10-30C12-16 22-12 22 0Z" fill="#000" stroke="#fff" stroke-width="3"/><path d="M-15-70L-17-87L-8-79L0-91L8-79L17-87L15-70Z" fill="#8ec641" stroke="#fff" stroke-width="2.500"/>'}
function passi(P,da,a,pos,cb,vivo){var i=da,s=a>da?1:-1;(function f(){if(!vivo())return;if(i===a)return cb();i+=s;var p=pos(i);at(P,p[0],p[1]);setTimeout(f,RM?60:210)})()}

/* ---- conquista le zone */
G.J=function(s){var F=$(s,'.hm-gf0'),k=0,Z,n,ok,Dd,R=45,
T=[['Piemonte',0,0],['Lombardia',1,0],['Veneto',2,0],['Friuli',3,0],['Liguria',.5,1],['Emilia-Romagna',1.5,1],['Toscana',1,2],['Umbria',2,2],['Marche',3,2],['Lazio',2.5,3],['Abruzzo',3.5,3],['Campania',3,4],['Puglia',4,4],['Calabria',3.5,5],['Sicilia',2.2,5.35],['Sardegna',.35,3.75]],MARE=[[13,14],[9,15],[6,15]];
function xy(t){return[200+t[1]*80,217+t[2]*69.5]}
function vic(a,b){var p=xy(T[a]),q=xy(T[b]);return Math.hypot(p[0]-q[0],p[1]-q[1])<98||MARE.some(function(m){return m[0]===a&&m[1]===b||m[0]===b&&m[1]===a})}
function esa(x,y){var h='';for(var i=0;i<6;i++){var a=Math.PI/3*i+Math.PI/6;h+=(i?'L':'M')+(x+R*Math.cos(a)).toFixed(1)+' '+(y+R*Math.sin(a)).toFixed(1)}return h+'Z'}
function mie(){return Z.filter(function(z){return z.m}).length}
function agg(){punti(s,mie()+(mie()===1?' zona':' zone'));Z.forEach(function(z,i){var v=!z.m&&Z.some(function(q,j){return q.m&&vic(i,j)});z.v=v;z.g.setAttribute('class','hm-gk'+(v?' hm-gv0':''));z.p.setAttribute('fill',z.m?'#2cb466':v?'#fff':'#dfe6e2');z.p.setAttribute('stroke',v?'#2cb466':'#fff');z.u.innerHTML=z.m?ic(i===9?'house':'flag',z.x,z.y,36,'#fff'):v?ic('shield',z.x,z.y,32,'#8a948f'):'';z.g.setAttribute('aria-label',T[i][0]+(z.m?', tua':v?', attaccabile':', lontana'))})}
function dadi(a,b){Dd.innerHTML=dado(96,690,a,'#fff','#2cb466')+tx(190,739,'Tu',28,700,'#fff')+dado(548,690,b,'#000','#fff')+tx(530,739,'Concorrenti',28,700,'#fff','end')}
function via(){k++;F.textContent='';n=8;ok=1;MARE.forEach(function(m){var a=xy(T[m[0]]),b=xy(T[m[1]]);N(F,'<path d="M'+a+'L'+b+'" stroke="#2cb466" stroke-width="5" stroke-dasharray="2 13" stroke-linecap="round"/>')});
Z=T.map(function(t,i){var p=xy(t),g=N(F,'<path d="'+esa(p[0],p[1])+'" stroke-width="5" stroke-linejoin="round"/><g></g>'),z={x:p[0],y:p[1],g:g,p:g.firstChild,u:g.lastChild,m:i===9};btn(g,function(){colpo(i)},t[0]);return z});Dd=N(F.parentNode.parentNode,'');s.__d&&s.__d.remove();s.__d=Dd;dadi(6,1);agg();dire(s,'Tocca una zona vicina per conquistarla')}
function colpo(i){var z=Z[i],me=k;if(!ok||n<1)return;if(!z.v){dire(s,z.m?T[i][0]+': qui ci sei già':'Troppo lontana: parti dalle vicine');return}ok=0;n--;var c=0,a,b;(function gira(){if(me!==k)return;a=d6();b=d6();dadi(a,b);if(++c<(RM?1:7))return setTimeout(gira,70);
if(a>=b){z.m=true;agg();dire(s,'Conquistata: '+T[i][0]+'! Campagne rimaste: '+n)}else dire(s,'Respinto! Campagne rimaste: '+n);
if(n<1||mie()===T.length)setTimeout(function(){if(me!==k)return;Dd.textContent='';var m=mie();fine(s,m>6?'Che espansione!':m>3?'Buona conquista!':'Terreno difficile!',[['Zone conquistate',(m-1)+' su 8'],['Punto di partenza','Lazio'],['Prossima zona','la tua']],via)},1100);else ok=1})()}
via()};

/* ---- il giro d'affari */
G.K=function(s){var F=$(s,'.hm-gf0'),k=0,C=[['flag','Partenza',0],['users','Meta Ads',1],['gift','Passaparola',2],['search','Google Ads',1],['video','TikTok Ads',1],['clock','Richiami tardi',3],['message-circle','WhatsApp',1],['mail','Newsletter',1],['trending-up','Recensione top',2],['file-text','Landing page',1],['store','Evento',1],['eye','Solo curiosi',3]],P,B,L,p,lan,own,st,Ce,bt=$(s,'.hm-gb0'),b2=$(s,'.hm-gb1');
function pos(i){var a=(i%12)/12*2*Math.PI-Math.PI/2;return[360+246*Math.cos(a),424+166*Math.sin(a)]}
function lab(b,t){$(b,'text').textContent=t}
function due(v){b2.style.display=v?'':'none';var r=$(bt,'rect'),t=$(bt,'text');r.setAttribute('width',v?310:548);t.setAttribute('x',v?241:360)}
function cen(d){Ce.innerHTML=dado(322,326,d||6,'#fff','#2cb466')+tx(360,450,B+' €',42,700,'#000','middle')+tx(360,484,'budget',25,500,'#3a403d','middle')+tx(360,520,'Lanci: '+lan,25,600,'#3a403d','middle');punti(s,L+' lead')}
function cas(i){var c=C[i],q=own[i],g=s.querySelector('[data-c="'+i+'"]');g.querySelector('circle').setAttribute('fill',q?'#2cb466':c[2]===1?'#fff':c[2]===3?'#000':'#8ec641');g.querySelector('use').setAttribute('color',c[2]===1&&!q?'#2cb466':'#fff')}
function via(){k++;F.textContent='';B=500;L=0;p=0;lan=8;own={};st='tira';N(F,'<ellipse cx="360" cy="424" rx="246" ry="166" fill="none" stroke="#dfe6e2" stroke-width="30"/>');C.forEach(function(c,i){var q=pos(i),g=N(F,'<circle cx="'+q[0]+'" cy="'+q[1]+'" r="41" stroke="#2cb466" stroke-width="4"/>'+ic(c[0],q[0],q[1],38,'#fff'));g.setAttribute('data-c',i);cas(i)});Ce=N(F,'');P=N(F,pedina());P.setAttribute('pointer-events','none');at(P,pos(0)[0],pos(0)[1]+12);due(0);lab(bt,'Tira il dado');cen();dire(s,'Compra canali: ogni volta che torni, lead')}
function poi(t){dire(s,t);due(0);if(lan<1){st='fine';var me=k;setTimeout(function(){if(me===k)fine(s,L>13?'Affare fatto!':L>6?'Buon investimento!':'Budget da rivedere!',[['Lead raccolti',String(L)],['Canali attivi',String(Object.keys(own).length)],['Budget rimasto',B+' €']],via)},1300);return}st='tira';lab(bt,'Tira il dado')}
function arriva(){var c=C[p],o=own[p];if(c[2]===0){poi('Di nuovo alla partenza: si riparte!')}
else if(c[2]===2){L+=2;cen();poi(c[1]+': +2 lead')}else if(c[2]===3){var m=Math.min(50,B);B-=m;cen();poi(c[1]+': perdi '+m+' €')}
else if(o){L+=4;cen();poi(c[1]+' lavora per te: +4 lead')}else if(B<100){L+=1;cen();poi(c[1]+': budget finito, ma +1 lead')}else{st='scegli';dire(s,c[1]+': investi 100 €?');due(1);lab(bt,'Investi')}}
btn(bt,function(){if(st==='tira'){st='va';lan--;var me=k,c=0,d;(function g(){if(me!==k)return;d=d6();cen(d);if(++c<(RM?1:7))return setTimeout(g,70);var a=p+d;passi(P,p,a,function(i){var q=pos(i);return[q[0],q[1]+12]},function(){if(a>=12){B+=200;p=a-12;cen(d);if(p===0)return poi('Giro completo: +200 € di budget')}else p=a;arriva()},function(){return me===k})})()}
else if(st==='scegli'){B-=100;own[p]=1;L+=2;cas(p);cen();poi(C[p][1]+' è tuo: +2 lead')}});
btn(b2,function(){if(st==='scegli')poi('Hai passato. Tocca a te')});via()};

/* ---- gioco dell'oca */
G.L=function(s){var F=$(s,'.hm-gf0'),k=0,P,p,lan,st,bt=$(s,'.hm-gb0'),O=[4,9,15,19],E={6:['rocket','Offerta chiara: avanti di 2',8],12:['file-text','Modulo troppo lungo: torna al 7',7],17:['phone','Richiamato subito: avanti di 3',20],21:['clock','Nessuno richiama: torna al 14',14]},S=[];
(function(){var a=0,b=0,c=5,d=3,x,y;while(a<=c&&b<=d){for(x=a;x<=c;x++)S.push([x,b]);b++;for(y=b;y<=d;y++)S.push([c,y]);c--;if(b<=d){for(x=c;x>=a;x--)S.push([x,d]);d--}if(a<=c){for(y=d;y>=b;y--)S.push([a,y]);a++}}})();
function pos(i){var c=S[Math.max(0,i-1)];return[112+c[0]*99.2,226+c[1]*114+ (i<1?0:0)]}
function lab(t){$(bt,'text').textContent=t}
function via(){k++;F.textContent='';p=1;lan=0;st='tira';punti(s,'0 lanci');dire(s,'Arriva al 24: sull’oca vai avanti ancora');lab('Tira il dado');
S.forEach(function(c,j){var i=j+1,x=112+c[0]*99.2,y=226+c[1]*114,o=O.indexOf(i)>-1,e=E[i],u=i===24,f=u?'#000':o?'#8ec641':e?(e[2]>i?'#2cb466':'#5b6560'):'#fff',w=f!=='#fff';N(F,rc(x-46,y-53,92,106,18,f,w?'':'stroke="#dfe6e2" stroke-width="3"')+tx(x-36,y-25,i===1?'Via':i,22,700,w?'#fff':'#000')+(u?ic('trophy',x,y+10,50,'#8ec641'):o?ic('oca',x,y+10,58,'#fff'):e?ic(e[0],x,y+12,40,'#fff'):''));});
P=N(F,pedina());P.setAttribute('pointer-events','none');var q=pos(1);at(P,q[0]+14,q[1]+44)}
function muovi(a,cb){var me=k;a=Math.min(24,a);passi(P,p,a,function(i){var q=pos(i);return[q[0]+14,q[1]+44]},function(){p=a;cb()},function(){return me===k})}
function arriva(d){var me=k;if(p>=24){st='fine';dire(s,'Sei arrivato: un nuovo cliente!');setTimeout(function(){if(me===k)fine(s,lan<6?'Velocissimo!':lan<10?'Sei arrivato!':'Che fatica, ma ci sei!',[['Lanci',String(lan)],['Casella finale','Cliente'],['Con CULT adv','meno ostacoli']],via)},1000);return}
if(O.indexOf(p)>-1){dire(s,'Oca! Vai avanti di altri '+d);return setTimeout(function(){if(me===k)muovi(p+d,function(){arriva(d)})},650)}
if(E[p]){var e=E[p];dire(s,e[1]);return setTimeout(function(){if(me===k)muovi(e[2],function(){st='tira';lab('Tira il dado')})},950)}st='tira';lab('Tira il dado');dire(s,'Casella '+p+'. Tocca a te')}
btn(bt,function(){if(st!=='tira')return;st='va';lan++;punti(s,lan+(lan===1?' lancio':' lanci'));var d=d6();lab('È uscito '+d);dire(s,'Avanti di '+d);setTimeout(function(){muovi(p+d,function(){arriva(d)})},RM?50:300)});via()};

/* ---- cruciverba */
G.M=function(s){var F=$(s,'.hm-gf0'),k=0,W=[['CLIENTE',0,1,1,0,'Compra, e se è contento torna'],['GIOCO',2,0,0,1,'Fa rispondere volentieri'],['LEAD',6,0,0,1,'Un contatto interessato, in inglese'],['CLIC',0,1,0,1,'Si fa su un annuncio']],C,w,er,K,ok;
function cel(v,i){return(W[v][1]+W[v][3]*i)+'_'+(W[v][2]+W[v][4]*i)}
function piena(v){return W[v][0].split('').every(function(_,i){return C[cel(v,i)].on})}
function pross(){for(var i=0;i<W[w][0].length;i++)if(!C[cel(w,i)].on)return i;return -1}
function mostra(){var a={};for(var i=0;i<W[w][0].length;i++)a[cel(w,i)]=1;var n=cel(w,Math.max(0,pross()));Object.keys(C).forEach(function(q){var c=C[q];c.r.setAttribute('fill',c.on?(a[q]?'#2cb466':'#8ec641'):q===n&&a[q]?'#cfeedb':a[q]?'#e6f5ec':'#fff');c.r.setAttribute('stroke',a[q]?'#2cb466':'#cfd8d3')});dire(s,W[w][5]);tasti()}
function tasti(){K.textContent='';var L=[],i;for(i=0;i<W[w][0].length;i++)if(!C[cel(w,i)].on&&L.indexOf(W[w][0][i])<0)L.push(W[w][0][i]);mix('ABDEFGILMNOPRSTUVZ'.split('')).forEach(function(x){if(L.length<10&&L.indexOf(x)<0)L.push(x)});
mix(L).forEach(function(x,i){var X=88+(i%5)*110.500,Y=576+(i>4?94:0),g=N(K,rc(X,Y,102,84,20,'#000')+tx(X+51,Y+56,x,40,700,'#fff','middle'));g.setAttribute('data-l',x);btn(g,function(){metti(x,g)},'Lettera '+x)})}
function metti(x,g){if(!ok)return;var i=pross();if(i<0)return;var c=C[cel(w,i)];if(W[w][0][i]!==x){er++;punti(s,er+(er===1?' errore':' errori'));if(g){g.firstChild.setAttribute('fill','#8a948f');g.setAttribute('pointer-events','none')}return}
c.on=1;c.t.textContent=x;if(!piena(w))return mostra();var t=W.findIndex(function(_,v){return!piena(v)});if(t<0){ok=0;mostra();K.textContent='';var me=k;setTimeout(function(){if(me===k)fine(s,er?'Cruciverba risolto!':'Senza un errore!',[['Parole','4 su 4'],['Errori',String(er)],['Parola chiave','cliente']],via)},900);return}w=t;mostra()}
function via(){k++;F.textContent='';C={};er=0;w=1;ok=1;punti(s,'0 errori');W.forEach(function(a,v){a[0].split('').forEach(function(l,i){var q=cel(v,i);if(C[q])return;var p=q.split('_'),X=117+p[0]*69.500,Y=184+p[1]*69.500,g=N(F,rc(X,Y,66,66,12,'#fff','stroke-width="3"')+tx(X+33,Y+47,'',38,700,'#fff','middle'));C[q]={g:g,r:g.firstChild,t:g.lastChild,v:[]};btn(g,function(){var o=C[q].v.filter(function(z){return!piena(z)});if(!o.length)return;var j=o.indexOf(w);w=o[(j+1)%o.length];mostra()},'Casella')})});W.forEach(function(a,v){for(var i=0;i<a[0].length;i++)C[cel(v,i)].v.push(v)});K=N(F,'');mostra()}
document.addEventListener('keydown',function(e){if(!s.contains(document.activeElement)||e.ctrlKey||e.metaKey||e.altKey)return;var x=e.key.toUpperCase();if(/^[A-Z]$/.test(x)){e.preventDefault();metti(x,s.querySelector('[data-l="'+x+'"]'));var b=s.querySelector('.hm-gk');if(b&&!s.contains(document.activeElement))b.focus({preventScroll:true})}});via()};
/* ---- via i perditempo: il megafono spara da solo, si sposta con dito, mouse o frecce */
G.N=function(s){var F=$(s,'.hm-gf0'),k=0,st,P,X,mx,E,B,pt,dx,v,bt=$(s,'.hm-gb0'),I=['eye','clock','mail'];
function nuovo(){k++;F.textContent='';st='fermo';E=[];B=[];pt=0;X=mx=360;dx=1;v=62;punti(s,'0 su 15');dire(s,'Libera il campo prima che arrivino in fondo');
for(var r=0;r<3;r++)for(var c=0;c<5;c++){var e={x:152+c*92,y:228+r*80,r:r,g:N(F,rc(-34,-32,68,64,r===1?32:16,r===0?'#000':r===1?'#5b6560':'#fff',r===2?'stroke="#000" stroke-width="4"':'')+ic(I[r],0,0,38,r===2?'#000':'#fff'))};at(e.g,e.x,e.y);E.push(e)}
P=N(F,'<circle r="40" fill="#2cb466"/><path d="M-14-36L0-56L14-36Z" fill="#8ec641"/>'+ic('megaphone',0,1,44,'#fff'));at(P,X,590);bt.style.display='';$(bt,'text').textContent='Gioca'}
function via(){var me=++k,last=0,sp=0;st='va';bt.style.display='none';requestAnimationFrame(function f(n){if(me!==k)return;if(last&&visibile(s)){var d=Math.min(40,n-last)/1000,giu=false;X+=(mx-X)*Math.min(1,d*16);at(P,X,590);sp-=d;if(sp<=0){sp=.36;B.push({x:X,y:530,g:N(F,'<rect x="-6" y="-15" width="12" height="30" rx="6" fill="#2cb466"/>')})}
E.forEach(function(e){if(e.x+dx*v*d>624||e.x+dx*v*d<96)giu=true});if(giu)dx=-dx;E.forEach(function(e){if(giu)e.y+=34;else e.x+=dx*v*d;at(e.g,e.x,e.y)});
B=B.filter(function(b){b.y-=640*d;at(b.g,b.x,b.y);for(var i=0;i<E.length;i++)if(Math.abs(E[i].x-b.x)<40&&Math.abs(E[i].y-b.y)<42){E[i].g.remove();E.splice(i,1);b.g.remove();pt++;v+=9;punti(s,pt+' su 15');dire(s,['Un curioso in meno','Un perditempo in meno','Uno spam in meno'][pt%3]);return false}if(b.y<150){b.g.remove();return false}return true});
if(!E.length||E.some(function(e){return e.y>520})){st='fine';var w=!E.length;setTimeout(function(){if(me===k)fine(s,w?'Campo libero!':'Ti hanno sommerso!',[['Perditempo fermati',pt+' su 15'],['Tempo risparmiato',w?'tantissimo':'non abbastanza'],['Con CULT adv','li filtriamo noi']],nuovo)},500);return}}last=n;requestAnimationFrame(f)})}
function dove(e){var m=s.getScreenCTM();if(m&&st==='va')mx=Math.max(100,Math.min(620,(e.clientX-m.e)/m.a))}
s.addEventListener('pointermove',dove);s.addEventListener('pointerdown',dove);s.addEventListener('keydown',function(e){if(st!=='va')return;var q=e.key==='ArrowLeft'?-70:e.key==='ArrowRight'?70:0;if(q){mx=Math.max(100,Math.min(620,mx+q));e.preventDefault()}});
btn(bt,function(){if(st==='fermo'){via();s.setAttribute('tabindex','-1');s.focus({preventScroll:true})}});nuovo()};

/* ---- il labirinto dei lead */
G.O=function(s){var F=$(s,'.hm-gf0'),k=0,U=52,M=['###########','#....#....#','#.##.#.##.#','#.........#','#.#.###.#.#','#.#.....#.#','#.#.###.#.#','#.........#','###########'],V={su:[0,-1],giu:[0,1],sx:[-1,0],dx:[1,0]},P,E,D,st,pt,tot,vi,fr,want,dir;
function X(c){return 100+c*U}function Y(r){return 194+r*U}
function lib(c,r){return M[r]&&M[r][c]==='.'}
function posa(o){at(o.g,X(o.c+(o.d?o.d[0]*o.p:0)),Y(o.r+(o.d?o.d[1]*o.p:0)))}
function inizio(){P.c=5;P.r=7;P.d=null;P.p=0;want=null;E.forEach(function(e,i){e.c=i?9:1;e.r=1;e.d=null;e.p=0;posa(e)});posa(P)}
function nuovo(){k++;F.textContent='';st='fermo';D={};tot=0;pt=0;vi=3;fr=0;var h='';M.forEach(function(q,r){q.split('').forEach(function(x,c){if(x==='#'){if(c<10&&q[c+1]==='#')h+='M'+X(c)+' '+Y(r)+'h'+U;if(r<8&&M[r+1][c]==='#')h+='M'+X(c)+' '+Y(r)+'v'+U;if(!(q[c+1]==='#'||q[c-1]==='#'||(M[r+1]||'')[c]==='#'||(M[r-1]||'')[c]==='#'))h+='M'+X(c)+' '+Y(r)+'h.1'}})});N(F,'<path d="'+h+'" stroke="#2cb466" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" fill="none"/>');
M.forEach(function(q,r){q.split('').forEach(function(x,c){if(x!=='.'||c===5&&r===7)return;var t=(c===1||c===9)&&r===7||c===5&&r===3;D[c+'_'+r]={t:t,g:N(F,t?'<circle cx="'+X(c)+'" cy="'+Y(r)+'" r="19" fill="#000"/>'+ic('phone',X(c),Y(r),22,'#8ec641'):'<circle cx="'+X(c)+'" cy="'+Y(r)+'" r="7.500" fill="#8ec641"/>')};tot++})});
P={g:N(F,'<circle r="22" fill="#000"/>'+ic('magnet',0,0,27,'#8ec641'))};E=[0,1].map(function(){return{g:N(F,'<rect x="-21" y="-21" width="42" height="42" rx="12" fill="#fff" stroke="#000" stroke-width="4"/>'+ic('clock',0,0,26,'#000'))}});inizio();punti(s,'0 lead');dire(s,'Raccogli i lead, evita i perditempo')}
function passo(o,v){if(!o.d)return false;o.p+=v;if(o.p>=1){o.c+=o.d[0];o.r+=o.d[1];o.p=0;return true}return false}
function via(){var me=++k,last=0;st='va';requestAnimationFrame(function f(n){if(me!==k)return;if(last&&visibile(s)){var d=Math.min(40,n-last)/1000;fr=Math.max(0,fr-d);
if(P.d&&want&&P.p>0&&want[0]===-P.d[0]&&want[1]===-P.d[1]){P.c+=P.d[0];P.r+=P.d[1];P.d=want;P.p=1-P.p}
if(passo(P,d*5)||!P.d){var q=D[P.c+'_'+P.r];if(q){q.g.remove();delete D[P.c+'_'+P.r];pt++;punti(s,pt+' lead');if(q.t){fr=4;dire(s,'Richiami subito: i perditempo si fermano!')}}if(want&&lib(P.c+want[0],P.r+want[1]))P.d=want;else if(P.d&&!lib(P.c+P.d[0],P.r+P.d[1]))P.d=null}
posa(P);E.forEach(function(e,i){e.g.setAttribute('opacity',fr>0?.4:1);if(fr>0)return;if(passo(e,d*(2.7+i*.3))||!e.d){var o=Object.keys(V).map(function(z){return V[z]}).filter(function(z){return lib(e.c+z[0],e.r+z[1])}),b=e.d;if(o.length>1&&b)o=o.filter(function(z){return!(z[0]===-b[0]&&z[1]===-b[1])});if(Math.random()<.62)o.sort(function(a,c){return Math.hypot(e.c+a[0]-P.c,e.r+a[1]-P.r)-Math.hypot(e.c+c[0]-P.c,e.r+c[1]-P.r)});else o=mix(o);e.d=o[0]}posa(e)});
function xy(o){return[o.c+(o.d?o.d[0]*o.p:0),o.r+(o.d?o.d[1]*o.p:0)]}var a=xy(P),preso=fr<=0&&E.some(function(e){var b=xy(e);return Math.hypot(a[0]-b[0],a[1]-b[1])<.62});
if(preso){vi--;if(vi>0){dire(s,'Preso! Vite rimaste: '+vi);inizio();last=0;st='pausa';setTimeout(function(){if(me===k){st='va';requestAnimationFrame(f)}},900);return}}
if(vi<1||!Object.keys(D).length){st='fine';var w=vi>0;setTimeout(function(){if(me===k)fine(s,w?'Tutti i lead sono tuoi!':pt>25?'Quasi tutti!':'Troppi perditempo!',[['Lead raccolti',pt+' su '+tot],['Vite rimaste',String(vi)],['Con CULT adv','nessun labirinto']],nuovo)},500);return}}last=n;requestAnimationFrame(f)})}
function vai(z){want=V[z];if(st==='fermo')via()}
Object.keys(V).forEach(function(z){var b=$(s,'.hm-d'+z);b.addEventListener('pointerdown',function(e){e.preventDefault();b.__p=1;vai(z)});btn(b,function(){if(b.__p){b.__p=0;return}vai(z)},{su:'Su',giu:'Giù',sx:'Sinistra',dx:'Destra'}[z])});
F.parentNode.addEventListener('pointerdown',function(e){var m=s.getScreenCTM();if(!m||st==='fine')return;var a=(e.clientX-m.e)/m.a-X(P.c),b=(e.clientY-m.f)/m.d-Y(P.r);vai(Math.abs(a)>Math.abs(b)?a>0?'dx':'sx':b>0?'giu':'su')});
s.addEventListener('keydown',function(e){var z={ArrowUp:'su',ArrowDown:'giu',ArrowLeft:'sx',ArrowRight:'dx'}[e.key];if(z&&st!=='fine'){e.preventDefault();vai(z)}});nuovo()};
window.cultGiochi=function(k){var s=R.querySelector('svg[data-g="'+k+'"]');if(!s||s.dataset.on)return;s.dataset.on=1;conta('gioco_visto',k);if(!G[k])return;G[k](s);var ini=function(e){if(e.type==='keydown'&&!/^(Arrow|Enter| |[a-z]$)/i.test(e.key)||e.target.closest&&e.target.closest('a'))return;s.removeEventListener('click',ini,true);s.removeEventListener('keydown',ini,true);conta('gioco_iniziato',k)};s.addEventListener('click',ini,true);s.addEventListener('keydown',ini,true)}
})();
