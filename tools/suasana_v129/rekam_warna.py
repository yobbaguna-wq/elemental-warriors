import sys,base64,os
from playwright.sync_api import sync_playwright
src=open('/home/claude/elemental-warriors/tools/musuh_v123/rec.py').read();i=src.index('INIT="""')+8;INIT=src[i:src.index('"""',i)].replace('48000*175','48000*20')+";localStorage.setItem('ew_cahaya','2')"
S=dict(padang=(1,''),api=(0,'api'),es=(1,'es'),tanah=(2,'tanah'),angin=(3,'angin'),kayu=(4,'kayu'),petir=(5,'petir'))
out,pil,N=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]);O='/home/claude/alam/out/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox'])
    for n in pil:
        h,c=S[n];g=b.new_page(viewport={'width':1280,'height':720},service_workers='block');er=[];g.on('pageerror',lambda e:er.append(str(e)[:300]));g.add_init_script(INIT)
        if out=='b':g.route('**/a/img/*',lambda r:r.fulfill(path=O+r.request.url.split('/')[-1],content_type='image/webp') if os.path.exists(O+r.request.url.split('/')[-1]) else r.continue_())
        g.goto(f"http://localhost:8799/{'uji_al' if out=='b' else 'index'}.html#uji#buka");g.wait_for_function('window.__g&&__g.loaded',timeout=90000);g.evaluate(f"__g.setS({h});__g.bertahan()");g.keyboard.press('q');g.wait_for_timeout(2500)
        if c:g.evaluate('c=>__g.setScene(c)',c);g.wait_for_timeout(2500)
        g.evaluate("__man=1");g.wait_for_timeout(150)
        for _ in range(30):g.evaluate("for(let k=0;k<6;k++){if(__g.state==='story')__g.stNext();__g.bersih();__g.setBreak(99999);__step()}");g.wait_for_timeout(15)
        g.evaluate("""n=>{__seed(9);const P=__g.P;P.x=__g.camX+150;P.face=1;for(let i=0;i<70;i++){__g.bersih();__step()}for(const[t,d]of[['skel',150],['zomb',230]]){const e=__g.spawn(t);e.x=P.x+d;e.face=-1;e.cd=99999;e.hp=e.max=1e6;e.elite=false;e.spM=0}}""",n)
        os.makedirs(f'{out}/{n}',exist_ok=True)
        for t in range(N):
            r=g.evaluate("([t,N])=>{const g=__g;g.setBreak(99999);g.P.hp=g.P.mx;g.setKey('right',t>N*.25&&t<N*.42);g.setKey('atk',t>N*.5&&t<N*.85&&t%14<4);__step();return document.querySelector('#c').toDataURL('image/jpeg',.95)}",[t,N]);open(f'{out}/{n}/{t:04d}.jpg','wb').write(base64.b64decode(r.split(',')[1]))
        print(out,n,er[:3],flush=True);g.close()
    b.close()
