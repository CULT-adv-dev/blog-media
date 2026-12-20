import re,json
src=open('hero_prop.py').read(); ns={}; exec(src[:src.index('h0=open(')],ns)
ic,t,r,c,lead,conf,G,L,K=[ns[x] for x in('ic','t','r','c','lead','conf','G','L','K')]
def sym(n):
    b=ns['I0'](n,24,'currentColor'); return f'<symbol id="gi-{n}" viewBox="0 0 24 24">'+re.sub(r'^<svg[^>]*>','<g fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">',b).replace('</svg>','</g></symbol>')
ICO=['check','user-check','eye','house','graduation-cap','handshake','map-pin','map','globe','zap','calendar','lightbulb','megaphone','gamepad-2','phone','trophy','bird','flag','search','users','video','mail','message-circle','gift','rocket','store','clock','file-text','shield','trending-up','magnet','arrow-up','arrow-down','arrow-left','arrow-right']
OCA='<symbol id="gi-oca" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M6.500 5.500a2.600 2.600 0 0 1 5.200 0v5.200c0 1.200.8 1.800 2 1.800H22c0 4.300-3.200 7-8 7s-7.500-2.300-7.500-5.600c0-2.200.9-3.200.9-5.200 0-1.200-.9-1.700-.9-3.200z"/><path d="M6.500 5.500H3l3.700 2.200"/><path d="M12 19.500V22"/><path d="M15.500 19.300V22"/></g></symbol>'
SPR='<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+OCA+''.join(sym(x) for x in ICO)+'</svg>'
def cab(tit,btn='',campo='#f4f7f5',hc=470):
    s=ns['DEF']+f'<g filter="url(#sh)">{r(20,16,680,792,56,"url(#hg)")}</g>'+r(56,48,608,96,30,K)+t(88,108,tit,36,700,'#fff')+f'<text class="hm-gp" x="632" y="108" font-size="30" font-weight="700" fill="{L}" text-anchor="end"></text>'
    s+=r(56,164,608,hc,30,campo)
    return s
LG=lambda y,col='#000':f'<text class="hm-gl" x="360" y="{y}" font-size="28" font-weight="600" fill="{col}" text-anchor="middle" aria-live="polite"></text>'
BT=f'<g class="hm-gb0">{r(86,690,548,84,42,K)}<text x="360" y="743" font-size="32" font-weight="700" fill="#fff" text-anchor="middle"></text></g>'
def D(): return cab('Acchiappa il lead',hc=476)+'<clipPath id="vet"><rect x="56" y="164" width="608" height="476" rx="30"/></clipPath><g clip-path="url(#vet)"><g class="hm-gf0"></g></g>'+r(56,164,608,22,11,'#dfe6e2')+LG(674,'#fff')+BT
def E(): return cab('Il lead sei tu',campo='#fff',hc=600)+'<g class="hm-gf0"></g><text class="hm-gl" x="360" y="798" font-size="1" fill="none"></text>'
def F(): return cab('Trova le coppie',campo='#fff',hc=600)+'<g class="hm-gf0"></g>'+LG(180,'#000').replace('y="180"','y="650"')
def Gg(): return cab('Prendi i lead buoni',hc=476)+'<clipPath id="vet"><rect x="56" y="164" width="608" height="476" rx="30"/></clipPath><g clip-path="url(#vet)"><g class="hm-gf0"></g></g>'+LG(674,'#fff')+BT
def H(): # flipper
    s=ns['DEF']+f'<g filter="url(#sh)">{r(90,16,540,792,70,"url(#hg)")}</g>'+r(122,48,476,92,28,K)+t(150,106,'Flipper',36,700,'#fff')+t(570,106,'+5 lead',32,700,L,'end')+r(122,160,476,616,44,'#f4f7f5')
    s+='<path d="M122 560V732A44 44 0 0 0 166 776H250Z" fill="#dff0e5"/><path d="M598 560V732A44 44 0 0 1 554 776H470Z" fill="#dff0e5"/>'
    for x,y,q,f,i,l in((240,290,62,G,'search','Google'),(470,270,62,L,'users','Meta'),(360,440,62,G,'video','TikTok')): s+=f'<g class="hm-bu">'+c(x,y+10,q,'#209450' if f==G else '#74a82f')+c(x,y,q,f)+c(x,y,q-11,'none','stroke="#fff" stroke-opacity=".5" stroke-width="4"')+ic(i,x,y-9,44,'#fff',2.1)+t(x,y+36,l,21,700,'#fff','middle',-.01)+'</g>'
    for x,y in((176,420),(176,470),(544,420),(544,470)): s+=c(x,y,15,L)+ic('star',x,y,17,'#fff',2.6)
    s+=f'<path class="hm-fs" d="M196 640L312 690" stroke="{K}" stroke-width="30" stroke-linecap="round"/><path class="hm-fd" d="M524 640L408 690" stroke="{K}" stroke-width="30" stroke-linecap="round"/>'
    s+=r(290,726,140,36,18,K)+t(360,752,'Cliente',23,700,'#fff','middle')+f'<g class="hm-pa">{c(0,0,22,K)}{c(-7,-8,6,"#fff")}</g>'
    return s+f'<g filter="url(#s2)" class="hm-gf">{r(0,536,212,92,28,"#fff")}</g><g class="hm-gf">'+c(48,582,29,L)+ic('trophy',48,582,32,'#fff',2.1)+t(90,576,'+1 lead',26)+t(90,606,'in esclusiva',21,500,'#3a403d')+'</g>'+conf([(650,120,22,10,G,30),(680,220,12,12,K,15),(656,330,20,9,L,-40),(40,120,22,10,L,-25),(62,230,12,12,G,20)])
