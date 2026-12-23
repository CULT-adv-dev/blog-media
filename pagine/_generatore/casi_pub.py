import subprocess,tema,strutturati,os,re,glob,sys
from playwright.sync_api import sync_playwright
B='/home/claude/blog-media/'
X={'ghione':('casi2.py ghione','page_ghione.html',B+'casi-studio/ghione/','page.txt','marketing-per-teatro-un-case-study-di-successo-firmato-cult-adv'),'abracadabra':('casi2.py abracadabra','page_abracadabra.html',B+'casi-studio/abracadabra/','page.txt','marketing-spettacolo-abracadabra'),'risolvi':('casi2.py risolvi','page_risolvi.html',B+'casi-studio/risolvi/','page.txt','lead-generation-sovraindebitamento'),'casi':('casi.py','page_casi.html',B+'pagine/casi-studio/','casi-studio.txt','casi-studio')}
loc={}
for f in glob.glob(B+'**/*.*',recursive=True)+glob.glob('/home/claude/w/home/*.*')+glob.glob('/tmp/teatro*'): loc.setdefault(os.path.basename(f),f)
def route(r):
    u=r.request.url
    if u.startswith('file:') : return r.continue_()
    f=loc.get(u.split('/')[-1].split('?')[0]) or loc.get(re.sub(r'-\d+x\d+(?=\.)','',u.split('/')[-1]))
    if f: return r.fulfill(path=f)
    miss.add(u.split('/')[-1][:80]); r.abort()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    for k in sys.argv[1:] or X:
        c,g,d,f,s=X[k]; o=subprocess.run('python3 '+c,shell=True,capture_output=True,text=True); assert o.returncode==0,o.stderr[-800:]
        raw=open(g).read(); h=tema.patch(tema.decode(raw)); h,_=strutturati.ld(h,s,False); t=tema.encode(raw,h); assert tema.decode(t)==h
        open(d+f,'w').write(t); open(d+('casi-studio-' if k=='casi' else '')+'sorgente-leggibile.html','w').write(h); open(f'/tmp/{k}.html','w').write('<meta charset=utf-8><body style="margin:0">'+h)
        for w in(1440,390):
            miss=set(); er=[]; q=b.new_page(viewport={'width':w,'height':900}); q.route('**/*',route); q.on('pageerror',lambda e:er.append(str(e)[:120]))
            q.goto(f'file:///tmp/{k}.html'); q.wait_for_timeout(900)
            H=q.evaluate('document.body.scrollHeight')
            for y in range(0,H,700): q.evaluate(f'scrollTo(0,{y})'); q.wait_for_timeout(60)
            q.wait_for_timeout(1500); q.evaluate('scrollTo(0,0)'); q.screenshot(path=f'/tmp/{k}{w}.png',full_page=True)
            print(k,w,'larghezza',q.evaluate('document.documentElement.scrollWidth'),'errori',er,'mancano',sorted(miss)[:8])
