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
/* riquadro finale uguale per tutti i giochi */
function fine(s,tit,righe,again){var B0=$(s,'.hm-gb0'),L0=$(s,'.hm-gl');if(B0)B0.style.display='none';L0.style.display='none';var h=rc(56,164,608,600,30,'#fff')+'<circle cx="92" cy="214" r="9" fill="#8ec641"/>'+tx(112,224,s.dataset.g==='E'?'Nuovo lead':'Partita finita',28)+tx(628,224,'adesso',26,500,'#5b6560','end')+tx(88,290,tit,40);
righe.forEach(function(r,i){var y=356+i*56;h+=ic('check',104,y-9,32,'#2cb466')+tx(134,y,r[0],28,500,'#3a403d')+tx(628,y,r[1],28,700,'#000','end')});
var g=N(s,h),a=document.createElementNS(NS,'a');a.setAttribute('href','https://cultadv.com/contatti/');a.setAttribute('class','hm-gk');a.innerHTML=rc(88,548,544,88,44,'#2cb466')+tx(360,603,'Voglio lead così',31,700,'#fff','middle');g.appendChild(a);
var b=N(g,rc(88,650,544,84,42,'#fff','stroke="#000" stroke-width="3"')+tx(360,703,'Gioca ancora',29,700,'#000','middle'));btn(b,function(){g.remove();if(B0)B0.style.display='';L0.style.display='';again()},'Gioca ancora');festa(s);a.focus&&s.dataset.kb&&a.focus();return g}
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
window.cultGiochi=function(k){var s=R.querySelector('svg[data-g="'+k+'"]');if(G[k]&&s&&!s.dataset.on){s.dataset.on=1;G[k](s)}}
})();
