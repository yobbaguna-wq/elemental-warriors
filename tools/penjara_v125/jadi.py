import sys,json,os,numpy as np,cv2
from PIL import Image
from multiprocessing import Pool
from rig import *
def over(D,c):D[:]=c+D*(1-c[...,3:]/255)
def lut(k,c):
    c=np.float32(c);x=np.linspace(0,1,len(c));return np.stack([np.interp(k,x,c[:,j]) for j in range(4)],-1)
def pot(q,ax,ay):
    a=q[...,3]>5;ys=np.where(a.any(1))[0];xs=np.where(a.any(0))[0];return q[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1],ax-xs[0],ay-ys[0]
WR=dict(api=[(255,252,225,255),(255,214,80,255),(255,110,20,235),(150,20,0,0)],tanah=[(255,250,225,255),(238,196,110,255),(170,108,40,230),(80,44,10,0)],angin=[(255,255,255,255),(232,240,255,245),(160,180,220,200),(90,110,160,0)],kayu=[(246,255,214,255),(170,236,80,255),(60,150,30,230),(16,60,8,0)],petir=[(255,250,255,255),(226,170,255,255),(150,60,240,235),(60,10,120,0)])
def sabit(k):
    o=[];rx,ry=108,92;n=rx*2+16
    for a0,a1,al,tb in[(-165,-70,1,1),(-165,10,1,1),(-125,38,1,.95),(-70,42,.8,.66),(-15,42,.42,.38)]:
        y,x=np.mgrid[:n*2,:n*2].astype(np.float32)/2-n/2;r=np.hypot(x/rx,y/ry);th=np.degrees(np.arctan2(y/ry,x/rx));u=np.clip((th-a0)/(a1-a0),0,1);tk=.4*tb*np.clip(np.sin(np.pi*u**1.7),0,1)**.9+.002
        e=np.clip((1-r)*rx*1.2,0,1)*np.clip((r-(1-tk))*rx*.8,0,1)*(th>a0)*(th<a1);c=lut(np.clip((1-r)/tk,0,1),WR[k]);c[...,3]*=e*al;c[...,:3]*=c[...,3:]/255;c=c[:,::-1].astype(np.float32);o.append(pot(c,n+18*2,n+64*2))
    return o
si=lambda u:float(np.sin(u*2*np.pi))
def gerak(r):
    F={}
    def P(**a):q,ax,ay=r.pose(S=.28,ss=2,**a);return pot(q,ax,ay)
    F['idle']=[P(ky=6*si(i/8),kr=1.3*si(i/8+.1),lent=5*si(i/8+.3),fas=i/8,sq=.005*si(i/8)) for i in range(8)]
    F['walk']=[P(ky=7*si(i/8),kr=1.6*si(i/8+.1),lent=10*si(i/8+.3),fas=i/8,rd=-i*45/8,dy=-5*abs(si(i/8)),rot=.7+.7*si(i/8),pj=10) for i in range(8)]
    g,o,a,h='geram','desain','angkat','hantam'
    SW=[dict(kep=g,tgn=a,rot=2,tr=-22,tx=-40,ty=20),dict(kep=g,tgn=a,rot=5,tr=4,tx=-20,lent=-8,kx=10),dict(kep=g,tgn=a,rot=5.7,tr=8,tx=-16,ty=-6,lent=-10,kx=13),dict(kep=g,tgn=a,rot=6.2,tr=12,tx=-10,ty=-10,lent=-12,kx=14),
        dict(kep=o,tgn=a,rot=3,tr=-8,tx=-40,kx=-6,lent=-6),dict(kep=o,tgn=a,rot=-1,dx=-45,tr=-42,tx=-70,kx=-14,lent=8),dict(kep=o,tgn=a,rot=-2.6,dx=-78,tr=-84,tx=-100,ty=6,kx=-22,kr=-3,lent=17,pj=20),dict(kep=o,tgn=h,rot=-2.6,dx=-82,tr=8,tx=-88,kx=-22,kr=-3,lent=18,pj=24),
        dict(kep=o,tgn=h,rot=-2,dx=-66,tr=-6,tx=-66,kx=-14,kr=-2,lent=10,pj=14),dict(kep=g,tgn=h,rot=-1.2,dx=-42,tr=-12,tx=-40,lent=-4),dict(kep=o,rot=-.5,dx=-20,kx=-6,lent=-8),dict(kep=o,dx=-6,lent=4)]
    F['sweep2']=[P(fas=i/8,rd=-v.get('dx',0)/4,**{**v}) for i,v in enumerate(SW)]
    SM=[dict(kep=g,tgn=a,rot=4,tr=-14,tx=-30),dict(kep=g,tgn=a,rot=9,tr=2,tx=-20,lent=-10),dict(kep=g,tgn=a,rot=9.8,tr=5,tx=-18,lent=-12),dict(kep=o,tgn=a,rot=12,tr=8,tx=-20,kr=4,lent=-14),dict(kep=o,tgn=a,rot=12.6,tr=9,tx=-20,kr=5,lent=-12),dict(kep=o,tgn=a,rot=5,tr=-34,tx=-50,lent=8,dx=-14),
        dict(kep=o,tgn=h,rot=-2,dx=-34,tr=-24,tx=-30,sq=.05,kr=-3,kx=-14,lent=22,pj=20),dict(kep=o,tgn=h,rot=-1.2,dx=-34,tr=-22,tx=-30,sq=.03,kr=-2,kx=-12,lent=12,pj=12),dict(kep=o,tgn=h,dx=-30,tr=-22,tx=-28,sq=.01,lent=-6),dict(kep=g,tgn=h,dx=-22,tr=-20,tx=-24,lent=-10),dict(kep=g,tgn=h,dx=-10,tr=-8,tx=-10,ty=-20,lent=5),dict(kep=o,dx=-3,lent=3)]
    F['smash2']=[P(fas=i/8,**v) for i,v in enumerate(SM)]
    F['hurt']=[P(kep='sakit',tgn=a,rot=6,tr=-26,tx=-64,lent=18,pj=24,fas=.2),P(kep='sakit',tgn=a,rot=9,tr=-34,tx=-74,lent=26,pj=34,fas=.5),P(kep='sakit',tgn=a,rot=4,tr=-20,tx=-54,lent=-8,pj=6,fas=.8)]
    F['sweep']=F['sweep2'][::2];F['smash']=F['smash2'][::2]
    return F
