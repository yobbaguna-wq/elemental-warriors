from lib import *
import cv2, functools
from PIL import ImageDraw
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
DY=[0,4,8,9,9,9,6,3,0,0,4,8,9,9,9,6,3,0]
def ss(a,b,v):
  t=np.clip((v-a)/(b-a),0,1);return t*t*(3-2*t)
def pre(im):
  a=np.array(im).astype(np.float32);a[...,:3]*=a[...,3:]/255;return a
POL=[(98,158),(120,149),(137,146),(142,156),(139,167),(131,177),(114,184),(100,199),(91,216),(84,256),(50,256),(52,214),(78,176)]
RUN=[pre(fr('run',i)) for i in range(18)]
def mask(dy):
  m=Image.new('L',(W,H));ImageDraw.Draw(m).polygon([(x,y+dy) for x,y in POL],fill=255);return np.array(m).astype(np.float32)[...,None]/255
def potong(i):
  m=mask(DY[i]);d=cv2.dilate(m[...,0],np.ones((19,19)))
  b=RUN[i]*(1-m);n,l,st,_=cv2.connectedComponentsWithStats((b[...,3]>12).astype(np.uint8))
  for q in range(1,n):
    p=l==q
    if st[q,4]<1500 and (d[p]>0).mean()>.7:m[cv2.dilate(p.astype(np.uint8),np.ones((3,3)))>0]=1
  b=RUN[i]*(1-m);b[(b[...,3]<=12)&(d>0)]=0
  return b,RUN[i]*m
CUT=[potong(i) for i in range(18)]
def cocok(i,T):  # golok utuh dari gambar lain ditempel tepat di atas golok gambar i
  best=None;m0=T[...,3]>200
  for an in np.arange(-10,10.1,1):
    M_=cv2.getRotationMatrix2D((136,154+DY[13]),an,1);t=cv2.warpAffine(T,M_,(W,H));m=(t[...,3]>200)
    for dy in range(-10,6):
      for dx in range(-6,12):
        r=np.roll(RUN[i],(-dy,-dx),(0,1));e=np.abs(r[m][:,:3]-t[m][:,:3]).mean()
        if best is None or e<best[0]:best=(e,an,dx,dy)
  e,an,dx,dy=best;M_=cv2.getRotationMatrix2D((136,154+DY[13]),an,1);M_[0,2]+=dx;M_[1,2]+=dy
  t=np.clip(cv2.warpAffine(T,M_,(W,H),flags=cv2.INTER_CUBIC),0,255);k=cv2.dilate((t[...,3]>40).astype(np.uint8),np.ones((3,3)))[...,None]
  b=RUN[i]*(1-k);n,l,st,_=cv2.connectedComponentsWithStats((b[...,3]>12).astype(np.uint8));near=cv2.dilate(k[...,0],np.ones((13,13)))>0
  for q in range(1,n):
    p=l==q
    if st[q,4]<400 and near[p].mean()>.7:b[p]=0
  print('golok',i,best);return b,t
for _i in(9,10,11,12):CUT[_i]=cocok(_i,CUT[13][1])
_s=CUT[8][1];_n,_l,_st,_=cv2.connectedComponentsWithStats((_s[...,3]>12).astype(np.uint8))
for _q in range(1,_n):
  if _st[_q,4]<300:_s[_l==_q]=0
_z=(_s[...,2]<95)&(yy>205)&(xx>86);_s[_z]=0
def rot(px,py,cx,cy,th):  # perpindahan akibat putaran kecil; th>0 = condong ke depan
  c,s=np.cos(th),np.sin(th);dx,dy=px-cx,py-cy
  return dx*c-dy*s-dx,dx*s+dy*c-dy
rad=np.pi/180
def medan(px,py,dy,lean,roll,hair,coat,shear,headk=.75):
  y=py-dy
  w=1-ss(128,178,y)
  X,Y=rot(px,py,172,172+dy,(lean+roll)*rad);X,Y=X*w,Y*w
  hw=1-ss(108,122,y);hx,hy=rot(px,py,183,116+dy,-(lean+roll)*headk*rad);X=X+hx*hw;Y=Y+hy*hw
  r=(1-ss(100,116,y))*(1-ss(158,192,px));Y=Y+hair*r;X=X+hair*.35*r
  c=ss(172,212,y)*(1-ss(218,232,y))*ss(112,126,px)*(1-ss(158,180,px));X=X+coat*c;Y=Y-abs(coat)*.35*c
  X=X+shear*ss(190,264,py)
  return X,Y
def warp(a,**k):
  X,Y=medan(xx,yy,**k);return cv2.remap(a,(xx-X).astype(np.float32),(yy-Y).astype(np.float32),cv2.INTER_CUBIC,borderValue=0)
def lari(i,sub,shear=0,lean0=0,swing0=0,k=1):
  ph=(i+sub)/18*2*np.pi;dy=DY[i]
  n=dict(dy=dy,lean=lean0+k*1.8*np.sin(2*ph+.6),roll=k*2.6*np.sin(ph),hair=k*3.6*np.sin(2*ph-1.0),coat=k*4.5*np.sin(2*ph-1.6),shear=shear)
  b=warp(CUT[i][0],**n)
  sw=swing0+k*(7*np.sin(ph-.5)+2.5*np.sin(2*ph-1.2))
  cx,cy=136.,154.+dy
  X,Y=medan(np.float32(cx),np.float32(cy),**{**n,'shear':0})
  m=cv2.getRotationMatrix2D((cx,cy),-(sw+lean0*.8),1);m[0,2]+=float(X);m[1,2]+=float(Y)
  s=cv2.warpAffine(CUT[i][1],m,(W,H),flags=cv2.INTER_CUBIC)
  s=np.clip(s,0,255);return np.clip(s+b*(1-s[...,3:]/255),0,255)
IDL=[pre(fr('idle',i)) for i in range(16)]
A1=pre(fr('atk1',0))
def pose(a,lean=0,hair=0,coat=0):
  return warp(a,dy=0,lean=lean,roll=0,hair=hair,coat=coat,shear=0)
def rgba(a):
  o=a.copy();al=np.maximum(o[...,3:],1);o[...,:3]=o[...,:3]*255/al;return Image.fromarray(np.clip(o,0,255).astype(np.uint8))