def P(): # puzzle
    def pez(x,y,f,dx,sx,gi,su): # lato 280, incastri: 1 sporge, -1 rientra, 0 dritto
        a=f'M{x} {y}'
        a+=f'H{x+102}'+(f'a42 42 0 1 {1 if su==1 else 0} 76 0' if su else 'h76')+f'H{x+280}'
        a+=f'V{y+102}'+(f'a42 42 0 1 {1 if dx==1 else 0} 0 76' if dx else 'v76')+f'V{y+280}'
        a+=f'H{x+178}'+(f'a42 42 0 1 {1 if gi==1 else 0} -76 0' if gi else 'h-76')+f'H{x}'
        a+=f'V{y+178}'+(f'a42 42 0 1 {1 if sx==1 else 0} 0 -76' if sx else 'v-76')+'Z'
        return f'<path d="{a}" fill="{f}" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>'
    s=ns['DEF']; X,Y=70,110
    def eti(x,y,i,l): return ic(i,x+140,y+104,80,'#fff',1.9)+t(x+140,y+188,l,32,700,'#fff','middle')
    s+='<g filter="url(#sh)">'+pez(X,Y,G,1,0,-1,0)+pez(X+280,Y,L,0,-1,1,0)+pez(X,Y+280,L,-1,0,0,1)+'</g>'+eti(X,Y,'megaphone','Annuncio')+eti(X+280,Y,'gamepad-2','Gioco')+eti(X,Y+280,'message-circle','Risposte')
    s+=f'<g class="hm-pz"><g filter="url(#sh)">{pez(X+280,Y+280,K,0,1,0,-1)}</g>{eti(X+280,Y+280,"trophy","Cliente")}</g>'
    return s+conf([(662,60,22,10,G,30),(600,40,12,12,K,15),(676,180,20,9,L,-40),(40,70,22,10,L,-25),(30,190,12,12,G,20),(60,730,20,9,G,35),(120,770,12,12,K,10)])
