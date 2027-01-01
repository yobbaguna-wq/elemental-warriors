import pickle,numpy as np,cv2,json,math,sys
from PIL import Image,ImageDraw
from scipy import ndimage as nd
P=pickle.load(open('p.pkl','rb'));r_=np.random.default_rng(5)
def topeng(a,pts,balik=False):
    m=Image.new('L',(a.shape[1]*2,a.shape[0]*2));ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in pts],fill=255)
    m=(np.asarray(m.resize((a.shape[1],a.shape[0]),Image.BOX),np.float32)/255)[...,None];return a*((1-m) if balik else m)
def over(d,s): d[:]=s+d*(1-s[...,3:]/255)
def tempel(d,a,piv,to,deg=0,sx=1,sy=1):
    c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg));M=np.float32([[c*sx,-s*sy,0],[s*sx,c*sy,0]]);M[:,2]=np.float32(to)-M[:,:2]@np.float32(piv)
    over(d,np.clip(cv2.warpAffine(a,M,(d.shape[1],d.shape[0]),flags=cv2.INTER_AREA if sx<.9 else cv2.INTER_LINEAR),0,255))
def bersih(a,n=400):
    l,k=nd.label(a[...,3]>30);z=nd.sum(a[...,3]>30,l,range(1,k+1)) if k else [];m=nd.binary_dilation(np.isin(l,[i+1 for i,v in enumerate(z) if v>=n]),iterations=2);return a*m[...,None]
def isi(a,pts,w):   # tambal lubang di belakang kaki/lengan
    d=np.zeros_like(a);m=topeng(np.ones_like(a)*255,pts);d[...,:3]=np.float32(w)*m[...,3:]/255;d[...,3]=m[...,3];o=d;over(o,a);return o
