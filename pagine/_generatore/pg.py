# pagine Agency e Consulting: pg.py <chiave>   (stesso sistema di go.py)
import sys; KEY=sys.argv[1]
LGS=open('lg.py').read()
exec(LGS[:LGS.index("CH=['mail'")])
CSSL=LGS[LGS.index("css+=CSSK+'''")+len("css+=CSSK+'''"):]; CSSL=CSSL[:CSSL.index("'''")]
FBS=open('fb.py').read(); CSSF=FBS[FBS.index('.fbc{display'):FBS.index('.kge .fbk')]
GOS=open('go.py').read(); CSSG=GOS[GOS.index(".gva li{"):]; CSSG=CSSG[:CSSG.index("'''")]
GR='style="background:#f4f7f5"'
bg=lambda g:f' {GR}' if g else ''
def hero(nome,h1,lead,b2,href2,vis,cons=False):
    q=top('X',h1,lead,'Richiedi un preventivo',vis); i=q.index('<p class="bc">'); j=q.index('</p>',i)
    mid=f'<a href="{S}consulenza-aziendale/">Consulenza aziendale</a> &#187; ' if cons else ''
    q=q[:i]+f'<p class="bc"><a href="{S}">CULT adv</a> &#187; <a href="{S}consulenza-web-marketing/">Servizi</a> &#187; {mid}{nome}'+q[j:]
    return q.replace('href="#risultati"',f'href="{href2}"').replace('Vai ai risultati',b2)
def due(h,ps,right,g=0,id=''): return f'''<section class="sec"{f' id="{id}"' if id else ''}{bg(g)}><div class="w ksf"><div><h2 style="{H2}">{h}</h2>{''.join(p if p[0]=='<' else f'<p>{p}</p>' for p in ps)}</div>{right}</div></section>'''
def intro(h,p): return f'<div class="g2" style="align-items:end;margin-bottom:44px"><h2 style="{H2}">{h}</h2><p style="margin:0;font-size:19px;line-height:1.7">{p}</p></div>'
def cards(h,p,L,g=0,id=''): return f'''<section class="sec"{f' id="{id}"' if id else ''}{bg(g)}><div class="w">{intro(h,p) if p else f'<h2 style="{H2};margin-bottom:44px">{h}</h2>'}<ul class="kst{' gva' if g else ''}{' pg6' if len(L)==6 else ''}">'''+''.join(f'<li>{O(i,60)}<div><h3>{t}</h3><p>{x}</p></div></li>' for i,t,x in L)+'</ul></div></section>'
def metodo(h,L,g=0): return f'''<section class="sec"{bg(g)}><div class="w"><h2 style="{H2};margin-bottom:44px">{h}</h2><ol class="ktl {'pg3' if len(L)==6 else 'g5' if len(L)==5 else ''}">'''+''.join(f'<li><strong>{n+1}</strong><h3>{t}</h3><p>{x}</p></li>' for n,(t,x) in enumerate(L))+'</ol></div></section>'
def lista(L,g=0): return f'<ul class="kw4{"" if g else " fbw"}">'+''.join(f'<li>{O(i,54)}<span><strong>{t}</strong>{x}</span></li>' for i,t,x in L)+'</ul>'
def box(h,L,g=0): return f'<div class="kbx"{" style=background:#fff" if g else ""}><h3>{h}</h3><ul class="kl">{"".join(ck(x) for x in L)}</ul></div>'
def banner(h,p,b='Richiedi un preventivo gratuito',g=0): return f'''<section class="sec"{bg(g)}><div class="w"><div class="lgc"><div><h2 style="{H2W}">{h}</h2><p>{p}</p></div>{cta2(b,'#modulo','background:#fff;color:#000;font-weight:700')}</div></div></section>'''
wl=lambda t,u:f'<a href="{S}{u}" style="color:#fff;font-weight:700;text-underline-offset:5px">{t}</a>'
def pannelli(h,p,gid,L,g=0,id=''):
    return f'''<section class="sec"{f' id="{id}"' if id else ''}{bg(g)}><div class="w">{intro(h,p)}'''+tabs(gid,[(t,f'<div class="kad{"" if g else " pgk"}"><span class="kic">{I(i,64,"#fff")}</span><div><h3>{hh}</h3><p>{x}</p></div></div>') for t,i,hh,x in L])+'</div></section>'
def confronto(a,b): return f'''<div class="fbc"><div><span>{I(a[0],26,'#2cb466')}{a[1]}</span><strong>{a[2]}</strong><p>{a[3]}</p></div><div class="fbx"><span>{I(b[0],26)}{b[1]}</span><strong>{b[2]}</strong><p>{b[3]}</p></div></div>'''
JS=''
Z="var d=document,G=function(i){return d.getElementById(i)};"
def gioco(h,ps,ic,R,fine,sub='Tre domande, un clic ciascuna',g=1,id='gioco'):
    global JS
    J0=GOS[GOS.index("var Q=G('goQuiz')"):GOS.index("var C=G('goCalc')")]
    JS+="(function(){"+Z+J0+"})();"
    q=f'<div class="lgq gom" id="goQuiz"><p class="lgh">{sub}</p><div class="lgb"><i></i></div>'+''.join(f'<div class="lgs{" kon" if n==0 else ""}"><h3>{q}</h3>'+''.join(f'<button type="button" class="gobt" data-ok="{ok}" data-m="{msg}">{I(ic,20,"#2cb466")}{o}</button>' for o,ok,msg in os)+'<p class="gof" aria-live="polite"></p><button type="button" class="gon">Avanti</button></div>' for n,(q,os) in enumerate(R))+f'<div class="lgs"><h3><span class="goz">3</span> risposte giuste su 3</h3><p>{fine}</p><button type="button" class="lgx">Gioca ancora</button></div></div>'
    return due(h,ps,q,g,id).replace('w ksf','w ksf lgm')
