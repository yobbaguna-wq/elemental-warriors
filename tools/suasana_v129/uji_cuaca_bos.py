import io,sys
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('/home/claude/elemental-warriors/tools/musuh_v123/rec.py').read();i=src.index('INIT="""')+8;INIT=src[i:src.index('"""',i)].replace('48000*175','48000*5')+";localStorage.setItem('ew_cahaya','2')"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox']);er=[];W=Image.new('RGB',(1930,4*365));n=0
    def buka(f):
        c=b.new_context(viewport={'width':1280,'height':720},service_workers='block');g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)[:300]));g.add_init_script(INIT);g.goto(f'http://localhost:8799/{f}#uji#buka');g.wait_for_function('window.__g&&__g.loaded',timeout=90000);return g
    def foto(g):
        global n
        W.paste(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=88))).resize((640,360)),((n%3)*645,(n//3)*365));n+=1
    g=buka('index.html');g.evaluate("__g.wsSet(1);__g.setS(1);__g.bertahan()");g.keyboard.press('q');g.wait_for_timeout(1500)
    for k in('es','tanah','angin','kayu','api','petir'):
        g.evaluate("k=>{__g.wsMasuk(k);__g.setScene(k);__g.CU.uji=1;Object.assign(__g.CUJ,{r:k==='es'||k==='api'?0:1,g:1,f:.6,p:1});Object.assign(__g.CU,{r:k==='es'||k==='api'?0:1,g:1,f:.6,p:1});__g.P.hp=__g.P.mx}",k);g.wait_for_timeout(3200);foto(g)
    # bos kalah sampai selesai di bab 3
    g.evaluate("__g.CU.uji=0;__g.wsSet(0);__g.setS(0);__g.mulai(0,3)");g.wait_for_timeout(1500)
    def lew(t):
        for _ in range(t):
            g.evaluate("if(__g.state==='story')__g.stNext();__g.P.hp=__g.P.mx");g.wait_for_timeout(50)
    lew(40);g.evaluate("__g.spawnBoss()");lew(120);g.evaluate("for(const e of __g.enemies)if(/^pj|boss/.test(e.type)){e.hp=1;__g.damage(e,{dmg:9,kb:1,stop:1,dir:1,en:0})}");lew(45);foto(g);lew(330);print('setelah bos',g.evaluate("[__g.state,__g.chap,__g.scKey]"));foto(g);lew(200);print(g.evaluate("[__g.state,__g.chap,__g.scKey,JSON.stringify(__g.WS.a),!!__g.HW.ta]"));foto(g)
    W.save('/home/claude/cs/s.png');g.context.close()
    for f in('lama_uji.html','index.html','lama_uji.html','index.html'):
        g=buka(f);o=[]
        for h,k in((1,''),(4,'kayu'),(0,'undead')):
            g.evaluate("h=>{__g.setS(h);__g.bertahan()}",h);g.keyboard.press('q');g.wait_for_timeout(800);g.evaluate("k=>{if(k)__g.setScene(k)}",k);g.wait_for_timeout(5000)
            o.append(g.evaluate("""()=>{__man=1;const g=__g;g.setBreak(99999);g.bersih();for(let i=0;i<8;i++){const e=g.spawn(['skel','zomb','monk','dog'][i%4]);e.x=g.P.x+60+i*40;e.hp=e.max=1e6}for(let i=0;i<30;i++)__step();const c=document.querySelector('#c').getContext('2d');c.getImageData(0,0,1,1);const a=Date.now();for(let i=0;i<120;i++){g.P.hp=g.P.mx;g.setKey('atk',i%14<4);__step()}c.getImageData(0,0,1,1);const r=(Date.now()-a)/120;__man=0;return Math.round(r*10)/10}"""));g.wait_for_timeout(200)
            g.evaluate("window.requestAnimationFrame&&0");g.reload();g.wait_for_function('window.__g&&__g.loaded',timeout=90000)
        print(f,o,flush=True);g.context.close()
    print('galat',er[:6]);b.close()
