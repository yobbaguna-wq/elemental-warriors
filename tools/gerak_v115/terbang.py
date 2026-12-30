import sys;sys.path.insert(0,'/tmp/w')
from hero6 import *
UP={'n':'d88c32de','a':'5a125c7c','s':'c1e448fd','p':'a60f16c2','k':'266602f4','c':'128328e5'}
#      naik(x)  layang turun dash(x,y)
TX={'n':(315,915,280,830,905),'a':(320,935,265,790,890),'s':(315,905,245,770,905),'p':(345,965,285,820,890),'k':(315,945,245,770,900),'c':(315,925,265,790,905)}
SKL={'n':.43,'a':.43,'s':.42,'p':.42,'k':.42,'c':.42}
def potong4(k):
  o=kunci(U+UP[k]+'-image.png',None,k=='k');z=o.shape[1]/1254
  if k!='k':o[...,1]=np.minimum(o[...,1],np.maximum(o[...,0],o[...,2])+6)
  l,n=nd.label(o[...,3]>0,np.ones((3,3)));sz=nd.sum(o[...,3]>0,l,range(1,n+1));cm=nd.center_of_mass(o[...,3]>0,l,range(1,n+1));q=[np.zeros_like(l,bool) for _ in range(4)]
  for i,(s_,(cy,cx)) in enumerate(zip(sz,cm)):
    if s_>60:q[(cy>627*z)*2+(cx>(627 if cy<627*z else 460)*z)]|=l==i+1
  return [o*m[...,None] for m in q],z
def poses(k):
  (a,b,c,d),z=potong4(k);sk=SKL[k]/z;t=TX[k];kaki=lambda o:np.where((o[...,3]>200).any(1))[0].max()
  def T(o,x,yimg,naik):  # naik = tinggi titik yimg di atas kaki (px atlas)
    h,w=o.shape[:2];r=cv2.resize(o,(round(w*sk),round(h*sk)),interpolation=cv2.INTER_AREA)
    return np.clip(cv2.warpAffine(r,np.float32([[1,0,AX-x*z*sk],[0,1,AY-naik-yimg*sk]]),(W,H)),0,255)
  return [T(a,t[0],kaki(a),-14),T(b,t[1],kaki(b),14),T(c,t[2],kaki(c),0),T(d,t[3],t[4]*z,80)]
def kibar(o,fase,A=3.):  # kain, rambut, dan kaki belakang berayun halus, makin jauh dari badan makin besar
  w=ss(20,130,AX-xx)
  Y=A*w*np.sin((AX-xx)/26+fase);return np.clip(cv2.remap(o,xx,(yy-Y).astype(np.float32),cv2.INTER_CUBIC,borderValue=0),0,255)
if __name__=='__main__':
  T=Image.new('RGBA',(6*340,6*300),(90,90,100,255))
  for r,k in enumerate('anspkc'):
    h=Hero.__new__(Hero);h.k=k;h.M=lib.meta('hero_'+k);h.im=Image.open(glob.glob(f'/home/claude/ewlama/a/img/hero_{k}-*.webp')[0]).convert('RGBA')
    P=poses(k)
    for q,a in enumerate([pre(h.fr('idle',0)),P[0],P[1],P[2],P[3],kibar(P[3],0)]):T.alpha_composite(rgba(a).crop((40,100,380,400)),(q*340,r*300))
  T=T.convert('RGB')
  d=ImageDraw.Draw(T)
  for r in range(6):d.line((0,r*300+260,T.width,r*300+260),fill=(255,255,0))
  T.save('/tmp/w/tb.png')
