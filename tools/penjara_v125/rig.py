# v125: rangka penjara 32-bit. Gambar desain (1254) + lembar 12 bagian -> bagian terpisah, lalu pose() merakit satu gambar.
import numpy as np,cv2,math
from PIL import Image
from scipy import ndimage as N
U='/mnt/user-data/uploads/'
DS=dict(api='05c737b0',tanah='3bcac448',angin='57cf46de',kayu='344654b8',petir='4a13f556')
BG=dict(api='692ede28',tanah='68167e17',angin='dfd20d8b',kayu='d3cfa638',petir='9a8d7a35')
def buka(f,mag):
    a=np.asarray(Image.open(U+f+'-image.png').convert('RGB')).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2]
    k=np.minimum(r,b)-g if mag else g-np.maximum(r,b)
    al=np.clip(1-(k-40)/90,0,1)
    if mag:
        lim=np.maximum(g,np.minimum(r,b)*.0+g);over=np.maximum(0,np.minimum(r,b)-g);a=a.copy();m=al<1;a[...,0]=np.where(m,r-over,r);a[...,2]=np.where(m,b-over,b)
    else:a=a.copy();a[...,1]=np.minimum(g,np.maximum(r,b))if False else np.where(k>0,np.maximum(r,b),g)
    al=np.where(al<.12,0,al);return np.dstack([a*al[...,None],al*255]).astype(np.float32)
def poli(pts,sh):
    m=np.zeros(sh,np.uint8);cv2.fillPoly(m,[np.array(pts,np.int32)],255);return m
TNG=[(310,1016),(290,970),(262,992),(238,1003),(222,1062),(120,1062),(20,1062),(20,815),(205,815),(203,760)]
LEHER=[(482,640),(488,760),(480,870),(452,935),(440,985),(418,985),(405,980),(386,1016),(364,985),(345,980),(326,1020)]
def garis(k):
    if k=='tanah':return [(203,470),(215,445),(262,398),(308,385),(330,340),(350,325),(372,345),(394,388),(440,402),(478,435),(500,475),(504,520),(545,508),(534,560),(520,600),(498,628)]+LEHER+TNG
    h={'api':(470,388),'petir':(441,384),'angin':(430,374),'kayu':(441,388)}[k];ex=dict(api=(580,492),petir=(568,500),angin=(555,503),kayu=(560,505))[k]
    return [(203,470),(203,432),(222,408),(240,418),(252,436),(330,418),(h[0]-28,424),(h[0]-8,h[1]),(h[0]+4,h[1]),(h[0]+12,430),(482,455),(505,458),(508,515),ex,(ex[0]-14,565),(535,612),(500,632)]+LEHER+TNG
