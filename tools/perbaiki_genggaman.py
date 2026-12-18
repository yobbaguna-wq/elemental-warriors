# Perbaiki genggaman golok di lembar lari Beruang: kepalan+gagang+pomel+pelindung diambil dari pakem (dicerminkan),
# bilah asli diputar +40 derajat agar tegak lurus lengan bawah. Pakai: python3 tools/perbaiki_genggaman.py 40 (sumber: SRC di bawah)
import numpy as np, cv2, math
from PIL import Image
SRC='/mnt/user-data/uploads/c8f5408b-image.png'
a=np.array(Image.open(SRC).convert('RGBA')); A0=a.copy()
r,g,b=[a[...,i].astype(int) for i in range(3)]
green=(g>150)&(g-r>60)&(g-b>60)
M=cv2.morphologyEx((~green).astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8)).astype(bool)
n,lab,st,_=cv2.connectedComponentsWithStats(M.astype(np.uint8),8)
big=sorted([i for i in range(1,n) if st[i][4]>1500],key=lambda i:st[i][0])
skin=(r>150)&(g>90)&(b>60)&(r-g>20)&(r-b>40)
gold=(r>120)&(g>90)&(b<110)&(r-b>60)&(g-b>30)&(r>g)
blue=(b>170)&(b>r+60)
# --- sprite genggaman dari pakem ---
pk=np.array(Image.open('/home/claude/elemental-warriors/pakem/2-air-beruang.png').convert('RGBA'))
poly=np.array([(28,262),(50,250),(84,232),(100,224),(122,216),(150,214),(152,276),(128,276),(100,276),(62,290),(28,292)],np.int32)
pm=np.zeros(pk.shape[:2],np.uint8); cv2.fillPoly(pm,[poly],1)
pr,pg_,pb=[pk[...,i].astype(int) for i in range(3)]
YYp,XXp=np.mgrid[0:pk.shape[0],0:pk.shape[1]]
coat=(pb>pr+10)&(np.maximum(pr,np.maximum(pg_,pb))<110)&(YYp>262)&(XXp>96)
coat|=(pb>pr+10)&(np.maximum(pr,np.maximum(pg_,pb))<110)&(XXp>128)&(YYp<240)
gm=(pm>0)&(pk[...,3]>0)&~coat
spr=pk.copy(); spr[...,3]=np.where(gm,255,0)
FIST=np.array([106.,250.]); GUARD=np.array([136.,246.]); POM=np.array([44.,270.])
S=0.686
def place(dst_shape,Hc,ang):
    # mirror + skala + putar sprite; pusat kepalan -> Hc ; sumbu pomel->pelindung -> ang
    t=spr.copy()[:, ::-1]; W=t.shape[1]
    f=np.array([W-1-FIST[0],FIST[1]]); gq=np.array([W-1-GUARD[0],GUARD[1]]); pq=np.array([W-1-POM[0],POM[1]])
    a0=math.degrees(math.atan2(gq[1]-pq[1],gq[0]-pq[0]))
    Rm=cv2.getRotationMatrix2D((float(f[0]),float(f[1])),-(ang-a0),S)
    Rm[:,2]+=Hc-f
    out=cv2.warpAffine(t,Rm,(dst_shape[1],dst_shape[0]),flags=cv2.INTER_NEAREST,borderValue=(0,0,0,0))
    gnew=Rm@np.array([gq[0],gq[1],1.0])
    return out,gnew
