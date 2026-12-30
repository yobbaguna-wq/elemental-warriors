import sys,base64,os,io
from playwright.sync_api import sync_playwright
from PIL import Image
out,on=sys.argv[1],int(sys.argv[2]);os.makedirs(out,exist_ok=True)
INIT="""(()=>{let q=[],n=1e3;window.__now=()=>n;performance.now=()=>n;let s=7;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};
window.__real=window.requestAnimationFrame.bind(window);window.__man=0;window.requestAnimationFrame=f=>{if(window.__man){q.push(f);return 1}return window.__real(()=>{n+=16.6667;f(n)})};
window.__step=()=>{n+=16.6667;const a=q;q=[];for(const f of a)f(n)}})()"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox'])
    pg=b.new_page(viewport={'width':1280,'height':720});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script(INIT)
    for h in range(6):
        pg.goto('about:blank');pg.goto('http://localhost:8765/index.html#uji#buka');pg.wait_for_function('window.__g&&__g.loaded',timeout=60000)
        pg.evaluate(f'__g.setS({h})');pg.evaluate('__g.bertahan()')
        for _ in range(60):
            if pg.evaluate('__g.state')=='story':pg.evaluate('__g.stNext()')
            pg.wait_for_timeout(100)
        print(h,pg.evaluate('[__g.state,__g.heroI,__g.P.st,!!__g.META.hero.lyg]'))
        pg.evaluate(f'__g.LJ.on={on};__man=1');pg.wait_for_timeout(200)
        for f in range(150):
            # lompat di tempat, lalu lompat sambil lari
            if f==10 or f==80:pg.evaluate("__g.setKey('jump',true)")
            if f==32 or f==102:pg.evaluate("__g.setKey('jump',false)")
            if f==62:pg.evaluate("__g.setKey('right',true)")
            if f==132:pg.evaluate("__g.setKey('right',false)")
            r=pg.evaluate("""()=>{__g.bersih();__g.setBreak(999);__step();const c=[...document.querySelectorAll('canvas')].sort((a,b)=>b.width*b.height-a.width*a.height)[0];return [c.toDataURL('image/jpeg',.95),__g.P.x-__g.camX,__g.P.st,c.width,+__g.P.y.toFixed(1),+(__g.P.sq||0).toFixed(2)]}""")
            im=Image.open(io.BytesIO(base64.b64decode(r[0].split(',')[1])));im.save(f'{out}/{h}_{f:03d}.jpg',quality=95)
            if h==1 and f in range(8,60,3):print(f,r[1:])
    print('error:',errs);b.close()
