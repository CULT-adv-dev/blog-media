# Modello unico cover blog CULT adv (restyling 12/2026). Uso: python3 cover.py [slug ...]
import sys,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image
import os;F=os.environ.get('NM','/home/claude/node_modules')+'/@fontsource/plus-jakarta-sans/files/plus-jakarta-sans-latin-%d-normal.woff2'
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
fonts=''.join("@font-face{font-family:PJ;font-weight:%d;src:url(data:font/woff2;base64,%s)}"%(w,b(F%w)) for w in(400,500,600,700,800))
G,L='#2cb466','#8ec641'
IC={'check':"<path d='M5 12.5l4.5 4.5L19 7.5'/>",'x':"<path d='M6 6l12 12M18 6L6 18'/>",
'user':"<circle cx='12' cy='8' r='4'/><path d='M4 20c1-4 4-6 8-6s7 2 8 6'/>",
'chart':"<path d='M5 20V12M12 20V5M19 20V9'/>",'shield':"<path d='M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6z'/>",
'heart':"<path d='M12 20S3 14.500 3 8.800C3 5.500 7.500 3.500 12 8c4.500-4.500 9-2.500 9 .8C21 14.500 12 20 12 20z'/>",
'phone':"<path d='M5 3h4l2 5-2.500 1.500a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z'/>",
'target':"<circle cx='12' cy='12' r='9'/><circle cx='12' cy='12' r='4'/>",'lock':"<rect x='5' y='11' width='14' height='9' rx='2'/><path d='M8 11V8a4 4 0 0 1 8 0v3'/>",
'drop':"<path d='M12 3s7 7 7 12a7 7 0 0 1-14 0c0-5 7-12 7-12z'/>",'pen':"<path d='M4 20l1-5L16 4l4 4L9 19z'/>"}
def chip(x,y,ic,t,c=G):return f"<div class=chip style='left:{x}px;top:{y}px'><i style='background:{c}'><svg viewBox='0 0 24 24'>{IC[ic]}</svg></i>{t}</div>"
def bars(x=890,op=.16):
    return ''.join(f"<rect x='{x+i*112}' y='{860-h}' width='82' height='{h+60}' rx='16' fill='{G if i<3 else L}' opacity='{op}'/>" for i,h in enumerate((150,260,370,500,630)))
