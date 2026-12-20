import re,json,glob,os,sys,subprocess,tema
src=open('hero_prop.py').read(); ns={}; exec(src[:src.index('h0=open(')],ns); T=ns['T']
D='/home/claude/blog-media/pagine/home/'
f=max(glob.glob('/tmp/claude-tool-results/29f43c5a-3537-5c95-a385-050c75b3226d/*'),key=os.path.getmtime)
live=json.JSONDecoder().raw_decode(open(f).read())[0]['results']; live=live[0] if isinstance(live,list) else live
raw=live.get('content_raw') or live['content']['raw'] if not isinstance(live.get('content'),str) else live['content']
print('modificata',live['modified'],'uguale al file',raw==open(D+'home.txt').read()); assert raw==open(D+'home.txt').read()
h=tema.decode(raw); assert "class='pay'" not in h
AL=dict(A='Un telefono con una pagina a domande e punti: la persona risponde e arriva un nuovo lead',B='Un gioco da tavolo che va dall’annuncio al cliente, con una pedina con la corona',C='Una macchina da sala giochi con un magnete che prende il contatto giusto')
def fig(k):
    p,fn,vb=T[k]; s=ns['DEF']+fn()
    s=s.replace(' aria-hidden="true" style="flex:none"','')
    for i in('hg','sh','s2','vet'): s=s.replace(f'id="{i}"',f'id="{i}{k}"').replace(f'url(#{i})',f'url(#{i}{k})')
    return f'<svg class="hm-gv" data-g="{k}"{"" if k=="A" else " hidden"} viewBox="{vb}" role="img" aria-label="{AL[k]}">{s}</svg>'
# galleggiano riquadri e pedina
L0=ns['lead']; ns['lead']=lambda *a,**q:'<g class="hm-gf">'+L0(*a,**q)+'</g>'
i=h.index("<h1"); j=h.index("<div class='hm-s2'>",i)
h=h[:i]+"<h1 class='hm-pn'>Agenzia di Performance Marketing</h1><p class='hm-pay'>Il marketing è un gioco da ragazzi</p>"+''.join(f"<p class='hm-s1' data-g='{k}'{'' if k=='A' else ' hidden'}>{T[k][0]}</p>" for k in T)+h[j:]
i=h.index("<div class='hm-sn'>"); j=h.index('</ol></div>',i)+len('</ol></div>')
JS="(function(){var d=document.getElementById('hm'),n=['A','B','C'],u;try{u=localStorage.getItem('cultHero')}catch(e){}n=n.filter(function(x){return x!==u});var k=n[Math.floor(Math.random()*n.length)];try{localStorage.setItem('cultHero',k)}catch(e){}d.querySelectorAll('[data-g]').forEach(function(e){if(e.getAttribute('data-g')===k)e.removeAttribute('hidden');else e.setAttribute('hidden','')})})();"
h=h[:i]+"<div class='hm-sn'>"+''.join(fig(k) for k in T)+f"<script data-no-optimize='1' data-cfasync='false'>{JS}</script></div>"+h[j:]
CSS="#hm h1.hm-pn{margin:0 0 16px!important;padding:0!important;font-size:21px!important;line-height:1.3!important;font-weight:700!important;letter-spacing:-.02em!important;color:#000!important}#hm p.hm-pay{margin:0 0 22px!important;padding:0!important;font-size:clamp(46px,5.350vw,77px)!important;line-height:1.02!important;font-weight:700!important;letter-spacing:-.05em!important;color:#000!important;text-wrap:balance}#hm [data-g][hidden]{display:none!important}#hm .hm-gv text{font-family:'Plus Jakarta Sans',system-ui,sans-serif}#hm .hm-gf{animation:hm-fl 2.800s ease-in-out infinite alternate}@media(max-width:800px){#hm h1.hm-pn{font-size:17px!important;margin-bottom:10px!important}#hm p.hm-pay{font-size:clamp(40px,12.300vw,50px)!important}}"
i=h.index('</style>'); h=h[:i]+CSS+h[i:]
t=tema.encode(raw,h); assert tema.decode(t)==h
os.makedirs('/tmp/nuove/home',exist_ok=True); open('/tmp/nuove/home/s.html','w').write(h); open('/tmp/nuove/home/page.txt','w').write(t); print('peso',len(raw),len(t),len(h))
