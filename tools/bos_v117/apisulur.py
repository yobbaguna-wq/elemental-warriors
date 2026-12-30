# v117: api hitam di kaki Jenderal (jenkaki), semburan api hitam (jenapi baru), dan sulur melilit Raja (rajalilit).
# Bentuk api diadaptasi dari "Shadow flames" & "Shadow tendrils" patch-gg/pixelfx (MIT). Hasil: /tmp/ew/vk_*.png
import numpy as np,cv2
from PIL import Image
PI2=2*np.pi;Q=2                       # Q = supersampling di atas ukuran 2x
def simpan(n,fr,kol):
  h,w=fr[0].shape[:2];b=(len(fr)+kol-1)//kol;O=np.zeros((b*h,kol*w,4),np.float32)
  for i,f in enumerate(fr):O[i//kol*h:i//kol*h+h,i%kol*w:i%kol*w+w]=f
  a=np.maximum(O[...,3:],1);O[...,:3]=np.minimum(255,O[...,:3]*255/a);im=Image.fromarray(O.clip(0,255).astype(np.uint8));im.save(f'/tmp/ew/vk_{n}.png');print(n,im.size,(w,h),len(fr))
def timpa(dst,m,rgb):                  # m 0..1, rgb (H,W,3) atau warna; premultiplied
  m=m[...,None];dst[...,:3]=dst[...,:3]*(1-m)+np.asarray(rgb,np.float32)*m;dst[...,3:]=dst[...,3:]*(1-m)+255*m
def kecil(o,w,h):return cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA)
BIRU=dict(kulit=(150,215,250),tepi=(52,122,232),dalam=(18,40,124),inti=(7,5,13),glow=(37,96,217))
UNGU=dict(kulit=(226,205,255),tepi=(132,74,240),dalam=(50,22,120),inti=(8,4,16),glow=(96,44,210))
def isi(o,mask,P,t0=1.6,t1=4.2,t2=8.5,arah=None,pudar=None):   # warnai topeng menurut jarak dari tepi: kulit terang tipis -> biru -> gelap -> hitam
  d=cv2.distanceTransform((mask>.5).astype(np.uint8),cv2.DIST_L2,5)/Q
  if arah is not None:d=d+arah
  c=np.zeros(mask.shape+(3,),np.float32)+np.float32(P['inti'])
  for lim,k in((t2,'dalam'),(t1,'tepi'),(t0,'kulit')):c[d<lim]=P[k]
  timpa(o,cv2.GaussianBlur(mask,(0,0),.6*Q/2)*(1 if pudar is None else pudar),cv2.GaussianBlur(c,(0,0),.5*Q))
def lidah(W,H,x0,y0,h,w,t,s,condong=0):   # satu lidah api: gelombang merambat naik, ujung meliuk; t 0..1 berputar mulus
  h*=1+.13*np.sin(PI2*(t+s*.37))+.07*np.sin(PI2*(2*t+s*.71));n=48;u=np.linspace(0,1,n)
  cx=x0+condong*u*h+w*(.55*np.sin(PI2*(u*.9-t+s*.13))*u+.35*np.sin(PI2*(u*1.7-2*t+s*.53))*u**1.4)
  hb=w*(np.minimum(1,(u+.16)/.34)**.8)*(1-u)**.78*(1+.2*np.sin(PI2*(u*1.6-2*t+s*.29)))+.2
  y=y0-u*h;y[0]+=16*Q;p=np.concatenate([np.stack([cx-hb,y],1),np.stack([cx+hb,y],1)[::-1]])
  return p,(cx[-1],y[-1])
def poli(W,H,ps):
  m=np.zeros((H,W),np.uint8)
  for p in ps:cv2.fillPoly(m,[np.round(p*16).astype(np.int32)],255,cv2.LINE_AA,4)
  return m.astype(np.float32)/255
def lick(m,x,y,r,lean):                # percikan yang lepas dari ujung
  a=np.linspace(0,PI2,14);k=np.stack([x+np.cos(a)*r*.55+lean*(np.sin(a)<0)*r*.6,y+np.sin(a)*r*np.where(np.sin(a)<0,1.9,.9)],1);return k