sh="<ellipse cx='1150' cy='872' rx='310' ry='14' fill='#000' opacity='.08'/>"
def person(x,y,s,c):return f"<g transform='translate({x} {y}) scale({s})' fill='{c}'><circle cx='0' cy='-24' r='21'/><path d='M-40 42c0-26 16-40 40-40s40 14 40 40z'/></g>"
def phone():
    w=''.join(f"<rect x='{1012+i*44}' y='{560-h/2}' width='22' height='{h}' rx='11' fill='{G if i<4 else L}'/>" for i,h in enumerate((56,120,210,90,170,60,110)))
    return bars()+sh+f"""<path d='M900 560C900 330 1010 220 1150 220S1400 330 1400 560' fill='none' stroke='url(#g)' stroke-width='58' stroke-linecap='round'/>
<path d='M948 540C950 372 1036 284 1150 284S1350 372 1352 540' fill='none' stroke='#000' stroke-width='12' stroke-linecap='round'/>
<rect x='846' y='500' width='116' height='200' rx='54' fill='#000'/><rect x='930' y='522' width='44' height='156' rx='22' fill='{G}'/>
<rect x='1338' y='500' width='116' height='200' rx='54' fill='#000'/><rect x='1326' y='522' width='44' height='156' rx='22' fill='{L}'/>
<path d='M1398 700C1396 800 1320 826 1220 826' fill='none' stroke='#000' stroke-width='16' stroke-linecap='round'/><rect x='1120' y='798' width='120' height='54' rx='27' fill='url(#g)'/>"""+w
def health():
    rows=''.join(f"<circle cx='1038' cy='{y}' r='24' fill='{c}'/><path d='M1027 {y}l8 9 15-17' stroke='#fff' stroke-width='6' fill='none' stroke-linecap='round' stroke-linejoin='round'/><rect x='1080' y='{y-18}' width='{w}' height='14' rx='7' fill='#000'/><rect x='1080' y='{y+6}' width='{w-50}' height='10' rx='5' fill='#cfd8d3'/>" for y,w,c in((520,190,G),(606,150,G),(692,176,L)))
    return bars()+sh+f"""<rect x='950' y='250' width='400' height='612' rx='44' fill='url(#g)'/><rect x='980' y='296' width='340' height='536' rx='26' fill='#fff'/>
<rect x='1070' y='216' width='160' height='76' rx='26' fill='#000'/><circle cx='1150' cy='244' r='11' fill='#fff'/>
<path d='M1128 338h44v40h40v44h-40v40h-44v-40h-40v-44h40z' fill='{G}'/>{rows}
<path d='M1300 420C1290 560 1340 610 1400 600S1470 500 1456 410' fill='none' stroke='#000' stroke-width='18' stroke-linecap='round'/>
<path d='M1380 604C1384 700 1400 720 1404 742' fill='none' stroke='#000' stroke-width='18' stroke-linecap='round'/>
<circle cx='1406' cy='780' r='50' fill='#000'/><circle cx='1406' cy='780' r='30' fill='{L}'/><circle cx='1300' cy='412' r='15' fill='{G}'/><circle cx='1456' cy='402' r='15' fill='{G}'/>"""
def plant():
    def leaf(x,y,r,s,f,fl=1):return f"<g transform='translate({x} {y}) rotate({r}) scale({s*fl} {s})'><path d='M0 0C20-90 110-130 220-110C210-10 130 50 0 0Z' fill='{f}'/><path d='M6-4C70-30 130-66 186-92' stroke='#fff' stroke-width='6' opacity='.55' fill='none' stroke-linecap='round'/></g>"
    return bars()+sh+f"""<path d='M1150 730C1146 600 1170 480 1150 300' fill='none' stroke='#000' stroke-width='18' stroke-linecap='round'/>"""+\
    leaf(1152,640,0,1.05,G)+leaf(1150,570,0,1.12,'url(#g)',-1)+leaf(1158,470,-6,.98,L)+leaf(1156,400,6,.82,G,-1)+\
    f"""<path d='M1150 330C1080 280 1090 190 1150 130C1210 190 1220 280 1150 330Z' fill='url(#g)'/><path d='M1150 300V200' stroke='#fff' stroke-width='6' opacity='.55' stroke-linecap='round'/>
<path d='M990 700H1310L1284 836Q1278 866 1248 866H1052Q1022 866 1016 836Z' fill='#000'/><rect x='970' y='676' width='360' height='56' rx='24' fill='{G}'/><path d='M1060 780h180' stroke='{L}' stroke-width='12' stroke-linecap='round'/>"""
def chat():
    return bars()+sh+f"""<path d='M910 210H1390Q1440 210 1440 260V620Q1440 670 1390 670H1080L980 762V670H910Q860 670 860 620V260Q860 210 910 210Z' fill='url(#g)'/>
<rect x='906' y='262' width='300' height='20' rx='10' fill='#fff'/><rect x='906' y='302' width='220' height='20' rx='10' fill='#fff' opacity='.6'/>
<rect x='906' y='364' width='488' height='250' rx='30' fill='#fff'/><rect x='936' y='396' width='150' height='186' rx='20' fill='#000'/><path d='M972 532l36-46 26 28 22-24 24 42z' fill='{L}'/><circle cx='984' cy='440' r='14' fill='{G}'/>
<rect x='1116' y='402' width='110' height='34' rx='17' fill='{G}'/><text x='1171' y='426' font-family='PJ' font-weight='700' font-size='19' fill='#fff' text-anchor='middle'>Annuncio</text>
<rect x='1116' y='456' width='236' height='18' rx='9' fill='#000'/><rect x='1116' y='488' width='180' height='14' rx='7' fill='#cfd8d3'/><rect x='1116' y='532' width='150' height='48' rx='24' fill='#000'/><path d='M1168 556h42m-14-12l14 12-14 12' stroke='#fff' stroke-width='5' fill='none' stroke-linecap='round' stroke-linejoin='round'/>
<path d='M1244 566l22 92 22-34 42-4z' fill='#000' stroke='#fff' stroke-width='8' stroke-linejoin='round'/>"""
def mixer():
    s=''
    for i,(y,on,c) in enumerate(((470,1,G),(600,1,G),(380,0,0),(430,0,0),(540,1,L))):
        x=932+i*108
        s+=f"<rect x='{x-9}' y='330' width='18' height='350' rx='9' fill='#e4e9e6'/>"
        if on:s+=f"<rect x='{x-9}' y='{y}' width='18' height='{680-y}' rx='9' fill='{c}'/><rect x='{x-38}' y='{y-25}' width='76' height='50' rx='18' fill='{c}'/><path d='M{x-16} {y}h32' stroke='#fff' stroke-width='6' stroke-linecap='round'/>"
        else:s+=f"<rect x='{x-38}' y='{y-25}' width='76' height='50' rx='18' fill='#000'/><g transform='translate({x-15} {y-16}) scale(1.25)' stroke='#fff' stroke-width='2.400' fill='none'>{IC['lock']}</g>"
        s+=f"<circle cx='{x}' cy='738' r='24' fill='{c if on else '#cfd8d3'}'/><path d='M{x} 738V722' stroke='#fff' stroke-width='6' stroke-linecap='round'/>"
    return bars()+sh+f"<rect x='840' y='236' width='620' height='620' rx='56' fill='url(#g)'/><rect x='866' y='290' width='568' height='540' rx='34' fill='#fff'/><circle cx='900' cy='263' r='9' fill='#fff'/><circle cx='928' cy='263' r='9' fill='#fff' opacity='.6'/>"+s