BT2=BT+f'<g class="hm-gb1" style="display:none">{r(412,690,222,84,42,"#fff")}<text x="523" y="743" font-size="32" font-weight="700" fill="#000" text-anchor="middle">Passa</text></g>'
VET='<clipPath id="vet"><rect x="56" y="164" width="608" height="476" rx="30"/></clipPath><g clip-path="url(#vet)"><g class="hm-gf0"></g></g>'
def Jj(): return cab('Conquista la zona',hc=476)+VET+LG(674,'#fff')
def Kk(): return cab('Giro d’affari',hc=476)+VET+LG(674,'#fff')+BT2
def Ll(): return cab('Gioco dell’oca',hc=476)+VET+LG(674,'#fff')+BT
def Mm(): return cab('Cruciverba',campo='#fff',hc=610)+'<g class="hm-gf0"></g>'+LG(558,'#000')
PAD='<g class="hm-gd0">'+''.join(f'<g class="hm-d{z}">{r(86+n*140,690,128,84,30,K)}<use href="#gi-arrow-{a}" x="{86+n*140+42}" y="710" width="44" height="44" color="#fff"/></g>' for n,(z,a) in enumerate((('sx','left'),('su','up'),('giu','down'),('dx','right'))))+'</g>'
def Nn(): return cab('Via i perditempo',hc=476)+VET+LG(674,'#fff')+BT
def Oo(): return cab('Labirinto dei lead',hc=476)+VET+LG(674,'#fff')+PAD
V=dict(
N=('Curiosi, spam, perditempo: non sono clienti. <strong>Fermali prima che arrivino in fondo</strong>: noi lo facciamo con le domande giuste.',Nn,'Gioco: sposta il megafono e ferma i perditempo','Via i perditempo'),
O=('Trovare clienti può sembrare un labirinto. <strong>Raccogli tutti i lead</strong> e stai lontano da chi ti fa perdere tempo.',Oo,'Gioco: raccogli i lead nel labirinto ed evita i perditempo','Labirinto dei lead'),
J=('Ogni mercato ha i suoi concorrenti. <strong>Conquista nuove zone</strong>, una campagna alla volta: noi facciamo lo stesso per i nostri clienti.',Jj,'Gioco: conquista le regioni vicine tirando i dadi','Conquista la zona'),
K=('Il budget va messo dove rende. <strong>Compra i canali giusti</strong> e raccogli lead a ogni giro.',Kk,'Gioco: gira sul tabellone e investi nei canali pubblicitari','Giro d’affari'),
L=('Dal primo clic al cliente la strada è piena di ostacoli. <strong>Tira il dado</strong> e scopri quali: noi li togliamo di mezzo.',Ll,'Gioco dell’oca, dal via alla casella cliente','Gioco dell’oca'),
M=('Quattro parole per capire come lavoriamo. <strong>Risolvi il cruciverba</strong>: è più facile di una campagna fatta male.',Mm,'Cruciverba con quattro parole del marketing','Cruciverba'),
D=('Nel tuo mercato ci sono curiosi e clienti veri. <strong>Prova a prendere quelli giusti</strong>: noi lo facciamo con la gamification.',D,'Gioco: ferma il magnete sopra i contatti buoni','Acchiappa il lead'),
E=('Tre domande, tre tocchi. <strong>Prova tu</strong>: è così che la nostra lead generation trasforma un clic in un contatto.',E,'Gioco: tre domande a risposta rapida','Il lead sei tu'),
F=('Annuncio, gioco, contatto, cliente. <strong>Trova le coppie</strong> e scopri come funziona la nostra lead generation.',F,'Gioco: trova le coppie di carte','Trova le coppie'),
G=('Tanti clic non fanno un cliente. <strong>Prendi i contatti buoni</strong> e lascia cadere gli altri: è il nostro lavoro.',Gg,'Gioco: muovi il magnete e prendi i contatti buoni che cadono','Prendi i lead buoni'),
H=('Google, Meta, TikTok: facciamo rimbalzare il tuo messaggio <strong>nei posti giusti</strong>, finché diventa un cliente.',H,'Un flipper con Google, Meta e TikTok: la pallina finisce su Cliente','Il flipper'),
I=('Annuncio, gioco, risposte: <strong>mettiamo insieme i pezzi</strong> e ti consegniamo contatti che diventano clienti.',P,'Un puzzle con quattro pezzi: annuncio, gioco, risposte, cliente','Il puzzle'))
def figg(k):
    s=V[k][1]().replace(' aria-hidden="true" style="flex:none"','')
    for i in('hg','sh','s2','vet'): s=s.replace(f'id="{i}"',f'id="{i}{k}"').replace(f'url(#{i})',f'url(#{i}{k})')
    ro='role="group"' if k in 'DEFGJKLMNO' else 'role="img"'
    return f'<svg class="hm-gv hm-gj" data-g="{k}" hidden viewBox="0 0 720 830" {ro} aria-label="{V[k][2]}">{s}</svg>'
