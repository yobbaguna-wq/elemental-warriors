# Lembar partikel segel (Kenney Particle Pack, CC0) + tirai cahaya buatan sendiri -> /tmp/ew/segelfx.png (1024x768, putih di alfa)
# sel 128: 0-1 api,2-3 air,4-5 debu,6-7 angin,8-9 daun,10-11 petir,12 kabut A,13 kabut B,14 bintang,15 kilat bawah; baris 256: 16 cakram kabut, 17 cincin debu, 18 cincin cahaya, 19 tirai (256x256, menyambung atas-bawah)
import numpy as np,cv2,math
from PIL import Image,ImageDraw
D='/home/claude/cari/kenney-particle-pack/addons/kenney_particle_pack/'
def L(n,s,crop=1):
  a=np.array(Image.open(D+n+'.png').convert('RGBA')).astype(np.float32)/255;m=a[...,:3].max(2)*a[...,3];y,x=np.where(m>.04);h=m.shape[0]
  if crop:
    r=max(abs(x-h/2).max(),abs(y-h/2).max())+4;r=int(min(h/2,r));c=h//2;m=m[c-r:c+r,c-r:c+r]
  return cv2.resize(m,(s,s),interpolation=cv2.INTER_AREA)
O=np.zeros((512,1024),np.float32)
def put(i,m):
  s=m.shape[0]
  if i<16:O[i//8*128:i//8*128+128,i%8*128:i%8*128+128]=m
  else:O[256:512,(i-16)*256:(i-16)*256+256]=m
yy,xx=np.mgrid[0:128,0:128]
# gelembung/percikan air: butir bulat berkilau di atas kabut
def air(seed):
  r=np.random.RandomState(seed);m=L('smoke_07',128)*.55
  for _ in range(9):
    x,y=64+r.randn(2)*22;q=r.uniform(4,11);d=np.hypot(xx-x,yy-y)/q;m=np.maximum(m,np.clip((1-d)*3,0,1)*(.35+.65*np.clip(d,0,1)**2));m=np.maximum(m,np.clip(1-np.hypot(xx-x+q*.3,yy-y+q*.3)/(q*.4),0,1))
  return m
def daun(seed):
  r=np.random.RandomState(seed);im=Image.new('L',(512,512));d=ImageDraw.Draw(im)
  for _ in range(5):
    x,y=256+r.randn(2)*95;a=r.uniform(0,6.28);l=r.uniform(60,100);P=[]
    for s in(1,-1):
      for k in range(13):
        u=k/12 if s>0 else 1-k/12;w=math.sin(math.pi*u**.8)*l*.27*s;px,py=(u-.5)*l*2*.8,w;P.append((x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a)))
    d.polygon(P,fill=int(r.uniform(150,255)));q=l*.7;d.line([(x-q*math.cos(a),y-q*math.sin(a)),(x+q*math.cos(a),y+q*math.sin(a))],fill=70,width=6)
  return np.array(im.resize((128,128),Image.LANCZOS)).astype(np.float32)/255
for i,m in enumerate([L('fire_01',128),L('fire_02',128),air(1),air(4),L('dirt_01',128),L('dirt_03',128),L('twirl_01',128),L('twirl_03',128),daun(2),daun(7),L('spark_01',128),L('spark_02',128),L('smoke_07',128),L('smoke_04',128),L('star_09',128),L('muzzle_01',128)]):put(i,np.clip(m*(1.25 if i<12 else 1),0,1))
def fbm(h,w,ox,oy,seed,okt=5):    # derau menyambung di kedua arah
  r=np.random.RandomState(seed);t=np.zeros((h,w),np.float32);A=1;S=0
  for o in range(okt):
    gx,gy=ox*2**o,oy*2**o;g=r.rand(gy,gx).astype(np.float32);g=np.tile(g,(3,3));b=cv2.resize(g,(w*3,h*3),interpolation=cv2.INTER_CUBIC)[h:2*h,w:2*w];t+=b*A;S+=A;A*=.55
  return t/S
y,x=np.mgrid[0:256,0:256];r=np.hypot(x-127.5,y-127.5)/127;an=(np.arctan2(y-127.5,x-127.5)/(2*np.pi)+.5)
# cakram kabut: derau dipilin, terang di tepi dan sedikit di pusat
F=fbm(256,256,6,3,5);u=((an+r*.55)*255).astype(np.float32)%256;n=cv2.remap(F,u,(r*230).astype(np.float32)%256,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP);n=np.clip((n-.34)*3,0,1)
put(16,cv2.GaussianBlur(np.clip(n*(.35+.75*np.clip(r,0,1)**2)+.35*np.exp(-((r-.9)/.06)**2),0,1)*np.clip((1-r)*14,0,1),(0,0),1.1))
put(17,L('smoke_10',256));put(18,L('circle_03',256))
# tirai cahaya: derau dipanjangkan tegak dan dibelokkan
W=fbm(256,256,4,2,11,3)-.5;Q=fbm(256,256,7,2,21,4);m=cv2.remap(Q,((x+W*70)%256).astype(np.float32),((y+W*50)%256).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP);put(19,np.clip((m-.33)*2.6,0,1)**1.25)
A=(np.clip(O,0,1)*255).astype(np.uint8);im=Image.fromarray(np.dstack([np.full_like(A,255)]*3+[A]));im.save('/tmp/ew/segelfx.png')
T=Image.new('RGBA',im.size,(16,10,34,255));T.alpha_composite(im);T.convert('RGB').save('/tmp/o/sfx.png')
