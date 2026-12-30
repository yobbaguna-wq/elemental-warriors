import re,json,glob
from PIL import Image
import numpy as np
R='/home/claude/yobbaguna-wq/elemental-warriors/'
s=open(R+'index.html').read()
def meta(h,need='"run"'):
  for m in re.finditer(r'"?'+h+r'"?:\{',s):
    j=m.end()-1;d=0
    for k in range(j,len(s)):
      d+=(s[k]=='{')-(s[k]=='}')
      if d==0:break
    b=s[j:k+1]
    if need in b:
      try:return json.loads(b)
      except:pass
M=meta('hero_a')
im=Image.open(glob.glob(R+'a/img/hero_a-*.webp')[0]).convert('RGBA')
W,H,AX,AY=360,300,170,270
def fr(an,i):
  f=M[an][i];c=im.crop((f[0],f[1],f[0]+f[2],f[1]+f[3]))
  o=Image.new('RGBA',(W,H));o.paste(c,(int(AX-f[4]),int(AY-f[5])));return o
