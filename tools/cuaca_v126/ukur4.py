import sys,re;from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox','--mute-audio'])
    g=b.new_page(viewport={'width':1280,'height':720});g.on('pageerror',lambda e:print(str(e)[:300]));g.add_init_script("localStorage.setItem('ew_cahaya','2');const real=requestAnimationFrame.bind(window);window.__m=0;window.requestAnimationFrame=f=>window.__m?1:real(f)")
    for c,h,W in((2,0,["p:0","p:.35","p:1,g:.7"]),(3,2,["p:0","s:.4,p:1,f:1,g:.5"]),(4,3,["p:0","g:1,p:1"]),(7,1,["p:0","f:.9","r:1,f:.55,g:.6"]),(8,1,["p:0","p:1,f:.75,g:.6"])):
        g.goto('about:blank');g.goto('http://localhost:8796/index.html#uji#buka');g.wait_for_function('window.__g&&__g.loaded',timeout=90000);g.evaluate(f"__g.setS({h});__g.mulai(0,{min(c,7)})");g.evaluate("c=>{__g.CU.uji=1;if(c===8)__g.setScene('es')}",c)
        for _ in range(40):g.evaluate("if(__g.state=='story')__g.stNext()");g.wait_for_timeout(50)
        g.evaluate("__m=1");g.wait_for_timeout(200)
        for w in W:
            print(c,w,g.evaluate("(w)=>{for(const k of 'pgfrns')__g.CU[k]=0;Object.assign(__g.CU,w);Object.assign(__g.CUJ,{p:0,g:0,f:0,r:0,n:0,s:0},w);for(const q of Object.values(window.__pf||{}))q.t=0;const x=document.querySelector('#c').getContext('2d');const M=[];for(let j=0;j<12;j++){const t=performance.now();for(let i=0;i<4;i++)__g.render();x.getImageData(0,0,1,1);M.push((performance.now()-t)/4)}M.sort((a,b)=>a-b);return [M[6].toFixed(1),__g.SS]}",eval('{'+re.sub(r'([a-z]):',r'"\1":',w)+'}')))
    b.close()
