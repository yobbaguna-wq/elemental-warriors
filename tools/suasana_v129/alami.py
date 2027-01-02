# warna alami: mewarnai ulang lapisan latar per arena. Masukan a/img, keluaran out/ dengan nama sama
import glob,os,sys,numpy as np
from PIL import Image
R='/home/claude/elemental-warriors/a/img/';O='/home/claude/alam/out/'
def hsv(c):
    mx=c.max(-1);mn=c.min(-1);d=mx-mn;r,g,b=c[...,0],c[...,1],c[...,2];dd=np.where(d<1e-6,1,d)
    h=np.where(mx==r,((g-b)/dd)%6,np.where(mx==g,(b-r)/dd+2,(r-g)/dd+4))*60;return np.where(d<1e-6,0,h),d/np.maximum(mx,1e-6),mx
def rgb(h,s,v):
    k=lambda n:(n+h/60)%6;f=lambda n:v-v*s*np.clip(np.minimum(k(n),4-k(n)),0,1);return np.stack([f(5),f(3),f(1)],-1)
ss=lambda x,a,b:np.clip((x-a)/(b-a+1e-9),0,1)**2*(3-2*np.clip((x-a)/(b-a+1e-9),0,1))
Y=lambda c:c@np.array([.3,.59,.11])
class G:
    def __init__(s,f):s.f=f;i=Image.open(f).convert('RGBA');a=np.asarray(i).astype(float)/255;s.c=a[...,:3].copy();s.a=a[...,3];s.H,s.W=s.a.shape
    # bobot: rentang rona h0..h1 (boleh melewati 360), jenuh s, terang v, kotak [x0,y0,x1,y1]
    def w(s,h=None,sm=(0,1),v=(0,1),kotak=None,e=.06,eh=10):
        H,S,V=hsv(s.c);m=ss(S,sm[0]-e,sm[0]+e)*(1-ss(S,sm[1]-e,sm[1]+e)) if sm!=(0,1) else np.ones_like(S)
        if sm!=(0,1) and sm[0]<=0:m=1-ss(S,sm[1]-e,sm[1]+e)
        if sm!=(0,1) and sm[1]>=1:m=ss(S,sm[0]-e,sm[0]+e)
        if v[0]>0:m=m*ss(V,v[0]-e,v[0]+e)
        if v[1]<1:m=m*(1-ss(V,v[1]-e,v[1]+e))
        if h:
            c=(h[0]+((h[1]-h[0])%360)/2)%360;L=((h[1]-h[0])%360)/2;d=abs((H-c+180)%360-180);m=m*(1-ss(d,L-eh/2,L+eh/2))*ss(S,.02,.06)
        if kotak:
            q=np.zeros_like(m)
            for x0,y0,x1,y1 in kotak:q[max(0,y0):y1,max(0,x0):x1]=1
            m=m*q
        return m
    # h: rona baru, sk: kali jenuh, sj: jenuh tetap, vk: kali terang, jaga: terang mata dipertahankan
    def u(s,m,h=None,sk=1,sj=None,vk=1,jaga=.8):
        H,S,V=hsv(s.c);S2=np.clip(S*sk if sj is None else sj+(S-S.mean())*.15,0,1);n=rgb(np.full_like(H,h) if h is not None else H,S2,V)
        r=np.clip(Y(s.c)/np.maximum(Y(n),1e-3),.5,1.8);n=np.clip(n*(1+(r-1)*jaga)[...,None]*vk,0,1);s.c=s.c*(1-m[...,None])+n*m[...,None];return s
    def simpan(s):Image.fromarray((np.dstack([s.c,s.a]).clip(0,1)*255+.5).astype('uint8')).save(O+os.path.basename(s.f),'WEBP',quality=93,method=5,exact=True)
def L(a,k):
    g=glob.glob(f'{R}ar_{a}_{k}-*.webp') if a else glob.glob(f'{R}{k}-*.webp');return G(g[0]) if g else None
