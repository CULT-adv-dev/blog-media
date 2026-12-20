from cover import G,L,IC,bars,sh
K,W,S='#000','#fff','#cfd8d3'
IC.update({'play':"<path d='M8 5l11 7-11 7z' fill='currentColor'/>",'search':"<circle cx='11' cy='11' r='6.500'/><path d='M16 16l5 5'/>",'mail':"<rect x='3' y='5' width='18' height='14' rx='2'/><path d='M3 7l9 7 9-7'/>",
'star':"<path d='M12 3l2.700 5.800 6.300.8-4.600 4.300 1.200 6.200L12 17l-5.600 3.100 1.200-6.200L3 9.600l6.300-.8z'/>",'link':"<path d='M10 14a4 4 0 0 0 6 0l3-3a4 4 0 0 0-6-6l-1 1M14 10a4 4 0 0 0-6 0l-3 3a4 4 0 0 0 6 6l1-1'/>",
'globe':"<circle cx='12' cy='12' r='9'/><path d='M3 12h18M12 3c5 5 5 13 0 18M12 3c-5 5-5 13 0 18'/>",'clock':"<circle cx='12' cy='12' r='9'/><path d='M12 7v5l4 2'/>",'euro':"<path d='M18 6.500A7 7 0 1 0 18 17.500M4 10.500h9M4 13.500h9'/>",
'bolt':"<path d='M13 3L5 14h6l-1 7 8-11h-6z'/>",'cart':"<path d='M3 4h3l2 11h10l2-8H7'/><circle cx='9' cy='19' r='1.500'/><circle cx='17' cy='19' r='1.500'/>",'pin':"<path d='M12 21s7-6.500 7-12a7 7 0 0 0-14 0c0 5.500 7 12 7 12z'/><circle cx='12' cy='9' r='2.500'/>",
'cal':"<rect x='4' y='5' width='16' height='15' rx='2'/><path d='M4 10h16M8 3v4M16 3v4'/>",'eye':"<path d='M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z'/><circle cx='12' cy='12' r='3'/>",'chat':"<path d='M4 5h16v11H11l-5 4v-4H4z'/>",
'gear':"<circle cx='12' cy='12' r='4'/><path d='M12 3v4M12 17v4M3 12h4M17 12h4M5.600 5.600l2.800 2.800M15.600 15.600l2.800 2.800M18.400 5.600l-2.800 2.800M8.400 15.600l-2.800 2.800'/>",'home':"<path d='M4 11l8-7 8 7v9H4zM10 20v-6h4v6'/>",
'mic':"<rect x='9' y='3' width='6' height='11' rx='3'/><path d='M5 11a7 7 0 0 0 14 0M12 18v3'/>",'tag':"<path d='M4 4h8l8 8-8 8-8-8z'/><circle cx='8.500' cy='8.500' r='1'/>",'pct':"<path d='M6 18L18 6'/><circle cx='7.500' cy='7.500' r='2'/><circle cx='16.500' cy='16.500' r='2'/>",
'img':"<rect x='3' y='5' width='18' height='14' rx='2'/><path d='M4 17l5-5 4 4 3-3 4 4'/>",'users':"<circle cx='9' cy='8' r='3.500'/><path d='M2 20c1-4 3-6 7-6s6 2 7 6M16 5a3.500 3.500 0 0 1 0 6.500M18 14c2 .8 3 2.800 4 6'/>",'spark':"<path d='M12 3l2 7 7 2-7 2-2 7-2-7-7-2 7-2z'/>",'up':"<path d='M4 17l6-6 4 4 6-8M15 7h5v5'/>",'flag':"<path d='M5 21V4h13l-3 4 3 4H5'/>"})
IC.update({'mega':"<path d='M4 10v4h4l9 5V5L8 10zM9 14l1 6'/><path d='M20 10v4'/>",'book':"<path d='M12 6C9 4 6 4 3 5v14c3-1 6-1 9 1 3-2 6-2 9-1V5c-3-1-6-1-9 1zM12 6v14'/>",'bulb':"<path d='M9 17c0-3-3-4-3-8a6 6 0 0 1 12 0c0 4-3 5-3 8zM10 21h4'/>"})
def R(x,y,w,h,r,f,e=''):return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{f}' {e}/>"
def Ci(x,y,r,f,e=''):return f"<circle cx='{x}' cy='{y}' r='{r}' fill='{f}' {e}/>"
def P(d,f='none',s=None,w=0,e=''):return f"<path d='{d}' fill='{f}' "+(f"stroke='{s}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round' " if s else '')+f"{e}/>"
def I(n,x,y,z,c=W,w=2.2):
    if n not in IC: return f"<text x='{x}' y='{y+z*.26}' font-family='PJ' font-weight='800' font-size='{z*.75 if len(n)<3 else z*.5}' letter-spacing='-2' fill='{c}' text-anchor='middle'>{n}</text>"
    return f"<g transform='translate({x-z/2} {y-z/2}) scale({z/24})' fill='none' color='{c}' stroke='{c}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'>{IC[n]}</g>"