def sud(dx,dy):return math.degrees(math.atan2(-dx,dy))
# K: badan, jangkar x, tanah y, skala game, pinggul (jauh, dekat), langkah R, skala kaki, panjang paha, kaki: [pinggul, lutut, tumit] dekat & jauh, naik-turun
S=lambda k,n=2:P[k]['pose'][n][1]
B={}
b=topeng(P['skel']['desain'],[(425,850),(495,800),(530,812),(598,788),(600,835),(545,850),(538,890),(530,905),(525,1010),(600,1100),(600,1200),(300,1200),(300,1100),(430,1000)],1)
b=topeng(b,[(765,950),(778,925),(800,908),(850,920),(870,915),(1100,990),(1100,1200),(780,1200)],1)
B['skel']=dict(b=bersih(isi(bersih(b,6000),[(530,795),(604,785),(606,870),(550,880)],(44,24,18)),6000),ax=620,gy=1162,sc=.09,hip=[(705,800),(630,770)],R=150,ks=1.75,lp=165,kk=[[(218,895),(163,935),(180,1045)],[(478,900),(455,962),(485,1050)]],bob=9,miring=1.4)
b=topeng(P['elit']['desain'],[(380,935),(440,922),(538,922),(540,952),(752,952),(757,925),(836,906),(930,1018),(930,1254),(200,1254),(200,1000),(330,960)],1)
B['elit']=dict(b=bersih(b,9000),ax=650,gy=1215,sc=.098,hip=[(690,872),(625,872)],R=125,ks=1.43,lp=150,kk=[[(190,895),(170,975),(175,1062)],[(490,890),(480,975),(483,1062)]],bob=7,miring=.5)
z=S('zomb');LA=[(222,262),(300,252),(322,300),(317,345),(306,385),(302,410),(284,440),(290,520),(275,546),(172,540),(176,490),(203,430),(229,362),(240,330),(254,305),(238,275)];LJ=[(70,284),(86,284),(100,290),(134,290),(122,345),(100,395),(84,412),(106,450),(106,505),(78,540),(0,540),(0,460),(22,400),(34,335),(56,300)]
zd,zj=topeng(z,LA),topeng(z,LJ);zb=topeng(topeng(z,LA,1),LJ,1)
zb=topeng(zb,[(136,400),(150,416),(158,402),(170,420),(184,396),(199,398),(215,430),(215,546),(85,546),(85,495),(140,480)],1);zb=topeng(zb,[(362,447),(380,430),(395,456),(401,433),(434,430),(480,500),(480,546),(320,546),(320,500),(385,470)],1)
zb=isi(bersih(zb,4000),[(200,330),(240,300),(250,262),(322,262),(325,420),(300,440),(215,410)],(74,42,34))
B['zomb']=dict(b=zb,ax=270,gy=541,sc=.194,hip=[(215,372),(375,372)],R=34,ks=.78,lp=70,kk=[[(185,915),(165,1010),(180,1095)],[(480,910),(480,1010),(505,1095)]],bob=5,miring=1.1,arm=[(zj,(98,285),-1),(zd,(275,262),1)])
m=S('monk');c=m[...,:3]/np.maximum(m[...,3:],1)*255;kn=nd.binary_dilation((c[...,0]-c[...,2]>112)&(m[...,3]>100),iterations=4)
w=topeng(np.ones_like(m),[(113,455),(120,430),(133,412),(330,412),(345,577),(60,577),(60,505),(113,478)])[...,0]>.5
B['monk']=dict(b=bersih(m*(~(w&~kn))[...,None],4000),ax=212,gy=571,sc=.19,hip=[(190,392),(246,392)],R=48,ks=.72,lp=82,kk=[[(180,890),(160,1010),(172,1095)],[(475,890),(482,1010),(492,1095)]],bob=6,miring=.9)
a=S('arch');D=(30,24,42);a=topeng(a,[(150,405),(172,386),(234,370),(238,392),(200,412),(190,420),(208,445),(224,470),(226,495),(247,520),(247,546),(138,546),(138,513),(194,490),(184,455),(152,428)],1);a=topeng(a,[(328,418),(345,412),(378,445),(378,466),(357,482),(347,500),(408,518),(412,546),(293,546),(296,515),(303,495),(322,460),(332,450)],1)
a0=S('arch');jb=topeng(np.ones_like(a0),[(192,392),(240,366),(330,400),(402,430),(398,468),(365,482),(300,492),(226,474),(204,440)])[...,0]>.5
ls=jb&(a0[...,3]>128)&(a[...,3]<128);ls=nd.binary_dilation(ls,iterations=2)&jb;fl=np.zeros_like(a);fl[ls]=(15,11,21,255);over(fl,a);a=fl
B['arch']=dict(b=bersih(a),ax=280,gy=541,sc=.226,hip=[(225,392),(325,400)],R=44,ks=.68,lp=78,kk=[[(180,880),(115,925),(180,1085)],[(472,880),(410,925),(470,1085)]],bob=4,miring=.5,naik=8)
q=S('gen');c=q[...,:3]/np.maximum(q[...,3:],1)*255;kn=nd.binary_dilation(nd.binary_opening((c[...,0]-c[...,2]>75)&(c[...,0]-c[...,1]>75)&(q[...,3]>100),iterations=1),iterations=3)
w=topeng(np.ones_like(q),[(60,466),(130,462),(182,474),(250,474),(345,458),(345,600),(60,600)])[...,0]>.5
q=q*(~(w&~kn))[...,None]
B['gen']=dict(b=bersih(q,6000),ax=218,gy=592,sc=.22,hip=[(190,425),(245,425)],R=46,ks=.67,lp=76,kk=[[(165,885),(155,1000),(165,1080)],[(440,885),(435,1000),(445,1080)]],bob=5,miring=.7)
CW,CH=1700,1500
def potkaki(k,n):
    (x0,y0,_,_),a=P[k]['kep'][n];j=[(x-x0,y-y0) for x,y in B[k]['kk'][n-8]];h,w=a.shape[:2];H,L,T=j
    def belah(p,q0,q1):   # garis potong tegak lurus di sendi
        dx,dy=q1[0]-q0[0],q1[1]-q0[1];n_=math.hypot(dx,dy);y,x=np.mgrid[:h,:w];return ((x-p[0])*dx+(y-p[1])*dy)/n_
    s1=belah(L,(0,0),(0,1));s2=belah(T,(0,0),(0,1))
    return dict(p=a*np.clip(8-s1,0,1)[...,None],s=a*(np.clip(s1+8,0,1)*np.clip(5-s2,0,1))[...,None],f=a*np.clip(s2+5,0,1)[...,None],H=H,L=L,T=T)
