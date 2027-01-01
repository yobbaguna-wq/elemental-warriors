import json,subprocess,glob
src=open('/home/claude/sk/suara.py').read();exec(src[:src.index("B={'tl_jalan1'")]);exec(src[src.index('def load(n)'):src.index("ref=lou")])
from scipy.signal import resample
Q='/home/claude/sk/gse/package/public/sounds/'
def raw(p,f=1.,d=None):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',glob.glob(Q+p)[0],'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').astype(float)
    if f!=1:x=resample(x,int(len(x)/f))
    if d:x=x[:int(d*SR)].copy();n=min(len(x),int(.05*SR));x[-n:]*=np.linspace(1,0,n)
    return nm(x)
def mix(d,*L):
    o=np.zeros(int(d*SR))
    for x,t,g in L:add(o,x,t,g)
    n=int(.02*SR);o[-n:]*=np.linspace(1,0,n);return nm(o)
def thud(big=1.,d=.5):
    t=T(d);f=52/big+70*np.exp(-t/.02);return nm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/(.11*big))+.55*nm(lp(N(d),700)*np.exp(-t/.03))+.3*nm(bp(N(d),1200,5000)*np.exp(-t/.006)))
def angin(d,a,b,pk=.45):
    t=T(d);p=t/d;n=N(d);return nm((bp(n,a,b)+.5*bp(n,a*2,min(b*2,15000)))*np.exp(-((p-pk)/.2)**2))
def geram(d,f0,f1,gar=26):   # geraman rendah: getar kasar + napas
    t=T(d);p=t/d;f=f0*(f1/f0)**p*(1+.05*np.sin(2*np.pi*7*t));ph=np.cumsum(f)/SR;s=np.sign(np.sin(2*np.pi*ph))*.5+2*(ph%1-.5);s*=.55+.45*np.sin(2*np.pi*gar*t+np.sin(2*np.pi*3*t))
    return nm((bp(s,90,700)+.5*bp(s,700,1600)+.25*bp(N(d),300,1800))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.15))
def desis(d,a=2500,b=9000,dc=.18):t=T(d);return nm(bp(N(d),a,b)*np.minimum(1,t/.01)*np.exp(-t/dc))
def nyala(d):t=T(d);n=lp(N(d),900)+.35*bp(N(d),900,4200);m=np.interp(t,np.linspace(0,d,int(d*34)),r.uniform(.5,1,int(d*34)));return nm(n*m*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.25))
def tarik():   # busur ditarik: derit kayu makin rapat
    o=np.zeros(int(.42*SR));t=0
    while t<.34:add(o,bone(r.uniform(520,700)+900*t,.005),t,.35+t*1.6);t+=.034-.055*t
    return nm(o)
def hantu(d,f):t=T(d);p=t/d;F=f*(1+.5*p)*(1+.02*np.sin(2*np.pi*5.5*t));ph=2*np.pi*np.cumsum(F)/SR;return nm((np.sin(ph)+.45*np.sin(2*ph+1)+.2*np.sin(3*ph)+.5*bp(N(d),700,2600)*.5)*np.sin(np.pi*p)**1.3)
B={}
for i,f in((1,1150),(2,980)):
    B[f'skel_jalan{i}']=langkah(f);B[f'monk_jalan{i}']=mix(.25,(nm(lp(N(.1),600)*np.exp(-T(.1)/.02)),0,1),(bone(700+60*i,.008),.02,.25))
    B[f'elit_jalan{i}']=mix(.3,(raw(f'impact-sounds/impactSoft_heavy_00{i}.mp3',1.1),0,.8),(raw(f'impact-sounds/impactMetal_light_00{i}.mp3',1.3),.02,.28))
    B[f'zomb_jalan{i}']=mix(.45,(thud(1.25),0,1),(raw(f'opengameart/squish-{i+2}.mp3',.8),.01,.35));B[f'gen_jalan{i}']=mix(.45,(thud(1.05),0,1),(raw(f'impact-sounds/impactMetal_light_00{i+1}.mp3',.9),.015,.35))
    B[f'dog_jalan{i}']=mix(.22,(raw(f'impact-sounds/impactSoft_heavy_00{i}.mp3',1.5),0,.8),(bone(1500+200*i,.006),.0,.35),(bone(1300,.006),.045,.25));B[f'arch_jalan{i}']=mix(.2,(nm(lp(N(.08),800)*np.exp(-T(.08)/.015)),0,1),(bone(1250,.006),.015,.25))
