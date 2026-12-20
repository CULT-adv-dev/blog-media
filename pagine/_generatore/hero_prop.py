import re,math,glob
from playwright.sync_api import sync_playwright
B=open('build.py').read(); ns={'re':re}; exec(B[B.index('def I('):B.index('CH=[')],ns); I0=ns['I']
G,L,K='#2cb466','#8ec641','#000'
def ic(n,x,y,s,c='#fff',w=1.9): return I0(n,s,c).replace('<svg ',f'<svg x="{x-s/2}" y="{y-s/2}" ',1).replace('stroke-width="1.900"',f'stroke-width="{w}"')
def t(x,y,s,f=20,w=700,c=K,a='start',ls=-.03): return f'<text x="{x}" y="{y}" font-size="{f}" font-weight="{w}" fill="{c}" text-anchor="{a}" letter-spacing="{ls}em">{s}</text>'
def r(x,y,w,h,q,f,e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{q}" fill="{f}" {e}/>'
def c(x,y,q,f,e=''): return f'<circle cx="{x}" cy="{y}" r="{q}" fill="{f}" {e}/>'
DEF='''<defs><linearGradient id="hg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#2cb466"/><stop offset=".5" stop-color="#2cb466"/><stop offset="1" stop-color="#8ec641"/></linearGradient><filter id="sh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="18" stdDeviation="20" flood-color="#000" flood-opacity=".16"/></filter><filter id="s2" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="8" stdDeviation="9" flood-color="#000" flood-opacity=".14"/></filter></defs>'''
def lead(x,y,tit,righe,w=370):
    h=112+len(righe)*38; s=f'<g filter="url(#sh)">{r(x,y,w,h,26,"#fff")}</g>'+c(x+32,y+37,6,L)+t(x+48,y+43,'Nuovo lead',18)+t(x+w-26,y+43,'adesso',16,500,'#5b6560','end')+t(x+26,y+81,tit,24)
    for n,(a,b) in enumerate(righe): s+=ic('check',x+37,y+111+n*38,20,G,2.6)+t(x+58,y+117+n*38,a,18,500,'#3a403d')+t(x+w-26,y+117+n*38,b,18,700,K,'end')
    return s
def conf(P): return ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{f}" transform="rotate({a} {x} {y})"/>' for x,y,w,h,f,a in P)

def A(): # la partita: telefono con landing gamificata
    s=r(150,60,600,760,80,'url(#hg)')
    s+=c(240,700,120,'#fff','opacity=".1"')+c(690,170,150,'#fff','opacity=".1"')
    s+=f'<g filter="url(#sh)">{r(232,18,402,812,62,K)}</g>'+r(246,32,374,784,50,'#fff')+r(383,48,100,24,12,K)
    s+=t(276,116,'Livello 2 di 3',20)+ic('star',530,109,26,L,2.4).replace('fill="none"',f'fill="{L}"')+ic('star',560,109,26,L,2.4).replace('fill="none"',f'fill="{L}"')+ic('star',590,109,26,'#cfd8d3',2.2)
    s+=r(276,134,314,12,6,'#e4eae7')+r(276,134,209,12,6,G)
    s+=t(276,204,'Dove vorresti',34,700,K,'start',-.045)+t(276,244,'la tua pergola?',34,700,K,'start',-.045)
    for n,(i,a) in enumerate((('trees','In giardino'),('sun','In terrazzo'),('store','Nel mio locale'))):
        y=280+n*112; on=n==1
        s+=r(276,y,314,96,24,G if on else '#fff','' if on else 'stroke="#cfd8d3" stroke-width="2.5"')+c(326,y+48,29,'#fff' if on else '#e6f5ec')+ic(i,326,y+48,31,G,2.1)+t(372,y+56,a,23,700,'#fff' if on else K)
        if on: s+=c(556,y+48,16,'#fff')+ic('check',556,y+48,21,G,3)
    s+=r(276,628,314,70,35,K)+t(433,671,'Avanti',23,700,'#fff','middle')
    s+=f'<g filter="url(#s2)">{r(22,214,236,104,28,"#fff")}</g>'+c(74,266,32,L)+ic('trophy',74,266,34,'#fff',2.1)+t(120,259,'+50 punti',23)+t(120,287,'bella scelta!',18,500,'#3a403d')
    s+=lead(588,668,'Vuole una pergola',[('Dove','In terrazzo'),('Quando','Entro l’estate'),('Chiamata','Oggi alle 18')],330)
    s+=f'<g filter="url(#s2)">{c(742,120,52,"#fff")}</g>'+ic('gamepad-2',742,120,54,G,1.9)
    return s+conf([(660,250,22,10,L,30),(705,300,12,12,K,15),(668,390,20,9,G,-40),(120,420,22,10,L,-25),(90,480,12,12,G,20),(170,560,20,9,K,35),(800,230,20,9,G,60),(820,330,12,12,L,10)])

def Bc(): # il percorso: gioco da tavolo
    P=[(150,770),(420,800),(700,740),(790,540),(560,450),(270,470),(160,290),(400,190),(690,170)]
    d='M150 770C240 830 330 830 420 800S620 790 700 740S850 610 790 540S650 450 560 450S340 500 270 470S110 360 160 290S300 190 400 190S590 190 690 170'
    s=f'<path d="{d}" fill="none" stroke="#000" stroke-opacity=".08" stroke-width="104" stroke-linecap="round" transform="translate(0 22)"/><path d="{d}" fill="none" stroke="#fff" stroke-width="104" stroke-linecap="round"/><path d="{d}" fill="none" stroke="url(#hg)" stroke-width="7" stroke-dasharray="2 24" stroke-linecap="round"/>'
    M={0:('megaphone','Annuncio',G),2:('gamepad-2','Gioco',G),4:('message-circle','Risposte',G),6:('phone','Contatto',L),8:('trophy','Cliente',L)}
    for n,(x,y) in enumerate(P):
        if n in M:
            i,l,f=M[n]; R=78 if n==8 else 62; dk='#209450' if f==G else '#74a82f'
            s+=f'<ellipse cx="{x}" cy="{y+20}" rx="{R}" ry="{R*.94}" fill="{dk}"/>'+c(x,y,R,f)+c(x,y,R-12,'none','stroke="#fff" stroke-opacity=".5" stroke-width="3"')+ic(i,x,y,R*.95,'#fff',2)
            ly=y+R+58; s+=f'<g filter="url(#s2)">{r(x-70,ly-27,140,40,20,"#fff")}</g>'+t(x,ly,l,20,700,K,'middle')
        else: s+=f'<ellipse cx="{x}" cy="{y+12}" rx="32" ry="30" fill="#cfd8d3"/>'+c(x,y,32,'#eef2f0')+ic('star',x,y,28,G,2.2)
    # pedina con corona, sulla casella "Gioco"
    def ped(x,y,k,a,b): return f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="4" rx="46" ry="13" fill="#000" opacity=".18"/><path d="M-42 0C-42-22-22-30-18-58C-22-66-20-74-12-78A34 34 0 1 1 12-78C20-74 22-66 18-58C22-30 42-22 42 0Z" fill="{a}"/><path d="M-28-132L-32-164L-15-149L0-172L15-149L32-164L28-132Z" fill="{b}"/></g>'
    s+=ped(790,542,1.12,K,L)
    s+=lead(20,20,'Ha finito il percorso',[('Interesse','Verificato'),('Chiamata','Domani alle 10')],340)
    return s+conf([(590,60,22,10,G,30),(640,40,12,12,K,15),(770,52,20,9,L,-40),(820,110,12,12,G,20),(835,210,20,9,K,60),(565,120,12,12,L,10)])

def C(): # acchiappa-lead
    s=f'<ellipse cx="420" cy="884" rx="330" ry="18" fill="#000" opacity=".1"/>'
    s+=f'<g filter="url(#sh)">{r(150,30,540,846,54,"url(#hg)")}</g>'+r(186,58,468,96,30,K)+t(420,121,'Acchiappa il lead',44,700,'#fff','middle',-.04)
    for n in range(9): s+=c(212+n*52,172,6.5,'#fff','opacity="%s"'%(1 if n%2 else .5))
    s+=r(186,194,468,420,30,'#f4f7f5')+r(186,194,468,30,15,'#dfe6e2')
    s+='<clipPath id="vet"><rect x="186" y="194" width="468" height="420" rx="30"/></clipPath><g clip-path="url(#vet)">'
    import random; random.seed(4)
    BL=[(222,590,42,G),(304,600,44,'#fff'),(392,592,42,L),(478,602,44,G),(560,592,42,'#fff'),(634,598,44,L),(262,526,40,L),(346,530,42,G),(520,532,41,L),(602,524,42,G),(208,512,30,'#fff')]
    for n,(x,y,q,f) in enumerate(BL): s+=c(x,y,q,f,'stroke="#dfe6e2" stroke-width="2"' if f=='#fff' else '')+ic('user',x,y,q*1.05,G if f=='#fff' else '#fff',2)+f'<path d="M{x-q*.62} {y-q*.42}A{q*.75} {q*.75} 0 0 1 {x-q*.1} {y-q*.74}" stroke="#fff" stroke-opacity=".7" stroke-width="5" fill="none" stroke-linecap="round"/>'
    s+='</g>'
    s+=r(414,206,12,82,0,'#5b6560')+r(384,194,72,26,10,K)
    s+='<g transform="translate(420 344)"><path d="M-62 46V-6A62 62 0 0 1 62-6V46H26V-4A26 26 0 0 0-26-4V46Z" fill="#000"/><rect x="-62" y="24" width="36" height="24" fill="#8ec641"/><rect x="26" y="24" width="36" height="24" fill="#8ec641"/></g>'
    s+=f'<path d="M338 400l-18 16M502 400l18 16M330 372h-24M510 372h24" stroke="{L}" stroke-width="7" stroke-linecap="round"/>'
    s+=c(420,438,48,G)+ic('user-check',420,438,52,'#fff',2.1)+'<path d="M388 418A40 40 0 0 1 410 402" stroke="#fff" stroke-opacity=".7" stroke-width="6" fill="none" stroke-linecap="round"/>'
    s+=r(186,636,468,132,30,'#fff')+r(250,674,14,52,7,'#5b6560')+c(257,668,25,K)+r(216,722,82,20,10,'#cfd8d3')
    s+=c(566,706,44,'#74a82f')+c(566,698,44,L)+ic('hand-metal' if 0 else 'magnet',566,698,42,'#fff',2.2)+t(412,694,'Livello 3',26,700,K,'middle')+t(412,724,'ultima domanda',18,500,'#3a403d','middle')
    s+=r(330,790,180,62,20,K)+r(346,806,148,30,10,'#333')
    s+=lead(604,236,'Vuole essere richiamato',[('Interesse','Verificato'),('Zona','Roma'),('Chiamata','Oggi alle 18')],334)
    s+=f'<g filter="url(#s2)">{r(8,262,218,96,28,"#fff")}</g>'+c(58,310,30,L)+ic('trophy',58,310,32,'#fff',2.1)+t(102,303,'+1 lead',23)+t(102,331,'in esclusiva',18,500,'#3a403d')
    return s+conf([(730,130,22,10,G,30),(770,200,12,12,K,15),(745,560,20,9,L,-40),(90,120,22,10,L,-25),(60,190,12,12,G,20),(110,470,20,9,K,35),(800,90,20,9,L,60)])

T=dict(A=('Trasformiamo la ricerca di clienti in un gioco: le persone rispondono, si divertono e ti lasciano il contatto. È la nostra <strong>lead generation con gamification</strong>.',A,'0 0 920 900'),B=('Guidiamo le persone <strong>una casella alla volta</strong>, dall’annuncio alla telefonata. È la nostra lead generation con gamification.',Bc,'0 0 920 930'),C=('Chi gioca risponde volentieri. Noi trasformiamo quelle risposte in <strong>contatti pronti da richiamare</strong>, con la gamification.',C,'0 0 940 900'))
h0=open('/home/claude/blog-media/pagine/home/home-sorgente-leggibile.html').read()
def pagina(k):
    p,f,vb=T[k]; h=h0[:h0.index('</section>')+10].replace('https://cultadv.com/wp-content/uploads/2026/12/','file:///home/claude/blog-media/pagine/home/')
    i=h.index("<h1"); j=h.index("<div class='hm-s2'>")
    h=h[:i]+f"<h1 class='pn'>Agenzia di Performance Marketing</h1><p class='pay'>Il marketing è un gioco da ragazzi</p><p class='hm-s1'>{p}</p>"+h[j:]
    i=h.index("<div class='hm-sn'>")
    h=h[:i]+f"<div class='hm-sn'><svg viewBox='{vb}' role='img' font-family='Plus Jakarta Sans'>{DEF}{f()}</svg></div></div></section></div>"
    css="@font-face{font-family:'Plus Jakarta Sans';font-weight:200 800;src:url(file:///home/claude/w/font/node_modules/@fontsource-variable/plus-jakarta-sans/files/plus-jakarta-sans-latin-wght-normal.woff2)}body{margin:0;background:#f0f3f1}.top{display:flex;align-items:center;gap:30px;height:76px;padding:0 max(24px,calc(50vw - 620px));background:#fff;font:600 16px 'Plus Jakarta Sans'}.top img{height:40px;margin-right:auto}@media(max-width:800px){.top span{display:none}.top{height:64px}.top::after{content:'☰';font-size:26px}}#hm h1.pn{margin:0 0 16px!important;font-size:21px!important;line-height:1.3!important;font-weight:700!important;letter-spacing:-.02em!important;color:#000}#hm p.pay{margin:0 0 22px!important;padding:0;font-size:clamp(46px,5.35vw,77px);line-height:1.02;font-weight:700;letter-spacing:-.05em;color:#000;text-wrap:balance}@media(max-width:800px){#hm h1.pn{font-size:17px!important;margin-bottom:10px!important}}"
    return f"<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width'><style>{css}</style><div class=top><img src='file:///home/claude/w/home/logo-trasparente.png'><span>Home</span><span>Chi siamo</span><span>Servizi</span><span>Casi studio</span><span>Blog</span><span>Strumenti</span><span>Contatti</span></div>"+h
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    for k in T:
        open(f'/tmp/hero/{k}.html','w').write(pagina(k))
        for w,hh in((1440,860),(390,1180)):
            g=b.new_page(viewport={'width':w,'height':hh}); g.goto(f'file:///tmp/hero/{k}.html',wait_until='domcontentloaded'); g.wait_for_timeout(300)
            g.evaluate('document.getAnimations().forEach(a=>{a.pause();a.currentTime=3600})'); g.wait_for_timeout(100); print(k,w,g.evaluate('[document.documentElement.scrollWidth,document.documentElement.scrollHeight]')); g.screenshot(path=f'/tmp/hero/{k}{w}.png')