def api(W,H,L,t,P,rng):
  """L daftar [x,y0,tinggi,lebar,seed]. Semua lidah disatukan jadi satu massa hitam; biru hanya di tepi luar + sedikit urat gelap di dalam"""
  o=np.zeros((H,W,4),np.float32);yg=np.mgrid[0:H,0:W][0].astype(np.float32);U=np.zeros((H,W),np.float32);BW=U.copy();D=np.zeros((H,W),np.float32)
  for x,y0,h,w,s in L:
    p,tip=lidah(W,H,x,y0,h,w,t,s,(np.sin(s*1.7))*.16);ps=[p]
    q,_=lidah(W,H,x+(1 if np.sin(s*2.3)>0 else -1)*w*.95,y0,h*(.5+.12*np.sin(s*3)),w*.6,t,s*2.1,.24*np.sign(np.sin(s*2.3)));ps.append(q)
    f=(t*2+s*.31)%1;ps.append(lick(None,tip[0]+np.sin(f*5+s)*w*.5,tip[1]-f*h*.34-2*Q,w*.3*(1-f)+.3,np.sin(s)))
    m=poli(W,H,ps);b=np.clip(((y0-yg)/Q+9)/11,0,1);b=b*b*(3-2*b)
    # urat: tepi lidah ini di atas massa hitam, samar
    d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,3)/Q;D=np.where(m>.5,np.clip(1-np.abs(d-1.4)/1.6,0,1)*(U>.5),D)
    BW=np.maximum(BW,b*m);U=np.maximum(U,m)
  y1=max(q[1] for q in L);H0=max(q[2] for q in L);rel=np.clip((y1-yg)/H0,0,1.2)
  isi(o,U,P,.9,2.3,4.4,arah=.55-.75*rel,pudar=np.clip(BW,0,1))
  c=np.float32(P['dalam'])*1.15;v=(D*.75*np.clip(BW,0,1))[...,None];o[...,:3]=o[...,:3]*(1-v)+c*v
  g=cv2.GaussianBlur(U*(BW>.5),(0,0),5*Q)*.42;gl=np.clip(g*(1-o[...,3]/255),0,1)
  o[...,:3]+=np.float32(P['glow'])*gl[...,None];o[...,3]+=255*gl
  return o
# ---------- 1. cincin api di kaki Jenderal: 200x92 logis, dua lapis (belakang 16, depan 16)
def kaki():
  w,h=400,184;W,H=w*Q,h*Q;K=2*Q;cx,by=100*K,78*K;rx,ry=76*K,8.5*K;B=[];D=[];rng=np.random.default_rng(3)
  def daf(depan):
    n=11;L=[]
    for i in range(n):
      a=np.pi*(i+.5+.25*np.sin(i*2.7))/n;x=cx+np.cos(a)*rx;y=by+(np.sin(a)*ry if depan else -np.sin(a)*ry);tg=(35 if depan else 47)+[8,-8,4,11,-6,6,-9,10,-3,5][(i*3+depan)%10]
      L.append((x,y,tg*K,(12.5+2.2*np.sin(i*1.9))*K,i*1.37+depan*5.1+1))
    return sorted(L,key=lambda q:q[1])
  Lb,Ld=daf(0),daf(1)
  for i in range(16):
    B.append(kecil(api(W,H,Lb,i/16,BIRU,rng),w,h));D.append(kecil(api(W,H,Ld,i/16,BIRU,rng),w,h))
  simpan('jenkaki',B+D,4)
# ---------- 2. semburan api hitam untuk serangan (pengganti sulur jenapi), 256 px, pangkal di y=222
def semburan():
  W=H=256*Q;L=[(128*Q+x*Q,(220+y)*Q,t*Q,w*Q,s) for x,y,t,w,s in[(-44,-3,96,19,1.2),(42,-3,108,20,2.9),(-20,-1,150,24,4.1),(22,0,138,23,5.3),(-58,1,60,14,6.6),(57,1,64,14,7.7),(0,2,118,24,8.4)]]
  F=[]
  for i in range(16):F.append(kecil(api(W,H,L,i/16,BIRU,None),256,256))
  simpan('jenapi',F,4)
