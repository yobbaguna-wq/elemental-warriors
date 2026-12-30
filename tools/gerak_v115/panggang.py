# merakit ulang atlas hero_X dengan gerak v115
import sys,json,os;sys.path.insert(0,'/tmp/w')
from hero6 import *
k=sys.argv[1];h=Hero(k);S={3,4,5,6,12,13,14,15};kk=h.c['kaki'];che=k=='c'
def lr(i,sub,sh):return h.lari(i,sub,shear=-(sh-.5)*kk if i in S else 0,lean0=1.5)
run=[lr(i,.25 if i in S else .5,.25) for i in range(18)]
run2=[lr(i,.75,.75) for i in sorted(S)]
def rem(u):return h.pose(h.REM,lean=3-5*np.sin(min(1,u*2)*np.pi/2)+5*u*u,hair=-3*np.cos(u*3),coat=4*np.cos(u*4))
A=dict(run=run,run2=run2,rem=[rem(.1),rem(.45),rem(.9)],mul=[h.pose(h.IDL[0],lean=6,hair=1,coat=-4)],put=[h.pose(h.PUT,lean=0)])
if k=='a':A['amb']=[h.pose(h.LINK,lean=1,hair=1,coat=3)]
st=[]
for m in(2,6,10):
  e=np.exp(-m/16);c=np.cos(m*.32);st.append(h.pose(h.IDL[0],lean=2.2*e*c,hair=-2*e*c,coat=7*e*np.cos(m*.3-.8)))
A['mpn']=st
M=h.M;src=h.im;sprites=[];meta2={};kunci={}
def tambah(im,ax,ay,key=None):
  if key is not None and key in kunci:return kunci[key]
  sprites.append(im);i=len(sprites)-1
  if key is not None:kunci[key]=i
  return i
for a,v in M.items():
  if not isinstance(v,list):meta2[a]=v;continue
  if a=='run' :continue
  meta2[a]=[(tambah(src.crop((f[0],f[1],f[0]+f[2],f[1]+f[3])),0,0,tuple(f[:4])),f[4],f[5]) for f in v]
for a,v in A.items():
  L=[]
  for x in v:
    p=rgba(x);al=np.array(p);al[al[...,3]<10]=0;p=Image.fromarray(al);b=p.getbbox();L.append((tambah(p.crop(b),0,0),AX-b[0],AY-b[1]))
  meta2[a]=L
W0=1990;pos=[0]*len(sprites);x=y=rh=0
for i in sorted(range(len(sprites)),key=lambda i:-sprites[i].height):
  s_=sprites[i]
  if x+s_.width>W0:x=0;y+=rh+2;rh=0
  pos[i]=(x,y);x+=s_.width+2;rh=max(rh,s_.height)
at=Image.new('RGBA',(W0,y+rh))
for i,s_ in enumerate(sprites):at.paste(s_,pos[i])
mj={a:v if not isinstance(v,list) else [[*pos[i],sprites[i].width,sprites[i].height,ax,ay] for i,ax,ay in v] for a,v in meta2.items()}
os.makedirs('/tmp/ew',exist_ok=True);at.save(f'/tmp/ew/hero_{k}.png');json.dump(mj,open(f'/tmp/ew/hero_{k}.json','w'));print('ATLAS',k,src.size,'->',at.size)
