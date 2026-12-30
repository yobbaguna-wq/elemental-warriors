# Potong lembar 2x2 bos dari ChatGPT: hapus latar hijau, pisahkan 4 pose, samakan skala kepala
import numpy as np,cv2,pickle
from PIL import Image
from scipy import ndimage as nd
import os;U=os.path.dirname(os.path.abspath(__file__))+'/../../sumber/%s.png'
S={'boss':['bos-jenderal/1','bos-jenderal/2','bos-jenderal/3'],'raja':['bos-raja/1','bos-raja/2','bos-raja/3']}
def kunci(p):
  a=np.array(Image.open(p).convert('RGB')).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2];m=np.maximum(r,b)
  k=np.clip((g-m-25)/110,0,1)          # 1 = hijau penuh
  al=1-k
  k2=(g-m)>60;l,n=nd.label(k2)         # hijau nyata termasuk celah sempit
  # buang tumpahan hijau di tepi: g dibatasi oleh max(r,b)
  tepi=nd.binary_dilation(k>.05,iterations=3);g2=np.where(tepi,np.minimum(g,m),g)
  o=np.dstack([r,g2,b])
  # warna piksel setengah: pulihkan dari campuran latar hijau
  s=(al>.02)&(al<.98);o[s]=np.clip((a[s]-(1-al[s])[:,None]*np.float32([0,255,0]))/np.maximum(al[s],.25)[:,None],0,255)
  o[...,1]=np.where(tepi,np.minimum(o[...,1],np.maximum(o[...,0],o[...,2])),o[...,1])
  return np.dstack([o*al[...,None],al*255]).astype(np.float32)   # premultiplied
def pose(a):
  l,n=nd.label(nd.binary_dilation(a[...,3]>40,iterations=6));out=[None]*4
  H,W=a.shape[:2]
  sz=nd.sum(a[...,3]>40,l,range(1,n+1));cm=nd.center_of_mass(a[...,3]>40,l,range(1,n+1))
  besar=sorted(np.argsort(sz)[-4:],key=lambda i:-sz[i]);pos={}
  for i in besar:pos[(cm[i][0]>H/2)*2+(cm[i][1]>W/2)]=i
  assert len(pos)==4,(sz,cm)
  for q,i in pos.items():
    m=l==i+1
    for j in range(n):       # potongan lepas (mis. senjata di tanah) ikut pose di petak yang sama
      if j not in besar and sz[j]>60:
        print('lepas',q,j,sz[j],cm[j])
        if (cm[j][0]>H/2)*2+(cm[j][1]>W/2)==q:m|=l==j+1
    o=a*m[...,None];y=np.where((o[...,3]>30).any(1))[0];x=np.where((o[...,3]>30).any(0))[0]
    out[q]=o[y[0]:y[-1]+1,x[0]:x[-1]+1];print(q,(x[0],y[0],x[-1],y[-1]),out[q].shape)
  return out
P={k:[pose(kunci(U%f)) for f in v] for k,v in S.items()}
pickle.dump(P,open('/tmp/pose_bos.pkl','wb'))
for k in P:
  T=np.zeros((3*600,4*720,3),np.float32)+np.float32([200,90,160])
  for i,L in enumerate(P[k]):
    for j,o in enumerate(L):
      h,w=o.shape[:2];y,x=i*600+590-h,j*720+5;s=T[y:y+h,x:x+w];s[:]=o[...,:3]+s*(1-o[...,3:]/255)
  Image.fromarray(np.clip(T,0,255).astype(np.uint8)).save(f'/tmp/pose_{k}.png')
