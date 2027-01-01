import sys
from rakit import *
# --- efek serangan, satuan piksel game dari jangkar (x ke depan positif), digambar menghadap kiri
def lut(k,c):
    c=np.float32(c);x=np.linspace(0,1,len(c));return np.stack([np.interp(k,x,c[:,j]) for j in range(4)],-1)
def pm(c):c=c.copy();c[...,:3]*=c[...,3:]/255;return c.astype(np.float32)
def sabit(F,cx,cy,rx,ry,warna,tebal=.27,garis=1,sudut=None):
    for a0,a1,al,tb in(sudut or[(-150,-60,1,1),(-150,0,1,1),(-120,18,.95,.9),(-70,24,.7,.6),(-20,26,.38,.34)]):
        N=rx*2+12;y,x=np.mgrid[:N*2,:N*2].astype(np.float32)/2-N/2;D=None
        for q in range(garis):
            s=1-q*.2;r=np.hypot(x/rx/s,y/ry/s);th=np.degrees(np.arctan2(y/ry,x/rx));u=np.clip((th-a0)/(a1-a0),0,1);inn=(th>a0)&(th<a1);tk=(tebal/(1.6 if garis>1 else 1))*tb*np.clip(np.sin(np.pi*np.clip(u**1.7,0,1)),0,1)**.9+.002
            e=np.clip((1-r)*rx*1.2,0,1)*np.clip((r-(1-tk))*rx*.8,0,1)*inn;c=lut(np.clip((1-r)/tk,0,1),warna);c[...,3]*=e*al;c=pm(c)
            if D is None:D=c
            else:over(D,c)
        D=D[:,::-1];F.setdefault('teb',[]).append(potong(D,N+cx*2*-1*-1,N+cy*2))   # jangkar: titik pusat badan di tanah
def potong(d,ax,ay):
    ys=np.where((d[...,3]>6).any(1))[0];xs=np.where((d[...,3]>6).any(0))[0]
    if not len(ys):return np.zeros((2,2,4),np.float32),0,0
    return d[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1],ax-xs[0],ay-ys[0]