# ---------- 3. sulur melilit Raja: dua sulur heliks + sulur tanah di depan, 230x176 logis, lapis belakang 16 + depan 16
def lilit():
  w,h=460,352;W,H=w*Q,h*Q;K=2*Q;cx,by=115*K,160*K;B=[];D=[]
  def bulat(pts,ws):
    m=np.zeros((H,W),np.uint8)
    for (x,y),r in zip(pts,ws):
      if r>.3:cv2.circle(m,(int(x*16),int(y*16)),int(r*16),255,-1,cv2.LINE_AA,4)
    return m
  def garis(o,pts,ws,luas=None,y0=None):   # hitam bertepi ungu; luas = garis yang dipanjangkan supaya sambungan tidak bertepi
    m=bulat(pts,ws);p=None
    if luas is not None:p=m.astype(np.float32)/255;isi(o,bulat(*luas).astype(np.float32)/255,UNGU,1.1,2.8,4.6,pudar=p)
    else:
      if y0 is not None:p=np.clip(((y0-np.mgrid[0:H,0:W][0])/K+1)/7,0,1).astype(np.float32)
      isi(o,m.astype(np.float32)/255,UNGU,1.1,2.8,4.6,pudar=p)
      if p is not None:m=(m*p).astype(np.uint8)
    return m
  def heliks(ph,t):
    n=420;u=np.linspace(0,1,n);a=PI2*(1.35*u-t*.5)+ph;r=(86-26*u+4*np.sin(PI2*(u*2-t*2)+ph))*K
    x=cx+np.cos(a)*r;y=by-(3+116*u**.95)*K+np.sin(a)*(9-2*u)*K+3*K*np.sin(PI2*(u*3-t*1)+ph)
    teb=(7.2*np.minimum(1,u/.06+.2)*(1-u)**.85+.35)*K*(1+.16*np.sin(u*34-PI2*t*2))*(1+.13*np.sin(a))
    return np.stack([x,y],1),teb,np.sin(a)
  for i in range(16):
    t=i/16;ob=np.zeros((H,W,4),np.float32);od=np.zeros((H,W,4),np.float32);gb=np.zeros((H,W),np.float32);gd=gb.copy()
    for ph in(0,np.pi):
      # satu putaran atlas = setengah putaran; kedua sulur bertukar tempat, jadi mulus
      p,b,z=heliks(ph,t);dep=z>0;n_=len(p)
      for lap,o in((0,ob),(1,od)):
        pilih=np.convolve((dep==bool(lap)).astype(float),np.ones(3),'same')>0;idx=np.where(pilih)[0]
        for seg in np.split(idx,np.where(np.diff(idx)>1)[0]+1):
          if len(seg)>2:
            ex=np.arange(max(0,seg[0]-16),min(n_,seg[-1]+17));m=garis(o,p[seg],b[seg],(p[ex],b[ex]));G=gd if lap else gb;G[:]=np.maximum(G,m/255.)
            # duri kecil di sepanjang sulur
            for j in seg[::34]:
              if b[j]<2.2*K or j+1>=len(p) or j==0:continue
              T=p[min(j+2,len(p)-1)]-p[j-1];T/=np.hypot(*T)+1e-6;N=np.array([T[1],-T[0]])*(1 if (j//34)%2 else -1);pu=p[j]+N*b[j]*.7
              s=np.linspace(0,1,12);garis(o,pu+np.outer(s*8*K*.8,N*.75+T*.75*s[-1]),(1-s)*1.9*K+.2)
    # sulur tanah pendek di depan, ujungnya melengkung
    for j,(dx,tg,ln) in enumerate([(-80,84,-.34),(-62,56,.4),(-38,44,-.42),(-10,31,.45),(16,34,-.42),(42,46,.42),(64,60,-.36),(82,90,.32)]):
      n=60;u=np.linspace(0,1,n);x0=cx+dx*K;y0=by+(9*np.sqrt(max(0,1-(dx/86)**2)))*K
      tt=PI2*t+j*1.9;x=x0+K*tg*(ln*u**2*.75+.12*np.sin(tt)*u+.1*np.sin(PI2*u*1.1-tt)*u);y=y0-K*tg*u*(1-.12*u*u)*(1+.06*np.sin(tt))
      m=garis(od,np.stack([x,y],1),((5.2+tg*.045)*(1-u)**.9*(1+.7*np.exp(-u*9))+.25)*K,y0=y0+2*K);gd=np.maximum(gd,m/255.)
    for o,G in((ob,gb),(od,gd)):
      g=cv2.GaussianBlur(G,(0,0),4*K/2)*.55*(1-o[...,3]/255);o[...,:3]+=np.float32(UNGU['glow'])*g[...,None];o[...,3]+=255*g
    B.append(kecil(ob,w,h));D.append(kecil(od,w,h))
  simpan('rajalilit',B+D,4)
if __name__=='__main__':
  import sys;kaki();semburan();len(sys.argv)<2 and lilit()