# kepingan: nama, jenis bunyi, x, y (titik desain), skala ke desain, putar awal, tunda, vx, vy, sudut rebah, pantul
K=[('sakit','K',350,640,1.42,0,2,-3.6,-5.2,-72,.3),('angkat','d',170,930,1.32,0,0,-5,-3.5,-62,.25),('atapL','w',360,300,1.62,0,4,-3.2,-7.4,-6,.3),('atapR','w',900,290,1.62,0,4,3.3,-7.8,8,.3),('jeruji','m',760,690,1.4,0,1,2.4,-5.4,90,.32),('roda','r',1007,1023,1.23,0,0,4.6,-3.6,0,.45),('dinding','w',300,760,1.25,0,3,-1.6,-4.4,90,.28),('alas','w',560,1080,1.35,0,0,1.2,-3.4,0,.25),('rantai','m',560,1000,1.25,0,1,-.8,-5.8,0,.3),('lentera','g',131,560,1,0,0,-5.4,-4.8,-90,.3),('unsur','x',680,200,1.0,0,0,.5,-6,0,.2)]
def kerja(k):
    r=Rig(k);F=gerak(r);F['teb']=sabit(k);kp=[];S=.28;r.P['lentera']=pot(r.lentera,0,0)[0]
    for n,jn,x,y,z,rt_,dl,vx,vy,ra,pt in K:
        if n=='unsur' and k!='tanah':continue
        q=r.P[n];sc=z*S;q=cv2.resize(cv2.GaussianBlur(q,(0,0),max(.01,.35/sc)),None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);H,W=q.shape[:2];F['k_'+n]=[(q,W/2,H/2)]
        t=abs(np.sin(np.radians(ra)))*W+abs(np.cos(np.radians(ra)))*H;kp.append([n,jn if jn!='x' else 's',round((x-620)*.14,1),round((y-1216)*.14,1),rt_,dl,vx,vy,ra,round(t/4*.92,1),pt])
    F['death']=[(np.zeros((2,2,4),np.float32),1,1)]
    L=[];U={}
    for n in F:
        for i,(q,ax,ay) in enumerate(F[n]):
            id_=(q.shape,np.uint8(np.clip(q,0,255)).tobytes());key=hash(id_)
            if key not in U:U[key]=len(L);L.append(q)
            F[n][i]=(U[key],ax,ay)
    W=2000;x=y=h=0;pos={}
    for i in sorted(range(len(L)),key=lambda i:-L[i].shape[0]):
        hh,ww=L[i].shape[:2]
        if x+ww+2>W:y+=h+2;x=h=0
        pos[i]=(x,y);x+=ww+2;h=max(h,hh)
    at=np.zeros((y+h,W,4),np.float32)
    for i,(x,y) in pos.items():at[y:y+L[i].shape[0],x:x+L[i].shape[1]]=L[i]
    png(at).save(f'pj{k}.webp',quality=90,method=6,alpha_quality=92)
    meta={n:[[*pos[i],L[i].shape[1],L[i].shape[0],round(float(ax),1),round(float(ay),1)] for i,ax,ay in F[n]] for n in F};meta['hd']=2
    json.dump(dict(meta=meta,k=kp),open(f'pj{k}.json','w'))
    # siluet: [utuh, terpukul], 4 px per satuan game
    sil=[]
    for a in(dict(),dict(rot=13,kep='desain',tgn='angkat',tr=-36,tx=-84,kr=7,kx=-6,ky=-10,lent=30,pj=46,fas=.4)):
        a=dict(a,S=.56,ss=1,tinggi=(-330,1262));q,ax,ay=r.pose(**a);sil.append((halus(q[...,3])*(1-np.clip((cv2.GaussianBlur(r.lubang(**a),(0,0),1.3)/255-.5)*4+.5,0,1)),ax,ay))
    return k,at.shape,os.path.getsize(f'pj{k}.webp')//1024,sil
