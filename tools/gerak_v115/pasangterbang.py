import sys;sys.path.insert(0,'/tmp/w')
from terbang import *
import subprocess,os
RP='/home/claude/elemental-warriors/'
for k in 'anspkc':
  lib.s=open(RP+'index.html').read();M=lib.meta('hero_'+k)
  for a in('lyg','dtb'):M.pop(a,None)
  at=Image.open(glob.glob(f'/home/claude/ewlama/a/img/hero_{k}-*.webp')[0]).convert('RGBA');P=poses(k);sp=[]
  for a,L in(('lyg',P[:3]),('dtb',P[3:])):
    M[a]=[]
    for o in L:
      for f in(0,np.pi):
        p=np.array(rgba(kibar(o,f)));p[p[...,3]<10]=0;p=Image.fromarray(p);b=p.getbbox();sp.append((p.crop(b),a,len(M[a])));M[a].append([0,0,b[2]-b[0],b[3]-b[1],AX-b[0],AY-b[1]])
  x=0;y=at.height+2;rh=0
  for im_,a,i in sorted(sp,key=lambda q:-q[0].height):
    if x+im_.width>1990:x=0;y+=rh+2;rh=0
    M[a][i][0:2]=[x,y];x+=im_.width+2;rh=max(rh,im_.height)
  n=Image.new('RGBA',(1990,y+rh));n.paste(at,(0,0))
  for im_,a,i in sp:n.paste(im_,tuple(M[a][i][:2]))
  n.save(f'/tmp/ew/hero_{k}.png');json.dump(M,open(f'/tmp/ew/hero_{k}.json','w'));print(k,at.size,n.size)
  subprocess.run(['python3',RP+'tools/pasang_atlas.py',k],check=True)