def kaki(d,G,K,hip,ank,pit,ks,lp):
    lb=math.hypot(K['T'][0]-K['L'][0],K['T'][1]-K['L'][1])*ks;l0=math.hypot(K['L'][0]-K['H'][0],K['L'][1]-K['H'][1])*ks
    dx,dy=ank[0]-hip[0],ank[1]-hip[1];L=math.hypot(dx,dy);mx=lp+lb-1
    if L>mx:dx*=mx/L;dy*=mx/L;L=mx
    A=math.acos(max(-1,min(1,(lp*lp+L*L-lb*lb)/(2*lp*L))));t=math.atan2(dy,dx)+A;kn=(hip[0]+lp*math.cos(t),hip[1]+lp*math.sin(t));an=(hip[0]+dx,hip[1]+dy)
    p0=sud(K['L'][0]-K['H'][0],K['L'][1]-K['H'][1]);s0=sud(K['T'][0]-K['L'][0],K['T'][1]-K['L'][1])
    # paha dipanjangkan sepanjang tulangnya lewat dua tempelan
    q=sud(kn[0]-hip[0],kn[1]-hip[1])-p0
    if lp>l0*1.12:tempel(d,K['p'],K['H'],hip,q,ks,ks)
    tempel(d,K['p'],K['L'],kn,q,ks,ks);tempel(d,K['f'],K['T'],an,pit,ks,ks);tempel(d,K['s'],K['L'],kn,sud(an[0]-kn[0],an[1]-kn[1])-s0,ks,ks)
def jejak(p,R,u_):
    if p<.6:u=p/.6;e=max(0,(u-.78)/.22);return -R+2*R*u,(e*.13+.05*max(0,1-u/.12))*u_,(14*(1-u/.12) if u<.12 else -20*e)
    u=(p-.6)/.4;e=u*u*(3-2*u);return R-2*R*e,(math.sin(math.pi*u)*.24+.13*(1-u)**2+.05*u**4)*u_,-20*(1-u)**1.5+14*u**2-16*math.sin(math.pi*u)*(1-u)
def warp(a,dx,dy):
    h,w=a.shape[:2];y,x=np.mgrid[:h,:w].astype(np.float32);return cv2.remap(a,(x-dx).astype(np.float32),(y-dy).astype(np.float32),cv2.INTER_LINEAR,borderValue=0)
def kain(k,a,ph,ax,gy,sc,A=1.):   # kain/api melambai; satuan tinggi 100 px game
    h,w=a.shape[:2];y,x=np.mgrid[:h,:w].astype(np.float32);X,Y=(x-ax)*sc,(gy-y)*sc;f=np.sin(ph-X/9)
    if k in('zomb','gen'):return a
    if k=='dog':
        c=a[...,:3]/np.maximum(a[...,3:],1)*255;m=((c[...,2]-c[...,0]>70)&(a[...,3]>90)).astype(np.float32);m=cv2.GaussianBlur(nd.binary_dilation(m>0,iterations=3).astype(np.float32),(0,0),5/sc/3)*(Y>32)*np.clip((X+22)/18,0,1)
        return warp(a,1.1*A/sc*m*np.sin(ph+Y/6),2.0*A/sc*m*f)
    if k=='mage':m=np.clip((52-Y)/42,0,1)+.5*np.clip((X-14)/16,0,1);return warp(a,2.6*A/sc*m*np.sin(ph+Y/11),.8*A/sc*m*f)
    m=dict(skel=lambda:np.clip((X-14)/16,0,1)*(Y>42),elit=lambda:np.clip((X-10)/14,0,1)*((Y>34)*(Y<68) if h>1000 and sc<.15 else (Y>18)*(Y<45)*(w<1300)),monk=lambda:np.clip((X-10)/16,0,1)*(Y>26)*(Y<84),arch=lambda:np.clip((X-16)/16,0,1))[k]()
    return warp(a,0,2.0*A/sc*m*f)
def condong(a,kx,gy,pw=1.25):
    h,w=a.shape[:2];y=np.mgrid[:h,:w][0].astype(np.float32);return warp(a,kx*np.clip((gy-y)/gy,0,1)**pw,0)
