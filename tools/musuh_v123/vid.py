import subprocess,json,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.io import wavfile
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';f=ImageFont.truetype(B,34);f2=ImageFont.truetype(B,24)
R=json.load(open('baru/r.json'));SR,X=wavfile.read('baru/suara.wav');X=X.astype(float);A=[];nf=0
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 60 -i - -c:v libx264 -crf 24 -pix_fmt yuv420p t.mp4'.split(),stdin=subprocess.PIPE)
def lab(a,b):
    L=Image.new('RGBA',(1280,720));d=ImageDraw.Draw(L);w=max(d.textlength(a,f),d.textlength(b,f2))+48;d.rounded_rectangle((28,26,28+w,130),14,fill=(12,10,30,222));d.text((52,37),a,font=f,fill='#ffcf7a');d.text((52,85),b,font=f2,fill='white');return L
def klip(n,a,b,cr,L):
    global nf
    for k in range(a,b):
        i=Image.open(f'baru/{n}/{k:04d}.jpg').crop(cr).resize((1280,720),Image.LANCZOS).convert('RGB');i.paste(L,(0,0),L);p.stdin.write(i.tobytes());nf+=1
    N=round((b-a)/60*SR);i=round((R[n]['vt']+(a+1)/60)*SR);x=X[i:i+N].copy();x[:480]*=np.linspace(0,1,480)[:,None];x[-2400:]*=np.linspace(1,0,2400)[:,None];A.append(x)
D=(600,278,1280,660);J=(520,232,1280,660)
T=[('skel','Prajurit Tengkorak','tebasan pedang'),('elit','Pasukan Elite Tengkorak','tusukan tombak'),('zomb','Zombie','hantaman tangan'),('monk','Monk Undead','telapak batu'),('dog','Anjing Undead','semburan api'),('mage','Mage Undead','bola api arwah'),('arch','Pemanah Tengkorak','panah jarak jauh'),('gen','Kapten Undead','hantaman golok raksasa')]
for i,(t,n,s) in enumerate(T):
    L=lambda b:lab(f'{i+1}. {n}',b);klip(t+'_jalan',0,105 if t!='dog' else 80,J,L('Lari' if t=='dog' else 'Melayang' if t=='mage' else 'Jalan'))
    klip(t+'_serang',4,dict(mage=86,arch=78).get(t,72),J if t in('mage','arch') else D,L('Serang: '+s));klip(t+'_sakit',4,44,D,L('Terluka'));klip(t+'_pecah',3,165,D,L('Hancur'+(', apinya padam' if t=='dog' else '')))
Z=lab('Di dalam game','melawan Beruang Es');klip('ramai1',0,330,(0,0,1280,720),Z);klip('ramai2',0,430,(0,0,1280,720),Z)
p.stdin.close();assert p.wait()==0
x=np.concatenate(A);print(nf/60,len(x)/SR,abs(x).max());x/=max(1,abs(x).max()/29000);wavfile.write('t.wav',SR,x.astype('int16'))
subprocess.run('ffmpeg -v error -y -i t.mp4 -i t.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart Video_8_Musuh_32-bit.mp4'.split(),check=True)
