import subprocess,re,numpy as np
S=[('opengameart-sound-effect',r'fresh-meat/.*ogg$','meat'),('opengameart-sound-effect-11',r'(break-pumpkin|big-and-small-item|68-workshop.* - thuds|Money Bag Fall).*\.(ogg|mp3|wav)$','o'),('free-sfx-library',r'(CaptSubtle - Melon/(Ham|Rip|Slap|Unc|Unim|Rough).*wav|bfh1_falling.*ogg|bfh1_hit_0.*ogg)$','f'),('opengameart-sound-effect-10',r'Impacts/(fruit|slap).*wav$','ow')]
out=[]
for d,p,t in S:
    for f in subprocess.run(['git','-C',d,'ls-tree','-r','-z','HEAD','--name-only'],capture_output=True,text=True).stdout.split('\0'):
        if not re.search(p,f):continue
        b=subprocess.run(['git','-C',d,'show','HEAD:'+f],capture_output=True).stdout
        n=t+'_'+re.sub(r'\W+','_',f.split('/')[-1].rsplit('.',1)[0]);e=f.rsplit('.',1)[1];open(f'calon/{n}.{e}','wb').write(b)
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'calon/{n}.{e}','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4')
        if len(x)<500:print('GAGAL',n,len(b));continue
        h=480;r=np.sqrt(np.array([(x[i:i+h]**2).mean() for i in range(0,len(x)-h,h)]))+1e-9;db=20*np.log10(r/r.max());ak=(db>-35).nonzero()[0]
        on=[i/100 for i in range(3,len(db)) if db[i]>-16 and db[i]-db[i-3:i].min()>9 and (i<8 or db[i-6:i-2].max()<db[i]-5)]
        o2=[];[o2.append(q) for q in on if not o2 or q-o2[-1]>.08]
        F=abs(np.fft.rfft(x))**2;fr=np.fft.rfftfreq(len(x),1/48000);c=np.cumsum(F)/F.sum()
        print(f"{n:42s} {len(x)/48000:5.2f}s aktif {ak[0]/100:.2f}-{ak[-1]/100:.2f} puncak {abs(x).max():.2f} median {fr[np.searchsorted(c,.5)]:5.0f} p85 {fr[np.searchsorted(c,.85)]:5.0f} lantai {np.percentile(db,10):.0f} on {[round(q,2) for q in o2][:10]}")
