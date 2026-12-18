# Potong lembar induk (latar hijau) jadi 6 referensi transparan + palet 32 warna per tokoh
import numpy as np, cv2, json, os
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
a=np.array(Image.open('pakem/lembar-induk.png').convert('RGBA'))
r,g,b=[a[...,i].astype(int) for i in range(3)]
fg=(~((g>150)&(g-r>60)&(g-b>60))).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(fg,8)
ids=sorted([i for i in range(1,n) if st[i][4]>2000],key=lambda i:st[i][0])
assert len(ids)==6,len(ids)
names=['1-api-naga','2-air-beruang','3-tanah-singa','4-udara-pegasus','5-kayu-kera','6-petir-cheetah']
FOOT=max(st[i][1]+st[i][3] for i in ids);pal={}
for nm,i in zip(names,ids):
  x,y,w,h,_=st[i];m=lab==i
  o=a.copy();o[...,3]=np.where(m,255,0)
  gg=o[...,1].astype(int);mx=np.maximum(o[...,0],o[...,2]).astype(int)
  o[...,1]=np.where(m&(gg>mx+25),np.minimum(gg,mx+10),gg).astype(np.uint8)
  c=Image.fromarray(o).crop((x-8,y-8,x+w+8,FOOT+8));c.save(f'pakem/{nm}.png')
  q=c.convert('RGB').quantize(32,method=Image.Quantize.MEDIANCUT).getpalette()[:96]
  pal[nm]=[q[k:k+3] for k in range(0,96,3)]
json.dump(pal,open('pakem/palet.json','w'))
print('ok',FOOT)
