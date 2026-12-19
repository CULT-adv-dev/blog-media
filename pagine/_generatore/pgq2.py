import glob
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0])
    for k in 'as au co pr fi cq fx te an bb'.split():
        g=b.new_page(viewport={'width':1280,'height':800});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(f'file:///home/claude/w/home/v_{k}.html');g.wait_for_timeout(400);E=g.evaluate
        if E("!!document.getElementById('goQuiz')"):
            for i in range(3):
                E("[...document.querySelectorAll('#goQuiz .hm-kon .hm-gobt')].find(x=>x.dataset.ok==='1').click()");E("document.querySelector('#goQuiz .hm-kon .hm-gon').click()")
            print(k,'quiz',g.inner_text('#goQuiz .hm-kon')[:40].replace('\n',' '))
        if E("!!document.getElementById('pgCalc')"):
            E("()=>{const i=document.querySelector('#pgCalc input');i.value=i.max;i.dispatchEvent(new Event('input',{bubbles:true}))}");print(k,'calc',g.inner_text('#pgCalc dl').replace('\n',' '))
        if E("!!document.getElementById('caCheck')"):
            for n in (0,1,2): E(f"document.querySelectorAll('#caCheck button')[{n}].click()")
            print(k,g.inner_text('#caCheck .hm-car').replace('\n',' '))
        if E("!!document.getElementById('dsOrd')"):
            E("document.querySelector('#dsOrd .hm-dsb').click()");print(k,g.inner_text('.hm-dsm'))
            for o in range(5):E(f"document.querySelector('#dsOrd [data-o=\"{o}\"]').click()")
            print(k,g.inner_text('.hm-dsm'));E("document.querySelector('.hm-dsx').click()");print(g.inner_text('.hm-dsm'))
        if E("!!document.getElementById('pgYt')"): E("document.getElementById('pgYt').click()");print(k,E("document.querySelector('.hm-pgy iframe').src"))
        T=E("document.querySelectorAll('.hm-kbt button').length")
        if T: E("document.querySelectorAll('.hm-kbt button')[2].click()");print(k,'tab',g.inner_text('.hm-kpl.hm-kon h3'))
        print(k,er)
