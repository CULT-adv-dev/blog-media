import glob,json,subprocess,base64
from playwright.sync_api import sync_playwright
T={'wa':('Consulenza web analytics','Sapere quali campagne portano clienti'),'sw':('Realizzazione siti web','Pagine veloci che portano contatti'),'am':('Vendere su Amazon','Account, schede prodotto e annunci'),'us':('Ufficio stampa','La tua storia ai giornalisti giusti'),'ac':('Lead per centri acustici','Dal contatto all’appuntamento'),'st':('Strumenti web marketing gratuiti','Calcolatori e guide per decidere'),'o_r1':('Calcolatore ROI','Quanto rende la tua campagna'),'o_c1':('Calcolatore CPL CPA','Quanto ti costa un cliente'),'o_c2':('Calcolatore CPA CPL','Quanto pagare al massimo un lead'),'o_ct':('Calcolatore CTR','I tuoi annunci vengono cliccati?'),'o_gu':('Guida alla lead generation','E-book gratuito di CULT adv'),'o_cn':('Parliamo del tuo progetto','Contatti di CULT adv'),'o_bl':('Blog CULT adv','Lead generation e performance marketing')}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    FF="<meta charset=utf-8><style>body{margin:0}@font-face{font-family:'Plus Jakarta Sans';font-weight:200 800;src:url(file:///home/claude/w/font/node_modules/@fontsource-variable/plus-jakarta-sans/files/plus-jakarta-sans-latin-wght-normal.woff2)}</style>"
    for k in T:
        open(f'v_{k}.html','w').write('<!doctype html>'+FF+open(f'inner_{k}.html').read())
        g=b.new_page(viewport={'width':1440,'height':900},device_scale_factor=1.5);g.goto(f'file:///home/claude/w/home/v_{k}.html',wait_until='domcontentloaded');g.wait_for_timeout(300)
        g.evaluate("()=>{document.querySelectorAll('.hm-hero>svg,.hm-wv').forEach(e=>e.style.display='none');[document.documentElement,document.body,document.querySelector('#hm'),document.querySelector('.hm-hcs')].forEach(e=>e.style.setProperty('background','transparent','important'));document.querySelectorAll('.hm-hero .hm-kcp').forEach(e=>e.remove());document.getAnimations().forEach(a=>{a.pause();a.currentTime=3600})}");g.wait_for_timeout(150)
        bb=g.locator('.hm-kv').bounding_box();g.screenshot(path=f'/tmp/kv_{k}.png',omit_background=True,clip={'x':bb['x']-14,'y':max(0,bb['y']-20),'width':bb['width']+28,'height':bb['height']+36});g.close()
for k,(t,s) in T.items():
    M=json.load(open(f'meta_{k}.json'));d=f"/home/claude/blog-media/pagine/{M['nome']}";subprocess.run(['mkdir','-p',d])
    open('ogt.html','w').write(f'<style>.t{{z-index:2}}h1{{font-size:62px}}.t p{{max-width:520px}}.kvv{{position:absolute;right:26px;top:0;height:630px;display:flex;align-items:center;}}.kvv img{{width:530px;max-height:600px;object-fit:contain}}</style><div class="kvv"><img src="data:image/png;base64,{base64.b64encode(open(f"/tmp/kv_{k}.png","rb").read()).decode()}"></div>')
    subprocess.run(['python3','og.py',f"{d}/{M['nome']}-cult-adv.jpg",t,s,'ogt.html'],stderr=subprocess.DEVNULL)