g='url(#g)'
def ln(x,y,w,c=K,h=16):return R(x,y,w,h,h/2,c)
M={}
def m(f):M[f.__name__]=f;return f
@m
def browser(p):return R(-310,-280,620,560,46,g)+R(-286,-216,572,472,28,W)+Ci(-270,-248,9,W)+Ci(-242,-248,9,W)+R(-254,-184,250,180,20,K)+I(p,-129,-94,104,L)+ln(30,-170,210)+ln(30,-134,160,S)+ln(30,-100,190,S)+R(30,-58,170,56,28,G)+''.join(R(-254+i*174,30,160,190,20,'#eef2ef')+Ci(-174+i*174,90,30,(G,L,K)[i])+ln(-224+i*174,146,100,S,14) for i in range(3))
@m
def mobile(p):return f"<g transform='rotate(7)'>"+R(-165,-340,330,640,56,K)+R(-145,-318,290,596,40,g)+R(-50,-300,100,22,11,K)+Ci(0,-90,86,W)+I(p,0,-90,100,G)+ln(-110,50,220,W)+ln(-110,86,150,W,12)+R(-110,140,220,74,37,W)+I('up',0,177,44,K)+"</g>"
@m
def gauge(p):return P('M-260 120A260 260 0 0 1 260 120','none',S,70)+P('M-260 120A260 260 0 0 1 130 -105','none',g,70)+P('M0 120L118 -60','none',K,24)+Ci(0,120,44,K)+Ci(0,120,16,W)+R(-120,190,240,90,45,G)+I(p,0,235,58)
@m
def calc(p):return R(-210,-330,420,620,56,g)+R(-166,-286,332,140,28,K)+I(p,80,-216,96,L)+''.join(R(-166+(i%3)*118,-110+(i//3)*94,96,74,22,K if i==11 else W)+(P(f'M{-132+(i%3)*118} {-73+(i//3)*94}h28','none',W if i==11 else (G if i%4 else L),9)) for i in range(12))
@m
def coins(p):return ''.join(R(x,y-i*54,190,46,23,(G,L)[(i+j)%2]) for j,(x,y,n) in enumerate(((-300,234,3),(-95,234,6),(110,234,9))) for i in range(n))+Ci(-205,-30,84,K)+Ci(-205,-30,64,g)+I(p,-205,-30,76)
@m
def funnel(p):return P('M-300 -260H300L70 60V250L-70 180V60Z',g)+P('M-300 -260H300L262 -206H-262Z',K)+''.join(Ci(x,y,r,c) for x,y,r,c in((-190,-316,24,K),(-90,-330,18,L),(20,-310,26,G),(130,-330,20,K),(220,-312,24,L)))+I(p,0,-80,130)+Ci(0,274,22,K)
@m
def magnet(p):return "<g transform='rotate(-24)'>"+P('M-170 -190V30A170 170 0 0 0 170 30V-190','none',g,110)+R(-225,-250,110,90,14,K)+R(115,-250,110,90,14,K)+"</g>"+''.join(Ci(x,y,36,c)+I('user',x,y,40) for x,y,c in((-230,-300,G),(-110,-320,K),(0,-250,L)))+Ci(60,90,64,W)+I(p,60,90,74,G)
@m
def mail(p):return R(-250,-290,500,400,34,W)+ln(-190,-230,260)+ln(-190,-190,340,S)+ln(-190,-156,300,S)+Ci(160,-222,34,L)+I(p,160,-222,40)+P('M-310 -70L0 120L310 -70V250Q310 290 270 290H-270Q-310 290 -310 250Z',g)+P('M-300 280L-60 84M300 280L60 84','none',W,10,"opacity='.6'")
@m
def calen(p):return R(-280,-270,560,550,50,W)+P('M-280 -120V-220Q-280 -270 -230 -270H230Q280 -270 280 -220V-120Z',g)+R(-180,-320,36,100,18,K)+R(144,-320,36,100,18,K)+''.join(R(-232+(i%4)*122,-80+(i//4)*112,96,86,20,G if i in(1,) else K if i==6 else L if i==9 else '#eef2ef') for i in range(12))+I('check',-62,-37,50)+I(p,182,-37,56,G)
@m
def lens(p):return R(-250,-320,400,560,36,W)+''.join(ln(-200,-260+i*62,w,K if i%2==0 else S) for i,w in enumerate((240,290,180,300,220,260,150)))+P('M170 170L280 290','none',K,56)+Ci(60,50,170,g)+Ci(60,50,130,W)+I(p,60,50,150,G)
@m
def bulb(p):return P('M-100 150C-100 70 -210 20 -210 -110A210 210 0 0 1 210 -110C210 20 100 70 100 150Z',g)+R(-96,168,192,40,20,K)+R(-76,220,152,38,19,K)+I(p,0,-90,170)+''.join(P(d,'none',K,16) for d in('M-280 -110h-40','M280 -110h40','M-200 -310l-26 -26','M200 -310l26 -26'))
@m
def puzzle(p):
    def t(x,y,c):return P(f'M{x} {y}h80a40 40 0 1 1 80 0h80v80a40 40 0 1 1 0 80v80h-240z',c)
    return t(-270,-40,G)+t(-20,-290,L)+"<g transform='translate(40 10) rotate(10)'>"+t(0,0,K)+"</g>"+I(p,170,170,110,L)+t(-270,-290,g)
@m
def medal(p):return P('M-130 -330L-20 -60H-120L-230 -300Z',K)+P('M130 -330L20 -60H120L230 -300Z',G)+Ci(0,90,200,g)+Ci(0,90,150,W)+I(p,0,90,190,G)
@m
def book(p):return P('M0 -190C-90 -260 -220 -260 -310 -220V230C-220 190 -90 190 0 260Z',g)+P('M0 -190C90 -260 220 -260 310 -220V230C220 190 90 190 0 260Z',W)+P('M0 -190V260','none',K,14)+I(p,-155,0,150)+''.join(P(f'M60 {y}C120 {y-30} 190 {y-34} 250 {y-20}','none',c,14) for y,c in((-110,K),(-50,S),(10,S),(70,S),(130,G)))
@m
def mapp(p):return P('M-310 -60L-110 -130V250L-310 290Z',G)+P('M-110 -130L110 -60V290L-110 250Z',L)+P('M110 -60L310 -130V250L110 290Z',G)+P('M-260 220C-160 100 -20 240 60 150S220 100 260 40','none',W,14,"stroke-dasharray='2 34'")+P('M10 130C-130 -30 -150 -110 -150 -170A160 160 0 0 1 170 -170C170 -110 150 -30 10 130Z',K)+Ci(10,-170,92,W)+I(p,10,-170,110,G)
@m
def compass(p):return Ci(0,0,290,g)+Ci(0,0,236,W)+''.join(P(f'M{x} {y}l{a} {b}','none',K,14) for x,y,a,b in((0,-210,0,36),(0,210,0,-36),(-210,0,36,0),(210,0,-36,0)))+P('M110 -130L34 34L-34 -34Z',G)+P('M-110 130L34 34L-34 -34Z',K)+Ci(0,0,18,W)+R(-34,-346,68,60,20,K)
@m
def mega(p):return P('M-150 -120L230 -290V210L-150 40Z',g)+R(-290,-120,160,160,50,K)+P('M-210 40L-160 250H-70L-110 50Z',K)+R(214,-310,44,540,22,K)+I(p,60,-40,150)+''.join(P(d,'none',L,20) for d in('M290 -190l46 -30','M300 -40h52','M290 110l46 30'))
@m
def robot(p):return P('M0 -230V-310','none',K,16)+Ci(0,-320,24,L)+R(-230,-230,460,330,90,g)+R(-180,-170,360,200,64,K)+Ci(-80,-70,32,L)+Ci(80,-70,32,L)+P('M-40 70h80','none',W,14)+R(-280,-130,44,130,22,K)+R(236,-130,44,130,22,K)+R(-170,120,340,170,50,K)+I(p,0,205,100,L)
@m
def shield(p):return P('M0 -330L270 -230V0C270 160 150 250 0 300C-150 250 -270 160 -270 0V-230Z',g)+P('M0 -270L216 -190V0C216 130 120 200 0 242Z',W,e="opacity='.22'")+Ci(0,-10,124,W)+I(p,0,-10,150,G)
@m
def stopw(p):return R(-50,-340,100,64,22,K)+P('M180 -220l50 -46','none',K,34)+Ci(0,20,270,g)+Ci(0,20,214,W)+P('M0 20V-194A214 214 0 0 1 203 88Z',L,e="opacity='.4'")+P('M0 20V-120M0 20L90 70','none',K,20)+Ci(0,20,24,G)+I(p,-90,90,70,G)
@m
def scale(p):return P('M0 -290V250M-150 270H150','none',K,26)+P('M-240 -190L240 -250','none',K,24)+Ci(0,-290,26,L)+P('M-240 -190L-320 40M-240 -190L-160 40M240 -250L160 -20M240 -250L320 -20','none',K,9)+P('M-340 40H-140A100 100 0 0 1 -340 40Z',G)+P('M140 -20H340A100 100 0 0 1 140 -20Z',L)+Ci(-240,-14,50,K)+I(p,-240,-14,56)+R(200,-100,80,76,16,G)
@m
def shop(p):return R(-260,-120,520,400,24,W)+R(-200,20,170,260,16,K)+R(20,20,190,150,16,'#eef2ef')+I(p,115,95,96,G)+''.join(P(f'M{-300+i*120} -290h120v170a60 60 0 0 1 -120 0z',(G,W,L,W,G)[i]) for i in range(5))+P('M-300 -290H300','none',K,22)+Ci(-60,150,10,L)
@m
def cart(p):return P('M-320 -240H-230L-150 110H210','none',K,28)+P('M-214 -170H280L222 50H-164Z',g)+Ci(-110,200,50,K)+Ci(170,200,50,K)+Ci(-110,200,18,W)+Ci(170,200,18,W)+I(p,40,-60,130)+R(-60,-300,110,110,18,L)+R(70,-280,90,90,18,K)
@m
def donut(p):return P('M0 -210A210 210 0 1 1 -200 64','none',g,110)+P('M-216 -10A210 210 0 0 1 -70 -206','none',K,110)+I(p,0,0,170,G)
@m
def board(p):return R(-310,-290,620,440,40,K)+R(-280,-260,560,380,24,W)+P('M-230 60L-120 -40L-30 10L90 -120L220 -200','none',g,26)+''.join(Ci(x,y,20,W,f"stroke='{G}' stroke-width='12'") for x,y in((-120,-40),(-30,10),(90,-120)))+P('M-60 150L-130 290M60 150L130 290','none',K,24)+Ci(200,50,54,L)+I(p,200,50,62)
@m
def nodes(p):
    a=((-230,-220,56,G),(220,-260,64,K),(270,60,52,L),(120,240,60,G),(-190,200,66,K),(-300,0,40,L));return ''.join(P(f'M0 -10L{x} {y}','none',K,10) for x,y,r,c in a)+''.join(Ci(x,y,r,c)+I('user',x,y,r) for x,y,r,c in a)+Ci(0,-10,124,g)+I(p,0,-10,140)
@m
def road(p):return P('M-260 290C-260 110 240 200 200 20S-200 -40 -150 -200','none',K,96)+P('M-260 290C-260 110 240 200 200 20S-200 -40 -150 -200','none',W,10,"stroke-dasharray='34 34'")+P('M-150 -160V-340','none',K,16)+P('M-150 -340H70L20 -280L70 -220H-150Z',g)+Ci(230,-60,60,G)+I(p,230,-60,68)+Ci(-200,90,48,L)+I('check',-200,90,52)
@m
def badge(p):return P('M-170 -350L-40 -150M170 -350L40 -150','none',G,40)+R(-50,-190,100,60,20,K)+R(-220,-150,440,440,44,W)+P('M-220 -10V-106Q-220 -150 -176 -150H176Q220 -150 220 -106V-10Z',g)+Ci(0,20,84,K)+I(p,0,20,90,L)+ln(-120,140,240)+ln(-80,184,160,S)+R(-80,222,160,36,18,G)
@m
def micro(p):return R(-120,-330,240,400,120,g)+''.join(P(f'M-60 {y}h120','none',W,14,"opacity='.7'") for y in(-230,-170,-110))+P('M-200 -70A200 200 0 0 0 200 -70M0 130V260M-120 270H120','none',K,28)+Ci(0,-10,44,K)+I(p,0,-10,48,L)
@m
def clap(p):return R(-300,-130,600,410,36,K)+"<g transform='rotate(-10 -300 -150)'>"+R(-300,-240,600,90,20,G)+''.join(P(f'M{-240+i*150} -240h70l-50 90h-70z',W) for i in range(4))+"</g>"+Ci(0,80,120,g)+I(p,0,80,120)
@m
def brain(p):return P('M-20 -250C-120 -330 -230 -250 -220 -160C-320 -120 -320 10 -250 50C-270 170 -150 250 -20 190Z',G)+P('M20 -250C120 -330 230 -250 220 -160C320 -120 320 10 250 50C270 170 150 250 20 190Z',L)+P('M-90 -170C-150 -150 -130 -80 -80 -90M-190 0C-130 -20 -110 50 -150 80M90 -170C150 -150 130 -80 80 -90M190 0C130 -20 110 50 150 80','none',W,14)+Ci(0,-20,76,K)+I(p,0,-20,88)
@m
def quiz(p):return R(-240,-320,480,600,46,W)+R(-240,-320,480,170,46,g)+I(p,0,-235,110)+''.join(R(-190,y,380,88,30,c)+Ci(-146,y+44,22,W)+ln(-104,y+36,w,t) for y,c,w,t in((-110,'#eef2ef',200,K),(4,G,240,W),(118,'#eef2ef',170,K)))+I('check',-146,48,28,G,3)
@m
def steps(p):return ''.join(R(-310+i*155,200-i*110,140,90+i*110,18,(G,G,L,K)[i]) for i in range(4))+P('M225 -130V-330','none',K,14)+P('M225 -330H60L100 -280L60 -230H225Z',g)+Ci(-85,10,56,K)+I(p,-85,10,62)
@m
def key(p):return "<g transform='rotate(-38)'>"+Ci(-170,0,150,g)+Ci(-200,0,46,W)+R(-40,-34,370,68,20,K)+R(220,20,44,90,10,K)+R(286,20,44,70,10,K)+"</g>"+Ci(170,190,70,G)+I(p,170,190,80)
@m
def drop(p):return P('M0 -330C120 -180 220 -50 220 80A220 220 0 0 1 -220 80C-220 -50 -120 -180 0 -330Z',g)+P('M-130 90A130 130 0 0 0 -20 210','none',W,24,"opacity='.8'")+I(p,20,60,180)
@m
def flagr(p):return P('M-240 -330V300','none',K,28)+''.join(R(-220+i*110,-300+j*100,110,100,0,K if (i+j)%2 else W) for i in range(5) for j in range(4))+R(-220,-300,550,400,0,'none',f"stroke='{K}' stroke-width='14'")+Ci(60,-100,96,g)+I(p,60,-100,110)
@m
def desk(p):return R(-310,-300,620,420,44,K)+R(-280,-270,560,330,22,g)+I(p,0,-105,190)+P('M-70 120H70L96 250H-96Z',S)+R(-180,244,360,36,18,K)+Ci(0,90,12,W)
@m
def wheel(p):return Ci(0,-10,290,K)+Ci(0,-10,220,W)+''.join(f"<g transform='rotate({i*30} 0 -10)'>{P('M0 -10V-220','none',S,9)}</g>" for i in range(12))+Ci(0,-10,210,'none',f"stroke='{G}' stroke-width='22'")+Ci(0,-10,90,g)+I(p,0,-10,100)
@m
def box(p):return P('M-280 -120L0 -10V300L-280 170Z',G)+P('M280 -120L0 -10V300L280 170Z',L)+P('M-280 -120L0 -230L280 -120L0 -10Z',K)+P('M-140 -175L140 -65V20L100 4V-50L-180 -160Z',W,e="opacity='.9'")+I(p,-140,110,120)
@m
def people(p):
    def a(x,y,s,c):return f"<g transform='translate({x} {y}) scale({s})'>"+Ci(0,-120,74,c)+P('M-140 160C-140 30 -80 -20 0 -20S140 30 140 160Z',c)+"</g>"
    return a(-210,120,1,L)+a(210,120,1,K)+a(0,70,1.35,g)+R(-130,210,260,90,45,W)+I(p,0,255,80 if len(p)<9 else 60,K)
@m
def blocks(p):return R(-290,60,180,220,28,G)+R(-90,60,180,220,28,K)+R(110,60,180,220,28,L)+R(-190,-150,180,190,28,L)+R(10,-150,180,190,28,g)+R(-90,-340,180,170,28,K)+I(p,0,-255,90,L)+I('check',-200,170,80)+I('up',200,170,80)+I('gear',0,170,80)
@m
def abtest(p):return ''.join(f"<g transform='rotate({r} {x} 0)'>"+R(x-145,-290,290,560,40,c)+R(x-121,-262,242,504,24,W)+R(x-97,-238,194,160,18,b)+I(t,x,-158,110)+ln(x-97,-40,180)+ln(x-97,-6,140,S)+ln(x-97,26,160,S)+R(x-97,120,194,70,35,b)+"</g>" for x,r,c,b,t in((-160,-4,K,K,'A'),(160,4,g,G,'B')))
@m
def chain(p):return "<g transform='rotate(-35)'>"+R(-330,-90,330,180,90,'none',f"stroke='{G}' stroke-width='56'")+R(0,-90,330,180,90,'none',f"stroke='{K}' stroke-width='56'")+P('M-90 0H90','none',L,56)+"</g>"+Ci(190,190,72,g)+I(p,190,190,80)
@m
def ball(p):return Ci(0,-60,250,g)+P('M-150 -170A190 190 0 0 1 -40 -250','none',W,22,"opacity='.8'")+I(p,0,-60,190)+P('M-170 160H170L220 280H-220Z',K)+Ci(-250,-250,14,L)+Ci(270,-230,20,G)
@m
def talk(p):return P('M-310 -290H90Q140 -290 140 -240V-60Q140 -10 90 -10H-160L-250 70V-10H-270Q-310 -10 -310 -60Z',g)+I(p,-85,-150,150)+P('M-60 50H260Q310 50 310 100V210Q310 250 260 250H250V310L170 250H-60Q-110 250 -110 210V100Q-110 50 -60 50Z',K)+''.join(Ci(x,150,20,c) for x,c in((30,L),(100,W),(170,L)))
@m
def pen(p):return R(-290,-280,470,540,40,W)+R(-240,-230,370,230,24,'#eef2ef')+I(p,-55,-115,150,G)+ln(-240,50,300)+ln(-240,92,220,S)+ln(-240,134,260,S)+"<g transform='translate(190 60) rotate(32)'>"+R(-42,-340,84,60,20,K)+R(-42,-270,84,400,0,g)+P('M-42 130H42L0 230Z',K)+"</g>"
@m
def rack(p):return ''.join(R(-260,-310+i*150,520,130,30,(K,g,K,g)[i])+Ci(-200,-245+i*150,16,L if i%2==0 else W)+Ci(-150,-245+i*150,16,G if i%2==0 else W)+P(f'M0 {-245+i*150}h200','none',W,12,"opacity='.6'") for i in range(4))+Ci(230,200,76,W)+I(p,230,200,88,G)
@m
def price(p):return "<g transform='rotate(-18)'>"+P('M-130 -310H130L230 -200V270Q230 310 190 310H-190Q-230 310 -230 270V-200Z',g)+Ci(0,-210,36,W)+I(p,0,20,220)+ln(-110,190,220,W)+"</g>"+P('M10 -205C60 -330 160 -350 250 -300','none',K,14)
@m
def lead(p):return R(-250,-330,500,610,46,W)+R(-250,-330,500,610,46,'none',f"stroke='{G}' stroke-width='16'")+Ci(0,-210,76,g)+I(p,0,-210,84)+''.join(ln(-190,y-30,110,K,12)+R(-190,y,380,62,20,'#eef2ef') for y in(-70,36))+R(-190,150,380,80,40,G)+I('check',0,190,50)
@m
def flask(p):return P('M-80 -320H80M-56 -310V-100L-230 210Q-270 290 -180 290H180Q270 290 230 210L56 -100V-310',W,K,24)+P('M-130 50H130L216 212Q240 266 180 266H-180Q-240 266 -216 212Z',g)+Ci(-60,0,22,L)+Ci(40,-60,16,G)+I(p,0,165,130)
def illo(n,p='check'):
    return bars()+sh+f"<g transform='translate(1150 575) scale(.93)'>{M[n](p)}</g>"
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    import cover
    s=''.join(f"<div style='display:inline-block;width:250px;text-align:center;font:16px sans-serif'><svg viewBox='-380 -380 760 700' width=245>{M[n]({'people':'1965-1980'}.get(n,'star'))}</svg>{n}</div>" for n in M)
    h=f"<style>{cover.fonts}body{{background:#f0f3f1;margin:0}}</style><svg width=0 height=0><defs><linearGradient id=g x1=0 y1=1 x2=1 y2=0><stop offset='.1' stop-color='{G}'/><stop offset=1 stop-color='{L}'/></linearGradient></defs></svg>"+s
    with sync_playwright() as q:
        b=q.chromium.launch(executable_path='/opt/pw-browsers/chromium');a=b.new_page(viewport={'width':2030,'height':900});a.set_content(h);a.wait_for_timeout(300);a.screenshot(path='lib.png',full_page=True)
    print(len(M))
