# Protegge le pagine #hm dalle regole del tema Salient (numeri, etichette, sottolineature, margini ai lati)
import re,base64,urllib.parse
CSS="#hm h1,#hm h2,#hm h3{font-weight:700}#hm i{font-family:inherit}#hm dt,#hm dd{font-family:inherit;padding:0;text-transform:none}#hm em{font-family:inherit;font-size:inherit;line-height:inherit;letter-spacing:inherit}#hm label,#hm label span{color:#000!important;font-family:inherit}"
JS="(function(){var h=document.getElementById('hm');function f(){h.style.margin='0';var r=h.getBoundingClientRect(),w=document.documentElement.clientWidth,m=function(v){return Math.min(30,Math.max(0,v))};h.style.margin='0 -'+m(w-r.right)+'px 0 -'+m(r.left)+'px'}f();addEventListener('resize',f);addEventListener('load',f)})();"
def decode(c): return urllib.parse.unquote(base64.b64decode(re.search(r'\[vc_raw_html\](.*?)\[/vc_raw_html\]',c,re.S)[1]).decode())
def patch(h):
    if '#hm dt,#hm dd{font-family' in h: return h
    assert h.count("<style>#hm{")==1
    i=h.index('#hm dl{margin:0}')+16
    h=h[:i]+CSS+h[i:]
    h=h.replace('text-underline-offset:','text-decoration-line:underline!important;text-underline-offset:')
    i=h.rindex('<script>')+8
    return h[:i]+JS+h[i:]
def encode(c,h):
    b=base64.b64encode(urllib.parse.quote(h,safe="-_.~!*'()").encode()).decode()
    assert not re.search(r'\b\d[\d.,]*x\d[\d.,]*\b',b),'texturize'
    return re.sub(r'(\[vc_raw_html\]).*?(\[/vc_raw_html\])',lambda m:m[1]+b+m[2],c,flags=re.S)
