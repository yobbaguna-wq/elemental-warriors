from playwright.sync_api import sync_playwright
src=open('/home/claude/elemental-warriors/tools/musuh_v123/rec.py').read();i=src.index('INIT="""')+8;INIT=src[i:src.index('"""',i)].replace('48000*175','48000*5')+";localStorage.setItem('ew_cahaya','2')"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox'])
    for f in('lama_uji.html','index.html')*2:
        o=[]
        for h,k in((1,''),(4,'kayu'),(0,'undead')):
            g=b.new_context(viewport={'width':1280,'height':720},service_workers='block').new_page();g.add_init_script(INIT);g.goto(f'http://localhost:8799/{f}#uji#buka');g.wait_for_function('window.__g&&__g.loaded',timeout=90000)
            g.evaluate("h=>{__g.setS(h);__g.bertahan()}",h);g.keyboard.press('q');g.wait_for_timeout(800);g.evaluate("k=>{if(k)__g.setScene(k)}",k);g.wait_for_timeout(5000);g.evaluate("__man=1");g.wait_for_timeout(200)
            o.append(g.evaluate("""()=>{const g=__g,c=document.querySelector('#c').getContext('2d');g.setBreak(99999);g.bersih();for(let i=0;i<8;i++){const e=g.spawn(['skel','zomb','monk','dog'][i%4]);e.x=g.P.x+60+i*40;e.hp=e.max=1e6}for(let i=0;i<30;i++)__step();let S=0;for(let i=0;i<120;i++){g.P.hp=g.P.mx;g.setKey('atk',i%14<4);const a=Date.now();__step();c.getImageData(0,0,1,1);S+=Date.now()-a}return Math.round(S/12)/10}"""));g.context.close()
        print(f,'desa kayu undead',o,flush=True)
    b.close()
