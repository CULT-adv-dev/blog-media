from playwright.sync_api import sync_playwright
import glob
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    def t(slug,vals):
        g=b.new_page(viewport={'width':1440,'height':900}); g.goto(f'file:///tmp/nuove/{slug}/v.html',wait_until='domcontentloaded'); g.wait_for_timeout(300)
        for v in vals:
            for k,x in v.items(): g.fill('#sti-'+k,str(x))
            print(slug,v,g.evaluate("[...document.querySelectorAll('#stCalc .hm-sto [id]')].map(e=>e.textContent)"), g.evaluate("[...document.querySelectorAll('.hm-str')].map(e=>e.value)"))
        return g
    t('calcolatore-roi',[{},{'m':60,'c':500,'s':5,'t':24,'d':3},{'i':0},{'i':5000,'v':1000000},{'v':0}])
    t('calcolatore-cpl-cpa',[{},{'v':100},{'c':0}])
    g=t('calcolatore-cpa-cpl',[{},{'c':35},{'a':50}]); print(g.evaluate("[...document.querySelectorAll('#stScen tr')].map(e=>e.innerText)"))
    g=t('calcolatore-ctr',[{},{'i':''},{'i':100,'c':300}]); g.fill('#sti-i','10000'); g.fill('#sti-c','120'); g.click('text=Instagram'); print(g.evaluate("[...document.querySelectorAll('#stCalc [id]')].map(e=>e.id+e.textContent).join(' | ')"))
    for s in ['consulenza-web-analytics','realizzazione-siti-web','vendere-su-amazon','ufficio-stampa','lead-centri-acustici']:
        g=b.new_page(viewport={'width':390,'height':844}); g.goto(f'file:///tmp/nuove/{s}/v.html',wait_until='domcontentloaded'); g.wait_for_timeout(200)
        for _ in range(3): g.click('#goQuiz .hm-kon [data-ok="1"]'); g.click('#goQuiz .hm-kon .hm-gon')
        print(s,g.inner_text('#goQuiz .hm-kon h3'))
    b.close()
