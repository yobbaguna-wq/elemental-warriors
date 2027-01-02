import sys,base64,os,numpy as np
from playwright.sync_api import sync_playwright
from scipy.io import wavfile
src=open('/home/claude/elemental-warriors/tools/musuh_v123/rec.py').read();i=src.index('INIT="""')+8;INIT=src[i:src.index('"""',i)].replace('48000*175','48000*60')+";localStorage.setItem('ew_cahaya','2')"
S=dict(hujan=(1,'',330),padang=(1,'',560),kayu=(4,'kayu',420),angin=(3,'angin',330),es=(1,'es',300),petir=(5,'petir',300),undead=(0,'undead',420),tanah=(2,'tanah',330),api=(0,'api',300))
out,pil,on=sys.argv[1],sys.argv[2].split(','),sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox'])
    for n in pil:
        h,c,N=S[n];g=b.new_page(viewport={'width':1280,'height':720});er=[];g.on('pageerror',lambda e:er.append(str(e)[:300]));g.add_init_script(INIT)
        g.goto('http://localhost:8799/uji_hw.html#uji#buka');g.wait_for_function('window.__g&&__g.loaded',timeout=90000);g.evaluate(f"__g.setS({h});__g.bertahan()");g.keyboard.press('q');g.wait_for_timeout(2500)
        if c:g.evaluate('c=>__g.setScene(c)',c);g.wait_for_timeout(2500)
        g.evaluate("__man=1");g.wait_for_timeout(150)
        for _ in range(30):g.evaluate("for(let k=0;k<6;k++){if(__g.state==='story')__g.stNext();__g.bersih();__g.setBreak(99999);__step()}");g.wait_for_timeout(15)
        g.evaluate("([n,on])=>{__g.HW.on=on;__seed(9);__g.CU.uji=1;Object.assign(__g.CUJ,{f:n==='padang'||n==='hujan'?.25:0,r:0,g:0,b:0});Object.assign(__g.CU,{f:n==='padang'||n==='hujan'?.25:0,r:0,g:0,b:0});window.__n=n;const P=__g.P;P.x=__g.camX+150;P.face=1;for(let i=0;i<70;i++){__g.bersih();__step()}__g.hwIsi(n==='hujan'?'padang':n)}",[n,int(on)]);v=g.evaluate('__vt()')
        os.makedirs(f'{out}/{n}',exist_ok=True);ms=[]
        for t in range(N):
            r=g.evaluate("([t,N])=>{const g=__g;if(window.__n==='hujan'&&t===70){g.CUJ.r=1;g.CU.r=.5}g.bersih();g.setBreak(99999);g.P.hp=g.P.mx;g.setKey('right',t>N*.38&&t<N*.86);const a=performance.timeOrigin,d=Date.now();__step();return[Date.now()-d,document.querySelector('#c').toDataURL('image/jpeg',.95)]}",[t,N])
            ms.append(r[0]);open(f'{out}/{n}/{t:04d}.jpg','wb').write(base64.b64decode(r[1].split(',')[1]))
        d=g.evaluate("""async()=>{const b=await __ac.startRendering(),L=b.getChannelData(0),n=L.length,a=new Int16Array(n);for(let i=0;i<n;i++)a[i]=Math.max(-1,Math.min(1,L[i]*.95))*32767;const u=new Uint8Array(a.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}""")
        x=np.frombuffer(base64.b64decode(d),'i2');wavfile.write(f'{out}/{n}.wav',48000,x[int(v*48000):int(v*48000)+N*800])
        print(n,er[:3],'ms',round(np.mean(ms),1),flush=True)
        if n==pil[0]:
            g.evaluate("()=>{const S=__g.HW.S,c=document.createElement('canvas');c.width=1400;c.height=800;const x=c.getContext('2d');x.fillStyle='#7a80a8';x.fillRect(0,0,1400,800);x.imageSmoothingEnabled=false;let y=0;const R=[S.kucing.slice(0,6),S.kucing.slice(6),S.kelinci,S.kadal,S.salam,S.tupai,S.bangau.slice(0,5),S.elang,S.hantu,S.gagakT,S.laba,S.capung[0]];R.forEach((r,j)=>r.forEach((s,i)=>x.drawImage(s,(j%2)*700+i*112,(j>>1)*130,s.width*1.8,s.height*1.8)));window.__d=c.toDataURL()}");open('spr.png','wb').write(base64.b64decode(g.evaluate('__d').split(',')[1]))
        g.close()
    b.close()
