# v121: kepala kapak Cheetah di bingkai serangan diganti kepala kapak pakem (pakem/senjata/potongan/6-kapak.png).
# Pakai: python3 tools/kapak_v121/kapak.py ATLAS_V120.webp [--pasang]   (sekali saja, dari atlas v120)
# Hasil /tmp/ew/hero_c.png/json, lalu python3 tools/pasang_atlas.py c. Bilah besar selalu di sisi searah jarum jam dari arah kapak.
import sys,json,re,os
import numpy as np,cv2
RP=os.path.dirname(os.path.abspath(__file__))+'/../../'
A=cv2.imread(sys.argv[1],-1)
h=open(RP+'index.html',encoding='utf8').read();j=json.JSONDecoder()
i=h.index('"hero_c":{');M=j.raw_decode(h[i+9:])[0]
# bingkai: (ujung runcing), (titik lain di gagang), potong di garis tanah?
T={'atk1.0':((1,104),(74,94)),'atk1.1':((11,13),(67,64)),'atk1.3':((248,48),(173,59)),'atk1.4':((183,134),(58,89)),
 'atk2.0':((3,85),(134,108)),'atk2.1':((179,114),(44,88)),'atk2.4':((212,96),(119,78)),'atk3.0':((1,87),(149,98)),'atk3.1':((13,17),(116,83)),
 'atk3.2':((7,47),(119,5)),'atk3.3':((165,195),(112,131)),'atk3.4':((212,117),(89,105),1),'plunge.1':((136,153),(95,104)),'plunge.2':((212,117),(89,105),1)}
K=cv2.imread(RP+'pakem/senjata/potongan/6-kapak.png',-1)[:500].astype(np.float32);K[...,:3]*=K[...,3:]/255
S=.116;TP=(302,2);PAD=40;PJ=52
TANPA_CERMIN={'atk2.1'};BATAS={'atk1.1':35,'atk2.0':49,'atk3.0':52,'atk1.0':52} # BATAS: kepala berhenti sebelum tangan
KAKI={'atk2.1':[(112,95),(129,95),(131,124),(148,137),(148,147),(112,147)]} # bagian kaki yang tadinya tertutup bilah lama
def pre(I):
    I=I.astype(np.float32).copy();I[...,:3]*=I[...,3:]/255;return I
def crop(f):
    return cv2.copyMakeBorder(A[f[1]:f[1]+f[3],f[0]:f[0]+f[2]],PAD,PAD,PAD,PAD,cv2.BORDER_CONSTANT,value=(0,0,0,0))
def matr(src_tip,src_dir,dst_tip,dst_dir,k):
    a=np.arctan2(*dst_dir[::-1])-np.arctan2(*src_dir[::-1]);R=k*np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
    return np.float32(np.c_[R,np.array(dst_tip)-R@np.array(src_tip,float)])
def ax(t):
    p=np.array(t[0],float)+PAD;q=np.array(t[1],float)+PAD;d=(p-q)/np.linalg.norm(p-q);return p,d
def zona(shape,p,d,L,W):
    y,x=np.mgrid[:shape[0],:shape[1]];u=(p[0]-x)*d[0]+(p[1]-y)*d[1];v=-(x-p[0])*d[1]+(y-p[1])*d[0];return (u>-5)&(u<L)&(abs(v)<W)
