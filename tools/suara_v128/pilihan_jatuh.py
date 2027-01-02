import subprocess,sys,json,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=48000;C='/home/claude/cari/calon/';JT=int(sys.argv[1])
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',C+f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
def lou(x):
    y=sosfilt(butter(2,[120,6000],'band',fs=SR,output='sos'),np.pad(x,(0,9600)));w=4800;return 10*np.log10(np.convolve(y**2,np.ones(w)/w,'valid').max()+1e-12)
def pot(x,a=0,b=None):
    x=x[int(a*SR):int(b*SR) if b else None].copy();x=sosfilt(butter(2,45,'high',fs=SR,output='sos'),x);n=min(2400,len(x)//4);x[-n:]*=np.linspace(1,0,n);i=(abs(x)>.12*abs(x).max()).argmax();return x[max(0,i-96):]
P=[('Erangan saja','suara lama, sebagai pembanding',None),('1. Daging becek','rekaman lumpur, basah dan berat',pot(rd('m_mud_03.ogg'),.14)),('2. Daging tebal','rekaman lumpur, lebih empuk dan dalam',pot(rd('m_mud_19.ogg'))),('3. Hancur basah','labu dibanting sampai pecah',pot(rd('o_pumpkin_break_01_0.ogg'))),('4. Hantaman basah','semangka dihantam palu',pot(rd('f_Hammer_Strike.wav'),0,.4)),('5. Badan ambruk','benda berat dan lunak jatuh',pot(rd('f_bfh1_hit_06.ogg'))),('6. Benda jatuh','benda keras jatuh ke lantai',pot(rd('o_workshop_thuds.wav'),.86))]
R=json.load(open('z/r.json'))['zomb_pecah'];X=wavfile.read('z/suara.wav')[1].astype(float)/32768;N=108;T0=round((R['vt']+1/60)*SR);dasar=X[T0:T0+N*800].copy();dasar[-2400:]*=np.linspace(1,0,2400)[:,None];Lz=lou(dasar[:,0]);print('erangan',round(Lz,1))
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';f=ImageFont.truetype(B,40);f2=ImageFont.truetype(B,26)
F=[Image.open(f'z/zomb_pecah/{k:04d}.jpg').crop((600,278,1280,660)).resize((1280,720),Image.LANCZOS).convert('RGB') for k in range(N)]
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1280x720 -r 60 -i - -c:v libx264 -crf 23 -pix_fmt yuv420p t.mp4'.split(),stdin=subprocess.PIPE);A=[]
for a,b,x in P:
    L=Image.new('RGBA',(1280,720));q=ImageDraw.Draw(L);w=max(q.textlength(a,f),q.textlength(b,f2))+48;q.rounded_rectangle((28,26,28+w,140),14,fill=(12,10,30,230));q.text((52,36),a,font=f,fill='#ffcf7a');q.text((52,92),b,font=f2,fill='white')
    for i in F:
        i=i.copy();i.paste(L,(0,0),L);p.stdin.write(i.tobytes())
    y=dasar.copy()
    if x is not None:
        g=10**((Lz-1-lou(x))/20);x=.62*np.tanh(x*g/.62);x*=min(1.6,10**((Lz-1-lou(x))/20));s=JT*800;n=min(len(x),len(y)-s);y[s:s+n]+=x[:n,None];print(a,f'{len(x)/SR:.2f}s puncak {abs(x).max():.2f}')
    A.append(y)
p.stdin.close();assert p.wait()==0
y=np.concatenate(A);m=abs(y).max();print('maks',m);y*=.92/max(.92,m);wavfile.write('t.wav',SR,(y*32767).astype('int16'))
subprocess.run('ffmpeg -v error -y -i t.mp4 -i t.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart Pilihan_Suara_Zombie_Jatuh.mp4'.split(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','Pilihan_Suara_Zombie_Jatuh.mp4','-filter_complex','[0:v]fps=10/9,scale=230:-1,tile=7x2[a];[0:a]aresample=16000,showspectrumpic=s=1610x300:legend=0[b];[a][b]vstack','-frames:v','1','c.png'])
