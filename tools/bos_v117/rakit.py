# v117: rakit atlas 2x kedua bos dari 12 pose per bos (bos32/pose.pkl hasil potong.py) -> /tmp/ew/boss.png|json, raja.png|json
import pickle,cv2,json,os,numpy as np
from PIL import Image
from scipy import ndimage as nd
os.makedirs('/tmp/ew',exist_ok=True)
P=pickle.load(open('/tmp/pose_bos.pkl','rb'))
W,H,AX,AY=1000,640,520,560
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);PI=np.pi
def ss(a,b,v):
  t=np.clip((v-a)/(b-a),0,1);return t*t*(3-2*t)
# nama pose: (lembar, petak, titik tengah x & tanah y di lembar asli, skala samakan kepala). kotak = pojok kiri atas potongan di lembar asli
J=dict(k=186/521*2,rona=205,p=dict(
 diri=(0,0,315,560,1,41,40),jalA=(0,1,945,551,1.04,594,92),jalB=(0,2,345,1167,1.04,16,685),luka=(0,3,1010,1163,1.02,621,686),
 ancang=(1,0,280,535,1.09,79,66),tebas=(1,1,1000,535,1.09,535,130),akhir=(1,2,385,1174,1.09,28,774),angkat=(1,3,865,1184,1.07,680,640),
 hantam=(2,0,400,536,1.05,12,156),bangkit=(2,1,1030,536,1.05,647,111),lutut=(2,2,330,1143,1.05,118,638),tumbang=(2,3,985,1130,1.05,627,926)))
K=dict(k=182/556*2,rona=None,p=dict(
 diri=(0,0,250,570,1,57,18),jalA=(0,1,915,570,1,697,34),jalB=(0,2,278,1208,1,91,651),luka=(0,3,965,1209,1.02,686,653),
 ancang=(1,0,325,522,1.09,89,52),tebas=(1,1,945,520,1.09,618,90),akhir=(1,2,345,1157,1.1,45,723),panggil=(1,3,880,1160,1.09,646,613),
 jurus=(2,0,286,553,1.05,41,38),perintah=(2,1,940,553,1.08,639,81),lutut=(2,2,280,1106,1.04,44,741),tumbang=(2,3,980,1102,1.04,582,915)))
def muat(k,C):
  O={}
  for n,(i,j,cx,gy,s,x0,y0) in C['p'].items():
    o=P[k][i][j].copy()
    if C['rona']:   # samakan rona api biru di semua lembar
      a=np.maximum(o[...,3:],1);rgb=np.clip(o[...,:3]*255/a,0,255).astype(np.uint8);h=cv2.cvtColor(rgb,cv2.COLOR_RGB2HSV_FULL).astype(np.float32);d=h[...,0]*360/255
      m=(d>175)&(d<235)&(h[...,1]>90)&(h[...,2]>110);med=np.median(d[m]);h[...,0]=np.where(m,np.clip(d+(C['rona']-med),180,232)*255/360,h[...,0])
      z=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2RGB_FULL).astype(np.float32);o[...,:3]=np.where(m[...,None],z*a/255,o[...,:3]);print(k,n,'rona',round(float(med)))
    q=C['k']*s;hh,ww=o.shape[:2]
    if q<1:o=cv2.GaussianBlur(o,(0,0),.28/q)   # kecilkan tanpa bergerigi
    M=np.float32([[q,0,AX-(cx-x0)*q],[0,q,AY-(gy-y0)*q]]);u=np.clip(cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_CUBIC),0,255)
    # peta kain merah/jubah di belakang badan, jambul, dan api bahu
    a=np.maximum(u[...,3:],1);c=u[...,:3]*255/a;r,g,b=c[...,0],c[...,1],c[...,2];ada=u[...,3]>60
    kain=ada&(r>g*1.9+15)&(r>b*1.25);api=ada&(b>150)&(b>r*1.8)
    l,nn=nd.label(api);sz=nd.sum(api,l,range(1,nn+1));api=np.isin(l,[i+1 for i,z in enumerate(sz) if z>140]) if nn else api
    if k=='raja':kain=ada&(xx>AX+55)
    O[n]=(u,cv2.GaussianBlur(nd.binary_dilation(kain,iterations=2).astype(np.float32),(0,0),7),cv2.GaussianBlur(nd.binary_dilation(api,iterations=3).astype(np.float32),(0,0),3) if k=='boss' else np.zeros((H,W),np.float32))
  return O
