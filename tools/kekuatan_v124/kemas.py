import json,pickle,numpy as np,cv2,os
from PIL import Image
from scipy import ndimage as N
P,_=pickle.load(open('pose.pkl','rb'));M=json.load(open('/home/claude/m8/m_dog.json'));m=M['meta'];AA=np.asarray(Image.open('/home/claude/m8/uji/m8_dog.webp').convert('RGBA'))
Z=.46;EYE=[(122,282),(600,265),(97,695),(590,700),(100,1180),(592,1190)];GR=[466,466,892,892,1368,1368];EX=[-63,-67,-71,-76,-72,-66]
CW,CH=340,260;AX,AY=150,225
def buat(i,rot,naik):
    q,x0,y0=P[i];ex,ey=EYE[i];K=2
    # pusat putar = badan; skala ke kanvas 2x lalu dihaluskan
    M1=np.array([[Z*K,0,(AX+EX[i])*K-(ex-x0)*Z*K],[0,Z*K,(AY-naik)*K-(GR[i]-y0)*Z*K]])
    R=cv2.getRotationMatrix2D((AX*K,(AY-70)*K),rot,1);MM=(np.vstack([R,[0,0,1]])@np.vstack([M1,[0,0,1]]))[:2]
    o=cv2.warpAffine(q.astype(np.float32),MM,(CW*K,CH*K),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR);o=cv2.resize(o,(CW,CH),interpolation=cv2.INTER_AREA)
    a=o[...,3:];s=np.where(a>1,o[...,:3]*255/np.maximum(a,1),0);return np.uint8(np.clip(np.dstack([s,a]),0,255))
# tiap pose dua gambar: [putar (+ = kepala naik? dibalik untuk arah kiri), naik tambahan]
V=[(0,0),(-2,-7),(-1,0),(-3,0),(-1,0),(-1,7),(0,0),(2.5,-7),(1,0),(2.5,0),(1,0),(0,8)]
F={k:[] for k in m if isinstance(m[k],list)}
def pot(q,ax,ay):
    a=q[...,3]>6;ys=np.where(a.any(1))[0];xs=np.where(a.any(0))[0];y,Y,x,X=ys[0],ys[-1]+1,xs[0],xs[-1]+1;return q[y:Y,x:X],ax-x,ay-y
for k in F:
    if k=='walk':
        for j,(r,n) in enumerate(V):F[k].append(pot(buat(j//2,r,n),AX,AY))
    else:
        for f in m[k]:F[k].append((AA[f[1]:f[1]+f[3],f[0]:f[0]+f[2]],f[4],f[5]))
# 'atk' menunjuk gambar yang sama dengan atk2: jangan digandakan
U={};L=[]
for k in F:
    for i,(q,ax,ay) in enumerate(F[k]):
        key=q.tobytes()[:0]+str(hash((q.shape,q.tobytes()))).encode()
        if key not in U:U[key]=len(L);L.append(q)
        F[k][i]=(U[key],ax,ay)
od=sorted(range(len(L)),key=lambda i:-L[i].shape[0]);W=2000;x=y=h=0;pos={}
for i in od:
    hh,ww=L[i].shape[:2]
    if x+ww+2>W:y+=h+2;x=h=0
    pos[i]=(x,y);x+=ww+2;h=max(h,hh)
H=y+h;at=np.zeros((H,W,4),np.uint8)
for i,(x,y) in pos.items():at[y:y+L[i].shape[0],x:x+L[i].shape[1]]=L[i]
Image.fromarray(at).save('dog.webp',quality=90,method=6)
meta={k:([[*pos[i],L[i].shape[1],L[i].shape[0],round(float(ax),1),round(float(ay),1)] for i,ax,ay in F[k]] if k in F else m[k]) for k in m}
json.dump(meta,open('dog.json','w'));print(W,H,os.path.getsize('dog.webp')//1024,'KB')
o=Image.new('RGBA',(4*330,3*240),'#5a5a78ff')
for j,(i,ax,ay) in enumerate(F['walk']):
    o.alpha_composite(Image.fromarray(L[i]),(int(j%4*330+150-ax),int(j//4*240+215-ay)))
    for X in range(j%4*330,j%4*330+325):o.putpixel((X,j//4*240+216),(255,255,255,255))
o.save('/tmp/d.png')
# ---- tombol ----
S=np.asarray(Image.open('/mnt/user-data/uploads/0eabe818-image.png').convert('RGB')).astype(int);l,n=N.label(S.min(2)<200);ob=[s for s in N.find_objects(l) if s[0].stop-s[0].start>300];ob.sort(key=lambda s:(s[0].start>300,s[1].start));print(len(ob))
def luar(c,t=170):
    p=c.min(2)>t;Q,_=N.label(p);e=np.isin(Q,[k for k in set(Q[0])|set(Q[-1])|set(Q[:,0])|set(Q[:,-1]) if k]);return N.binary_dilation(e)
for s,k in zip(ob,['left','right','atk','jump','dash','sp']):
    c=S[s[0].start-3:s[0].stop+3,s[1].start-3:s[1].stop+3];r=Image.fromarray(np.dstack([c,np.where(luar(c),0,255)]).astype(np.uint8));w=max(r.size);q=Image.new('RGBA',(w,w));q.paste(r,((w-r.width)//2,(w-r.height)//2));q.resize((232,232),Image.LANCZOS).save(f'tmb_{k}.webp',quality=90,method=6)
# ---- bintang: [menyala, kosong] ----
r=Image.open('/mnt/user-data/uploads/eb669bd6-image.png').convert('RGBA');c=np.asarray(r);print('alpha sudut',c[0,0]);b=Image.fromarray(np.uint8(c[...,3]>128)*255).getbbox();r=r.crop(b);w=max(r.size);q=Image.new('RGBA',(w,w));q.paste(r,((w-r.width)//2,(w-r.height)//2));q=q.resize((124,124),Image.LANCZOS)
e=np.asarray(q).astype(float);g=e[...,:3].mean(2,keepdims=True)*.28;k2=Image.fromarray(np.uint8(np.dstack([g*.9+18,g*.9+18,g+34,e[...,3]])))
o=Image.new('RGBA',(256,128));o.paste(q,(2,2));o.paste(k2,(130,2));o.save('bintang.webp',quality=92,method=6)
os.system('cp /home/claude/logo/logo.webp kekuatan.webp; ls -la *.webp')