K=['far','near','land','props','floor','fg','br']
def es():
    g=L('es','sky');yy=np.linspace(0,1,g.H)[:,None]*np.ones((1,g.W));aw=ss(yy,.44,.58);g.u(g.w((160,225),v=(.3,1))*aw,h=212,sk=.45);g.u(g.w((196,245))*(1-aw*.6),h=219,sk=.86);g.u(g.w((118,196),(.3,1))*(1-aw),sk=.8);g.simpan()
    for k in K:
        g=L('es',k)
        if not g:continue
        g.u(g.w((90,178),(.14,1),(0,.62)),h=128,sk=1.5,vk=1.1)                     # cemara & lumut
        air=g.w((178,212),(.55,1),(.45,1)) if k in('land','near','props') else 0
        g.u(g.w((180,260),(.08,.55),(.55,1))*(1-air),h=214,sk=.42,vk=1.02)             # salju lebih putih netral
        g.u(g.w((180,260),(.05,1),(0,.55))*(1-air),h=30,sj=.15)                         # batu cokelat keabu-abuan
        g.u(g.w(None,(0,.14),(0,.5)),h=30,sj=.17)
        if k=='land':
            B=[(10,40,105,118),(100,80,160,125),(262,60,315,112),(318,22,590,122),(600,60,642,112)]
            g.u(g.w(None,(0,.5),(0,.62),B),h=22,sj=.42,vk=1.05)                        # bangunan kayu
            g.u(g.w(None,(0,1),(.72,1),[(420,88,480,122),(330,98,400,118),(500,98,580,118),(30,92,95,112)])*g.w((20,60)),h=38,sk=2.2)
        if k=='props':
            g.u(g.w(None,(0,.5),(0,.6),[(40,20,150,108),(432,4,562,108)]),h=15,sj=.44,vk=1.05)  # gapura kayu merah bata
            g.u(g.w(None,(0,1),(0,.62),[(258,70,298,108)]),h=26,sj=.45);g.u(g.w(None,(0,1),(0,.6),[(202,40,258,106)]),h=132,sj=.5,vk=1.15)
        if k=='land':g.u(air,h=200,sk=.82)
        g.simpan()
def api():
    g=L('api','sky');g.u(g.w((330,50),(.18,1)),h=24,sk=.62,vk=1.05);g.u(g.w(None,(0,.2)),h=213,sj=.27,vk=1.5);g.simpan()
    for k in K:
        g=L('api',k)
        if not g:continue
        nyala=g.w((0,60),(.72,1),(.8,1))
        if k in('props','land'):nyala=np.maximum(nyala,g.w((345,16),(.74,1),(.45,1),None if k=='land' else [(90,20,128,84),(570,40,600,90)]))
        if k=='fg':
            B=[(0,270,105,334),(205,270,350,334),(462,270,575,334),(655,270,722,334),(728,270,800,334),(910,270,960,334)];g.u(g.w(None,(0,1),(0,.4),B)*(1-nyala),h=86,sj=.4,vk=1.3)
        g.u(g.w((338,30),(.3,1),(0,.72))*(1-nyala),h=25,sk=.62,vk=1.06)                # merah gelap -> cokelat kayu/tanah
        g.u(g.w(None,(0,.28)),h=40,sj=.07,vk=1.22)                                       # batu abu-abu netral
        g.u(g.w((20,52),(.28,.8),(.1,.8))*(1-nyala),h=32,sk=.72)
        g.simpan()
def tanah():
    g=L('tanah','sky');bg=np.median(g.c[:40].reshape(-1,3),0);d=np.abs(g.c-bg).sum(-1);aw=ss(d,.16,.42);ya=np.linspace(0,1,g.H)[:,None]
    H,S,V=hsv(g.c);lu=Y(g.c);lo,hi=np.percentile(lu,3),np.percentile(lu,99);t=np.clip((lu-lo)/(hi-lo),0,1)
    biru=np.stack([.32+.38*ya,.58+.24*ya,.86+.08*ya],-1)*np.ones_like(g.c);awan=np.stack([.66+.33*t,.66+.3*t,.72+.2*t],-1);g.c=biru*(1-aw[...,None])+awan*aw[...,None];g.simpan()
    for k in K:
        g=L('tanah',k)
        if not g:continue
        nyala=g.w((10,55),(.6,1),(.85,1))
        g.u(g.w((8,60),(.2,1))*(1-nyala),h=33,sk=.66,vk=1.06)                          # batu pasir pucat
        g.u(g.w((330,20),(.05,.5),(0,.6)),h=28,sk=.7)
        if k=='fg':g.u(g.w(None,(0,1),(0,.46),[(202,300,249,341),(416,286,484,344),(548,320,590,340),(762,292,838,341),(390,314,420,344)]),h=78,sj=.42,vk=1.28)
        if k=='props':g.u(g.w((20,70),(.2,1),(0,1),[(78,92,97,111),(110,92,126,111),(313,90,333,111),(534,90,554,111)]),h=74,sk=1.1)
        g.simpan()