API=[(10,30,120,0),(18,70,200,200),(30,140,255,245),(70,215,255,255),(225,252,255,255)]
def api(w,h,fn,sd):   # api piksel: fn(x,y)->daya 0..1, derau bergerak
    rg=np.random.default_rng(sd);n=cv2.resize(rg.random((h//5+2,w//7+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*.6+cv2.resize(rg.random((h//2+2,w//3+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*.4
    y,x=np.mgrid[:h,:w].astype(np.float32);k=np.clip(fn(x,y)*(.55+.9*n),0,1);k=np.floor(k*7)/6.5;k=np.where(k<.16,0,np.clip(k,0,1));d=pm(lut(k,API));return cv2.resize(d,(w*2,h*2),interpolation=cv2.INTER_NEAREST)
def efek(k,F):
    if k=='skel':sabit(F,10,56,86,62,[(255,252,240,255),(255,226,176,250),(232,140,70,170),(120,50,20,0)])
    if k=='gen':sabit(F,14,52,104,88,[(255,250,246,255),(255,170,150,255),(214,36,44,235),(90,0,16,0)],.36,1,[(-160,-70,1,1),(-160,20,1,1),(-120,36,1,.95),(-60,38,.75,.65),(-10,38,.4,.36)])
    if k=='zomb':sabit(F,12,50,82,66,[(250,246,214,255),(206,196,120,235),(120,112,50,140),(60,56,20,0)],.3,3,[(-140,-50,1,1),(-140,10,1,1),(-100,34,.95,.9),(-50,38,.7,.6),(-5,38,.36,.34)])
    if k=='elit':
        for i,(x0,x1,t,al) in enumerate([(40,112,9,1),(20,126,12,1),(48,136,9,.9),(84,140,6,.65),(112,142,3,.35)]):
            w,h=170,40;y,x=np.mgrid[:h*2,:w*2].astype(np.float32)/2;u=np.clip((x-x0)/(x1-x0),0,1);hh=t*np.sin(np.pi*u**2.2)**.8+.01;v=np.abs(y-20)/np.maximum(hh,.1);e=np.clip((1-v)*hh,0,1)*(u>0)*(u<1);c=lut(np.clip(v,0,1),[(255,255,255,255),(226,200,255,245),(150,90,220,190),(70,20,120,0)]);c[...,3]*=e*al
            if i in(1,2,3):   # kerucut angin di ujung tombak
                for rr in(0,1):
                    xx=x1-16-rr*14-(i-1)*6;R=8+rr*4+i*2;e2=np.clip(1.6-np.abs(np.hypot((x-xx)/.35,y-20)-R)/1.2,0,1)*(x<xx+2)*.75*al;c[...,:3]=np.where((e2*255>c[...,3])[...,None],(205,170,255),c[...,:3]);c[...,3]=np.maximum(c[...,3],e2*255)
            F.setdefault('teb',[]).append(potong(pm(c)[:,::-1],w*2,20*2+50*2))
    if k=='monk':
        for i in range(6):
            w,h=170,130;y,x=np.mgrid[:h*2,:w*2].astype(np.float32)/2;c=np.zeros((h*2,w*2,4),np.float32);al=[1,1,.95,.8,.5,.25][i]
            for q in range(3):
                X=76+i*9+q*9;R=20+i*7-q*5;
                if R<6:continue
                e=np.clip(2.2-np.abs(np.hypot((x-X+R*.45)/.5,y-65)-R)/(1.5-.15*i),0,1)*(x>X-R*.1);g_=[(255,255,236),(255,214,90),(240,150,30)][q];m=e*255*al>c[...,3];c[...,:3]=np.where(m[...,None],g_,c[...,:3]);c[...,3]=np.maximum(c[...,3],e*255*al)
            if i<2:e=np.clip(1-np.hypot((x-88)/16,(y-65)/24),0,1)**.7;c[...,:3]=np.where((e*230>c[...,3])[...,None],(255,246,200),c[...,:3]);c[...,3]=np.maximum(c[...,3],e*230)
            F.setdefault('teb',[]).append(potong(pm(c)[:,::-1],w*2,(65+53)*2))
    if k=='dog':
        for i in range(8):
            L=[40,84,112,116,116,108,80,50][i];x0=[0,0,0,0,4,16,44,74][i];w,h=128,64
            fn=lambda x,y:np.clip(1.25-np.abs(y-34-(x*.02))/(4+x*.19),0,1)*np.clip((x-x0+4)/8,0,1)*np.clip((L-x)/22,0,1)*1.15
            F.setdefault('teb',[]).append(potong(api(w,h,fn,i+3)[:,::-1],(w+40)*2,(34+36)*2))
    if k=='mage':
        for i in range(4):
            w,h=74,44;fn=lambda x,y:np.maximum(np.clip(1.5-np.hypot((x-54),(y-22))/12,0,1)*1.3,np.clip(1.15-np.abs(y-22-2*np.sin(x/5+i*1.6))/(1+x*.17),0,1)*np.clip(x/40,0,1)*(x<56));F.setdefault('bola',[]).append(potong(api(w,h,fn,i+20)[:,::-1],20*2,22*2))
        for i in range(5):
            w=h=84;R=[10,20,28,33,36][i];a=[1.3,1.2,1,.75,.45][i];fn=lambda x,y:np.clip(1.3-np.abs(np.hypot(x-42,y-42)-R*.55)/(R*.5),0,1)*a;F.setdefault('ledak',[]).append(potong(api(w,h,fn,i+40),42*2,42*2))
# --- kepingan: nama, jenis, x, y pada pose terluka (koordinat lembar), putaran, skala. jenis: k tengkorak, b tulang, m logam, s batu, c kain, d daging, g kaca, l lonceng, w kayu
K=dict(
skel=[('hat','m',1045,772,55,.92),('skull','k',995,758,28,.62),('chest','m',958,872,20,.68),('scarf','c',1085,880,12,.62),('hips','c',912,985,8,.7),('arm1','b',868,882,28,.6),('arm2','b',1040,925,-12,.66),('saber','m',745,855,22,.74),('leg1','b',778,1010,24,.7),('leg2','b',965,1080,-16,.7),('rib','b',935,905,10,.62),('spine','b',960,915,20,.62)],
elit=[('helm','m',1062,742,25,.55),('skull','k',1018,738,25,.52),('chest','m',962,812,18,.58),('bahu','m',1032,815,12,.56),('hips','m',892,948,20,.72),('kain','c',1050,1000,8,.7),('arm1','b',985,872,12,.52),('arm2','b',885,845,14,.5),('leg1','m',790,1022,26,.64),('leg2','m',952,1078,-10,.64),('mata','m',742,790,27,.95),('gagang','w',975,915,28,.95)],
zomb=[('kepala','K',945,715,32,.64),('badan','d',962,830,20,.78),('batu','s',1092,785,14,.72),('tali','c',1000,850,0,.7),('pinggul','c',880,972,14,.82),('lumut','c',1045,800,0,.6),('arm1','d',1072,905,-24,.66),('arm2','d',770,850,75,.66),('leg1','d',722,1030,30,.74),('leg2','d',952,1092,-8,.74),('kerikil','s',1120,720,0,.8),('jamur','c',862,770,0,.6)],
monk=[('skull','k',1070,668,26,.58),('tasbih','w',1010,728,10,.64),('chest','b',985,800,18,.72),('jubah','c',1062,812,8,.62),('hips','c',948,952,15,.74),('tangan','S',712,780,-88,.64),('lengan','s',872,785,38,.6),('arm2','b',1130,862,-75,.56),('leg1','d',790,950,36,.7),('leg2','d',956,1085,-6,.7),('jari','s',690,840,0,.8),('rib','b',965,835,10,.6)],
dog=[('kepala','S',985,702,18,.68),None,('dada','s',932,835,26,.6),('rusuk','b',955,905,38,.66),('pinggul','s',1005,958,40,.62),('lonceng','l',893,765,0,.5),('kd','s',810,905,58,.56),('kj','s',775,815,62,.56),('kbd','s',995,1060,-4,.62),('kbj','s',888,1030,10,.56),None,('kerikil','s',940,820,0,1)],
mage=[('topi','c',1085,716,20,.74),('skull','k',1008,755,34,.64),('dada','c',972,832,20,.84),('ikat','c',920,925,10,.8),('jubah','c',880,1035,20,.95),('lengan1','c',1070,905,-36,.74),('lengan2','c',842,805,12,.74),('tongkat','w',800,685,68,.55),('lentera','g',746,728,14,.76),('kertas','c',980,845,0,.7),('sobek','c',1045,1000,0,.9),('rib','b',930,870,0,.62)],
arch=[('tudung','c',1052,800,25,.7),('skull','k',1000,800,20,.54),('chest','b',940,930,10,.68),('jubah','c',1052,962,8,.92),('hips','c',930,992,10,.68),('tabung','w',985,1012,0,.68),('arm1','b',830,895,28,.52),('arm2','b',1112,928,-55,.52),('leg1','b',800,1040,22,.68),('leg2','b',965,1110,-10,.68),('busur','w',752,850,0,1.25),('panah','w',1000,985,62,.8)],
gen=[('helm','m',1042,772,24,.58),('skull','k',988,795,20,.54),('chest','m',952,892,15,.64),('bahu','m',1026,862,8,.58),('hips','m',937,1012,12,.74),('bendera','w',1142,785,26,.6),('arm1','m',892,920,12,.52),('arm2','m',835,945,22,.52),('leg1','m',800,1090,26,.64),('leg2','m',957,1140,-6,.64),('golok','M',705,1030,-20,.86),('tali','c',920,975,8,.5)])
REBAH=dict(arm1=75,arm2=75,leg1=90,leg2=-90,kd=90,kj=90,kbd=-90,kbj=90,busur=90,bendera=90,tongkat=0,lentera=88,tangan=-90,lengan=45,hat=0,tabung=90,sobek=90,jubah=0,spine=90,lengan1=80,lengan2=80,ikat=88)
def kepingan(k,F,sa,AN):
    L=[];ax=AN[3];x0,y0,x1,y1=P[k]['pose'][3][0];gy=y1-(3 if k!='mage' else -34);ht=(gy-y0)
    for q,(bb,a) in zip(K[k],P[k]['kep']):
        if not q:continue
        n,jn,x,y,rot,s=q;sc=sa*s;h,w=a.shape[:2];o=cv2.resize(np.pad(a,((6,6),(6,6),(0,0))),(round((w+12)*sc*2),round((h+12)*sc*2)),interpolation=cv2.INTER_AREA);F['k_'+n]=[(o,o.shape[1]/2,o.shape[0]/2)]
        ra=86 if k=='mage' and n in('jubah','dada') else REBAH.get(n,0);c,t=abs(math.cos(math.radians(ra))),abs(math.sin(math.radians(ra)));gr=max(3,(h*c+w*t)*sc/2*.86);X,Y=(x-ax)*sa,(y-gy)*sa;u=min(1,-Y/(ht*sa));bt=dict(k=.5,K=.34,c=.05,l=.45,g=.2,s=.18,S=.16,d=.12).get(jn,.28)
        kp=jn in'kK' or n in('helm','hat','topi','tudung') or(k=='dog' and n=='kepala')
        L.append([n,jn,round(X,1),round(Y,1),rot,0 if kp else round(2+13*(1-u)),round(max(-2.4,min(2.4,X*.045+(.5 if kp else 0))),2),round(-(4.9 if kp else 1.0+2.4*u)*(.72 if jn in'sSdK' else 1),2),ra,round(gr,1),bt])
    pr=dict(c=0,w=1);return sorted(L,key=lambda q:(0 if q[1]=='c' and q[0]!='topi' and q[0]!='tudung' else 1,q[2]))
def atlas(k):
    F,adv,sa,AN,simpan=buat(k);efek(k,F);kp=kepingan(k,F,sa,AN)
    if k=='dog':
        for n,i,s in(('surai',1,.62),('ekor',10,.66)):
            a=P[k]['kep'][i][1];F['a_'+n]=[(lambda o:(o,o.shape[1]/2,o.shape[0]))(cv2.resize(a,None,fx=sa*s*2,fy=sa*s*2,interpolation=cv2.INTER_AREA))]
    if k=='arch':a=P[k]['kep'][11][1];o=cv2.resize(a,None,fx=sa*.95*2,fy=sa*.95*2,interpolation=cv2.INTER_AREA);F['anak']=[(o,0,o.shape[0]/2)]
    L=[];sn=set()
    for v in F.values():
        for f in v:
            if id(f[0]) not in sn:sn.add(id(f[0]));L.append(f[0])
    AW=2000;x=y=rh=0;pos={}
    for a in sorted(L,key=lambda a:-a.shape[0]):
        h,w=a.shape[:2]
        if x+w>AW:x=0;y+=rh+2;rh=0
        pos[id(a)]=(x,y);x+=w+2;rh=max(rh,h)
    at=np.zeros((y+rh,AW,4),np.float32)
    for a in L:px,py=pos[id(a)];at[py:py+a.shape[0],px:px+a.shape[1]]=a
    al=at[...,3:];o=np.dstack([np.where(al>0,at[...,:3]*255/np.maximum(al,1),0),al]);im=Image.fromarray(np.clip(np.nan_to_num(o),0,255).astype('uint8'));im.save(f'uji/m8_{k}.webp',quality=92,method=5)
    meta={n:[[*map(int,pos[id(a)]),a.shape[1],a.shape[0],round(float(ax),1),round(float(ay),1)] for a,ax,ay in v] for n,v in F.items()};meta['hd']=2
    json.dump(dict(meta=meta,adv=round(adv,4),kp=kp),open(f'm_{k}.json','w'));import os;print(k,im.size,os.path.getsize(f'uji/m8_{k}.webp')//1024,'KB adv',round(adv,3))
if __name__=='__main__':
    import os;os.makedirs('uji/snd',exist_ok=True)
    for k in sys.argv[1].split(','):atlas(k)
