import json,cover,io,os,re,sys
from cover import C,IC,G,L
from lib import illo,M
from PIL import Image
from playwright.sync_api import sync_playwright
from concurrent.futures import ThreadPoolExecutor
KK=dict(ST='Strategia',NO='Novità',DA='Dati e misurazione',VE='Vendite',AD='Advertising',TO='Strumenti',AI='Intelligenza artificiale',LG='Lead generation',PS='Psicologia',BR='Brand',SO='Social media',CS='Casi di successo',CU='CULT adv',CO='Contenuti',SEO='SEO')
posts={p['id']:p for p in json.load(open(os.environ.get('POSTS','posts.json')))}
D=[l.rstrip('\n').split('|') for l in open(os.environ.get('DATI','dati.txt')) if l.strip()]
bad=[d for d in D if len(d)!=8 or int(d[0]) not in posts or d[4] not in M or d[1] not in KK or (d[5] not in IC and (len(d[5])>8 or (d[5].isalpha() and d[5].islower())))]
print('righe',len(D),'errate',bad)
done={p['id'] for p in posts.values() if p['slug'] in C}
miss=set(posts)-{int(d[0]) for d in D}-done-{16856};print('mancanti',miss,'doppi',len(D)-len({d[0] for d in D}))
def ch(t,i,pos):
    x=t.startswith('x:');t=t[2:] if x else t;ic='x' if x else ('check','chart')[i];c='#000' if x else (G,L)[i]
    return f"<div class=chip style='{pos}'><i style='background:{c}'><svg viewBox='0 0 24 24'>{IC[ic]}</svg></i>{t}</div>"
POS=[("left:790px;top:664px","right:44px;top:126px"),("left:790px;top:132px","right:44px;top:724px"),("left:770px;top:300px","right:44px;top:690px")]
def page(d,n):
    i,k,t,s,m,p,a,b=d;h=t.split('*');
    f=lambda x:x.strip('/').replace('/','<br>').replace('¦','/')
    title=(f(h[0])+('<br>' if h[0] else '') if len(h)>1 else '')+(f"<b>{f(h[1])}</b>" if len(h)>1 else f"<b>{f(t)}</b>")
    cover.C['_']=(KK[k],'A|B',s,lambda:illo(m,p),[])
    q=POS[0 if m in('puzzle','key','chain','rack','blocks','talk') else 1 if m in('stopw','lead','coins','shop') else n%3]
    return cover.html('_').replace('<h1>A<br><b>B</b></h1>',f'<h1>{title}</h1>')+ch(a,0,q[0])+ch(b,1,q[1])
FIT="""()=>{let h=document.querySelector('h1'),z=122;h.style.whiteSpace='nowrap';h.style.display='inline-block';while(h.getBoundingClientRect().width>680&&z>50){z-=2;h.style.fontSize=z+'px'}return [z,document.querySelector('.k').getBoundingClientRect().top,document.querySelector('.t p').getBoundingClientRect().bottom]}"""
if __name__=='__main__':
    os.makedirs('out',exist_ok=True);only=set(sys.argv[1:])
    with sync_playwright() as q:
        b=q.chromium.launch(executable_path='/opt/pw-browsers/chromium');g=b.new_page(viewport={'width':1536,'height':1024});rep=[]
        for n,d in enumerate(D):
            if only and d[0] not in only: continue
            g.set_content(page(d,n));g.evaluate('document.fonts.ready.then(()=>1)');z=g.evaluate(FIT);rep.append((z,d[0]))
            Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(f'out/{d[0]}.jpg',quality=88)
    print(min(r[0][1] for r in rep),max(r[0][2] for r in rep),[(r[1],r[0][0]) for r in rep if r[0][0]<72])
