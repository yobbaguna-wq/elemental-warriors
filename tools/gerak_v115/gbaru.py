from tubuh import *
from scipy import ndimage as nd
def ambil(p,sk,ax,ay):
  a=np.array(Image.open(p).convert('RGB')).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2]
  gr=(g>150)&(g-np.maximum(r,b)>70)
  l,n=nd.label(gr);sz=nd.sum(gr,l,range(1,n+1));big=np.isin(l,[i+1 for i,z in enumerate(sz) if z>60])
  kecil=gr&~big;print(p[-16:],'bintik hijau ditambal',int(kecil.sum()))
  if kecil.any():
    idx=nd.distance_transform_edt(gr,return_distances=False,return_indices=True);a[kecil]=a[idx[0][kecil],idx[1][kecil]]
  al=1-big.astype(np.float32);al=np.where(nd.binary_dilation(big),0,al)
  m=np.maximum(a[...,0],a[...,2]);tepi=nd.binary_dilation(big,iterations=4);a[...,1]=np.where(tepi,np.minimum(a[...,1],m+12),a[...,1])
  o=np.dstack([a*al[...,None],al*255]).astype(np.float32)
  h,w=al.shape;o=cv2.resize(o,(round(w*sk),round(h*sk)),interpolation=cv2.INTER_AREA)
  M_=np.float32([[1,0,AX-ax*sk],[0,1,AY-ay*sk]]);return np.clip(cv2.warpAffine(o,M_,(W,H),flags=cv2.INTER_LINEAR),0,255)
U='/mnt/user-data/uploads/'
REM=ambil(U+'11fdfda6-image.png',.195,745,903)
PUT=ambil(U+'43721748-image.png',.195,745,980)
