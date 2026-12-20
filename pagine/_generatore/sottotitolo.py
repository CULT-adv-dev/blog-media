import json,glob,os,tema,hashlib,shutil,subprocess,sys
B='/home/claude/blog-media/pagine/'; D=B+'home/'
f=[x for x in sorted(glob.glob('/tmp/claude-tool-results/29f43c5a-3537-5c95-a385-050c75b3226d/*'),key=os.path.getmtime) if os.path.isfile(x) and '"id":12495' in open(x,errors='ignore').read(60)][-1]
raw=json.JSONDecoder().raw_decode(open(f).read())[0]['results']['content_raw']; assert raw==open(D+'home.txt').read()
h=tema.decode(raw)
P="<p class='hm-s1'>Facciamo <strong>lead generation con la gamification</strong>: campagne che coinvolgono le persone come un gioco e ti portano <strong>contatti verificati e in esclusiva</strong>, pronti da richiamare.</p>"
i=h.index("<p class='hm-s1' data-g="); j=h.index("<div class='hm-s2'>",i); h=h[:i]+P+h[j:]; assert "<p class='hm-s1' data-g" not in h
t=tema.encode(raw,h); assert tema.decode(t)==h
open('/tmp/nuove/home/s.html','w').write(h); open('/tmp/nuove/home/page.txt','w').write(t)
