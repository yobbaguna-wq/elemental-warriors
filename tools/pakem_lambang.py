# Ganti lambang dada keenam pendekar di pakem/lembar-induk.png dengan gambar di pakem/lambang/<nama>.png
import numpy as np, cv2, os
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
a=np.array(Image.open('pakem/lembar-induk.png').convert('RGBA'))
H,W=a.shape[:2];yy,xx=np.mgrid[0:H,0:W]
def dline(p,q):
  p=np.array(p,float);q=np.array(q,float);v=(q-p)/np.linalg.norm(q-p)
  return np.abs((xx-p[0])*v[1]-(yy-p[1])*v[0])
# nama, pusat lambang lama (x,y), jari-jari area hapus (rx,ry), garis senjata yang lewat, pusat & tinggi lambang baru
T=[('naga',(188,287),(48,32),[((160,347),(270,290))],(186,288),50),
   ('beruang',(552,290),(32,30),[],(552,290),48),
   ('singa',(875,287),(33,36),[((770,415),(975,255))],(875,286),52),
   ('pegasus',(1262,296),(26,32),[],(1272,304),44),
   ('kera',(1613,289),(30,28),[((1613,345),(1667,285))],(1612,288),50),
   ('cheetah',(1965,288),(30,27),[((1943,343),(2020,293))],(1964,287),48)]
R,G,B=[a[...,i].astype(int) for i in range(3)]
mx=np.maximum(np.maximum(R,G),B);mn=np.minimum(np.minimum(R,G),B)
kulit=(R>140)&(G>80)&(B<130)&(R-B>45)&(xx>1212)&(xx<1268)&(yy>255)&(yy<302)  # tangan Pegasus saja
tangan=cv2.dilate(kulit.astype(np.uint8),np.ones((9,9),np.uint8)).astype(bool)  # tangan + garis tepinya
asli=a.copy()
for nm,(cx,cy),(rx,ry),lines,(px,py),h in T:
  ell=((xx-cx)/rx)**2+((yy-cy)/ry)**2<=1
  keep=np.zeros_like(ell)
  for p,q in lines: keep|=dline(p,q)<9
  m=ell&~keep&~tangan  # seluruh area lambang lama ditambal dari warna baju di sekelilingnya
  y0,y1,x0,x1=cy-ry-8,cy+ry+8,cx-rx-8,cx+rx+8
  near=np.zeros_like(ell)
  for p,q in lines: near|=dline(p,q)<16
  ring=(((xx-cx)/(rx+10))**2+((yy-cy)/(ry+10))**2<=1)&~ell&~near&(mx<90)
  coat=np.median(a[ring][:,:3],0)
  sub=a[y0:y1,x0:x1,:3].copy();nz=near[y0:y1,x0:x1]
  sub[nz]=coat  # senjata ditutup warna baju sementara agar warnanya tidak terserap
  sub=cv2.inpaint(np.ascontiguousarray(sub),(m[y0:y1,x0:x1]|nz&~keep[y0:y1,x0:x1]).astype(np.uint8),5,cv2.INPAINT_TELEA)
  k=keep[y0:y1,x0:x1]|(nz&~ell[y0:y1,x0:x1]);sub[k]=a[y0:y1,x0:x1,:3][k]  # kembalikan senjata
  a[y0:y1,x0:x1,:3]=sub
  # lambang baru: kecilkan dengan alfa premultiplied, tepi tegas
  e=np.array(Image.open(f'pakem/lambang/{nm}.png').convert('RGBA')).astype(np.float32)
  w=round(e.shape[1]*h/e.shape[0]);al=e[...,3:]/255;pm=np.concatenate([e[...,:3]*al,e[...,3:]],2)
  s=cv2.resize(pm,(w,h),interpolation=cv2.INTER_AREA);A=s[...,3:]/255
  rgb=np.where(A>0,s[...,:3]/np.maximum(A,1e-3),0);s=np.concatenate([rgb,(A>0.5)*255.],2).clip(0,255).astype(np.uint8)
  ox,oy=px-w//2,py-h//2;reg=a[oy:oy+h,ox:ox+w];mm=(s[...,3]>0)
  reg[mm]=s[mm]
  t=tangan[y0:y1,x0:x1];a[y0:y1,x0:x1][t]=asli[y0:y1,x0:x1][t]  # tangan tetap di depan lambang
Image.fromarray(a).save('pakem/lembar-induk.png');print('ok')
