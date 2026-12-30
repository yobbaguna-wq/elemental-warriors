# v121: gambar kapak lempar Cheetah (jr_c 'kapak') diganti kapak pakem utuh. Pakai: python3 tools/kapak_v121/lempar.py (sekali saja)
import json,re,os,hashlib,io
import numpy as np,cv2
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
h=open('index.html',encoding='utf8').read()
p=re.search(r'"jr_c":"(.*?)"',h).group(1);A=np.array(Image.open(p).convert('RGBA'))
i=h.index('"jr_c":{')+7;M,n=json.JSONDecoder().raw_decode(h[i:]);f=M['kapak'][0]
K=np.array(Image.open('pakem/senjata/potongan/6-kapak.png').convert('RGBA')).astype(np.float32);K[...,:3]*=K[...,3:]/255
K=np.rot90(K,-1);k=f[2]/K.shape[1];w,t=f[2],round(K.shape[0]*k)
o=cv2.resize(K,(w,t),interpolation=cv2.INTER_AREA);a=o[...,3:]/255;c=np.where(a>0,o[...,:3]/np.maximum(a,.02),0)
al=np.clip((a-.18)/.64,0,1);al=np.pad(al[...,0],1);c=np.pad(c,((1,1),(1,1),(0,0)))
g=cv2.dilate(al,np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8));c=c*al[...,None]+np.float32([18,8,22])*(1-al[...,None])
o=np.dstack([c.clip(0,255),g*255]).astype(np.uint8);o[g==0]=0
y=A.shape[0]+2;N=np.zeros((y+o.shape[0],A.shape[1],4),np.uint8);N[:A.shape[0]]=A;N[y:,:o.shape[1]]=o
M['kapak'][0]=[0,y,o.shape[1],o.shape[0],f[4]+1,round(302*k)+1]
b=io.BytesIO();Image.fromarray(N).save(b,'WEBP',lossless=True,quality=100,method=6);q=f'a/img/jr_c-{hashlib.sha1(b.getvalue()).hexdigest()[:8]}.webp'
open(q,'wb').write(b.getvalue());h=h[:i]+json.dumps(M,separators=(',',':'))+h[i+n:];h=h.replace(p,q);open('index.html','w',encoding='utf8').write(h);print(p,'->',q,M['kapak'],os.path.getsize(p),os.path.getsize(q))