def cards():
    def card(x,y,r,f,p,a,c):return f"<g transform='rotate({r} 1150 800)'><rect x='{x}' y='{y}' width='450' height='270' rx='34' fill='{f}'/><circle cx='{x+96}' cy='{y+110}' r='58' fill='{c}'/>{person(x+96,y+114,.95,p)}<rect x='{x+184}' y='{y+74}' width='200' height='20' rx='10' fill='{a}'/><rect x='{x+184}' y='{y+110}' width='140' height='14' rx='7' fill='{a}' opacity='.45'/><rect x='{x+184}' y='{y+140}' width='170' height='14' rx='7' fill='{a}' opacity='.45'/></g>"
    return bars()+sh+card(925,250,-13,L,'#fff','#fff','rgba(0,0,0,.18)')+card(925,320,-5,'#000','#000','#fff',L)+card(925,400,4,'url(#g)',G,'#fff','#fff')+\
    f"<path d='M850 590H1060L1100 640H1450Q1480 640 1476 670L1456 830Q1452 864 1418 864H884Q850 864 846 830L822 624Q818 590 850 590Z' fill='#fff' stroke='#000' stroke-width='14' stroke-linejoin='round'/><rect x='1040' y='716' width='220' height='64' rx='32' fill='{G}'/><path d='M1096 748h108' stroke='#fff' stroke-width='10' stroke-linecap='round'/>"
