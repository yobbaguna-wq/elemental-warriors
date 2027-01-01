import numpy as np,subprocess,glob
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000;r=np.random.default_rng(7)
N=lambda d:r.standard_normal(int(d*SR));T=lambda d:np.arange(int(d*SR))/SR
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x);lp=lambda x,a,o=2:sosfilt(butter(o,a,fs=SR,output='sos'),x)
nm=lambda x:x/np.abs(x).max()
def add(o,x,at,g=1.):
    i=int(at*SR);x=x[:max(0,len(o)-i)];o[i:i+len(x)]+=x*g
# resep tulang yang sama dengan video suara gabungan (dinilai bagus oleh pengguna)
def bone(f,dec):
    t=T(dec*8+.01);x=sum(a*np.sin(2*np.pi*f*m*t+r.random()*6)*np.exp(-t/(dec/m**.7)) for m,a in((1,1),(1.47,.6),(2.09,.5),(2.76,.35),(3.9,.15)))
    c=bp(N(len(t)/SR+.001)[:len(t)],1500,9000)*np.exp(-t/.0015);return nm(nm(x)+.5*nm(c))
def skull():
    o=np.zeros(int(.25*SR));add(o,bone(480,.026),0);add(o,bone(760,.018),0,.6);return nm(o)
def teeth(n,gap):
    o=np.zeros(int((n*gap+.2)*SR))
    for i in range(n):add(o,bone(r.uniform(1900,2500),.006),i*gap*r.uniform(.93,1.07),r.uniform(.6,1))
    return nm(o)
def langkah(f):
    o=np.zeros(int(.22*SR));t=T(.1);add(o,nm(lp(N(.1),420)*np.exp(-t/.022)),0,.8);add(o,bone(f,.01),.012,.5);add(o,bone(f*1.5,.006),.05,.25);return nm(o)
def ayun():
    d=.26;t=T(d);p=t/d;n=N(d);e=np.sin(np.pi*p**.7)**2
    a=bp(n,900,2600)*np.exp(-((p-.35)/.22)**2)+.8*bp(n,2400,6000)*np.exp(-((p-.55)/.18)**2);x=nm(a*e)
    m=sum(np.sin(2*np.pi*f*t)*a for f,a in((2310,1),(3470,.6),(5120,.3)))*np.exp(-np.abs(p-.5)/.16);return nm(x+.10*nm(m))
def sakit():
    o=np.zeros(int(.3*SR));add(o,bone(560,.022),0,1)
    for i in range(6):add(o,bone(r.uniform(900,2100),.009),.03+i*.028*r.uniform(.8,1.2),.55*.8**i)
    return nm(o)
B={'tl_jalan1':langkah(1150),'tl_jalan2':langkah(980),'tl_siap':teeth(4,.055),'tl_ayun':ayun(),'tl_sakit':sakit(),'tl_kepala':skull()}
for i,f in enumerate((860,1130,1440)):B[f'tl_jatuh{i+1}']=np.pad(bone(f,.018),(0,2000))
def load(n):
    f=glob.glob(f'/home/claude/elemental-warriors/a/snd/{n}-*.mp3')[0];return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
def lou(x):
    x=np.pad(x,(0,9600));y=bp(x,200,6000);w=int(.1*SR);return 10*np.log10(np.convolve(y**2,np.ones(w)/w,'valid').max()+1e-12)
ref=lou(load('x_tulang')*1.6);tg={'tl_jalan1':-21,'tl_jalan2':-21,'tl_siap':-11,'tl_ayun':-7,'tl_sakit':-7,'tl_kepala':-3,'tl_jatuh1':-9,'tl_jatuh2':-9,'tl_jatuh3':-9}
V={}
for k,x in B.items():
    wavfile.write(f'uji/snd/{k}.wav',SR,(x*.89*32767).astype('int16'));V['x_'+k]=round(float(10**((ref+tg[k]-lou(x*.89))/20)),3)
print('ref',ref,V);import json;json.dump(V,open('xv.json','w'))
