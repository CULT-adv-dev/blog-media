import re,os,json,tema,sys
W='/home/claude/w/home/'; OUT='/tmp/nuove/'; 
HSF='<script charset="utf-8" type="text/javascript" src="//js.hsforms.net/forms/embed/v2.js"></script><div id="cultform"></div><script>(function(){var d=0;function w(){if(d)return;if(window.hbspt){d=1;hbspt.forms.create({target:"#cultform",formInstanceId:"alto",portalId:"7091990",formId:"ca8a185e-2fa7-4c1d-ba17-4af6124e162c",region:"na1",onFormReady:function(f){var e=f.ownerDocument?f:f.get(0),d=e.ownerDocument,t=d.createElement("style");t.textContent=".hs-form{font-family:Plus Jakarta Sans,Helvetica Neue,Arial,sans-serif!important}.hs-form label,.hs-form span,.hs-form p{font-family:inherit!important;color:#3a403d!important}.hs-form a{color:#000!important}.hs-form .hs-input:not(.hs-form-booleancheckbox){font-family:inherit!important;border:2px solid #cfd8d3!important;border-radius:14px!important;background:#fff!important;color:#000!important;font-size:16px!important}.hs-form .hs-input:focus{border-color:#2cb466!important;box-shadow:none!important}.hs-form .hs-button{font-family:inherit!important;background:#2cb466!important;border-color:#2cb466!important;border-radius:99px!important;color:#fff!important;font-size:17px!important;padding:16px 32px!important}.hs-form .hs-button:hover{background:#2cb466!important;border-color:#2cb466!important}";d.head.appendChild(t)}})}else setTimeout(w,200)}w()})();</script>'
HSC=HSF.replace('ca8a185e-2fa7-4c1d-ba17-4af6124e162c','437ffdcf-1a64-4de3-b202-6e22f5e89977')+"<script>document.addEventListener('DOMContentLoaded',function(){document.querySelectorAll('h2').forEach(function(t){if(t.textContent.indexOf('Scopri le nostre soluzioni')>-1){var r=null,e=t;while(e=e.parentElement){if(e.classList.contains('wpb_row'))r=e}if(r)r.style.display='none'}})})</script>"
CAL='<iframe src="https://calendar.google.com/calendar/appointments/schedules/AcZssZ0dtZjxA-glvVk9FrOfS31P2OZKshKNpyl3VBgc4Vte_6R43F6nRnBt61GGoG4jAmPGl0dVroh2?gv=true" title="Prenota una call con CULT adv" loading="lazy" style="display:block;width:100%;height:720px;border:0;border-radius:24px;background:#fff"></iframe>'
LEX="#hml em{font-family:inherit;font-size:inherit;line-height:inherit}#hml{max-width:900px;margin:0 auto;padding:56px 0 90px;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-size:17px;line-height:1.7;color:#3a403d}#hml h2,#hml h3,#hml h4{font-family:inherit;color:#000;letter-spacing:-.03em;text-transform:none}#hml h2{margin:44px 0 14px;font-size:30px;line-height:1.2;font-weight:700}#hml h3{margin:30px 0 10px;font-size:22px;line-height:1.3;font-weight:700}#hml h4{margin:24px 0 8px;font-size:18px;line-height:1.4;font-weight:700}#hml h3:empty{display:none}#hml p{padding:0;margin:0 0 16px}#hml ul,#hml ol{margin:0 0 18px;padding:0 0 0 24px}#hml li{margin:0 0 8px;line-height:1.65}#hml a{color:#000;font-weight:600;text-decoration:underline;text-decoration-color:#2cb466;text-underline-offset:4px;overflow-wrap:anywhere}#hml hr{margin:24px 0;border:0;border-top:1px solid #dfe6e2}@media(max-width:720px){#hml{padding:34px 0 60px;font-size:16px}#hml h2{font-size:25px;margin-top:34px}#hml h3{font-size:20px}}"
ROW='[vc_row type="in_container" text_color="dark" text_align="left" top_padding="0" bottom_padding="0"][vc_column column_padding="no-extra-padding" width="1/1"][vc_column_text]'
def fai(k):
    c=open(W+f'page_{k}.html').read(); h=tema.patch(tema.decode(c)); slug=json.load(open(W+f'meta_{k}.json'))['slug']; coda=''
    h=h.replace('@@HSF@@',HSF).replace('@@HSC@@',HSC).replace('@@CAL@@',CAL)
    h=re.sub(r'@@SX:([\w.+]+)@@',lambda m:'<script>'+'\n'.join(open(W+'sx/'+x+'.js').read() for x in m[1].split('+'))+'</script>',h); assert '@@' not in h
    if k=='gu':
        n=h; h=re.sub(r'<a([^>]*)#modulo([^>]*)>Compila il modulo</a>',r'<a\1https://cultadv.com/contatti/\2>Scrivici dal form</a>',h); assert n!=h
        n=h; h=re.sub(r'<a[^>]*contatti/[^>]*>Richiedi un preventivo</a>','',h); assert n!=h
    if k in('pp','cp','pd','cg'):
        o=open(f'/tmp/old/{slug}.txt').read()
        if k=='cg': o=re.search(r'\[vc_column_text[^\]]*\](.*)\[/vc_column_text\]',o,re.S)[1]
        o=re.sub(r'(\[/vc_\w+\])+\s*$','',o.strip()); o=re.sub(r'(\s|&nbsp;)+$','',o)
        o=re.sub(r'<(/?)h1\b',r'<\1h2',o); assert '[vc_' not in o and '[/vc_' not in o
        h=h.replace('</style>',LEX+'</style>',1); coda=ROW+'<div id="hml">\n'+o+'\n</div>[/vc_column_text][/vc_column][/vc_row]'
    if k=='bl':
        o=open('/tmp/old/blog-cult-adv.txt').read(); n=o[o.index('[vc_row type="in_container"'):].replace('top_margin="-5%" ',''); assert 'recent_posts' not in n
        m=n.replace('post_offset="3"','post_offset="0"'); assert m!=n
        n=m; m=m.replace('load_in_animation="perspective"','load_in_animation="none"'); assert m!=n
        coda=m
    p=tema.encode(c,h)+coda
    os.makedirs(OUT+slug,exist_ok=True); open(OUT+slug+'/page.txt','w').write(p); open(OUT+slug+'/s.html','w').write(h+(re.sub(r'\[[^\]]*\]','',coda) if k!='bl' else ''))
    return slug
if __name__=='__main__':
    for k in sys.argv[1:]: print(k,fai(k))