# cetakan kepala lama, dari bingkai yang latarnya kosong
f0=M['atk1'][3];C0=crop(f0);p0,d0=ax(T['atk1.3']);m0=((C0[...,3]>10)&zona(C0.shape,p0,d0,PJ,40)).astype(np.uint8)*255
m0=np.maximum(m0,cv2.warpAffine(m0,np.float32(cv2.invertAffineTransform(np.float32([[1,0,0],[0,1,0]]))),m0.shape[::-1]))
def kerja(key):
    t=T[key];a,n=key.split('.');f=M[a][int(n)];C=crop(f);p,d=ax(t);hh,ww=C.shape[:2]
    old=cv2.warpAffine(m0,matr(p0,d0,p,d,1),(ww,hh))
    # cermin cetakan supaya bilah besar di sisi mana pun ikut terhapus
    y,x=np.mgrid[:hh,:ww].astype(np.float32);v=-(x-p[0])*d[1]+(y-p[1])*d[0]
    mir=cv2.remap(old,(x+2*v*d[1]).astype(np.float32),(y-2*v*d[0]).astype(np.float32),cv2.INTER_LINEAR)
    old=cv2.dilate(old if key in TANPA_CERMIN else np.maximum(old,mir),np.ones((5,5),np.uint8))>60
    # sisa kepala yang menyambung di luar cetakan, asal bukan badan
    u=(p[0]-x)*d[0]+(p[1]-y)*d[1];lim=BATAS.get(key,99);old&=u<lim+1
    P=pre(C);P[old]=0
    if key in KAKI:
        kk=np.zeros(old.shape,np.uint8);cv2.fillPoly(kk,[np.array(KAKI[key])+PAD],1);z=(kk>0)&old
        ip=cv2.inpaint(P[...,:3].astype(np.uint8),z.astype(np.uint8),3,cv2.INPAINT_TELEA);P[z,:3]=ip[z];P[z,3]=255
    n_,L,st,_=cv2.connectedComponentsWithStats((P[...,3]>10).astype(np.uint8),connectivity=8)
    for q in range(1,n_):
        if st[q,4]<60:P[L==q]=0
    G=cv2.GaussianBlur(K,(0,0),(1/S)*.36);N=np.clip(cv2.warpAffine(G,matr(TP,(0,-1),p,d,S),(ww,hh),flags=cv2.INTER_CUBIC),0,255)
    al=N[...,3:]/255
    al2=np.clip((al-.18)/.64,0,1);N[...,:3]=np.where(al>0,N[...,:3]/np.maximum(al,.02),0).clip(0,255);
    # tajamkan sedikit supaya setara gaya piksel sprite
    bl=cv2.GaussianBlur(N[...,:3],(0,0),1);N[...,:3]=np.clip((N[...,:3]*1.25-bl*.25)*.96,0,255)
    # garis luar hitam 1 piksel seperti sprite
    gl=cv2.dilate(al2,np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8));N[...,:3]=N[...,:3]*al2+np.float32([22,8,18])*(1-al2);al2=gl[...,None] if gl.ndim==2 else gl
    al2[(u>lim)&(abs(v)<11)]=0
    if len(t)>2:al2[PAD+f[3]:]=0
    O=P.copy();O[...,:3]=P[...,:3]*(1-al2)+N[...,:3]*al2;O[...,3:]=P[...,3:]*(1-al2)+255*al2
    a_=O[...,3:];O[...,:3]=np.where(a_>0,O[...,:3]*255/np.maximum(a_,1),0);O=O.clip(0,255).astype(np.uint8);O[O[...,3]<10]=0
    return C,O,f
H={k:kerja(k) for k in T}
if __name__=='__main__':
    import copy
    x=0;y=A.shape[0]+2;rh=0;sp=[];M2=copy.deepcopy(M);seen={}
    for k,(C,O,f) in H.items():
        ys,xs=np.where(O[...,3]>0);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
        o=O[y0:y1,x0:x1];w,hh=x1-x0,y1-y0
        if x+w>1990:x=0;y+=rh+2;rh=0
        n=[int(v) for v in(x,y,w,hh,f[4]+PAD-x0,f[5]+PAD-y0)];sp.append((o,x,y));x+=w+2;rh=max(rh,hh)
        for a,v in M.items():
            if isinstance(v,list):
                for q,g in enumerate(v):
                    if g==f:M2[a][q]=n
    at=np.zeros((y+rh,1990,4),np.uint8);at[:A.shape[0],:A.shape[1]]=A
    for o,x,y in sp:at[y:y+o.shape[0],x:x+o.shape[1]]=o
    cv2.imwrite('/tmp/ew/hero_c.png',at);json.dump(M2,open('/tmp/ew/hero_c.json','w'));print(at.shape)
    S_=np.full((4*560,4*1120,3),(125,130,120),np.uint8)
    for q,(k,(C,O,f)) in enumerate(H.items()):
        for z,I in enumerate((C,O)):
            I=cv2.resize(I,None,fx=2,fy=2,interpolation=0)[40:560,40:];I=I[:,:520];aa=I[...,3:]/255.;Y=q//4*560;X=q%4*1120+z*540
            b=S_[Y:Y+I.shape[0],X:X+I.shape[1]];b[:]=b*(1-aa[:b.shape[0],:b.shape[1]])+I[:b.shape[0],:b.shape[1],:3]*aa[:b.shape[0],:b.shape[1]]
        cv2.putText(S_,k,(q%4*1120+5,q//4*560+545),0,.8,(255,255,255),2)
    [cv2.imwrite(f'/tmp/ew/cek{q}.png',S_[q//2*1120:q//2*1120+1120,q%2*2240:q%2*2240+2240]) for q in range(4)]
