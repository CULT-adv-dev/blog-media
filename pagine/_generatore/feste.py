import base64,urllib.parse
HAT=base64.b64encode(open('/home/claude/w/team/cultino-natale-s.png','rb').read()).decode()
FL="<svg xmlns='http://www.w3.org/2000/svg' viewBox='-12 -12 24 24' fill='none' stroke='#2cb466' stroke-width='1.600' stroke-linecap='round'><g id='a'><path d='M0-10V10M0-6.500l-2.600-2.600M0-6.500l2.600-2.600M0 6.500l-2.600 2.600M0 6.500l2.600 2.600'/></g><use href='#a' transform='rotate(60)'/><use href='#a' transform='rotate(120)'/></svg>"
FLU='data:image/svg+xml,'+urllib.parse.quote(FL)
# fino al 6 gennaio 2027 compreso (ora di Roma), poi sparisce da solo
FESTE=("<style>"
"html.cult-feste .cf-pill{display:inline-flex;align-items:center;gap:10px;margin:0 0 18px;padding:6px 16px 6px 8px;border-radius:99px;background:#fff;box-shadow:0 6px 20px rgba(44,180,102,.16);font-size:15px;font-weight:600;letter-spacing:-.01em;color:#2cb466;line-height:1}"
"html.cult-feste .cf-pill img{display:block;width:auto!important;height:34px!important;margin:-6px 0 -4px!important}"
".cf-snow{position:absolute;inset:0;z-index:1;overflow:hidden;pointer-events:none}"
".cf-snow i{position:absolute;top:-30px;display:block;background:url("+FLU+") center/contain no-repeat;animation:cf-fall linear infinite;opacity:0}"
"@keyframes cf-fall{0%{transform:translate3d(0,0,0) rotate(0);opacity:0}10%{opacity:var(--o)}90%{opacity:var(--o)}100%{transform:translate3d(var(--x),var(--h),0) rotate(180deg);opacity:0}}"
"html.cult-feste .tmcu,html.cult-feste .hm-tmcu{background-image:url(data:image/png;base64,"+HAT+")!important;background-size:auto 24px!important;background-position:52% 40%!important}"
"html.cult-feste .tmqq .tmph i,html.cult-feste .hm-tmqq .hm-tmph i{background-image:url(data:image/png;base64,"+HAT+")!important}"
"@media(max-width:900px){html.cult-feste .tmcu,html.cult-feste .hm-tmcu{background-size:auto 17px!important}html.cult-feste .cf-pill{font-size:13px;margin-bottom:14px}html.cult-feste .cf-pill img{height:28px!important}}"
"@media(prefers-reduced-motion:reduce){.cf-snow{display:none}}"
"</style><script>(function(){if(Date.now()>=Date.parse('2027-01-07T00:00:00+01:00'))return;var d=document,r=d.documentElement;r.classList.add('cult-feste');"
"function go(){var H='data:image/png;base64,"+HAT+"';"
"var t=d.querySelector('#hm h1.hm-pn')||d.querySelector('.hm-thr h1')||d.querySelector('.thr h1');if(t&&!d.querySelector('.cf-pill')){var p=d.createElement('span');p.className='cf-pill';var g=d.createElement('img');g.src=H;g.alt='';g.width=38;g.height=68;p.appendChild(g);p.appendChild(d.createTextNode('Buone feste da CULT adv'));t.parentNode.insertBefore(p,t)}"
"var s=d.querySelector('#hm .hm-hero')||d.querySelector('.hm-thr')||d.querySelector('.thr');if(s&&!s.querySelector('.cf-snow')){if(getComputedStyle(s).position=='static')s.style.position='relative';var c=d.createElement('div');c.className='cf-snow';c.setAttribute('aria-hidden','true');var n=innerWidth<720?10:20,h=s.offsetHeight+60;"
"for(var k=0;k<n;k++){var e=d.createElement('i'),z=8+Math.random()*12;e.style.cssText='left:'+(Math.random()*100)+'%;width:'+z+'px;height:'+z+'px;--o:'+(.18+Math.random()*.22).toFixed(2)+';--h:'+h+'px;--x:'+(Math.random()*80-40).toFixed(0)+'px;animation-duration:'+(14+Math.random()*12).toFixed(1)+'s;animation-delay:-'+(Math.random()*20).toFixed(1)+'s';c.appendChild(e)}s.insertBefore(c,s.firstChild)}}"
"if(d.readyState=='loading')d.addEventListener('DOMContentLoaded',go);else go()})();</script>")
