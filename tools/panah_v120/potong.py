# gambar panah pengguna -> a/img: buang latar hitam & lingkar cokelat, luruskan mendatar, beri garis tepi gelap
import sys,numpy as np,cv2
from PIL import Image
im=cv2.imread(sys.argv[1])[:, :, ::-1].astype(np.float32);H,W=im.shape[:2]
mx=im.max(2);mn=im.min(2);sat=(mx-mn)/np.maximum(mx,1)
inti=((mx>95)&(sat<.45))|(mx>205)          # perak + emas terang; cokelat gelap dibuang
m=inti.astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
n,l,s,_=cv2.connectedComponentsWithStats(m);m=(l==1+s[1:,4].argmax()).astype(np.uint8)
c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);m=np.zeros_like(m);cv2.drawContours(m,c,-1,1,-1)
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(8,8)))
a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.1)
o=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))).astype(np.float32),(0,0),1.2)
g=np.array([30,32,54],np.float32);rgb=im*a[...,None]+g*(1-a[...,None]);al=np.maximum(a,o)
R=np.dstack([rgb*al[...,None],al*255])     # alfa pratimbang supaya tepi bersih
an=np.degrees(np.arctan2(85-248,532-100));M=cv2.getRotationMatrix2D((W/2,H/2),an,1);M[:,2]+=[60,60]
R=np.clip(cv2.warpAffine(R,M,(W+120,H+120),flags=cv2.INTER_CUBIC),0,255)
ys,xs=np.where(R[...,3]>20);R=R[ys.min():ys.max()+1,xs.min():xs.max()+1]
w=208;h=round(R.shape[0]*w/R.shape[1]);R=cv2.resize(R,(w,h),interpolation=cv2.INTER_AREA)
A=R[...,3:]/255;R[...,:3]=np.where(A>0,R[...,:3]/np.maximum(A,.004),0)
o=Image.fromarray(np.clip(R,0,255).astype(np.uint8),'RGBA');o.save(sys.argv[2],quality=95,method=6);print(o.size)