C={
'vendita-telefonica':('Vendite','Vendita|telefonica','Come rendere osservabile la chiamata e migliorarne la resa.',phone,[(800,330,'phone','Chiamata ascoltata'),(1200,130,'chart','Esito misurato',L)]),
'marketing-sanitario':('Settori','Marketing|sanitario','Che cosa è permesso, che cosa funziona e come si misura.',health,[(770,122,'shield','Che cosa è permesso'),(1172,122,'check','Che cosa funziona',L),(790,752,'chart','Come si misura')]),
'demand-generation':('Strategia','Demand|generation','Quando conviene più della lead generation e come si misura.',plant,[(806,250,'drop','Prima la domanda'),(1250,172,'user','Poi il lead',L)]),
'chatgpt-ads-target-cpa':('Novità','ChatGPT|Ads','Da gennaio addio a Max Bid e Max CPC. Che cosa cambia per chi genera lead.',chat,[(812,130,'x','Max Bid','#000'),(1040,130,'x','Max CPC','#000'),(1180,730,'target','Target CPA')]),
'meta-ads':('Advertising','Meta|Ads','Come funziona la piattaforma e che cosa controlli davvero.',mixer,[(812,156,'check','Lo controlli tu'),(1142,156,'lock','Decide la piattaforma','#000')]),
'clienti-prospect':('Lead generation','Clienti|prospect','Come si costruisce e si mantiene la lista.',cards,[(806,164,'pen','Lista aggiornata'),(1226,164,'user','Contatto giusto',L)]),
}
def html(s):
    k,t,d,ill,ch=C[s];a,z=t.split('|')
    return f"""<meta charset=utf8><style>{fonts}*{{box-sizing:border-box;margin:0}}body{{width:1536px;height:1024px;position:relative;overflow:hidden;font-family:PJ;color:#000;background:linear-gradient(180deg,#eef2ef,#fafcfb)}}
svg.a{{position:absolute;inset:0}}.logo{{position:absolute;left:66px;top:104px;width:270px}}
.t{{position:absolute;left:84px;top:270px;width:700px;height:600px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start}}
.k{{background:{G};color:#fff;font-weight:700;font-size:25px;letter-spacing:-.01em;padding:11px 26px 13px;border-radius:99px;margin-bottom:30px}}
h1{{font-weight:800;font-size:122px;line-height:1;letter-spacing:-.055em;margin-left:-5px}}h1 b{{font-weight:800;color:{G}}}
p{{font-weight:500;font-size:34px;line-height:1.34;letter-spacing:-.02em;max-width:590px;text-wrap:balance;margin-top:32px;color:#1d211f}}
.chip{{position:absolute;display:flex;align-items:center;gap:14px;height:76px;padding:0 30px 0 11px;border-radius:99px;background:#fff;font-weight:700;font-size:25px;letter-spacing:-.025em;white-space:nowrap;box-shadow:0 16px 38px rgba(0,40,20,.16)}}
.chip i{{width:54px;height:54px;border-radius:50%;display:flex;align-items:center;justify-content:center}}.chip svg{{width:28px;fill:none;stroke:#fff;stroke-width:2.3;stroke-linecap:round;stroke-linejoin:round}}</style>
<svg class=a viewBox='0 0 1536 1024'><defs><linearGradient id=g x1=0 y1=1 x2=1 y2=0><stop offset='.1' stop-color='{G}'/><stop offset=1 stop-color='{L}'/></linearGradient><linearGradient id=w><stop offset=0 stop-color='{G}'/><stop offset=1 stop-color='{L}'/></linearGradient></defs>
{ill()}
<path d='M0 930C260 850 520 860 780 925S1290 985 1536 905V1024H0Z' fill='{G}' opacity='.16'/><path d='M0 975C300 915 560 925 800 968S1300 1005 1536 950V1024H0Z' fill='url(#w)'/></svg>
<div class=logo><img src='data:image/png;base64,{b('logo.png')}' width=270></div>
<div class=t><div class=k>{k}</div><h1>{a}<br><b>{z}</b></h1><p>{d}</p></div>{''.join(chip(*c) for c in ch)}"""
if __name__=='__main__':
    S=sys.argv[1:] or list(C)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');g=br.new_page(viewport={'width':1536,'height':1024})
        for s in S:
            g.set_content(html(s));g.evaluate('document.fonts.ready');g.wait_for_timeout(150)
            Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(s+'.jpg',quality=90)
            print(s,g.evaluate("[...document.querySelectorAll('.chip,.t>*')].map(e=>{let r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.right)]}).join(' ')"))
    W=Image.new('RGB',(1560,1060*1),'white')
    for i,s in enumerate(list(C)):
        W.paste(Image.open(s+'.jpg').resize((760,507)),((i%2)*780+10,(i//2)*520+10)) if i<4 else None
    W.save('sheet1.png')
    W=Image.new('RGB',(1560,530),'white')
    for i,s in enumerate(list(C)[4:]): W.paste(Image.open(s+'.jpg').resize((760,507)),(i*780+10,10))
    W.save('sheet2.png')
