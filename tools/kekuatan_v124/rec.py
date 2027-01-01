import re,os,base64,subprocess,numpy as np,shutil
from playwright.sync_api import sync_playwright
from scipy.io import wavfile
src=open('/home/claude/m8/rec.py').read();INIT=src[src.index('INIT="""')+8:src.index('"""',src.index('INIT="""')+8)].replace('48000*175','48000*90')
W,H=915,412;shutil.rmtree('f',ignore_errors=True);os.makedirs('f');n=0;seg=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=1.4,has_touch=True,is_mobile=True);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
    g.add_init_script(INIT);g.goto('http://localhost:8797/index.html#uji#buka');g.wait_for_function('window.__g&&__g.loaded',timeout=90000)
    g.evaluate('__g.setS(1);__g.bertahan()');g.keyboard.press('q');g.wait_for_timeout(5000);g.evaluate('__man=1');g.wait_for_timeout(200)
    g.evaluate("for(let k=0;k<300;k++){__g.bersih();__g.setBreak(99999);__step()}")
    def klip(T,js,nama,awal=''):
        global n
        if awal:g.evaluate(awal)
        v=g.evaluate('__vt()');a=n
        for k in range(T):
            g.evaluate("(k)=>{for(let s=0;s<2;s++){const g=__g,P=g.P;if(!g.KK)g.setBreak(99999);P.hp=P.mx;const t=k*2+s;"+js+";__step()}}",k);g.screenshot(path=f'f/{n:05d}.jpg',type='jpeg',quality=93);n+=1
        seg.append((nama,a,T,v));print(nama,T,g.evaluate('__g.enemies.map(e=>e.type+e.st+Math.round(e.x-__g.P.x)).join()'))
    bersih="__g.bersih();__g.debris.length=0;__seed(11);for(const k of['atk','left','right'])__g.setKey(k,false);"
    # lari ke arah pendekar lalu menyerang
    klip(150,"","Anjing berlari ke pendekar",bersih+"{const e=__g.spawn('dog');e.x=__g.P.x+330;e.face=-1;e.cd=200;e.spM=1;e.hp=e.max=400;window.E1=e}")
    # lari di tempat tampilan dekat: kamera mengikuti
    bot="const L=g.enemies.filter(e=>e.st!=='death');const e=L.sort((a,b)=>Math.abs(a.x-P.x)-Math.abs(b.x-P.x))[0];const d=e?e.x-P.x:0;g.setKey('left',!!e&&(d<-78||(d<0&&P.face>0&&P.st!=='atk')));g.setKey('right',!!e&&(d>78||(d>0&&P.face<0&&P.st!=='atk')));g.setKey('atk',!!e&&Math.abs(d)<84&&t%9<2);for(const k of['left','right','atk']){const q=document.querySelector('[data-k='+k+']');q&&q.classList.toggle('on',k==='atk'?(!!e&&Math.abs(d)<84&&t%18<8):k==='left'?(!!e&&d<-78):(!!e&&d>78))}"
    klip(210,bot,"Tombol baru, logo, dan bintang",bersih+"[['beku',2],['petir',1],['haus',3],['murka',1]].forEach(q=>__g.setPK(...q));[['dog',230],['skel',300],['dog',-280],['elit',400]].forEach(([t,x])=>{const e=__g.spawn(t);e.x=__g.P.x+x;e.face=x>0?-1:1;e.spM=1;e.elite=false;e.hp=e.max=70})")
    for s in range(200):
        g.evaluate("__g.bersih();for(const k of['atk','left','right']){__g.setKey(k,false);document.querySelector('[data-k='+k+']').classList.remove('on')}__seed(%d);__g.kkMulai()"%(s+5))
        if g.evaluate("(()=>{const A=__g.KK.A.map(q=>q[0]);return A.includes('beku')&&A.includes('haus')===false&&A.includes('ledak')&&A[1]==='beku'})()"):break
    klip(110,"if(t===130&&g.KK)g.kkPilih(1)","Pilih kekuatan")
    d=g.evaluate("""async()=>{const b=await __ac.startRendering(),L=b.getChannelData(0),R=b.getChannelData(1),n=L.length,a=new Int16Array(n*2);for(let i=0;i<n;i++){a[2*i]=Math.max(-1,Math.min(1,L[i]*.96))*32767;a[2*i+1]=Math.max(-1,Math.min(1,R[i]*.96))*32767}const u=new Uint8Array(a.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}""")
    x=np.frombuffer(base64.b64decode(d),'i2').reshape(-1,2);print('galat',er);b.close()
from PIL import Image,ImageDraw,ImageFont
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26);A=[]
S=Image.open('f/00000.jpg').size;OW,OH=S[0]//2*2,S[1]//2*2;q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {OW}x{OH} -r 30 -i - -c:v libx264 -crf 21 -pix_fmt yuv420p t.mp4'.split(),stdin=subprocess.PIPE)
def tulis(nm,a,T,v,zoom,lambat=1):
    for k in range(a,a+T):
        i=Image.open(f'f/{k:05d}.jpg').convert('RGB').crop((0,0,OW,OH))
        if zoom:i=i.crop(zoom).resize((OW,OH),Image.LANCZOS)
        d=ImageDraw.Draw(i);w=d.textlength(nm,f);x0=(OW-w)/2;d.rounded_rectangle((x0-16,OH-50,x0+w+16,OH-10),10,fill=(12,10,30));d.text((x0,OH-46),nm,font=f,fill='#ffcf7a')
        for _ in range(lambat):q.stdin.write(i.tobytes())
    m=int(T/30*48000*lambat)
    if lambat==1:
        z=x[int(v*48000):int(v*48000)+m].astype(float).copy();z[-2000:]*=np.linspace(1,0,2000)[:,None]
    else:z=np.zeros((m,2))
    A.append(z)
n0,a0,T0,v0=seg[0];dz=(int(OW*.44),int(OH*.5),int(OW*.94),OH)
tulis(n0,a0,T0,v0,None);tulis('Gerak lambat',a0+8,60,0,(int(OW*.42),int(OH*.48),int(OW*.42)+int(OW*.5),int(OH*.48)+int(OH*.5)),3)
for s in seg[1:]:tulis(*s,None)
q.stdin.close();q.wait();y=np.concatenate(A);wavfile.write('t.wav',48000,y.astype('i2'));subprocess.run('ffmpeg -v error -y -i t.mp4 -i t.wav -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart Video_Contoh_Lari_Anjing_Tombol_Bintang.mp4'.split(),check=True);print(OW,OH,len(y)/48000,abs(y).max())
