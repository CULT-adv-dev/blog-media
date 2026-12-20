import re,json,glob,os,tema,giochi
D='/home/claude/blog-media/pagine/home/'; ON='HDEFGJKLMNO'
f=[x for x in sorted(glob.glob('/tmp/claude-tool-results/29f43c5a-3537-5c95-a385-050c75b3226d/*'),key=os.path.getmtime) if os.path.isfile(x) and '"id":12495' in open(x,errors='ignore').read(60)][-1]
live=json.JSONDecoder().raw_decode(open(f).read())[0]['results']; live=live[0] if isinstance(live,list) else live
raw=live['content_raw']; print(live['modified']); assert raw==open(D+'home.txt').read()
h=tema.decode(raw)
i=h.index("<p class='hm-s1' data-g="); j=h.index("<div class='hm-s2'>",i)
h=h[:i]+''.join(f"<p class='hm-s1' data-g='{k}'{'' if k=='H' else ' hidden'}>{giochi.V[k][0]}</p>" for k in ON)+h[j:]
JS="(function(){var d=document.getElementById('hm'),T='HDEFGJKLMNO'.split(''),v='';try{v=localStorage.getItem('cultHero')||''}catch(e){}var n=T.filter(function(x){return v.indexOf(x)<0});if(!n.length){n=T.filter(function(x){return x!==v.slice(-1)});v=''}var k=n[Math.floor(Math.random()*n.length)];try{localStorage.setItem('cultHero',v+k)}catch(e){}d.querySelectorAll('[data-g]').forEach(function(e){if(e.getAttribute('data-g')===k)e.removeAttribute('hidden');else e.setAttribute('hidden','')});cultGiochi(k)})();"
i=h.index("<div class='hm-sn'>"); j=h.index('</script>',i)+9
h=h[:i]+"<div class='hm-sn'>"+giochi.SPR+''.join(giochi.figg(k).replace(' hidden','',1) if k=='H' else giochi.figg(k) for k in ON)+"<script data-no-optimize='1' data-cfasync='false'>"+open('giochi.js').read()+JS+'</script>'+h[j:]
i=h.index('#hm .hm-gj{display:block'); j=h.index('#hm .hm-gv[data-g=B]{',i); e=h.index('}',j)+1
h=h[:i]+giochi.CSSG+h[e:]
assert all(h.count(f'data-g="{k}"')==1 and h.count(f"data-g='{k}'")==1 for k in ON) and 'data-g="B"' not in h
t=tema.encode(raw,h); assert tema.decode(t)==h
open('/tmp/nuove/home/s.html','w').write(h); open('/tmp/nuove/home/page.txt','w').write(t); print('peso',len(raw),len(t),len(h))