def halus(a,s=2.2):   # tepi licin: tambal lubang kecil, buang serpihan, haluskan
    m=a>110;L,n=N.label(m);z=np.bincount(L.ravel());z[0]=0;m=L==z.argmax();inv,n=N.label(~m);z=np.bincount(inv.ravel());kecil=np.isin(inv,np.where(z<260)[0]);m=m|kecil
    g=cv2.GaussianBlur(m.astype(np.float32),(0,0),s);return np.clip((g-.5)*4.5+.5,0,1)*255
def simpan(k,L):
    o=[];
    for a,ax,ay in L:
        ys=np.where((a>8).any(1))[0];xs=np.where((a>8).any(0))[0];o.append((a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1],ax-xs[0],ay-ys[0]))
    W=sum(q.shape[1]+2 for q,_,_ in o);H=max(q.shape[0] for q,_,_ in o);A=np.zeros((H,W,4),np.uint8);x=0;me=[]
    for q,ax,ay in o:A[:q.shape[0],x:x+q.shape[1],3]=np.uint8(q);A[:q.shape[0],x:x+q.shape[1],:3]=(5,2,8);me.append([x,0,q.shape[1],q.shape[0],round(float(ax),1),round(float(ay),1)]);x+=q.shape[1]+2
    Image.fromarray(A).save(f'sil_{k}.webp',lossless=True,method=6);return me
if __name__=='__main__':
    SM={}
    with Pool(2) as p:
        for k,sh,kb,sil in p.imap_unordered(kerja,DS):print(k,sh,kb,'KB',flush=True);SM['pj'+k]=simpan('pj'+k,sil)
    s=open('/home/claude/elemental-warriors/index.html').read();d=json.JSONDecoder().raw_decode(s[s.index('const AS=')+9:])[0]
    for k,f,cx,tinggi,kaki in(('boss','3d302cb5',790,905/165,1160),('raja','d08ced13',690,1165/192,1203)):
        A=np.asarray(Image.open('/home/claude/elemental-warriors/'+d['img'][k]).convert('RGBA')).astype(np.float32);q=d['meta'][k]['idle'][0];a=A[q[1]:q[1]+q[3],q[0]:q[0]+q[2],3];a=cv2.resize(np.pad(a,12),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);u=(halus(a,1.9),(q[4]+12)*2,(q[5]+12)*2)
        B=255-np.asarray(Image.open(U+f+'-image.png').convert('L')).astype(np.float32);B[B<60]=0;z=4/tinggi;B=cv2.resize(cv2.GaussianBlur(B,(0,0),.5/z*.8),None,fx=z,fy=z,interpolation=cv2.INTER_AREA);SM[k]=simpan(k,[u,(np.clip((B-128)*2+128,0,255),cx*z,kaki*z)])
    json.dump(SM,open('sil.json','w'));os.system('ls -la *.webp')
