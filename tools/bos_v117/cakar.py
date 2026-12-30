# v117: lembar efek 4x4 @256 "cakar arwah" Raja Undead (hadap kanan) -> /tmp/ew/vk_cakar.png
import numpy as np,cv2
from PIL import Image
S=512;yy,xx=np.mgrid[0:S,0:S].astype(np.float32);O=np.zeros((1024,1024,4),np.uint8)
rng=np.random.default_rng(7)
def bising(s,sd):
  r=np.random.default_rng(sd).random((S//s+2,S//s+2)).astype(np.float32);return cv2.resize(r,(S,S),interpolation=cv2.INTER_CUBIC)
N=[bising(26,i)*.6+bising(11,i+40)*.4 for i in range(4)]
for k in range(16):
  inti=np.zeros((S,S),np.float32);gelap=np.zeros((S,S),np.float32)
  for j in range(4):                       # empat jari, busur dari kanan atas belakang ke depan bawah
    cx,cy=60+j*6,262;R=np.hypot((xx-cx),(yy-cy)*1.08);A=np.arctan2(yy-cy,xx-cx)
    r0=[338,290,240,188][j];a0,a1=-.86+j*.03,.82-j*.05
    maju=min(1,(k+1.2-j*.35)/4.6);ekor=np.clip((k-4.5-j*.2)/9,0,1)
    ujung=a0+(a1-a0)*(1-(1-max(0,maju))**2);u=(A-a0)/(a1-a0);v=(A-a0)/max(1e-3,ujung-a0)
    q=np.clip(v,0,1);b=np.clip(q**1.05*(1-q)**.8*2.05,0,1)
    lb=[24,29,25,17][j]*(1+.28*(N[(j+1)%4]-.5))*b*(1-ekor*.75)
    d=np.abs(R-r0-6*np.sin(A*5+j));m=np.clip((lb-d)/5,0,1)
    hilang=np.clip((N[j]*1.5+.55-ekor*2.1+u*.35)*2.2,0,1);m*=hilang
    inti=np.maximum(inti,m*np.clip(1-d/np.maximum(lb,1)*.9,0,1)**.7*(1-ekor*.55));gelap=np.maximum(gelap,np.clip((lb*1.75-d)/9,0,1)*hilang*(1-ekor*.6))
  pend=cv2.GaussianBlur(inti,(0,0),16)*1.1
  v=np.clip(inti*.98,0,1);C=np.dstack([np.interp(v,[0,.42,.78,1],c) for c in([34,122,190,255],[10,56,150,250],[66,232,255,255])])
  al=np.clip(np.maximum(gelap*.8,np.maximum(v*1.6,pend)),0,1);dasar=np.array([84,40,190],np.float32);w=np.clip(np.maximum(gelap,v*2),0,1)[...,None]
  f=np.dstack([C*w+dasar*(1-w),al*255]);f[...,:3]*=f[...,3:]/255;f=cv2.resize(f.astype(np.float32),(256,256),interpolation=cv2.INTER_AREA);f[...,:3]=f[...,:3]*255/np.maximum(f[...,3:],1)
  O[k//4*256:k//4*256+256,k%4*256:k%4*256+256]=np.clip(f,0,255)
Image.fromarray(O).save('/tmp/ew/vk_cakar.png');b=Image.new('RGBA',(1024,1024),(50,55,70,255));b.alpha_composite(Image.fromarray(O));b.convert('RGB').resize((640,640)).save('/tmp/cakar.png')
