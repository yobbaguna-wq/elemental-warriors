# Perbaiki tangan penggenggam golok di lembar lari Beruang tanpa mengubah arah bilah.
# Pakai: python3 tools/perbaiki_tangan.py MENTAH.png HASIL.png 0   (0 = kepalan pakem tidak dicerminkan)
import numpy as np, cv2, math, sys
from PIL import Image
SRC=sys.argv[1]; OUT=sys.argv[2]; MIR=int(sys.argv[3]) if len(sys.argv)>3 else 1
a=np.array(Image.open(SRC).convert('RGBA')); A0=a.copy()
r,g,b=[a[...,i].astype(int) for i in range(3)]
green=(g>150)&(g-r>60)&(g-b>60)
M=cv2.morphologyEx((~green).astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(M,8)
big=sorted([i for i in range(1,n) if st[i][4]>1500],key=lambda i:st[i][0])
skin=(r>150)&(g>90)&(b>60)&(r-g>20)&(r-b>40)
gold=(r>120)&(g>90)&(b<110)&(r-b>60)&(g-b>30)&(r>g)
blue=(b>170)&(b>r+60)
pk=np.array(Image.open('/home/claude/elemental-warriors/pakem/2-air-beruang.png').convert('RGBA'))
pr,pg_,pb=[pk[...,i].astype(int) for i in range(3)]
YYp,XXp=np.mgrid[0:pk.shape[0],0:pk.shape[1]]
def poly_sprite(pts,excl):
    m=np.zeros(pk.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(pts,np.int32)],1)
    m=(m>0)&(pk[...,3]>0)&~excl; s=pk.copy(); s[...,3]=np.where(m,255,0); return s
coat=(pb>pr+10)&(np.maximum(pr,np.maximum(pg_,pb))<110)
fist=poly_sprite([(84,236),(96,226),(118,224),(124,232),(124,262),(118,272),(96,274),(86,266)],coat&(YYp>262))
pom=poly_sprite([(28,258),(46,248),(62,256),(62,280),(46,292),(28,290)],np.zeros_like(coat))
FC=np.array([105.,249.]); PC=np.array([44.,270.]); AX0=-15.0; S=0.686
def put(spr,c,ang,dst_c,shape,mir):
    t=spr; cc=c.copy(); a0=AX0
    if mir: t=t[:, ::-1].copy(); cc=np.array([t.shape[1]-1-c[0],c[1]]); a0=180-AX0
    R=cv2.getRotationMatrix2D((float(cc[0]),float(cc[1])),-(ang-a0),S); R[:,2]+=dst_c-cc
    return cv2.warpAffine(t,R,(shape[1],shape[0]),flags=cv2.INTER_NEAREST,borderValue=(0,0,0,0))
WS=420; SH=np.zeros((a.shape[0],WS*len(big),4),np.uint8); SH[...]=(0,255,0,255)
YY,XX=np.mgrid[0:a.shape[0],0:a.shape[1]]
for fi,ci in enumerate(big):
    fm=lab==ci; out=np.zeros_like(a); out[...]=(0,255,0,255); out[fm]=A0[fm]
    if fi>0:
        sk=(skin&fm).astype(np.uint8); sk[:330]=0; sk[430:]=0
        nn,l2,s2,c2=cv2.connectedComponentsWithStats(sk,8)
        k=min([i for i in range(1,nn) if s2[i][4]>60],key=lambda i:c2[i][0]); H=c2[k]
        ys,xs=np.where(blue&fm&(YY[:,0][:,None]>H[1]))
        j=np.argmax((H[0]-xs)+(ys-H[1])); T=np.array([xs[j],ys[j]],float); u=(T-H)/np.linalg.norm(T-H)
        ang=math.degrees(math.atan2(u[1],u[0]))
        P=(XX-H[0])*u[0]+(YY-H[1])*u[1]
        # buang kepalan lama (kulit + garis tepinya), sisakan pelindung & bilah
        old=cv2.dilate((skin&fm&(np.hypot(XX-H[0],YY-H[1])<22)).astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool)&fm&~gold&~blue
        out[old]=(0,255,0,255)
        C=H-u*1.5
        lay_p=put(pom,PC,ang,C-u*(FC-PC)@np.array([math.cos(math.radians(AX0)),math.sin(math.radians(AX0))])*S*0.62,a.shape,MIR)
        lay_f=put(fist,FC,ang,C,a.shape,MIR)
        for L in (lay_p,lay_f):
            al=L[...,3]>0; out[al]=L[al]
        # tambal celah kecil di dalam siluet
        o3=out[...,:3].astype(int); nm=~((o3[...,1]>150)&(o3[...,1]-o3[...,0]>60)&(o3[...,1]-o3[...,2]>60))
        cl=cv2.morphologyEx(nm.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)).astype(bool)
        hole=cl&~nm&old
        if hole.any():
            y0_,y1_=int(H[1])-40,int(H[1])+40; x0_,x1_=int(H[0])-50,int(H[0])+50
            sub=np.ascontiguousarray(out[y0_:y1_,x0_:x1_,:3]); out[y0_:y1_,x0_:x1_,:3]=cv2.inpaint(sub,hole[y0_:y1_,x0_:x1_].astype(np.uint8)*255,2,cv2.INPAINT_TELEA)
        print(fi,H.round(),round(ang))
    o3=out[...,:3].astype(int); nm=~((o3[...,1]>150)&(o3[...,1]-o3[...,0]>60)&(o3[...,1]-o3[...,2]>60))
    ys,xs=np.where(nm); dx=fi*WS+WS//2-(xs.min()+xs.max())//2; SH[ys,xs+dx]=out[ys,xs]
Image.fromarray(SH).save(OUT)