def angin():
    g=L('angin','sky');g.u(g.w((185,235),(.2,1)),h=209,sk=.74);g.u(g.w((185,330),(0,.3),(.6,1)),h=215,sk=.5);g.simpan()
    for k in K:
        g=L('angin',k)
        if not g:continue
        air=np.clip(g.w((184,218),(.2,1),(.5,1))*1.4,0,1)
        g.u(g.w((185,290),(.03,.6),(.55,1))*(1-air),h=40,sj=.07)                       # marmer putih gading
        g.u(g.w((185,290),(.05,1),(0,.6))*(1-air),h=32,sj=.17)                         # batu
        g.u(g.w((28,58),(.35,1),(.3,1)),h=37,sk=.72,vk=.97)                             # genteng & kayu
        g.u(g.w((80,160),(.3,1)),h=104,sk=.82)
        g.simpan()
def kayu():
    g=L('kayu','sky');g.u(g.w((190,240),(.2,1)),h=211,sk=.86,vk=1.06);g.simpan()
    for k in K:
        g=L('kayu',k)
        if not g:continue
        g.u(g.w((135,200),(.15,1)),h=116,sk=.74,vk=1.05)                                        # hijau kebiruan -> hijau daun
        g.u(g.w((70,135),(.3,1)),h=97,sk=.86,vk=1.04)
        g.u(g.w((34,72),(.25,1),(0,.62)),h=27,sk=.95)                                   # batang cokelat
        if k=='land':g.u(g.w((60,180),(.15,1),(0,1),[(452,62,562,98),(84,112,142,130)]),h=16,sj=.5)
        if k in('props','floor'):g.u(g.w((60,180),(.05,.34),(.2,1)),h=45,sj=.1)          # batu abu-abu
        g.simpan()
def petir():
    g=L('petir','sky');g.u(g.w((235,320),(.06,1)),h=220,sk=.42,vk=1.12);g.u(g.w(None,(0,.3)),h=216,sj=.16,vk=1.15);g.simpan()
    for k in K:
        g=L('petir',k)
        if not g:continue
        cah=g.w((250,315),(.4,1),(.62,1));kb=[(0,0,0,0)]
        if k=='land':g.u(cah*g.w(kotak=[(0,0,g.W,92)]),h=222,sk=.5,vk=1.1)              # petir putih kebiruan
        g.u(g.w((235,320),(.08,1),(0,.6))*(1-cah),h=226,sk=.38,vk=1.08)                 # kabut ungu -> abu-abu biru
        g.u(g.w(None,(0,.2)),h=36,sj=.08,vk=1.18)                                       # batu netral
        g.u(g.w((60,130),(.1,1)),h=98,sk=1.25,vk=1.1)
        g.simpan()
def padang():
    for k in['sky','mtnA','mtnB','temple','gate','ground','fg']:
        g=L(None,k)
        if k=='sky':g.u(g.w((215,275),(.3,1)),h=222,sk=.9,vk=1.05);g.u(g.w((250,350),(.05,.75),(.5,1)),h=222,sk=.38,vk=1.06)
        elif k in('mtnA','mtnB'):g.u(g.w((210,340),(.03,1)),h=220,sk=.48)
        elif k=='fg':g.u(g.w((200,330),(.05,1)),h=128,sk=.5,vk=1.1)
        else:
            g.u(g.w((215,335),(.05,1)),h=34,sj=.17 if k!='temple' else .1,vk=1.06)        # batu & jalan
            g.u(g.w((16,45),(.4,1),(0,.8)),h=25,sk=.8);g.u(g.w((80,200),(.2,1)),h=108,sk=.9)
        g.simpan()
for n in sys.argv[1:]:globals()[n]()
