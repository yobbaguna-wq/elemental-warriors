import lib
from lib import *
import cv2
from scipy import ndimage as nd
from PIL import ImageDraw
W,H,AX,AY=460,400,210,360
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rad=np.pi/180
def ss(a,b,v):
  t=np.clip((v-a)/(b-a),0,1);return t*t*(3-2*t)
def pre(im):
  a=np.array(im).astype(np.float32);a[...,:3]*=a[...,3:]/255;return a
def rgba(a):
  o=a.copy();al=np.maximum(o[...,3:],1);o[...,:3]=o[...,:3]*255/al;return Image.fromarray(np.clip(o,0,255).astype(np.uint8))
def rot(px,py,cx,cy,th):
  c,s=np.cos(th),np.sin(th);dx,dy=px-cx,py-cy
  return dx*c-dy*s-dx,dx*s+dy*c-dy
U='/mnt/user-data/uploads/'
CFG=dict(
 a=dict(nm='BERUANG ES',ar='es',spd0=2.6,spd=2.9,kaki=17.7,amp=1),
 n=dict(nm='NAGA API',ar='api',spd0=3.0,spd=3.0,kaki=17.5,amp=.75,sk=.283,f='a8a4e086',tx=1310,hair=1.7),
 s=dict(nm='SINGA TANAH',ar='tanah',spd0=2.6,spd=2.8,kaki=16.7,amp=.7,sk=.24,f='47b8fa18',tx=1305),
 p=dict(nm='PEGASUS UDARA',ar='angin',spd0=3.4,spd=3.4,kaki=19.,amp=.95,sk=.25,f='89a22390',tx=1315,hair=1.5),
 k=dict(nm='KERA KAYU',ar='kayu',spd0=3.4,spd=3.4,kaki=18.3,amp=.95,sk=.252,f='9da23e1d',tx=1315,mag=1),
 c=dict(nm='CHEETAH PETIR',ar='petir',spd0=4.0,spd=4.0,kaki=17.3,amp=.75,sk=.254,f='f95bd5c4',tx=1315,cape=1))
def kunci(p,box=None,mag=0):
  a=np.array(Image.open(p).convert('RGB')).astype(np.float32)
  if box:a=a[:,box[0]:box[1]]
  r,g,b=a[...,0],a[...,1],a[...,2]
  gr=((np.minimum(r,b)>150)&(np.minimum(r,b)-g>90)&(abs(r-b)<70)) if mag else((g>150)&(g-np.maximum(r,b)>70))
  l,n=nd.label(gr);sz=nd.sum(gr,l,range(1,n+1));big=np.isin(l,[i+1 for i,z in enumerate(sz) if z>60])
  kc=gr&~big
  if kc.any():
    idx=nd.distance_transform_edt(gr,return_distances=False,return_indices=True);a[kc]=a[idx[0][kc],idx[1][kc]]
  al=np.where(nd.binary_dilation(big),0,1).astype(np.float32);tepi=nd.binary_dilation(big,iterations=4)
  if mag:
    m=a[...,1]+12
    for q in(0,2):a[...,q]=np.where(tepi&(np.minimum(a[...,0],a[...,2])>a[...,1]+12),np.minimum(a[...,q],m),a[...,q])
  else:a[...,1]=np.where(tepi,np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])+12),a[...,1])
  l,n=nd.label(al>0);sz=nd.sum(al,l,range(1,n+1));al[np.isin(l,[i+1 for i,z in enumerate(sz) if z<400])]=0
  return np.dstack([a*al[...,None],al*255]).astype(np.float32)
def taruhk(o,sk,ax,ay):
  h,w=o.shape[:2];o=cv2.resize(o,(round(w*sk),round(h*sk)),interpolation=cv2.INTER_AREA)
  return np.clip(cv2.warpAffine(o,np.float32([[1,0,AX-ax*sk],[0,1,AY-ay*sk]]),(W,H),flags=cv2.INTER_LINEAR),0,255)
def skala(o,ref,rng=np.arange(.17,.31,.004)):  # ref: gambar lari/diam premul; cocokkan kepala
  best=None;t=ref[...,:3].astype(np.float32)/255
  a_=ref[...,3];ys=np.where(a_.any(1))[0]
  for s_ in rng:
    b=cv2.resize(o,None,fx=s_,fy=s_,interpolation=cv2.INTER_AREA)[...,:3]/255
    r=cv2.matchTemplate(b.astype(np.float32),t,cv2.TM_CCOEFF_NORMED,mask=np.repeat((a_>128)[...,None],3,2).astype(np.float32));r[~np.isfinite(r)]=-1
    if best is None or r.max()>best[0]:best=(float(r.max()),round(float(s_),3))
  return best
