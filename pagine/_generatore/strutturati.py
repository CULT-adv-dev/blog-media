# aggiunge Service + FAQPage (JSON-LD) al contenuto di una pagina
import re,json,html,tema
pul=lambda t:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<svg.*?</svg>','',t,flags=re.S)))).replace(' ,',',').replace(' .','.').replace(' :',':').strip()
def ld(h,slug,servizio=True):
    u='https://cultadv.com/'+(slug+'/' if slug else '')
    h1=re.search(r'<h1[^>]*>(.*?)</h1>\s*(?:<[^p][^>]*>\s*)*<p[^>]*>(.*?)</p>',h,re.S); g=[]
    if servizio: g.append({'@type':'Service','@id':u+'#service','name':pul(h1[1]),'serviceType':pul(h1[1]),'description':pul(h1[2]),'url':u,'areaServed':{'@type':'Country','name':'Italia'},'provider':{'@id':'https://cultadv.com/#organization'}})
    f=re.findall(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>',h,re.S)
    if f: g.append({'@type':'FAQPage','@id':u+'#faq','url':u,'inLanguage':'it-IT','mainEntity':[{'@type':'Question','name':pul(a),'acceptedAnswer':{'@type':'Answer','text':pul(b)}} for a,b in f]})
    h=re.sub(r'<script type="application/ld\+json" id="cult-ld">.*?</script>','',h)
    return h+'<script type="application/ld+json" id="cult-ld">'+json.dumps({'@context':'https://schema.org','@graph':g}).replace('/','\\/')+'</script>',g
