# uji v129: dua suasana, ganti-ganti, pertarungan ramai, bos, setelan
import io,sys
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('/home/claude/elemental-warriors/tools/musuh_v123/rec.py').read();i=src.index('INIT="""')+8;INIT=src[i:src.index('"""',i)].replace('48000*175','48000*5')+";localStorage.setItem('ew_cahaya','2')"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox']);c=b.new_context(viewport={'width':1280,'height':720},service_workers='block');g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:300]));g.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else 0);g.on('response',lambda r:er.append(f'{r.status} {r.url}') if r.status>=400 else 0)
    g.add_init_script(INIT);g.goto('http://localhost:8799/index.html#uji#buka');g.wait_for_function('window.__g&&__g.loaded',timeout=90000)
    print('tombol',g.inner_text('#wsBtn') or g.evaluate("document.querySelector('#wsBtn').textContent"))
    W=Image.new('RGB',(1930,16*365//2+400));n=0
    st=g.evaluate("__g.WS.a")
    for bab in range(1,8):
        urut=[]
        for u in range(2):
            g.evaluate("([b])=>{__g.setS([1,0,2,3,4,5,1][b-1]);__g.mulai(0,b)}",[bab]);g.wait_for_timeout(1800)
            for _ in range(30):
                if g.evaluate("__g.state==='story'"):g.evaluate('__g.stNext()')
                g.wait_for_timeout(40)
            g.wait_for_timeout(700)
            k=g.evaluate("__g.scKey||'padang'");m=g.evaluate("k=>__g.WS.a[k]||0",k);urut.append(m)
            g.evaluate("()=>{for(const[t,d]of[['skel',90],['zomb',160],['mage',260]]){const e=__g.spawn(t);e.x=__g.P.x+d}}");g.wait_for_timeout(300)
            q=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=88)));W.paste(q.resize((640,360)),((n%3)*645,(n//3)*365));n+=1
            if u==0 and bab in(1,3):
                g.evaluate("__g.spawnBoss&&__g.spawnBoss()");g.wait_for_timeout(2500)
        print('bab',bab,k,'suasana',urut,'galat',len(er))
    W.crop((0,0,1930,5*365)).save('/home/claude/cs/s.png')
    # setelan
    g.evaluate("document.querySelector('#wsBtn').click()");print(g.evaluate("[document.querySelector('#wsBtn').textContent,JSON.stringify(__g.WS.a),localStorage.ew_warna]"));g.evaluate("document.querySelector('#wsBtn').click()");print(g.evaluate("[document.querySelector('#wsBtn').textContent,JSON.stringify(__g.WS.a)]"))
    print('galat',er[:8]);b.close()