class Hero:
  def __init__(h,k):
    h.k=k;h.c=CFG[k];h.M=meta('hero_'+k);h.im=Image.open(glob.glob(R+f'a/img/hero_{k}-*.webp')[0]).convert('RGBA')
    h.RUN=[pre(h.fr('run',i)) for i in range(18)];h.IDL=[pre(h.fr('idle',i)) for i in range(16)]
    # naik-turun badan: cocokkan kepala tiap gambar
    f0=h.RUN[0];y0=int(np.where(f0[...,3].any(1))[0][0]);t=f0[y0:y0+60,205:250];h.DY=[]
    for a in h.RUN:
      e=[(np.abs(a[y0+d:y0+60+d,205:250]-t).mean(),d) for d in range(-4,20)];h.DY.append(min(e)[1])
    if k=='a':
      import tubuh,gbaru
      def g(a):
        o=np.zeros((H,W,4),np.float32);o[90:390,40:400]=a;return o
      h.CUT=[(g(x),g(y)) for x,y in tubuh.CUT];h.DY=tubuh.DY
      h.REM,h.PUT=g(gbaru.REM),g(gbaru.PUT);o=kunci(U+'b09dddc7-image.png')
      s_=(0,.205);h.LINK=taruhk(o,s_[1],715,940)
    else:
      w=Image.open(U+h.c['f']+'-image.png').width;z=w/1774
      L=kunci(U+h.c['f']+'-image.png',(0,round(870*z)),h.c.get('mag',0));Rr=kunci(U+h.c['f']+'-image.png',(round(870*z),w),h.c.get('mag',0))
      y=y0
      s1=skala(L,h.RUN[0][y:y+52,212:252]);s2=skala(L,h.IDL[0][155:240,190:245]);h.sk=(s1,s2);print(k,w,'skala',s1,s2,'dy',h.DY)
      sk=h.c.get('sk',s2[1]);
      def kaki(o):
        r=np.where((o[...,3]>200).sum(1)>20)[0].max();c=np.where((o[r-40:r+1,:,3]>200).any(0))[0];return r,c.min(),c.max()
      r,c0,c1=kaki(L);h.REM=taruhk(L,sk,c0+.375*(c1-c0),r+1)
      r,_,_=kaki(Rr);h.PUT=taruhk(Rr,sk,h.c['tx']*z-round(870*z),r+1)
  def fr(h,an,i):
    f=h.M[an][i];c=h.im.crop((f[0],f[1],f[0]+f[2],f[1]+f[3]));o=Image.new('RGBA',(W,H));o.paste(c,(int(AX-f[4]),int(AY-f[5])));return o
  def medan(h,px,py,dy,lean,roll,hair,coat,shear):
    y=py-dy-90;px=px-40;w=1-ss(128,178,y)
    X,Y=rot(px,y,172,172,(lean+roll)*rad);X,Y=X*w,Y*w
    hw=(1-ss(108,122,y))*(1-ss(212,232,px));hx,hy=rot(px,y,183,116,-(lean+roll)*.75*rad);X=X+hx*hw;Y=Y+hy*hw
    r=(1-ss(100,116,y))*(1-ss(158,192,px));q=h.c.get('hair',1);Y=Y+q*hair*r;X=X+hair*.35*r
    c=ss(172,212,y)*(1-ss(218,232,y))*ss(100,122,px)*(1-ss(158,180,px));X=X+coat*c;Y=Y-abs(coat)*.35*c
    if h.c.get('cape'):
      c=ss(112,150,y)*(1-ss(178,196,y))*(1-ss(130,165,px));X=X+coat*.8*c;Y=Y-coat*.9*c
    return X+shear*ss(190,264,py-90),Y
  def warp(h,a,**k):
    X,Y=h.medan(xx,yy,**k);return np.clip(cv2.remap(a,(xx-X).astype(np.float32),(yy-Y).astype(np.float32),cv2.INTER_CUBIC,borderValue=0),0,255)
  def lari(h,i,sub,shear=0,lean0=0,k=1):
    k*=h.c['amp'];ph=(i+sub)/18*2*np.pi;dy=h.DY[i]
    n=dict(dy=dy,lean=lean0+k*1.8*np.sin(2*ph+.6),roll=k*2.6*np.sin(ph),hair=k*3.6*np.sin(2*ph-1.0),coat=k*4.5*np.sin(2*ph-1.6),shear=shear)
    if h.k!='a':return h.warp(h.RUN[i],**n)
    b=h.warp(h.CUT[i][0],**n);sw=7*np.sin(ph-.5)+2.5*np.sin(2*ph-1.2);sw*=k;cx,cy=176.,244.+dy
    X,Y=h.medan(np.float32(cx),np.float32(cy),**{**n,'shear':0});m=cv2.getRotationMatrix2D((cx,cy),-(sw+lean0*.8),1);m[0,2]+=float(X);m[1,2]+=float(Y)
    s_=np.clip(cv2.warpAffine(h.CUT[i][1],m,(W,H),flags=cv2.INTER_CUBIC),0,255);return np.clip(s_+b*(1-s_[...,3:]/255),0,255)
  def pose(h,a,lean=0,hair=0,coat=0):return h.warp(a,dy=0,lean=lean,roll=0,hair=hair,coat=coat,shear=0)
