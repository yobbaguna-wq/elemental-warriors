import io,base64,subprocess,numpy as np
from playwright.sync_api import sync_playwright
from scipy.io import wavfile
from PIL import Image,ImageDraw,ImageFont
src=open('/home/claude/m8/rec.py').read();i=src.index('INIT="""')+8;INIT=src[i:src.index('"""',i)].replace('48000*175','48000*60')
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28);AU=[]
AI="""const g=__g,P=g.P;P.hp=P.mx;let b=null,m=1e9;for(const e of g.enemies){if(e.st==='death')continue;const d=Math.abs(e.x-P.x);if(d<m){m=d;b=e}}const s=b&&m<230?Math.sign(b.x-P.x):1,dk=b&&m<(g.heroI===3?190:82);g.setKey('left',!dk&&s<0);g.setKey('right',!dk&&s>0);if(dk)P.face=s;g.setKey('atk',!!dk&&t%14<4);"""
KL="const D=t<110||t>=230&&t<330;if(t===0)g.combo=34;if(t<620)g.comboT=150;if(t>=110&&g.combo<50)g.combo=49;if(D){if(g.enemies.filter(e=>e.st!=='death').length<4&&t%16===0){const e=g.spawn(['skel','zomb','monk'][t/16%3|0]);e.x=P.x+(t%32?120:-120)}}else if(t>=110&&t<230){if(g.enemies.filter(e=>e.st!=='death').length<2&&t%16===0){const e=g.spawn('skel');e.x=P.x+110}}else{g.bersih();g.setKey('atk',false);g.setKey('left',false);g.setKey('right',t>=390&&t<560);g.setKey('dash',t===430||t===480||t===530)}for(const e of g.enemies)e.cd=Math.max(e.cd||0,40);if(t>=620)if(t===620)g.comboT=1;if(t===112||t===320||t===360||t===470)0;P.inv=Math.min(P.inv,0);"
S=[('Kombo 35',1,1,760,[(0,'kepala beruang',{}),(112,'kombo 50: bayangan saat menyerang',{}),(330,'kombo 50: diam',{}),(390,'kombo 50: lari dan dash',{}),(620,'kombo putus',{})],KL)]
enc=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 30 -i - -c:v libx264 -crf 18 -pix_fmt yuv420p t4.mp4'.split(),stdin=subprocess.PIPE)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for nm,c,h,N,W,js in S:
        g=b.new_page(viewport={'width':1280,'height':720});er=[];g.on('console',lambda m:print(m.text,end=' ') if m.text[:1].isdigit() else 0);g.on('pageerror',lambda e:er.append(str(e)[:200]));g.add_init_script(INIT+";localStorage.setItem('ew_cahaya','2')")
        g.goto('http://localhost:8797/index.html#uji#buka');g.wait_for_function('window.__g&&__g.loaded',timeout=90000);g.evaluate(f"__g.setS({h});__g.mulai(0,{min(c,7)})");g.evaluate("c=>{if(c===8)__g.setScene('es')}",c);g.keyboard.press('q');g.wait_for_timeout(3500)
        g.evaluate("__man=1");g.wait_for_timeout(150)
        for _ in range(40):g.evaluate("for(let k=0;k<8;k++){if(__g.state==='story')__g.stNext();__g.P.hp=__g.P.mx;__step()}");g.wait_for_timeout(15)
        g.evaluate("__seed(5);document.querySelector('#pad').style.visibility='hidden';__g.CU.kn=1e9")
        g.evaluate("o=>{__g.CU.uji=1;Object.assign(__g.CU,{p:0,g:0,f:0,r:0,n:0,s:0,b:0},o)}",W[0][2])
        if c==6:g.evaluate("Object.assign(__g.CU,{r:1});__g.CUJ.r=1")
        v=g.evaluate('__vt()');lab=''
        for k in range(N//2):
            for t0,l,o in W:
                if t0//2==k:lab=(nm+': ' if t0==0 else '')+l;g.evaluate("o=>Object.assign(__g.CUJ,{p:0,g:0,f:0,r:0,n:0,s:0,laju:.007},o)",o)
            g.evaluate("(k)=>{for(let q=0;q<2;q++){const t=k*2+q;"+AI+js+"__step()}}",k)
            q=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=94))).convert('RGB');d=ImageDraw.Draw(q);w=d.textlength(lab,f);d.rounded_rectangle((24,656,24+w+32,704),10,fill=(12,10,30));d.text((40,663),lab,font=f,fill='#ffcf7a');enc.stdin.write(q.tobytes())
        d=g.evaluate("""async()=>{const b=await __ac.startRendering(),L=b.getChannelData(0),R=b.getChannelData(1),n=L.length,a=new Int16Array(n*2);for(let i=0;i<n;i++){a[2*i]=Math.max(-1,Math.min(1,L[i]*.96))*32767;a[2*i+1]=Math.max(-1,Math.min(1,R[i]*.96))*32767}const u=new Uint8Array(a.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}""")
        x=np.frombuffer(base64.b64decode(d),'i2').reshape(-1,2).astype(float);n=N//2*1600;z=x[int(v*48000):int(v*48000)+n].copy();z=np.pad(z,((0,n-len(z)),(0,0)));z[:2000]*=np.linspace(0,1,2000)[:,None];z[-9000:]*=np.linspace(1,0,9000)[:,None];AU.append(z)
        r=[int(np.sqrt((z[j:j+48000]**2).mean())) for j in range(0,n,48000)];print(nm,er,'SS',g.evaluate("__g.SS"),'rms/dtk',r,flush=True);g.close()
    b.close()
enc.stdin.close();enc.wait();y=np.concatenate(AU);print('puncak',abs(y).max(),len(y)/48000);wavfile.write('t4.wav',48000,y.astype('i2'))
subprocess.run('ffmpeg -v error -y -i t4.mp4 -i t4.wav -c:v libx264 -b:v 4200k -maxrate 6500k -bufsize 9000k -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart Video_Contoh_Kombo_Bayangan.mp4'.split(),check=True)
subprocess.run('ffmpeg -v error -y -i Video_Contoh_Kombo_Bayangan.mp4 -vf fps=20/12.6,scale=480:-2,tile=4x5 -frames:v 1 l.jpg'.split(),check=True)