out=a.copy(); out[green]=(0,255,0,255)
YY,XX=np.mgrid[0:a.shape[0],0:a.shape[1]]
OFF=float(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 55
WS=420; SH=np.zeros((a.shape[0],WS*9,4),np.uint8); SH[...]=(0,255,0,255)
fm0=lab==big[0]; ys,xs=np.where(fm0); dx=WS//2-(xs.min()+xs.max())//2; SH[ys,xs+dx]=A0[ys,xs]
for fi,ci in enumerate(big):
    if fi==0: continue
    fm=lab==ci
    out=np.zeros_like(a); out[...]=(0,255,0,255); out[fm]=A0[fm]
    sk=(skin&fm).astype(np.uint8); sk[:330]=0; sk[430:]=0
    nn,l2,s2,c2=cv2.connectedComponentsWithStats(sk,8)
    k=min([i for i in range(1,nn) if s2[i][4]>60],key=lambda i:c2[i][0]); H=c2[k]
    ys,xs=np.where(blue&fm&(YY[:,0][:,None]>H[1]))
    j=np.argmax((H[0]-xs)+(ys-H[1])); T=np.array([xs[j],ys[j]],float)
    u=(T-H)/np.linalg.norm(T-H)
    P=(XX-H[0])*u[0]+(YY-H[1])*u[1]; Q=-(XX-H[0])*u[1]+(YY-H[1])*u[0]
    ys,xs=np.where(gold&fm); sel=(np.hypot(xs-H[0],ys-H[1])<40)&((xs-H[0])*u[0]+(ys-H[1])*u[1]>-2)
    G=np.array([xs[sel].mean(),ys[sel].mean()]); pG=(G-H)@u
    bm=(fm&(P>pG+4)&(Q>-13)).astype(np.uint8); nn,l3=cv2.connectedComponents(bm,8)
    blade=(l3==l3[int(T[1]),int(T[0])])
    blade=cv2.dilate(blade.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool)&fm&(P>pG)&(Q>-15)
    metal=(gold|((np.abs(r-g)<30)&(np.abs(g-b)<40)&(r>90)))&fm&(np.hypot(XX-G[0],YY-G[1])<16)
    guard=cv2.dilate(metal.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)&fm&(np.hypot(XX-G[0],YY-G[1])<18)&~(blue&(Q<-8))
    fistm=cv2.dilate((skin&fm&(np.hypot(XX-H[0],YY-H[1])<22)).astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)&fm&(np.hypot(XX-H[0],YY-H[1])<20)&~blue
    erase=blade|guard|fistm
    near=cv2.dilate(blade.astype(np.uint8),np.ones((25,25),np.uint8)).astype(bool)&(P>pG-2)&~cv2.dilate(fistm.astype(np.uint8),np.ones((9,9),np.uint8)).astype(bool)
    out[erase]=(0,255,0,255)
    rest=(~green&~erase&near).astype(np.uint8); op_=cv2.morphologyEx(rest,cv2.MORPH_OPEN,np.ones((4,4),np.uint8)).astype(bool)
    out[(rest>0)&~op_]=(0,255,0,255)
    ang=math.degrees(math.atan2(u[1],u[0]))+OFF   # sumbu baru: lebih mendatar ke belakang
    gs,gnew=place(a.shape,H+u*2,ang)
    # bilah: ambil bilah asli, putar & taruh di pelindung baru
    bk=blade&(P>pG+9); src=np.zeros_like(a); src[bk]=A0[bk]
    th0=math.degrees(math.atan2(u[1],u[0]))
    Rb=cv2.getRotationMatrix2D((float(G[0]),float(G[1])),-(ang-th0),1.0); Rb[:,2]+=gnew-G+np.array([math.cos(math.radians(ang)),math.sin(math.radians(ang))])*(-3)
    bl=cv2.warpAffine(src,Rb,(a.shape[1],a.shape[0]),flags=cv2.INTER_NEAREST,borderValue=(0,0,0,0))
    for layer in (bl,gs):
        al=layer[...,3]>0; out[al]=layer[al]
    # tambal lubang di badan bekas genggaman lama
    o3=out[...,:3].astype(int); nm=~((o3[...,1]>150)&(o3[...,1]-o3[...,0]>60)&(o3[...,1]-o3[...,2]>60))
    cl=cv2.morphologyEx(nm.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)).astype(bool)
    hole=cl&~nm&(guard|fistm)&~blade
    if hole.any():
        y0_,y1_=int(H[1])-40,int(H[1])+40; x0_,x1_=int(H[0])-50,int(H[0])+50
        sub=np.ascontiguousarray(out[y0_:y1_,x0_:x1_,:3]); hm=hole[y0_:y1_,x0_:x1_].astype(np.uint8)*255
        out[y0_:y1_,x0_:x1_,:3]=cv2.inpaint(sub,hm,3,cv2.INPAINT_TELEA)
    o3=out[...,:3].astype(int); nm=~((o3[...,1]>150)&(o3[...,1]-o3[...,0]>60)&(o3[...,1]-o3[...,2]>60))
    y0_,y1_=int(H[1])-70,int(H[1])+90; x0_,x1_=int(H[0])-120,int(H[0])+60
    w_=nm[y0_:y1_,x0_:x1_].astype(np.uint8); nn,lw,sw,_=cv2.connectedComponentsWithStats(w_,8)
    for i in range(1,nn):
        if sw[i][4]<80: out[y0_:y1_,x0_:x1_][lw==i]=(0,255,0,255)
    print(fi,H,round(th0),round(ang))
    o3=out[...,:3].astype(int); nm=~((o3[...,1]>150)&(o3[...,1]-o3[...,0]>60)&(o3[...,1]-o3[...,2]>60))
    ys,xs=np.where(nm); cx=(xs.min()+xs.max())//2; dx=fi*WS+WS//2-cx
    ok=(xs+dx>=0)&(xs+dx<SH.shape[1]); SH[ys[ok],xs[ok]+dx]=out[ys[ok],xs[ok]]
Image.fromarray(SH).save('/tmp/grip/sheet.png'); Image.fromarray(SH).convert('RGB').resize((WS*9//3,a.shape[0]//3)).save('/tmp/grip/sheet_s.png')
