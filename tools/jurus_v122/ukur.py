import sys,json,time,statistics as S
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
from coba import buka
from playwright.sync_api import sync_playwright
def kerja(a):
    h,m,set_,s0,nb,nr,ns=a
    with sync_playwright() as p:
        b,g=buka(p);g.evaluate("d=>{for(const k of['0','1','2','3','4','5'])Object.assign(__J2D[k],d[k]||{});for(const k of['en','jeda'])if(d[k])__J2D[k]=d[k]}",set_)
        bos=[g.evaluate(f"__uji.bos({h},{c},{s0+s},{m})") for c in range(1,7) for s in range(nb)]
        raja=[g.evaluate(f"__uji.bos({h},7,{s0+s},{m})") for s in range(nr)]
        sv=[g.evaluate(f"__uji.ramai({h},{s0+s},{m})") for s in range(ns)]
        lab=[[S.mean(x[0] for x in L),S.mean(x[1] for x in L)] for n in(1,5) for c in(['biasa','jurus']+(['j2'] if 1 else [])) for L in[[g.evaluate(f"__uji.lab({h},{n},'{c}',{s0+s})") for s in range(6)]]]
        b.close()
    men=[x for x in bos if x[0]];rm=[x for x in raja if x[0]];M=lambda L:S.mean(L) if L else 0
    return dict(h=h,m=m,menang=len(men),nbos=len(bos),detik=M([x[1] for x in men]),darah=M([x[2] for x in bos]),raja=len(rm),nraja=len(raja),rdetik=M([x[1] for x in rm]),rdarah=M([x[2] for x in raja]),kills=M([x[0] for x in sv])/1.5,luka=M([x[1] for x in sv])/1.5,pk=M([x[3] for x in bos]),pks=M([x[2] for x in sv]),lab=lab)
N=['Naga','Beruang','Singa','Pegasus','Kera','Cheetah']
def cetak(R):
    for r in R:print(f"{N[r['h']]:8} j2={r['m']} bos {r['menang']}/{r['nbos']} {r['detik']:.0f}dtk darah {r['darah']*100:.0f}% | raja {r['raja']}/{r['nraja']} {r['rdetik']:.0f}dtk darah {r['rdarah']*100:.0f}% | ramai kalah {r['kills']:.1f}/mnt luka {r['luka']*100:.0f}%/mnt | pakai bos {r['pk']:.1f} ramai {r['pks']:.0f} | lab "+' '.join(f"{a:.0f}/{t/60:.1f}s" for a,t in r['lab']),flush=True)
def jalan(L):
    import os
    with Pool(min(len(L),os.cpu_count())) as P:return P.map(kerja,L,chunksize=1)
if __name__=='__main__':
    t=time.time();R=jalan([(h,0,{},100,16,32,12) for h in range(6)]+[(h,m,{},100,16,32,12) for h in(1,2) for m in(1,2)]);cetak(R);json.dump(R,open('/tmp/awal.json','w'));print(time.time()-t)