def lipat(P_,napas=0,condong=0,kain=0,f=0,api=0,geser=0,naik=0,kaki=1,kx=0,pin=150,tekan=0):
  """napas px naik di bahu, condong px di kepala (kiri +), kain/api goyangan, kaki = skala lebar langkah, kx = geser telapak, pin = tinggi pinggul"""
  u,mk,ma=P_;t=AY-yy                         # tinggi dari tanah
  at=ss(pin*.55,pin*1.7,t);X=np.zeros_like(xx);Y=np.zeros_like(xx)
  Y-=napas*at;X-=condong*ss(20,330,t)*np.clip(t/330,0,1.2)
  jx=np.clip((xx-AX)/190,0,1.6)**1.3         # makin jauh ke belakang makin berayun
  X+=kain*mk*jx*np.sin(f-jx*2.2)*.7;Y+=kain*mk*jx*np.sin(f-jx*2.2+1)
  X+=api*ma*np.sin(f*2+yy*.09);Y+=api*ma*.8*np.sin(f*2+1.3)
  bw=1-ss(10,pin,t)
  X+=kx*bw
  if kaki!=1:X+=(xx-AX)*(kaki-1)*(1-ss(pin*.25,pin*1.05,t))
  if tekan:Y+=t*tekan
  X+=geser;Y-=naik
  return np.clip(cv2.remap(u,xx-X.astype(np.float32),yy-Y.astype(np.float32),cv2.INTER_CUBIC,borderValue=0),0,255)
def rgba(a):
  al=np.maximum(a[...,3:],1);o=a.copy();o[...,:3]=np.minimum(255,o[...,:3]*255/al);o[o[...,3]<10]=0;return Image.fromarray(np.clip(o,0,255).astype(np.uint8))
