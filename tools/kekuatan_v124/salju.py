import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as N
S=Image.open('/mnt/user-data/uploads/6f9fdc73-image.png').convert('RGB');print(S.size)
a=np.asarray(S).astype(float)
cx,cy=168.5,317.5          # tengah logo 1
sx,sy=156.,303.            # tengah kristal asli
yy,xx=np.mgrid[0:S.height,0:S.width]
# lengan atas utuh -> baji 60 derajat, diputar enam kali (satu sisi dicermin supaya simetris)
K=4;n=300*K;R=300/2
Y,X=np.mgrid[0:n,0:n];X=(X+.5)/K-R;Y=(Y+.5)/K-R
z=1.16                      # diperbesar supaya mengisi lingkaran
r=np.hypot(X,Y)/z;t=np.arctan2(X,-Y);t=np.abs((t+np.pi/6)%(np.pi/3)-np.pi/6)
u=sx-r*np.sin(t);v=sy-r*np.cos(t)
o=np.stack([N.map_coordinates(a[...,c],[v,u],order=1) for c in range(3)],-1)
al=np.clip((o[...,2]-118)/50,0,1)*np.clip((o[...,1]-62)/40,0,1)*(r<84)
f=lambda q:np.asarray(Image.fromarray(np.uint8(np.clip(q,0,255))).resize((300,300),Image.BOX)).astype(float)
pm=np.stack([f(o[...,c]*al) for c in range(3)],-1);A=f(al*255)/255
x0,y0=int(cx-150),int(cy-150)
d=np.hypot(xx-cx,yy-cy);out=a.copy()
# isi lingkaran: biru tua dengan pendar lembut
yy2,xx2=np.mgrid[0:300,0:300];dd=np.hypot(xx2+x0-cx,yy2+y0-cy)
g=np.clip(1-dd/112,0,1)[...,None];bg=np.array([3,6,18])+g**1.1*np.array([6,62,150])
halo=N.gaussian_filter(A,9)[...,None];bg=bg+halo*np.array([10,80,150])
gar=np.clip(N.maximum_filter(A,5),0,1)[...,None];bg=bg*(1-.72*gar)+np.array([2,16,48])*.72*gar
isi=bg*(1-A[...,None])+pm
RI=float(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 108
m=np.clip(RI-dd,0,1)[...,None]
# hiasan awan & cincin tetap dari gambar asli
T=out[y0:y0+300,x0:x0+300];emas=(T[...,0]>T[...,2]+45)&(dd>92);emas&=~((xx2+x0>95)&(xx2+x0<160)&(yy2+y0>360)&(yy2+y0<418)&(dd<107))
m=m*(1-emas[...,None]);out[y0:y0+300,x0:x0+300]=T*(1-m)+isi*m
# bekas gagang di kiri bawah diganti cermin sisi kanan bawah
for y in range(372,424):
    for x in range(84,146):
        if 96<np.hypot(x-cx,y-cy)<126:out[y,x]=out[y,int(2*cx-x)]
Image.fromarray(np.uint8(np.clip(out,0,255))).save('lembar.png')
L=Image.open('lembar.png');c=lambda I:I.crop((18,168,318,468))
w=Image.new('RGB',(1500,760),'#20202c');w.paste(c(S).resize((700,700),0),(20,30));w.paste(c(L).resize((700,700),0),(760,30));w.save('cek.png')
