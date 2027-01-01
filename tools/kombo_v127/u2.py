from playwright.sync_api import sync_playwright;from PIL import Image
O=Image.new('RGB',(2000,6*300))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox','--mute-audio'])
    for h in range(6):
        g=b.new_page(viewport={'width':1280,'height':720});E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
        g.add_init_script("localStorage.setItem('ew_cahaya','2');let q=[],n=1e3;performance.now=()=>n;const real=requestAnimationFrame.bind(window);window.__m=0;window.requestAnimationFrame=f=>{if(window.__m){q.push(f);return 1}return real(()=>{n+=16.67;f(n)})};window.__st=()=>{n+=16.67;const a=q;q=[];for(const f of a)f(n)}")
        g.goto('http://localhost:8797/index.html#uji#buka');g.wait_for_function('window.__g&&__g.loaded',timeout=90000);g.evaluate(f"__g.setS({h});__g.mulai(0,{[2,1,3,4,5,6][h]})");g.wait_for_timeout(2500);g.evaluate("__m=1;__g.cuSet(0)");g.wait_for_timeout(100)
        g.evaluate("window.__j=(n,f)=>{for(let i=0;i<n;i++){if(__g.state==='story')__g.stNext();const P=__g.P;P.hp=P.mx;P.inv=0;__g.bersih();if(__g.combo)__g.comboT=150;f&&f(i,P);__st()}};__j(260);document.querySelector('#pad').style.visibility='hidden'")
        K="for(const k of ['left','right','atk','jump','dash'])__g.setKey(k,false);"
        for j,(c,js) in enumerate(((12,"__j(50)"),(24,"__j(45,i=>__g.setKey('right',true))"),(40,"__j(40,i=>__g.setKey('right',true))"),(55,"__j(50,i=>{__g.setKey('right',false);__g.setKey('atk',i%14<4)})"),(55,"__j(70,i=>{__g.setKey('right',true);__g.setKey('jump',i>50&&i<56)})"))):
            g.evaluate(K+f"__g.combo={c};__g.comboT=150;__g.KB.lv={[2,3,4,5,5][j]};"+js);g.screenshot(path='x.png')
            x=g.evaluate("(__g.P.x-__g.camX)*2*1280/1280");q=Image.open('x.png').convert('RGB');l=int(max(0,min(880,x-240)));O.paste(q.crop((l,330,l+400,630)),(j*400,h*300))
        g.evaluate(K+"__j(60)");print(h,E);g.close()
    b.close()
O.save('o.png')