def gerak(k,O):
  L=lambda n,**q:lipat(O[n],**q);J_=k=='boss';kn=9 if J_ else 7;G={}
  G['idle']=[L('diri',napas=3.2*(1-np.cos(f))/2,kain=kn*.7,f=f,api=2.4) for f in np.arange(8)/8*2*PI]
  # satu langkah = 8 gambar: tumit mendarat -> badan lewat di atas kaki -> kaki berikutnya maju (kedua kaki kembar, jadi A bergantian terbaca kiri/kanan)
  w=[('jalA',1,0,0),('jalA',.86,0,2.5),('jalA',.72,0,4.5),('jalB',1,-17,1),('jalB',1,0,3),('jalB',1,17,1),('jalA',.76,0,4.5),('jalA',.9,0,2)]
  G['walk']=[L(n,kaki=s,kx=x,naik=n_,kain=kn,f=i/8*2*PI,api=2.4,condong=2*np.sin(i/8*2*PI)) for i,(n,s,x,n_) in enumerate(w)]
  if J_:
    G['sweep']=[L('ancang',condong=8,kain=5,f=0,api=2),L('ancang',condong=-9,geser=5,kain=8,f=2,api=2),L('tebas',geser=10,condong=-4,kain=10,f=1,api=2),L('tebas',geser=-4,condong=5,kain=10,f=2.6,api=2),L('akhir',condong=5,kain=9,f=3.4,api=2),L('akhir',condong=-3,kain=7,f=5,api=2)]
    G['smash']=[L('angkat',condong=5,kain=6,f=0,api=2),L('angkat',condong=-9,napas=4,kain=8,f=1.6,api=2),L('angkat',condong=14,napas=5,kain=10,f=2.8,api=2),L('hantam',tekan=.03,geser=-5,kain=12,f=1,api=2),L('hantam',kain=10,f=2.6,api=2),L('bangkit',kain=8,f=4,api=2)]
  else:
    G['sweep']=[L('ancang',condong=8,kain=5,f=0),L('ancang',condong=-3,kain=7,f=1.4),L('ancang',condong=-11,geser=6,kain=8,f=2.6),L('tebas',geser=-5,condong=5,kain=10,f=1),L('tebas',geser=2,kain=9,f=2.8),L('akhir',condong=3,kain=8,f=4)]
    G['smash']=[L('panggil',condong=4,kain=6,f=0),L('panggil',napas=4,condong=-5,kain=8,f=1.5),L('jurus',napas=3,condong=-6,kain=8,f=2.6),L('perintah',geser=-6,condong=6,kain=10,f=1),L('perintah',kain=9,f=2.6),L('perintah',condong=-5,geser=3,kain=7,f=4.2)]
    G['cast']=[L('panggil',kain=7,f=1)]+[L('jurus',napas=3.5*(1-np.cos(f))/2,condong=-3*np.sin(f),kain=12,f=f) for f in np.arange(4)/4*2*PI]+[L('perintah',geser=-5,condong=5,kain=10,f=1)]
  G['hurt']=[L('luka',condong=8,kain=6,f=0,api=2),L('luka',condong=-6,geser=5,kain=9,f=2,api=2)]
  if J_:G['death']=[L('luka',condong=-4,kain=7,f=1),L('lutut',tekan=-.05,condong=-5,kain=6,f=0),L('lutut',kain=5,f=2),L('lutut',tekan=.03,condong=7,kain=5,f=3.4),L('lutut',tekan=.09,condong=20,kain=6,f=5),L('tumbang',naik=5,kain=7,f=1),L('tumbang')]
  else:G['death']=[L('akhir',condong=6,kain=6,f=0),L('lutut',tekan=-.05,kain=5,f=1),L('lutut',tekan=.04,condong=6,kain=5,f=3),L('tumbang')]
  return G
def atlas(k,G,tambah=None):
  sp=[];M={a:[None]*len(L) for a,L in G.items()}
  for a,L in G.items():
    for i,o in enumerate(L):
      im=rgba(o);b=im.getbbox();assert b[0]>0 and b[1]>0 and b[2]<W and b[3]<H,(k,a,i,b);sp.append((im.crop(b),a,i,AX-b[0],AY-b[1]))
  # susun rak: tinggi dulu
  MW=2040;x=y=rh=0;pos=[]
  sisa=sorted(sp,key=lambda q:-q[0].height)
  while sisa:
    j=next((n for n,q in enumerate(sisa) if x+q[0].width<=MW),None)
    if j is None:x=0;y+=rh+2;rh=0;continue
    q=sisa.pop(j);pos.append((q,x,y));rh=max(rh,q[0].height);x+=q[0].width+2
  im=Image.new('RGBA',(MW,y+rh))
  for q,x,y in pos:im.paste(q[0],(x,y));M[q[1]][q[2]]=[x,y,q[0].width,q[0].height,q[3],q[4]]
  M['hd']=2;im.save(f'/tmp/ew/{k}.png');json.dump(M,open(f'/tmp/ew/{k}.json','w'),separators=(',',':'));print(k,im.size,len(sp),'gambar');return im
if __name__=='__main__':
  for k,C in(('boss',J),('raja',K)):
    O=muat(k,C);G=gerak(k,O);atlas(k,G)
    n=max(map(len,G.values()));S=Image.new('RGB',(n*400,len(G)*256),(70,90,110))
    for r,(a,L) in enumerate(G.items()):
      for i,o in enumerate(L):
        im=rgba(o).resize((W//5*2,H//5*2),Image.LANCZOS);S.paste(im,(i*400,r*256),im)
        S.paste((255,220,90),(i*400+208,r*256+226,i*400+209,r*256+250));S.paste((255,220,90),(i*400,r*256+224,i*400+400,r*256+225))
    S.resize((n*250,len(G)*160)).save(f'/tmp/gerak_{k}.png')