def calc(h,p,SL,OUT,js,nota,id='calcolo'):
    global JS
    JS+="(function(){"+Z+"var C=G('pgCalc');if(C){var N=function(x){return Math.round(x).toString().replace(/(.)(?=(...)+$)/g,'$1.')},E=' '+String.fromCharCode(8364);var up=function(){var g=function(k){return +G('pgi-'+k).value},w=function(k,t){G('pgo-'+k).textContent=t};C.querySelectorAll('input').forEach(function(i){var c=(i.value-i.min)/(i.max-i.min)*100;i.style.background='linear-gradient(90deg,#2cb466 '+c+'%,#e4eae7 '+c+'%)';var u=i.dataset.u;w(i.id.slice(4),u==='e'?N(i.value)+E:u==='p'?i.value.replace('.',',')+'%':N(i.value))});"+js+"};C.addEventListener('input',up);up()}})();"
    return f'''<section class="sec" id="{id}" style="background:#2cb466"><div class="w"><div class="krs"><div class="lgk" style="align-items:end;margin-bottom:36px"><h2 style="{H2}">{h}</h2><p style="margin:0;font-size:19px;line-height:1.65">{p}</p></div><div class="lgk" id="pgCalc"><div class="lgi">'''+''.join(f'<label><span>{t}<output id="pgo-{k2}"></output></span><input type="range" data-u="{u}" id="pgi-{k2}" min="{a1}" max="{b1}" step="{s1}" value="{d1}" aria-label="{t}"></label>' for k2,t,u,a1,b1,s1,d1 in SL)+'</div><dl class="lgo">'+''.join(f'<div><dt id="pgo-{k2}"></dt><dd>{t}</dd></div>' for k2,t in OUT)+f'</dl></div><p style="margin:28px 0 0;font-size:16px;line-height:1.6">{nota}</p></div></div></section>'
def chip(c,a,b): return f'<span class="{c}"><strong>{a}</strong>{b}</span>'
def avviso(i,a,b): return f'<span class="fbn">{O(i,42)}<span><strong>{a}</strong>{b}</span></span>'
def casi(me='baro',g=1): return altricasi(me).replace('Gli altri casi studio','Campagne vere, con i numeri').replace('<section class="sec">',f'<section class="sec"{bg(g)}>',1)
CERT=cert.replace('I nostri clienti','Abbiamo generato lead e collaborato con')
_ci=cert.index('<h2 style',cert.index('cf2')+60); _cj=cert.index('</div>',_ci)
CERTA='<section class="clalto" style="padding:56px 0 40px"><div class="w">'+re.sub(r'font-size:clamp\([^)]*\);margin:[^"]*','font-size:clamp(24px,2.400vw,34px);margin:0 0 26px',cert[_ci:_cj]).replace('I nostri clienti','Abbiamo generato lead e collaborato con')+cert[_cj:]
CERTB=cert[:_ci]+'</div></section>'
def griglia(h,p,L,g=1): return f'''<section class="sec"{bg(g)}><div class="w">{intro(h,p)}<ul class="lgt{'' if g else ' pgt'}">'''+''.join(f'<li><a href="{S}{u}">{O(i,54)}<strong>{t}</strong></a></li>' for i,t,u in L)+'</ul></div></section>'
CSSP=''
META={}
_f=[l for l in SRCK.split('\n') if l.startswith('fig=lambda')][0]; exec(_f)
PAG={}; exec(open('pg_testi.py').read()); exec(open('ver_testi.py').read()); exec(open('alt_testi.py').read()); exec(open('oss_testi.py').read()); exec(open('set_testi.py').read()); exec(open('strum_testi.py').read()); exec(open('canali_testi.py').read()); exec(open('gam_testi.py').read())
m=PAG[KEY]()
m=m.replace('class=kon','class="kon"')
css+=CSSK+CSSL+CSSF+CSSG+'''
.pg6 li:nth-child(n){grid-column:span 2}.pg3{grid-template-columns:repeat(3,minmax(0,1fr));gap:44px 34px}.pgk{background:#f4f7f5}.pgt a{background:#f4f7f5;border-color:#f4f7f5}.pgv{position:relative;max-width:520px;margin:0 auto;padding:0 0 46px}.pgv>svg{display:block;width:100%;height:auto;overflow:visible}.pgc{border-radius:28px;background:#fff;box-shadow:0 22px 60px rgba(0,0,0,.14)}
@media(max-width:1060px){.pg6 li:nth-child(n){grid-column:span 6}.pg3{grid-template-columns:1fr 1fr}}
@media(max-width:720px){.pg3{grid-template-columns:minmax(0,1fr);gap:26px}}
'''+CSSP
RR2=SRCK[SRCK.index('rest=rest.replace("js='):]; which=KEY; exec(RR2[:RR2.index('\n')])
for x in '<&[': assert x not in JS,(x,JS[max(0,JS.index(x)-40):][:80])
if JS:
    assert rest.count('js="(function(){')==1
    rest=rest.replace('js="(function(){','js="'+JS+'(function(){')
exec(rest)
import json; json.dump(META[KEY],open('meta_'+KEY+'.json','w'),ensure_ascii=False)
