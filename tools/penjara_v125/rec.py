import os,base64,subprocess,shutil,sys,numpy as np
from playwright.sync_api import sync_playwright
from scipy.io import wavfile
from PIL import Image,ImageDraw,ImageFont
src=open('/home/claude/m8/rec.py').read();i=src.index('INIT="""')+8;INIT=src[i:src.index('"""',i)].replace('48000*175','48000*40')
T=[('Penjara Api','pjapi',2,1),('Penjara Tanah','pjtanah',3,5),('Penjara Angin','pjangin',4,4),('Penjara Kayu','pjkayu',5,0),('Penjara Petir','pjpetir',6,3),('Jenderal Tengkorak','boss',1,2),('Raja Undead','raja',7,1)]
shutil.rmtree('f',ignore_errors=True);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28);AU=[]
enc=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 30 -i - -c:v libx264 -crf 22 -pix_fmt yuv420p t.mp4'.split(),stdin=subprocess.PIPE)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    for nm,t,c,h in T:
        g=b.new_page(viewport={'width':1280,'height':720});er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]));g.add_init_script(INIT+";localStorage.setItem('ew_cahaya','2')")
        g.goto('http://localhost:8795/index.html#uji#buka');g.wait_for_function('window.__g&&__g.loaded',timeout=90000);g.evaluate(f"__g.setS({h});__g.mulai(0,{c})");g.keyboard.press('q');g.wait_for_timeout(3500)
        g.evaluate("__man=1");g.wait_for_timeout(150)
        lw="if(__g.state==='story')__g.stNext();"
        g.evaluate("for(let k=0;k<200;k++){"+lw+"__g.bersih();__step()}");g.evaluate("__g.bersih();__g.spawnBoss()")
        g.wait_for_timeout(400)
        for _ in range(60):g.evaluate("for(let k=0;k<8;k++){"+lw+"__step()}");g.wait_for_timeout(15)
        g.evaluate("__seed(5);for(const k of['atk','left','right'])__g.setKey(k,false);__g.boss.x=__g.P.x+235;__g.boss.cd=9999;__g.boss.st='walk';document.querySelector('#pad').style.visibility='hidden';__g.STAT&&(__g.STAT.krit=()=>0)")
        segs=[]
        def klip(n,lab,js,stop=None):
            v=g.evaluate('__vt()');m=0
            for k in range(n):
                g.evaluate("(k)=>{for(let s=0;s<2;s++){const g=__g,P=g.P,e=g.boss;P.hp=P.mx;const t=k*2+s;"+js+";__step()}}",k)
                q=Image.open(__import__('io').BytesIO(g.screenshot(type='jpeg',quality=94))).convert('RGB');d=ImageDraw.Draw(q);w=d.textlength(lab,f);d.rounded_rectangle((24,656,24+w+32,704),10,fill=(12,10,30));d.text((40,663),lab,font=f,fill='#ffcf7a');enc.stdin.write(q.tobytes());m+=1
                if stop and g.evaluate(stop):break
            AU.append((v,m));segs.append(len(AU)-1)
        if t[:2]=='pj':
            klip(34,nm+': jalan',"if(e){e.cd=9999;P.x=Math.min(P.x,e.x-90)}")
            klip(38,nm+': mencakar',"if(t===0){e.st='atk';e.atk='sweep';e.t=0;P.x=e.x-150;P.inv=0}")
            klip(50,nm+': menghantam',"if(t===0){e.st='atk';e.atk='smash';e.t=0;P.x=e.x-175}")
        else:klip(24,nm,"e.cd=9999")
        klip(90,nm+': pukulan penutup',"if(t===0){e.st='walk';P.x=e.x-120;P.ground=true;e.hp=0;g.killE(e)}","!__g.FIN")
        if t[:2]=='pj':klip(118,nm+': hancur',"")
        d=g.evaluate("""async()=>{const b=await __ac.startRendering(),L=b.getChannelData(0),R=b.getChannelData(1),n=L.length,a=new Int16Array(n*2);for(let i=0;i<n;i++){a[2*i]=Math.max(-1,Math.min(1,L[i]*.96))*32767;a[2*i+1]=Math.max(-1,Math.min(1,R[i]*.96))*32767}const u=new Uint8Array(a.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}""")
        x=np.frombuffer(base64.b64decode(d),'i2').reshape(-1,2).astype(float)
        for i in segs:
            v,m=AU[i];n=m*1600;z=x[int(v*48000):int(v*48000)+n].copy();z=np.pad(z,((0,n-len(z)),(0,0)));z[:300]*=np.linspace(0,1,300)[:,None];z[-900:]*=np.linspace(1,0,900)[:,None];AU[i]=z
        print(nm,er,[len(AU[i])//1600 for i in segs],g.evaluate("__g.SS"),flush=True);g.close()
    # uji resolusi turun lalu kembali
    g=b.new_page(viewport={'width':1280,'height':720});g.add_init_script("let q=[],n=1e3;performance.now=()=>n;const real=requestAnimationFrame.bind(window);window.__m=0;window.requestAnimationFrame=f=>{if(window.__m){q.push(f);return 1}return real(()=>{n+=16.67;f(n)})};window.__st=d=>{n+=d;const a=q;q=[];for(const f of a)f(n)}")
    g.goto('http://localhost:8795/index.html#uji#buka');g.wait_for_function('window.__g&&__g.loaded',timeout=90000);g.evaluate("__g.setS(1);__g.bertahan()");g.wait_for_timeout(3000);g.evaluate("__m=1");g.wait_for_timeout(100)
    J="([n,d])=>{for(let i=0;i<n;i++){__g.P.hp=__g.P.mx;__g.setBreak(9999);__g.bersih();__st(d)}return __g.SS}"
    print('resolusi: awal',g.evaluate("__g.SS"),'| berat',g.evaluate(J,[110,40]),'| lancar 7 dtk',g.evaluate(J,[420,16.67]),'| lancar 9 dtk',g.evaluate(J,[90,16.67]),'| berat lagi',g.evaluate(J,[110,40]),'| 9 dtk',g.evaluate(J,[540,16.67]),'| 17 dtk',g.evaluate(J,[480,16.67]))
    b.close()
enc.stdin.close();enc.wait();y=np.concatenate(AU);print('puncak',abs(y).max(),len(y)/48000);wavfile.write('t.wav',48000,y.astype('i2'))
subprocess.run('ffmpeg -v error -y -i t.mp4 -i t.wav -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart Video_Contoh_Penjara_dan_Siluet.mp4'.split(),check=True)