B|={'skel_siap':teeth(4,.055),'skel_serang':ayun(),'skel_sakit':sakit(),
'elit_siap':mix(.4,(raw('impact-sounds/impactMetal_light_003.mp3',1.5),0,.8),(raw('impact-sounds/impactMetal_light_001.mp3',1.2),.09,.5)),'elit_serang':mix(.35,(angin(.22,1500,5200,.4),0,1),(raw('impact-sounds/impactMetal_light_002.mp3',1.9),.07,.25)),'elit_sakit':mix(.35,(raw('impact-sounds/impactMetal_medium_001.mp3',1.1),0,1),(sakit(),.01,.6)),
'zomb_siap':geram(.6,72,92,19),'zomb_serang':mix(.6,(angin(.3,250,1100,.35),0,.7),(thud(1.4),.13,1),(raw('opengameart/squish-4.mp3',.7),.14,.4)),'zomb_sakit':mix(.5,(raw('opengameart/squish-3.mp3',.8),0,.8),(geram(.4,110,70,24),.02,.8)),
'monk_siap':mix(.9,(raw('opengameart/bell-2.mp3',.5,.85) if 0 else raw('impact-sounds/impactBell_heavy_001.mp3',.55,.85),0,.7),(bone(1500,.006),0,.5),(bone(1650,.006),.07,.4),(bone(1400,.006),.14,.4)),'monk_serang':mix(.55,(angin(.25,300,1500,.4),0,.8),(raw('impact-sounds/impactPunch_heavy_001.mp3',.75),.09,1),(thud(1.1),.09,.6)),'monk_sakit':mix(.35,(raw('impact-sounds/impactSoft_heavy_001.mp3'),0,.7),(sakit(),0,.7),(bone(420,.02),.04,.5)),
'dog_siap':mix(.6,(geram(.55,88,120,31),0,1),(desis(.5,1500,5000,.3),0,.15)),'dog_serang':mix(.75,(nyala(.7),0,1),(geram(.5,120,80,33),0,.55)),'dog_sakit':mix(.45,(raw('impact-sounds/impactPlate_heavy_001.mp3',.8),0,.5),(bone(360,.02),0,.7),(geram(.3,190,110,38),.02,.9)),
'mage_siap':mix(.75,(hantu(.7,310),0,1),(raw('opengameart/bell-3.mp3',1.,.6) if 0 else raw('impact-sounds/impactBell_heavy_003.mp3',1.1,.6),0,.25)),'mage_serang':mix(.7,(nyala(.45),0,.7),(hantu(.45,620),0,.5),(thud(.8),.12,.55)),'mage_sakit':mix(.45,(raw('impact-sounds/impactGlass_light_002.mp3'),0,.5),(hantu(.4,480)[::-1],0,.9)),
'arch_siap':tarik(),'arch_serang':mix(.4,(nm(sum(np.sin(2*np.pi*f*T(.25))*np.exp(-T(.25)/dc)*a for f,a,dc in((165,1,.05),(330,.6,.035),(520,.35,.02)))),0,.9),(angin(.3,2200,7500,.3),.01,.7)),'arch_sakit':mix(.3,(sakit(),0,1),(desis(.15,900,3500,.04),0,.5)),
'gen_siap':mix(.75,(geram(.7,62,80,16),0,1),(raw('impact-sounds/impactMetal_light_004.mp3',.8),.02,.35)),'gen_serang':mix(.8,(angin(.34,220,1300,.35),0,.8),(raw('impact-sounds/impactMetal_heavy_002.mp3',.8),.14,.55),(thud(1.5),.14,1)),'gen_sakit':mix(.45,(raw('impact-sounds/impactMetal_heavy_001.mp3',1.),0,.8),(thud(.7),0,.5)),
'kepala':skull(),'daging':mix(.45,(raw('opengameart/squish-5.mp3',.66),.006,.8),(raw('impact-sounds/impactPunch_heavy_001.mp3',.9),0,.9)),'batu':mix(.4,(thud(.75),0,.8),(raw('impact-sounds/impactPlate_heavy_002.mp3',.7),0,.45),(bone(300,.014),.0,.5)),'kaca':mix(.7,(raw('impact-sounds/impactGlass_heavy_001.mp3'),0,1),(raw('impact-sounds/impactGlass_light_003.mp3'),.09,.6)),'lonceng':raw('impact-sounds/impactBell_heavy_002.mp3',1.25,.9),'logam':raw('impact-sounds/impactMetal_light_002.mp3',1.05,.4),'kayu':raw('impact-sounds/impactWood_heavy_001.mp3',1.3,.3),
'padam':mix(.9,(desis(.85,1800,8500,.22),0,1),(nyala(.3),0,.5)),'hantu':mix(.95,(hantu(.9,520)[::-1],0,1),(angin(.6,500,2400,.3),0,.5)),'runtuh':mix(.9,(thud(1.2),0,1),(raw('impact-sounds/impactPlate_heavy_003.mp3',.6),0,.6),*[(bone(r.uniform(260,620),.012),.05+i*.05,.5*.86**i) for i in range(9)])}
O='opengameart/'
B|={'zomb_siap':nm(resample(load('x_zombi'),int(len(load('x_zombi'))/.82)))[:int(.75*SR)]*np.minimum(1,(.75-T(.75))/.15),'zomb_serang':mix(.9,(angin(.3,250,1100,.35),0,.6),(raw(O+'ground_slam-1.mp3',.95,.8),.12,1),(raw(O+'squish-4.mp3',.7),.14,.35)),'zomb_sakit':mix(.5,(raw(O+'squish-3.mp3',.8),0,.8),(raw('impact-sounds/impactPunch_heavy_002.mp3',.9),0,.8)),
'dog_siap':raw(O+'roar-3.mp3',1.15,.6),'dog_serang':mix(.8,(nyala(.75),0,1),(raw(O+'roar-1.mp3',1.1,.6),0,.6)),'dog_sakit':mix(.45,(raw('impact-sounds/impactPlate_heavy_001.mp3',.8),0,.5),(bone(360,.02),0,.6),(raw(O+'roar-5.mp3',1.5,.35),.02,.8)),
'gen_siap':mix(.8,(raw(O+'roar-2.mp3',.78,.75),0,1),(raw('impact-sounds/impactMetal_light_004.mp3',.8),.02,.3)),'gen_serang':mix(1.,(raw(O+'whoosh-1.mp3',.75,.5),0,.7),(raw(O+'ground_slam-2.mp3',.85,.9),.13,1),(raw('impact-sounds/impactMetal_heavy_002.mp3',.8),.14,.4)),
'mage_siap':raw(O+'magic-2.mp3',.9,.75),'mage_serang':mix(.9,(raw(O+'magic-1.mp3',.95,.8),0,.8),(nyala(.45),0,.6),(thud(.8),.12,.5)),
'arch_serang':mix(.5,(nm(sum(np.sin(2*np.pi*f*T(.25))*np.exp(-T(.25)/dc)*a for f,a,dc in((165,1,.05),(330,.6,.035),(520,.35,.02)))),0,.7),(nm(raw(O+'arrow-1.mp3')[int(1.06*SR):int(1.5*SR)]*np.linspace(1,0,int(1.5*SR)-int(1.06*SR))),.0,1)),
'padam':mix(1.,(raw(O+'hiss-1.mp3',1.,.9),0,1),(nyala(.3),0,.4))}
for i,f in enumerate((860,1130,1440)):B[f'jatuh{i+1}']=np.pad(bone(f,.018),(0,2000))
ref=lou(load('x_tulang')*1.6);tg=dict(jalan=-20,siap=-10,serang=-5,sakit=-7)
tk=dict(kepala=-3,daging=-6,batu=-7,kaca=-5,lonceng=-6,logam=-10,kayu=-10,padam=-6,hantu=-5,runtuh=-3);V={}
for k,x in B.items():
    if k in('gen_siap','dog_siap','dog_serang','zomb_siap'):x=nm(bp(x,130,12000))
    wavfile.write(f'uji/snd/{k}.wav',SR,(x*.89*32767).astype('int16'));g=tk.get(k,-9) if '_' not in k else tg[k.split('_')[1].rstrip('12')]+dict(zomb=3,gen=3).get(k.split('_')[0],0)*('jalan' in k)
    pk=20*np.log10(np.sqrt((x**2).mean())+1e-9);g-=dict(gen_siap=7,dog_siap=4,dog_serang=3,mage_siap=3).get(k,0);V['x_m_'+k]=round(float(min(2.2,10**((ref+g-lou(x*.89))/20))),3)
json.dump(V,open('xv.json','w'));print(len(V),{k:v for k,v in V.items() if v>1.8})
