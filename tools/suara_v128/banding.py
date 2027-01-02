import subprocess,json,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.io import wavfile
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';f=ImageFont.truetype(B,34);f2=ImageFont.truetype(B,26)
D={d:(json.load(open(d+'/r.json')),wavfile.read(d+'/suara.wav')[1].astype(float)) for d in('kini','baru')};SR=48000;A=[];nf=0
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 60 -i - -c:v libx264 -crf 23 -pix_fmt yuv420p t.mp4'.split(),stdin=subprocess.PIPE)
def klip(d,n,a,b,cr,t):
    global nf
    L=Image.new('RGBA',(1280,720));q=ImageDraw.Draw(L);s='SEKARANG (v127)' if d=='kini' else 'SUARA LAMA DIKEMBALIKAN';w=max(q.textlength(t,f),q.textlength(s,f2))+48
    q.rounded_rectangle((28,26,28+w,132),14,fill=(12,10,30,225));q.text((52,37),t,font=f,fill='white');q.text((52,86),s,font=f2,fill='#ff8a7a' if d=='kini' else '#7dffa0')
    for k in range(a,b):
        i=Image.open(f'{d}/{n}/{k:04d}.jpg').crop(cr).resize((1280,720),Image.LANCZOS).convert('RGB');i.paste(L,(0,0),L);p.stdin.write(i.tobytes());nf+=1
    R,X=D[d];N=round((b-a)/60*SR);i=round((R[n]['vt']+(a+1)/60)*SR);x=X[i:i+N].copy();x[:480]*=np.linspace(0,1,480)[:,None];x[-2400:]*=np.linspace(1,0,2400)[:,None];A.append(x)
C=(600,278,1280,660);F=(0,0,1280,720)
for n,a,b,c,t in[('zomb_serang',4,72,C,'Zombie menyerang'),('zomb_pecah',0,120,C,'Zombie kalah'),('skel_pecah',0,120,C,'Tulang berhamburan'),('gen_pecah',0,120,C,'Kapten Undead kalah'),('ramai1',0,300,F,'Saat ramai')]:
    for d in('kini','baru'):klip(d,n,a,b,c,t)
p.stdin.close();assert p.wait()==0
x=np.concatenate(A);print(nf/60,len(x)/SR,abs(x).max());x*=29000/max(29000,abs(x).max());wavfile.write('t.wav',SR,x.astype('int16'))
subprocess.run('ffmpeg -v error -y -i t.mp4 -i t.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart Banding_Suara_Zombie_dan_Tulang.mp4'.split(),check=True)
