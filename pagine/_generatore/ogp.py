import glob,json,subprocess,base64
from playwright.sync_api import sync_playwright
T={'tk':('Pubblicità su TikTok per aziende','Dall’agenzia del primo case study TikTok su una PMI'),'vd':('Realizzazione video aziendali','Istituzionali, spot, tutorial e video per i social'),'sm':('Social Media Management','Strategia, contenuti e report ogni mese'),'ev':('Marketing per eventi e spettacoli','Più pubblico pagante per teatri, artisti e promoter'),'ca':('Consulenza aziendale per crescere','Marketing, vendite e digitale in un solo piano'),'cr':('Conversion Rate Optimization','Più clienti dalle stesse visite'),'dm':('Consulenza Digital Marketing','I canali giusti, il budget giusto, risultati chiari'),'ds':('Digital Strategy per la tua azienda','Obiettivi, pubblico, canali e budget in un solo piano'),'ec':('Consulenza eCommerce','Vendi di più con il tuo negozio online')}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    for k in T:
        g=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=1.5);g.goto(f'file:///home/claude/w/home/v_{k}.html');g.wait_for_timeout(300)
        g.evaluate("()=>{document.querySelectorAll('.hm-hero>svg,.hm-wv').forEach(e=>e.style.display='none');[document.documentElement,document.body,document.querySelector('#hm'),document.querySelector('.hm-hcs')].forEach(e=>e.style.setProperty('background','transparent','important'));document.querySelectorAll('.hm-hero .hm-kcp').forEach(e=>e.remove());document.getAnimations().forEach(a=>{a.pause();a.currentTime=3600})}");g.wait_for_timeout(150)
        bb=g.locator('.hm-kv').bounding_box();g.screenshot(path=f'/tmp/kv_{k}.png',omit_background=True,clip={'x':bb['x']-14,'y':max(0,bb['y']-20),'width':bb['width']+28,'height':bb['height']+36});g.close()
for k,(t,s) in T.items():
    M=json.load(open(f'meta_{k}.json'));d=f"/home/claude/blog-media/pagine/{M['nome']}";subprocess.run(['mkdir','-p',d])
    open('ogt.html','w').write(f'<style>.t{{z-index:2}}h1{{font-size:62px}}.t p{{max-width:520px}}.kvv{{position:absolute;right:26px;top:0;height:630px;display:flex;align-items:center;}}.kvv img{{width:530px;max-height:600px;object-fit:contain}}</style><div class="kvv"><img src="data:image/png;base64,{base64.b64encode(open(f"/tmp/kv_{k}.png","rb").read()).decode()}"></div>')
    subprocess.run(['python3','og.py',f"{d}/{M['nome']}-cult-adv.jpg",t,s,'ogt.html'],stderr=subprocess.DEVNULL)
