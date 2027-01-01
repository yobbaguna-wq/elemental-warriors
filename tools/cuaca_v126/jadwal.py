from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox','--mute-audio'])
    I="localStorage.setItem('ew_cahaya','2');let q=[],n=1e3;performance.now=()=>n;const real=requestAnimationFrame.bind(window);window.__m=0;window.requestAnimationFrame=f=>{if(window.__m){q.push(f);return 1}return real(()=>{n+=16.67;f(n)})};window.__st=d=>{n+=d;const a=q;q=[];for(const f of a)f(n)}"
    def buka():
        g=b.new_page(viewport={'width':640,'height':360});g.er=[] if 0 else None;E=[];g.on('pageerror',lambda e:E.append(str(e)[:200]));g.add_init_script(I);g.goto('http://localhost:8796/index.html#uji#buka');g.wait_for_function('window.__g&&__g.loaded',timeout=90000);return g,E
    S="([k,d])=>{for(let i=0;i<k;i++){if(__g.state==='story')__g.stNext();__g.P.hp=__g.P.mx;__st(d||16.67)}}"
    C="()=>{const o={};for(const i of 'pgfrbns')if(__g.CU[i]>.01)o[i]=+__g.CU[i].toFixed(2);return JSON.stringify(o).replace(/\"/g,'')+' u'+__g.CU.u.toFixed(2)}"
    for c in range(1,8):
        g,E=buka();g.evaluate(f"__g.setS(1);__g.mulai(0,{c})");g.wait_for_timeout(1200);g.evaluate("__m=1");g.wait_for_timeout(80);g.evaluate(S,[200,0]);R=['awal '+g.evaluate(C)]
        for u in(.5,.9):
            g.evaluate("u=>{const m=__g.MS;if(m.w!==undefined)m.w=3600*(1-u);else if(m.tg)m.tg.slice(0,u>.8?3:2).forEach((e,i)=>{if(i<2){e.hp=0;e.st='death'}});else if(m.k===5)m.kp=u>.8?2:1;else __g.setKills(Math.round((m.k===6?25:40)*u));__g.bersih&&0}",u);g.evaluate(S,[420,0]);R.append(f'{u} '+g.evaluate(C))
        g.evaluate("__g.bersih();__g.spawnBoss()");g.evaluate(S,[500,0]);R.append('bos '+g.evaluate(C)+' '+str(g.evaluate("__g.boss&&__g.boss.type")))
        g.evaluate("__g.boss.hp=0;__g.killE(__g.boss)");g.evaluate(S,[1500,0]);R.append('menang '+g.evaluate(C)+' '+g.evaluate("__g.state+__g.goPh"));print('Bab',c,' | '.join(R),E,flush=True);g.close()
    g,E=buka();g.evaluate("__g.setS(1);__g.bertahan()");g.wait_for_timeout(1500);g.evaluate("__m=1");g.wait_for_timeout(80);R=[]
    for w in range(1,13):
        if w==6:g.evaluate("__g.setScene('es')")
        if w==11:g.evaluate("__g.setScene('api')")
        g.evaluate("w=>{__g.bersih();__g.startWave(w===5||w===10?w-1:w)}",w);g.evaluate(S,[300,0]);R.append(f'{w}:'+g.evaluate(C)+str(g.evaluate("__g.scKey")))
    print('Bertahan',R,E)
    print('turun sendiri: ',g.evaluate("__g.cuT"),end=' ')
    for d,k in((26,80),(26,80),(26,120),(16.67,300)):g.evaluate(S,[k,d]);print(g.evaluate("[__g.cuT,__g.SS]"),end=' ')
    g.evaluate("__m=0");g.evaluate("document.querySelector('#cuBtn').click()");print('tombol',g.evaluate("document.querySelector('#cuBtn').textContent"),g.evaluate("localStorage.ew_cuaca"));b.close()
