import re,json,glob,os,tema,giochi
D='/home/claude/blog-media/pagine/home/'
f=max(glob.glob('/tmp/claude-tool-results/29f43c5a-3537-5c95-a385-050c75b3226d/*'),key=os.path.getmtime)
live=json.JSONDecoder().raw_decode(open(f).read())[0]['results']; live=live[0] if isinstance(live,list) else live
raw=live.get('content_raw') or live['content']['raw']; print(live['modified']); assert raw==open(D+'home.txt').read()
h=tema.decode(raw); ON='BDEFGH'
# testi
i=h.index("<p class='hm-s1' data-g='A'>"); j=h.index("<div class='hm-s2'>",i); P=h[i:j]
pb=re.search(r"<p class='hm-s1' data-g='B' hidden>.*?</p>",P,re.S)[0].replace(' hidden','')
h=h[:i]+pb+''.join(f"<p class='hm-s1' data-g='{k}' hidden>{giochi.V[k][0]}</p>" for k in 'DEFGH')+h[j:]
# figure
i=h.index('<svg class="hm-gv" data-g="A"'); j=h.index("<script data-no-optimize",i); F=h[i:j]
a=F.index('<svg class="hm-gv" data-g="B"'); b=F.index('<svg class="hm-gv" data-g="C"'); fb=F[a:b].replace(' hidden','',1)
e=h.index('</script>',j)+9
JS="(function(){var d=document.getElementById('hm'),n=['B','D','E','F','G','H'],u;try{u=localStorage.getItem('cultHero')}catch(e){}n=n.filter(function(x){return x!==u});var k=n[Math.floor(Math.random()*n.length)];try{localStorage.setItem('cultHero',k)}catch(e){}d.querySelectorAll('[data-g]').forEach(function(e){if(e.getAttribute('data-g')===k)e.removeAttribute('hidden');else e.setAttribute('hidden','')});cultGiochi(k)})();"
h=h[:i]+giochi.SPR+fb+''.join(giochi.figg(k) for k in 'DEFGH')+"<script data-no-optimize='1' data-cfasync='false'>"+open('giochi.js').read()+JS+'</script>'+h[e:]
CSS=giochi.CSSG+"#hm .hm-gv[data-g=B]{max-width:640px;margin:0 auto}@media(max-width:BPpx){#hm .hm-hg{row-gap:0!important}#hm .hm-hg>div:first-child{display:contents}#hm .hm-hg>.hm-sn{order:5;margin:0 0 30px}#hm .hm-hg .hm-hp2{order:6}#hm .hm-hg .hm-s2{margin-bottom:34px!important}}"
bp=re.search(r'@media\(max-width:(\d+)px\)',h[h.rfind('@media',0,h.index('.hm-hg{grid-template-columns:minmax(0,1fr)}')):])[1]; print('bp',bp)
i=h.index('</style>'); h=h[:i]+CSS.replace('BP',bp)+h[i:]
assert h.count('data-g=')>10 and 'data-g="A"' not in h
t=tema.encode(raw,h); assert tema.decode(t)==h
open('/tmp/nuove/home/s.html','w').write(h); open('/tmp/nuove/home/page.txt','w').write(t); print('peso',len(raw),len(t),len(h))
