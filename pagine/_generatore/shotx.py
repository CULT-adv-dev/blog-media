from playwright.sync_api import sync_playwright
import glob,sys
X=sys.argv[1]
from PIL import Image
D='/home/claude/blog-media/pagine/home/'
h=open('inner_'+X+'.html').read()
W='/home/claude/w/home/'
for x in ['arquati','unipolsai','acorn']: h=h.replace('https://cultadv.com/wp-content/uploads/2026/12/agenzia-lead-generation-caso-'+x,'file://'+W+'agenzia-lead-generation-caso-'+x)
C='/home/claude/blog-media/casi-studio/'
for a,b in(('lead-generation-unipolsai','unipolsai/'),('performance-marketing-arquati','arquati/'),('lead-generation-montascale','acorn/'),('agenzia-performance-marketing-cliente-acorn-montascale','../pagine/home/'),('agenzia-performance-marketing-cliente-baro-cosmetics','baro/'),('case-study-tiktok','baro/'),('marketing-per-teatro-ghione','ghione/')): h=h.replace('https://cultadv.com/wp-content/uploads/2026/12/'+a,'file://'+C+b+a).replace('file:///home/claude/blog-media/pagine/home/'+a,'file://'+C+b+a)
import re
h=h.replace('-768x768.jpg','.jpg')
h=re.sub(r'(creativita-teatro[a-z-]*)\.webp',r'\1.jpg',h)
h=h.replace('https://cultadv.com/wp-content/uploads/2026/12/creativita-teatro','file:///home/claude/blog-media/pagine/chi-siamo/creativita-teatro')
h=h.replace('https://cultadv.com/wp-content/uploads/2026/12/','file://'+D).replace('https://www.gstatic.com/partners/badge/images/2026/PartnerBadgeClickable.svg','file://'+D+'agenzia-performance-marketing-google-partner.webp')
# css ostile che imita il tema Salient
T="body{margin:0;font:400 16px/1.7 Arial}body h1,body h2,body h3,body h5{font-size:33px;line-height:44px;margin-bottom:14px;letter-spacing:0}p{padding-bottom:27px}ul{margin-left:30px;margin-bottom:30px}li{list-style:disc}a{color:#2cb466;text-decoration:none!important}dt{font-family:serif;font-weight:700}dd{padding-left:20px}em{font-size:22px;font-family:serif}label span{color:#2cb466}body .fin{padding:0 5.5px}img{max-width:100%;height:auto}body .wpb_text_column{margin-bottom:30px}@font-face{font-family:'Plus Jakarta Sans';font-weight:200 800;src:url(file:///home/claude/w/font/node_modules/@fontsource-variable/plus-jakarta-sans/files/plus-jakarta-sans-latin-wght-normal.woff2)}"
open('v_'+X+'.html','w').write(f"<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width'><style>{T}</style><body><div class=fin>"+h+"</div><div style='height:200px;background:#ddd'>MODULO</div>")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    for w,hh in((1440,900),(1100,900),(820,1000),(390,844),(360,740)):
        g=b.new_page(viewport={'width':w,'height':hh});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto('file:///home/claude/w/home/v_'+X+'.html')
        for y in range(0,12000,700): g.evaluate(f'scrollTo(0,{y})');g.wait_for_timeout(40)
        g.evaluate("scrollTo(0,0);document.getAnimations().forEach(a=>{a.pause();a.currentTime=3600})");g.wait_for_timeout(200)
        g.screenshot(path=X+f'{w}.png',full_page=True)
        print(w,g.evaluate("[document.documentElement.scrollHeight,document.documentElement.scrollWidth,[...document.images].filter(i=>!i.naturalWidth).length]"),er,g.evaluate("[...document.querySelectorAll('#hm h1,#hm h2,#hm h3')].filter(e=>e.scrollWidth>e.clientWidth+2).map(e=>e.textContent)"))
def sheet(f,n,o,cols):
    a=Image.open(f);m=a.height//n+1;W=a.width
    s=Image.new('RGB',((W+20)*n,m),'#888')
    for k in range(n): s.paste(a.crop((0,m*k,W,min(a.height,m*k+m))),((W+20)*k,0))
    s.thumbnail((2000,2000));s.save(o)
sheet(X+'1440.png',3,f'/tmp/{X}_d.png',4);sheet(X+'390.png',7,f'/tmp/{X}_m.png',7);sheet(X+'820.png',5,f'/tmp/{X}_t.png',5)