class Rig:
    def __init__(s,k):
        s.k=k;mag=k=='kayu';D=buka(DS[k],mag);B=buka(BG[k],mag);s.D=D;sh=D.shape[:2]
        L,n=N.label(B[...,3]>60);ob=N.find_objects(L);R=[]
        # gabung komponen menurut sel 4x3
        for r in range(3):
            for c in range(4):
                best=[i+1 for i,o in enumerate(ob) if (o[0].start+o[0].stop)/2//(1024/3)==r and (o[1].start+o[1].stop)/2//(1536/4)==c and (L[o]==i+1).sum()>60]
                m=np.isin(L,best);m=N.binary_dilation(m,iterations=2);ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0];q=(B*m[...,None])[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];R.append(q)
        s.P=dict(zip(('geram','sakit','angkat','hantam','atapL','atapR','jeruji','roda','dinding','alas','rantai','unsur'),R))
        pl=poli(garis(k),sh)>0
        # samakan warna kulit & roda lembar bagian dengan gambar desain
        rata=lambda q,m:np.array([np.median(q[...,c][m]) for c in range(3)])+1
        q=s.P['geram'];n0=rata(q,(q[...,3]>200)&(q[...,:3].max(2)>70));n1=rata(D,pl&(D[...,3]>200)&(D[...,:3].max(2)>70));gn=np.clip(n1/n0,.78,1.15)
        for n in('geram','sakit','angkat','hantam'):s.P[n][...,:3]*=gn
        yy,xx=np.mgrid[0:sh[0],0:sh[1]];el=((xx-1007)/129)**2+((yy-1023)/146)**2;q=s.P['roda'];m1=(el>1.03)&(el<1.25)
        s.P['roda'][...,:3]*=np.clip(rata(D,m1&(D[...,:3].max(2)>60))/rata(q,(q[...,3]>200)&(q[...,:3].max(2)>60)),.75,1.15);print(k,gn.round(2))
        lan=np.zeros(sh,bool);lan[395:482,106:158]=True;lan[482:760,40:203]=True;lan&=~pl
        # lentera: mulai dari cincin gantungan
        lan[:398,:]=False;s.lentera=D*lan[...,None];s.kepala=D*pl[...,None]
        # pisahkan tangan dari kepala untuk pose serangan (kepala saja, menganga)
        tg=poli([(20,815),(236,815),(262,868),(300,905),(310,960),(300,975),(312,1020),(290,970),(262,992),(238,1003),(222,1062),(20,1062)],sh)>0
        s.nganga=s.kepala*(~tg)[...,None]
        # badan tanpa kepala, tangan, lentera
        H=N.binary_dilation(pl,iterations=3);b=D.copy();b[H]=0;b[lan]=0
        q=s.P['dinding'];m=(q[...,3]>200)&(q[...,:3].max(2)>50);alas=np.zeros(sh,bool);alas[975:1095,440:600]=True;q[...,:3]*=np.clip(rata(D,alas&(D[...,:3].max(2)>50))/rata(q,m),.6,1.2)
        w=s.P['dinding'];hh=int(w.shape[0]*.62);w=w[:hh];dx,dy,dw,dh=224,428,276,505
        W=cv2.resize(w,(dw,dh),interpolation=cv2.INTER_AREA);layer=np.zeros_like(D);layer[dy:dy+dh,dx:dx+dw]=W;layer[...,:3]*=.8
        isi=H&(layer[...,3]>200)&(np.arange(sh[0])[:,None]>446);b[isi]=layer[isi]
        sisa=H&~isi;sisa[:,:226]=False
        sisa[:430,:]&=True
        rgb=np.uint8(np.clip(b[...,:3],0,255));msk=np.uint8(sisa)*255;ip=cv2.inpaint(rgb,msk,7,cv2.INPAINT_TELEA);b[sisa,:3]=ip[sisa];b[sisa,3]=255
        if k=='tanah':
            for y in range(322,408):
                for x in range(300,410):
                    if H[y,x]:b[y,x]=D[y-14,x+112]
        # roda: kosongkan lubang, sisakan poros
        yy,xx=np.mgrid[0:sh[0],0:sh[1]];cx,cy=1007,1023;el=((xx-cx)/129)**2+((yy-cy)/146)**2<1;an=np.degrees(np.arctan2(yy-cy,(xx-cx)*146/129));rr=np.hypot(xx-cx,yy-cy)
        js=el&((np.abs((an+22.5)%45-22.5)<15)|(rr<56));ip=cv2.inpaint(np.uint8(np.clip(b[...,:3],0,255)),np.uint8(N.binary_erosion(js,iterations=1))*255,6,cv2.INPAINT_TELEA);b2=b.copy();m=js;b2[m,:3]=ip[m]*.8
        s.poros=D*(rr<50)[...,None];s.lub=el;s.badan=b2
        r=s.P['roda'];s.rd=r.shape[0]/2
        b2[428:486,150:226]=0;s.badan=b2
        # lubang untuk siluet: cahaya kurungan, sela roda, rongga mulut, mata
        lm=D[...,:3].max(2);z=np.zeros(sh,bool);cg=poli([(492,528),(625,548),(625,900),(492,900)],sh)>0;cg|=poli([(662,548),(985,520),(985,815),(830,840),(806,900),(662,900)],sh)>0
        batas=dict(api=150,tanah=150,angin=176,kayu=120,petir=150)[k];z=cg&(cv2.GaussianBlur(lm,(0,0),2)>batas);s.lg=np.zeros_like(D);s.lg[z]=255
        mu=poli([(262,668),(330,655),(385,672),(412,740),(418,830),(385,856),(290,858),(280,770)],sh)>0;gg=cv2.GaussianBlur(D[...,:3].mean(2),(0,0),2)<dict(angin=138,tanah=118).get(k,112);s.lk=np.zeros_like(D);s.lk[mu&gg]=255
        ey=poli([(212,525),(250,535),(250,585),(212,570)],sh)>0;ey|=poli([(300,545),(330,515),(400,512),(412,540),(380,570),(310,575)],sh)>0;s.lk[ey&(lm>200)&(D[...,:3].mean(2)>dict(api=125,tanah=130,angin=225,kayu=120,petir=175)[k])]=255
        # api/angin/petir di atap dipisah supaya bisa bergoyang
        at=np.zeros(sh,bool)
        if k!='tanah':
            a1=poli([(250,90),(620,80),(622,170),(560,212),(470,250),(390,282),(296,304),(286,290),(300,260),(250,250)],sh)>0;a2=poli([(738,90),(1240,80),(1240,300),(1100,262),(1040,290),(1000,300),(930,282),(860,245),(790,205),(742,170)],sh)>0;at=a1|a2
        s.atas=s.badan*at[...,None];s.badan=s.badan*(~at)[...,None]
    def lubang(s,**a):   # lubang siluet, dirender dengan gerak yang sama
        t=Rig.__new__(Rig);o=np.zeros_like(s.D);t.k='tanah';t.D=s.D;t.atas=o;t.badan=s.lg;t.kepala=t.nganga=s.lk;t.lentera=t.poros=o;t.lub=s.lub;t.rd=s.rd
        q=s.P['roda'];i=np.zeros_like(q);hh,ww=q.shape[:2];yy,xx=np.mgrid[0:hh,0:ww];i[(q[...,3]<60)&(np.hypot(xx-ww/2,yy-hh/2)<s.rd*.85)]=255;t.P={n:np.zeros_like(v) for n,v in s.P.items()};t.P['roda']=i
        return t.pose(**a)[0][...,3]
    def pose(s,S=.285,ss=2,lebar=(-300,1420),tinggi=(-170,1262),rot=0,piv=(1007,1215),dx=0,dy=0,sq=0,kep='desain',kx=0,ky=0,kr=0,tgn=None,tx=0,ty=0,tr=0,lent=0,pj=0,fas=0,rd=0,hx=0):
        if rot<0 and piv==(1007,1215):piv=(240,1215)
        Z=S*ss;w=int((lebar[1]-lebar[0])*Z);h=int((tinggi[1]-tinggi[0])*Z)
        c,d=math.cos(math.radians(rot)),math.sin(math.radians(rot))
        G=np.array([[Z,0,-lebar[0]*Z],[0,Z,-tinggi[0]*Z],[0,0,1.]])@np.array([[1,0,dx],[0,1,dy],[0,0,1.]])@np.array([[1,0,piv[0]],[0,1,piv[1]],[0,0,1.]])@np.array([[c,-d,0],[d,c,0],[0,0,1.]])@np.diag([1+sq*.5,1-sq,1.])@np.array([[1,0,-piv[0]],[0,1,-piv[1]],[0,0,1.]])
        out=np.zeros((h,w,4),np.float32)
        def tem(im,M=np.eye(3),k=1):
            T=(G@M)[:2];q=cv2.warpAffine(im,T,(w,h),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR);q=q*k;out[:]=q+out*(1-q[...,3:]/255)
        def rt(a,x,y,px,py,z=1):  # titik (px,py) bagian diletakkan di (x,y)
            c,d=math.cos(math.radians(a))*z,math.sin(math.radians(a))*z;return np.array([[c,-d,x-c*px+d*py],[d,c,y-d*px-c*py],[0,0,1.]])
        pre=lambda q:cv2.GaussianBlur(q,(0,0),max(.01,.42/Z)) if Z<.9 else q
        if not hasattr(s,'_c') or s._c!=Z:
            s._c=Z;s.b_={n:pre(getattr(s,n)) for n in('badan','atas','kepala','nganga','lentera','poros')};s.p_={n:cv2.GaussianBlur(q,(0,0),max(.01,.3/Z)) for n,q in s.P.items()}
        # unsur di atap bergoyang: geseran membesar ke atas
        a=s.b_['atas']
        if a[...,3].any():
            yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32);base=300-np.abs(xx-680)*-.0;j=np.clip((310-yy)/200,0,1);amp=dict(api=16,petir=10,angin=13,kayu=5)[s.k]
            a=cv2.remap(a,xx-amp*j*np.sin(fas*6.283+yy*.03+xx*.012),yy-amp*.5*j*np.sin(fas*6.283*1+xx*.03),cv2.INTER_LINEAR);tem(a)
        b=s.b_['badan']
        # panji bergoyang
        x0,x1,y0,y1=972,1200,478,845;q=b[y0:y1,x0:x1].copy();yy,xx=np.mgrid[0:y1-y0,0:x1-x0].astype(np.float32);j=np.clip(yy/330,0,1)**1.3*np.clip((xx-100)/40,0,1);b=b.copy();b[y0:y1,x0:x1]=cv2.remap(q,xx-(pj+9*np.sin(fas*6.283+yy*.018))*j,yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        tem(b)
        # jari-jari roda
        r=s.p_['roda'];z=150/s.rd;R1=rt(rd,0,0,r.shape[1]/2,r.shape[0]/2,z);M=np.array([[129/146,0,1007],[0,1,1023],[0,0,1.]])@R1
        full=cv2.warpAffine(r,M[:2],(s.D.shape[1],s.D.shape[0]),flags=cv2.INTER_LINEAR);tem(full*s.lub[...,None]);tem(s.b_['poros'])
        tem(s.b_['lentera'],rt(lent,131,402,131,402))
        K=rt(kr,480+kx,650+ky,480,650)
        if kep=='desain' and not tgn:tem(s.b_['kepala'],K)
        elif kep=='desain':tem(s.b_['nganga'],K)
        else:
            q=s.p_[kep];zz=1.42;tem(q,rt(kr,388+kx,(842 if s.k!='tanah' else 850)+ky,q.shape[1]*.5,q.shape[0]*.93,zz))
        if tgn:
            q=s.p_[tgn];H_,W_=q.shape[:2];e=(W_*.80,H_*.93) if tgn=='angkat' else (W_*.95,H_*.42);tem(q,rt(tr,350+tx,955+ty,e[0],e[1],1.32))
        o=cv2.resize(out,(w//ss,h//ss),interpolation=cv2.INTER_AREA);return o,(-lebar[0]+620)*S,(-tinggi[0]+1216)*S
def png(o):
    a=o[...,3:];return Image.fromarray(np.uint8(np.clip(np.dstack([np.where(a>1,o[...,:3]*255/np.maximum(a,1),0),a]),0,255)))
if __name__=='__main__':
    O=Image.new('RGBA',(2200,1750),'#6a6a88ff')
    for j,k in enumerate(DS):
        r=Rig(k)
        for i,a in enumerate((dict(),dict(kx=-14,ky=8,kr=-2,lent=9,pj=14,fas=.3,rd=15),dict(kep='geram',tgn='angkat',rot=5,tr=-14,tx=-45,ty=10),dict(kep='desain',tgn='hantam',tr=-22,rot=-2,kx=-20),dict(kep='sakit',tgn='angkat',tr=-30,tx=-70,rot=8,lent=18,pj=22))):
            q=png(r.pose(**a)[0]);q=q.resize((int(q.width*.9),int(q.height*.9)));O.alpha_composite(q,(i*440,j*350))
    O.save('/tmp/o.png')
