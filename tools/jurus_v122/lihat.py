import sys,base64,io,os
from playwright.sync_api import sync_playwright
from PIL import Image
INIT=open('tools/lompat_v119/rec.py').read().split('INIT="""')[1].split('"""')[0]
HAL=sys.argv[2] if len(sys.argv)>2 else 'uji_j2.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox']);c=b.new_context(service_workers='block',viewport={'width':1280,'height':720});E=[]
    for h in map(int,sys.argv[1].split(',')):
        pg=c.new_page();pg.on('pageerror',lambda e:E.append((h,str(e)[:300])));pg.on('response',lambda r:E.append((h,r.status,r.url)) if r.status>=400 else 0);pg.add_init_script(INIT)
        pg.goto('http://localhost:8765/'+HAL+'#uji#buka');pg.wait_for_function('window.__g&&__g.loaded',timeout=90000)
        pg.evaluate(f'__g.setS({h})');pg.evaluate('__g.bertahan()')
        for _ in range(25):
            if pg.evaluate('__g.state')=='story':pg.evaluate('__g.stNext()')
            pg.wait_for_timeout(100)
        ar=['api','es','tanah','angin','kayu','petir'][h];pg.evaluate(f"__g.setScene('{ar}')");pg.wait_for_timeout(4500)
        kiri=h%2
        pg.evaluate('k=>{__g.setBreak(99999);__g.bersih();const P=__g.P,s=k?-1:1;P.face=s;P.en=60;[80,130,185,-90].forEach((d,i)=>{const e=__g.spawn(["skel","zomb","gen","skel"][i]);e.x=P.x+s*d;e.face=-Math.sign(s*d);e.hp=e.max=260;e.cd=10+i*9});__man=1}',kiri);pg.wait_for_timeout(100)
        F=[];T=[];en=[]
        for n in range(190):
            if n==4:pg.evaluate("__g.setKey('atk',true)")
            if n==(150 if h in(1,4) else 60):pg.evaluate("__g.setKey('atk',false)")
            r=pg.evaluate("()=>{__g.setBreak(99999);const t=window.__real?0:0;const a=Date.now();__step();const d=Date.now()-a;const c=[...document.querySelectorAll('canvas')].sort((a,b)=>b.width*b.height-a.width*a.height)[0];return[c.toDataURL('image/jpeg',.9),d,__g.P.en|0,__g.P.st,__g.P.hp|0]}")
            T.append(r[1]);en.append((r[2],r[3]))
            if n%8==4:F.append(Image.open(io.BytesIO(base64.b64decode(r[0].split(',')[1]))).resize((480,270)))
            if n==24:pg.screenshot(path=f'/tmp/hud{h}.png')
        o=Image.new('RGB',(1920,270*6))
        for i,f in enumerate(F[:24]):o.paste(f,(i%4*480,i//4*270))
        o.save(f'/tmp/L{h}.jpg',quality=88)
        st=[i for i,x in enumerate(en) if x[1]=='j2'];print(h,'jurus',st[0] if st else None,st[-1] if st else None,'bar',en[0][0],en[-1][0],'darah',r[4],'ms biasa %.1f jurus rata %.1f maks %d'%(sum(T[:20])/20,sum(T[i] for i in st)/max(1,len(st)),max(T[i] for i in st) if st else 0));pg.close()
    print('ERR',E[:6]);b.close()
