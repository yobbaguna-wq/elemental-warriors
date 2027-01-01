# v124: lari Anjing Undead dari lembar 6 pose -> 12 gambar jalan, atlas dikemas ulang
import json,numpy as np,cv2
from PIL import Image
from scipy import ndimage as N
SRC='/mnt/user-data/uploads/d3bec571-image.png'
a=np.asarray(Image.open(SRC).convert('RGB')).astype(float)
H,W=a.shape[:2]
g=a[...,1]-np.maximum(a[...,0],a[...,2]);al=np.clip(1-(g-25)/70,0,1)
lim=np.maximum(a[...,0],a[...,2]);c=a.copy();c[...,1]=np.where(g>0,np.minimum(a[...,1],lim),a[...,1])
im=np.dstack([c*al[...,None],al*255]) # premultiplied
L,n=N.label(al>.3);bx=[]
ly=H//3
P=[]
for i in range(6):
    y0,x0=i//2*ly,i%2*W//2
    # komponen terbesar yang pusatnya di sel ini
    best=None
    for k,s in enumerate(N.find_objects(L),1):
        cy,cx=(s[0].start+s[0].stop)/2,(s[1].start+s[1].stop)/2
        if y0<=cy<y0+ly and x0<=cx<x0+W//2:
            ar=(L[s]==k).sum()
            if best is None or ar>best[0]:best=(ar,k,s)
    _,k,s=best;m=N.binary_dilation(L==k,iterations=2);y=max(0,s[0].start-3);x=max(0,s[1].start-3);Y=min(H,s[0].stop+3);X=min(W,s[1].stop+3)
    P.append((im[y:Y,x:X]*m[y:Y,x:X,None],x,y));print(i+1,'kotak',x,y,X,Y)
def rgb(q,bg=(70,70,90)):
    A=q[...,3:]/255;return np.uint8(np.clip(q[...,:3]+(1-A)*np.array(bg),0,255))
# kepala pose 2 sebagai acuan
T=rgb(P[1][0])[40:215,0:150]
hd=[];
for q,x,y in P:
    I=rgb(q)[:260,:230];b=max(((cv2.matchTemplate(I,cv2.resize(T,None,fx=z,fy=z),cv2.TM_CCOEFF_NORMED),z) for z in np.arange(.9,1.12,.02)),key=lambda t:t[0].max());_,v,_,loc=cv2.minMaxLoc(b[0]);hd.append((loc[0],loc[1],b[1]));print('kepala',loc,round(b[1],2),round(v,2))
M=json.load(open('/home/claude/m8/m_dog.json'));m=M['meta'];A=Image.open('/home/claude/m8/uji/m8_dog.webp').convert('RGBA');AA=np.asarray(A).astype(float)
def fr(k,i):
    f=m[k][i];q=AA[f[1]:f[1]+f[3],f[0]:f[0]+f[2]].copy();q[...,:3]*=q[...,3:]/255;return q,f
q,f=fr('idle',0);I=rgb(q)
best=max(((cv2.minMaxLoc(cv2.matchTemplate(I,cv2.resize(T,None,fx=z,fy=z,interpolation=cv2.INTER_AREA),cv2.TM_CCOEFF_NORMED))[1::2],z) for z in np.arange(.3,.6,.01)),key=lambda t:t[0][0]);print('skala',best, 'acuan idle',f)
json.dump(dict(hd=hd,sc=float(best[1]),old=[int(v) for v in best[0][1]]),open('ukur.json','w'))
import pickle;pickle.dump((P,hd),open('pose.pkl','wb'))
o=Image.new('RGB',(1500,420),'#446');o.paste(Image.fromarray(I).resize((I.shape[1]*2,I.shape[0]*2)),(0,20))
z=best[1];p=P[1][0];r=rgb(p);r=cv2.resize(r,None,fx=z*2,fy=z*2,interpolation=cv2.INTER_AREA);o.paste(Image.fromarray(r),(460,20))
p=rgb(fr('walk',3)[0]);o.paste(Image.fromarray(p).resize((p.shape[1]*2,p.shape[0]*2)),(950,20));o.save('/tmp/d.png')
