import cv2
RNG=np.random.default_rng(5)
def noise(s,seed):
  r=np.random.default_rng(seed).random((256//s+2,256//s+2)).astype(np.float32);return cv2.resize(r,(256,256),interpolation=cv2.INTER_CUBIC)
N=[np.clip(noise(14,i)*.6+noise(7,i+50)*.4,0,1) for i in range(16)]
CR=np.array([[12,20,74],[37,84,204],[58,132,230],[106,188,242],[195,243,251]],np.float32);CP=[0,.25,.5,.75,1]
def ramp(v):return np.dstack([np.interp(v,CP,CR[:,c]) for c in range(3)])
def biru(im,pusat,panjang=.2,rim=1.):  # hitam pekat + sorot putih diganti lidah api biru yang menjilat keluar dari pusat busur
  A=np.array(im.convert('RGBA')).astype(np.float32);O=np.zeros_like(A)
  yy,xx=np.mgrid[0:256,0:256].astype(np.float32);cx,cy=pusat
  for k in range(16):
    x0,y0=k%4*256,k//4*256;a=A[y0:y0+256,x0:x0+256];al=a[...,3]/255;mn=a[...,:3].min(2)/255
    w=np.clip((mn-.72)/.2,0,1)*al**.7
    er=cv2.erode(w,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)));w=np.clip(w-er*1.15,0,1);w=cv2.GaussianBlur(w,(0,0),.8)
    api=w*.9
    for j in range(1,29):
      u=j/28;z=1+panjang*u;n=N[(k//2+j//7)%16];n2=N[(k//2+7)%16];dx=(n-.5)*30*u;dy=-12*u*u+(n2-.5)*18*u
      s=cv2.remap(w,((xx-cx)/z+cx+dx).astype(np.float32),((yy-cy)/z+cy-dy).astype(np.float32),cv2.INTER_LINEAR)
      api=np.maximum(api,s*(1-u)**.8*np.clip((N[(k//2+3)%16]*2.3-.25-u*.8),0,1.1))
    api=np.clip(api*rim,0,1);glow=cv2.GaussianBlur(api,(0,0),6)*.4
    dal=np.where(al<.6,np.minimum(1,al*1.25),np.minimum(1,al*1.1));c0=np.array([9,6,14],np.float32)
    m=np.clip(api*2.6,0,1);col=c0*(1-m[...,None])+ramp(api**.8)*m[...,None]
    g_=glow*(1-dal);col=np.where((dal<.05)[...,None]&(m<.02)[...,None],np.array([37,103,217],np.float32),col)
    O[y0:y0+256,x0:x0+256]=np.dstack([col,255*np.maximum(np.maximum(dal,m),g_)])
  return Image.fromarray(O.clip(0,255).astype(np.uint8))
def tukar(im):  # oranye -> biru
  a=np.array(im.convert('RGBA'));a[...,:3]=a[...,[2,1,0]];b=a.astype(np.float32);b[...,1]=np.minimum(255,b[...,1]*1.12+12*(a[...,3]>0));return Image.fromarray(b.clip(0,255).astype(np.uint8))