CSSG="""#hm .hm-gj{display:block;width:100%;max-width:560px!important;margin:0 auto;-webkit-user-select:none;user-select:none;outline:0}#hm .hm-gj text{letter-spacing:-.02em}#hm .hm-gk{cursor:pointer;-webkit-tap-highlight-color:transparent;outline:0}#hm .hm-gk:focus-visible rect{stroke:#000;stroke-width:6}#hm .hm-gb0:hover rect{fill:#222}#hm .hm-gk:hover .hm-go0{stroke:#2cb466}#hm .hm-gsi .hm-go0{fill:#2cb466;stroke:#2cb466}#hm .hm-gsi>text{fill:#fff}#hm .hm-gj[data-g=G],#hm .hm-gj[data-g=N]{touch-action:pan-y}#hm .hm-gd0 .hm-gk{touch-action:manipulation}#hm .hm-gd0 .hm-gk:active rect{fill:#444}#hm .hm-gv0>path{animation:hm-gv0 1.200s ease-in-out infinite alternate}@keyframes hm-gv0{to{fill:#d5f0e0}}#hm .hm-gb1:hover rect{fill:#e6f5ec}
#hm .hm-fr,#hm .hm-re{transition:opacity .2s ease}#hm .hm-fr{opacity:0}#hm .hm-su .hm-fr{opacity:1}#hm .hm-su .hm-re{opacity:0}
#hm .hm-cz{transform-box:fill-box;transform-origin:center;animation:hm-cz 1.900s ease-in both}@keyframes hm-cz{from{transform:translateY(-60px)}to{transform:translateY(760px) rotate(var(--r));opacity:.2}}
#hm .hm-pa{transform:translate(360px,720px);animation:hm-pa 6s cubic-bezier(.45,.05,.55,.95) infinite}@keyframes hm-pa{0%{transform:translate(318px,660px)}12%{transform:translate(304px,352px)}24%{transform:translate(404px,308px)}36%{transform:translate(412px,378px)}48%{transform:translate(540px,540px)}60%{transform:translate(420px,650px)}70%{transform:translate(300px,480px)}80%{transform:translate(200px,560px)}92%,100%{transform:translate(360px,704px)}}
#hm .hm-fs,#hm .hm-fd{transform-box:fill-box;animation:hm-fs 6s ease-in-out infinite}#hm .hm-fs{transform-origin:0 0}#hm .hm-fd{transform-origin:100% 0;animation-name:hm-fe}@keyframes hm-fs{0%,5%{transform:rotate(-32deg)}10%,100%{transform:none}}@keyframes hm-fe{0%,57%,66%,100%{transform:none}61%{transform:rotate(32deg)}}
#hm .hm-pz{animation:hm-pz 4.500s ease-in-out infinite}@keyframes hm-pz{0%,12%{transform:translate(44px,40px) rotate(0)}38%,88%{transform:none}100%{transform:translate(44px,40px)}}"""