def buat(k):
    F={}
    def simpan(n,d,sc,ax,ay):
        o=cv2.resize(d,(round(d.shape[1]*sc*2),round(d.shape[0]*sc*2)),interpolation=cv2.INTER_AREA);ys=np.where((o[...,3]>10).any(1))[0];xs=np.where((o[...,3]>10).any(0))[0];x0,y0=max(0,xs[0]-1),max(0,ys[0]-1)
        F.setdefault(n,[]).append((o[y0:ys[-1]+2,x0:xs[-1]+2],ax*sc*2-x0,ay*sc*2-y0))
    adv=0
    if k in B:
        q=B[k];b=q['b'];sc=q['sc'];u_=14/sc;W,H=b.shape[1],b.shape[0];OX,OY=300,160;h_,w_=H+OY+120,W+600;KN,KF=potkaki(k,8),potkaki(k,9);ax,gy=q['ax']+OX,q['gy']+OY
        sole=lambda K,n:(P[k]['kep'][n][1].shape[0]-4-K['T'][1])*q['ks']
        def badan(d,ph,bx,by,rot):
            tempel(d,kain(k,b,ph,q['ax'],q['gy'],sc),(q['ax'],q['gy']*.75),(ax+bx,OY+q['gy']*.75+by),rot)
            for a,pv,s in q.get('arm',[]):
                if s>0:tempel(d,a,pv,(OX+pv[0]+bx,OY+pv[1]+by),-7*math.sin(ph/2))
        def belakang(d,ph,bx,by):
            for a,pv,s in q.get('arm',[]):
                if s<0:tempel(d,a,pv,(OX+pv[0]+bx,OY+pv[1]+by),7*math.sin(ph/2))
        nk=q.get('naik',0)
        for i in range(12):
            p=i/12;d=np.zeros((h_,w_,4),np.float32);bob=q['bob']/1.0*(1+.6*math.cos(4*math.pi*(p-.02)))*(.12/sc if sc<.15 else 1)*.6-nk*(.5-.5*math.cos(4*math.pi*p))
            belakang(d,4*math.pi*p,0,bob)
            for K,n,o,hp in((KF,9,.5,q['hip'][0]),(KN,8,0,q['hip'][1])):
                x,y,pit=jejak((p+o)%1,q['R'],u_);kaki(d,0,K,(OX+hp[0],OY+hp[1]+bob),(OX+hp[0]+x*(1 if k!='zomb' else 1)-(.06/sc*10),gy-sole(K,n)-y),pit,q['ks'],q['lp'])
            badan(d,4*math.pi*p,0,bob,-q['miring']*math.sin(4*math.pi*p+.6));simpan('walk',d,sc,ax,gy)
        for i in range(8):
            p=i/8;d=np.zeros((h_,w_,4),np.float32);n_=math.sin(2*math.pi*p);by=(1.4+.9*n_)*.1/sc*2
            belakang(d,.8*n_,0,by)
            for K,n,hp,o in((KF,9,q['hip'][0],.55),(KN,8,q['hip'][1],-.45)):kaki(d,0,K,(OX+hp[0],OY+hp[1]+by),(OX+hp[0]+o*q['R'],gy-sole(K,n)),0,q['ks'],q['lp'])
            badan(d,2*math.pi*p,0,by,.7*n_);simpan('idle',d,sc,ax,gy)
        adv=12/(2*q['R']*sc/.6)
    elif k=='mage':
        b=S('mage');ax,gy,sc=213,b.shape[0]+32,.22
        for nm,N,A,ln in(('walk',12,1.15,-6),('idle',8,.8,0)):
            for i in range(N):
                p=i/N;d=np.zeros((b.shape[0]+160,b.shape[1]+240,4),np.float32);tempel(d,kain(k,b,2*math.pi*p,ax,gy,sc,A),(0,0),(120,60+9*math.sin(2*math.pi*p)));simpan(nm,condong(d,ln/sc*.5,gy+60) if ln else d,sc,ax+120,gy+60)
        adv=.22
    else:
        a=S('dog');sc=.195;gy=404;ax=262
        LG=dict(ff=([(90,292),(138,292),(145,330),(140,412),(10,412),(10,372),(74,335)],(114,268),(108,338)),nf=([(200,256),(248,256),(264,290),(268,412),(145,414),(145,376),(197,338)],(222,258),(232,338)),fh=([(280,280),(336,270),(352,298),(360,335),(355,412),(258,412),(258,376),(302,342),(300,322)],(308,280),(330,338)),nh=([(376,262),(402,256),(418,288),(442,290),(448,320),(468,345),(480,410),(380,410),(380,382),(406,345),(400,318),(368,296)],(392,262),(434,336)))
        b=a
        for v in LG.values():b=topeng(b,v[0],1)
        b=isi(isi(bersih(b,3000),[(196,250),(252,250),(262,292),(204,292)],(52,50,50)),[(376,255),(408,252),(410,285),(376,290)],(70,64,58))
        def kk(d,n,up,lo,bx,by,rot):
            pts,pv,an=LG[n];l=topeng(a,pts);y=np.mgrid[:l.shape[0],:l.shape[1]][0];U=l*np.clip(an[1]+5-y,0,1)[...,None];Lw=l*np.clip(y-an[1]+5,0,1)[...,None]
            c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot));X,Y=pv[0]-ax,pv[1]-250;T=(ax+bx+c*X-s*Y+300,250+by+s*X+c*Y+160)
            v=(an[0]-pv[0],an[1]-pv[1]);cu,su=math.cos(math.radians(up)),math.sin(math.radians(up));K=(T[0]+cu*v[0]-su*v[1],T[1]+su*v[0]+cu*v[1]);tempel(d,Lw,an,K,lo);tempel(d,U,pv,T,up)
        for i in range(12):   # lari: kumpul -> tolak -> melayang -> mendarat
            p=i/12;d=np.zeros((a.shape[0]+330,a.shape[1]+600,4),np.float32);s=lambda f:math.sin(2*math.pi*(p+f));by=-16*max(0,s(.02))-2;rot=5.5*s(.30)
            for n,ph in(('ff',.06),('fh',.46)):
                w=s(ph);kk(d,n,34*w,(34*w+(-46 if n=='ff' else 40)*max(0,s(ph+.25))*.9),0,by,rot)
            tempel(d,kain(k,b,4*math.pi*p,ax,gy,sc,1.5),(ax,250),(ax+300,410+by),rot)
            for n,ph in(('nf',0),('nh',.40)):
                w=s(ph);kk(d,n,36*w,(36*w+(-46 if n=='nf' else 40)*max(0,s(ph+.25))*.9),0,by,rot)
            simpan('walk',d,sc,ax+300,gy+160)
        for i in range(8):
            p=i/8;d=np.zeros((a.shape[0]+330,a.shape[1]+600,4),np.float32);tempel(d,kain(k,a,2*math.pi*p,ax,gy,sc,1.1),(0,0),(300,160));simpan('idle',condong(d,1.5*math.sin(2*math.pi*p),gy+160),sc,ax+300,gy+160)
        adv=12/115
    # serangan & terluka
    sa=dict(skel=.244,elit=.231,zomb=.194,monk=.19,dog=.195,mage=.22,arch=.226,gen=.22)[k]
    AN=dict(skel=(275,940,345,940),elit=(325,1003,300,910),zomb=(270,985,319,920),monk=(265,985,288,905),dog=(314,890,312,960),mage=(330,920,300,900),arch=(390,980,355,955),gen=(300,1030,253,915))[k];GN=(-3,)*4 if k!='mage' else (26,80,32,34)
    def pose(n):
        (x0,y0,x1,y1),a=P[k]['pose'][n];d=np.zeros((a.shape[0]+260,a.shape[1]+700,4),np.float32);ox=round(d.shape[1]/2-(AN[n]-x0));oy=200;ox=max(2,min(ox,d.shape[1]-a.shape[1]-2));d[oy:oy+a.shape[0],ox:ox+a.shape[1]]=a
        return d,AN[n]-x0+ox,a.shape[0]+GN[n]+oy
    PS=[pose(n) for n in range(4)];u=1/sa
    def g(n,lean,ph,A=1.):
        d,ax,gy=PS[n];simpan('atk2' if n<3 or 0 else 'hurt',condong(kain(k,d,ph,ax,gy,sa,A),lean*u,gy),sa,ax,gy)
    fo=2 if k in('skel',) else 0 if k=='elit' else 1
    for n,l,ph in((0,-13,0),(0,-5,1),(0,1,2),(0,2.4,3.2),(0,7,4.2),(1,10,0),(1,-2.5,1),(1,0,2.4),(fo,-1.5 if fo!=1 else 6,3.6),(2,-5 if k!='skel' else 5,4.6)):g(n,l,ph,1.3)
    for l in(-12,0,2):g(3,l,l/4)
    F['atk']=[F['atk2'][i] for i in([2,4,6,8,9]+[9]*5)][:dict(skel=5,elit=5,zomb=5,monk=6,dog=6,mage=8,arch=9,gen=6)[k]];F['death']=[F['hurt'][1]]
    return F,adv,sa,AN,simpan
