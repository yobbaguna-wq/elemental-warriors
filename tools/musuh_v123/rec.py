import sys,base64,os,json,numpy as np
from playwright.sync_api import sync_playwright
from scipy.io import wavfile
page,out=sys.argv[1],sys.argv[2];pilih=sys.argv[3].split(',') if len(sys.argv)>3 else None
INIT="""(()=>{let q=[],n=1e3,vt=0;performance.now=()=>n;let s=7;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};window.__seed=v=>s=v;
localStorage.setItem('ew_vol','{"musik":0,"efek":70,"cerita":0}');
const real=window.requestAnimationFrame.bind(window);window.__man=0;window.requestAnimationFrame=f=>{if(window.__man){q.push(f);return 1}return real(()=>{n+=16.6667;f(n)})};
const E=[];window.__step=()=>{n+=16.6667;if(window.__ac)vt+=1/60;for(let i=E.length-1;i>=0;i--)if(E[i][0]<vt){const o=E[i][1];E.splice(i,1);if(o.onended)o.onended()}const a=q;q=[];for(const f of a)f(n)};window.__vt=()=>vt;
window.AudioContext=window.webkitAudioContext=function(){const c=new OfflineAudioContext(2,48000*175,48000);Object.defineProperty(c,'currentTime',{get:()=>vt});Object.defineProperty(c,'state',{get:()=>'running'});c.resume=()=>Promise.resolve();return window.__ac=c};
const S=AudioBufferSourceNode.prototype,st=S.start;S.start=function(t,...a){t=t||vt;if(!this.loop)E.push([t+this.buffer.duration/this.playbackRate.value,this]);return st.call(this,t,...a)};
})()"""
SET="""(o)=>{const g=__g;g.bersih();g.debris.length=0;__seed(o.seed||77);const P=g.P;P.hp=P.mx;P.x=window.__x0+(o.px||0);P.face=1;P.vx=0;P.inv=0;for(const k of['atk','left','right','sp','dash','jump'])g.setKey(k,false);
window.__E=o.e.map(([ty,dx,f,hp,cd])=>{const e=g.spawn(ty);e.x=window.__x0+dx;e.face=f;e.hp=e.max=hp;e.elite=false;e.cd=cd;e.t=0;e.spM=1;return e})}"""
K={}
for t in('skel','elit','zomb','monk','dog','mage','arch','gen'):
    far=-250
    K[t+'_jalan']=(150,dict(px=-115,e=[[t,100 if t!='dog' else 190,-1,22,9999]]),{})
    K[t+'_serang']=(120,dict(px=far,e=[[t,60 if t in('mage','arch') else 10,-1,22,9999]]),{12:"(()=>{const e=__E[0];e.st='atk';e.atk='atk';e.t=0})()"})
    K[t+'_sakit']=(62,dict(px=far,e=[[t,0,-1,90,9999]]),{8:"__g.damage(__E[0],{dmg:1,kb:2,stop:3,dir:1,en:0})"})
    K[t+'_pecah']=(190,dict(px=far,e=[[t,-45,-1,2,9999]]),{8:"__E[0].kvx=3;__g.killE(__E[0])"})
K['ramai1']=(360,dict(px=-40,e=[['skel',100,-1,40,40],['zomb',190,-1,60,60],['dog',300,-1,40,90],['arch',260,-1,40,70],['skel',-170,1,40,60],['elit',-260,1,60,80]]),{})
K['ramai2']=(440,dict(px=-40,seed=31,e=[['monk',110,-1,50,40],['gen',210,-1,70,70],['mage',280,-1,45,60],['elit',-180,1,50,50],['dog',-280,1,40,80]]),{})
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox','--autoplay-policy=no-user-gesture-required'])
    pg=b.new_page(viewport={'width':1280,'height':720},device_scale_factor=1);err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:err.append(m.text) if m.type=='error' or 'maks' in m.text else 0)
    pg.add_init_script(INIT);pg.goto(f'http://localhost:8798/{page}#uji#buka');pg.wait_for_function('window.__g&&__g.loaded',timeout=60000)
    pg.evaluate('__g.setS(1);__g.bertahan()');pg.keyboard.press('q')
    for _ in range(40):
        if pg.evaluate('__g.state')=='story':pg.evaluate('__g.stNext()')
        pg.wait_for_timeout(100)
    pg.wait_for_timeout(2500)
    pg.evaluate('__man=1');pg.wait_for_timeout(200);print(pg.evaluate('__g.state'))
    for i in range(7):pg.evaluate("(i)=>{const g=__g;g.bersih();g.setBreak(99999);g.P.x=g.camX+330+(i?170:0);for(let k=0;k<90;k++){g.bersih();__step()}}",i)
    pg.evaluate("window.__x0=__g.P.x;__g.STAT&&(__g.STAT.krit=()=>0)");print(pg.evaluate('[__g.state,__x0,!!window.__ac,__vt()]'))
    R={}
    for n,(T,o,A) in K.items():
        if pilih and n not in pilih:continue
        os.makedirs(f'{out}/{n}',exist_ok=True);pg.evaluate(SET,o)
        for _ in range(45):pg.evaluate("(()=>{__g.setBreak(99999);const X=__E.map(e=>e.x);__step();__E.forEach((e,i)=>{e.x=X[i];e.st='walk'})})()")
        pg.evaluate(f"window.__polos={'false' if 'ramai' in n else 'true'}");vt=pg.evaluate('__vt()');ev=[]
        for k in range(T):
            if k in A:pg.evaluate(A[k])
            js="const g=__g,P=g.P;g.setBreak(99999);P.hp=P.mx;"
            if 'serang' in n:js+="const X=__E[0].x;"
            if 0:js+=f"g.setKey('atk',{'true' if k in(20,21) else 'false'});"
            if 'ramai' in n:js+="const L=g.enemies.filter(e=>e.st!=='death');const e=L.sort((a,b)=>Math.abs(a.x-P.x)-Math.abs(b.x-P.x))[0];const d=e?e.x-P.x:0;g.setKey('left',!!e&&(d<-78||(d<0&&P.face>0&&P.st!=='atk')));g.setKey('right',!!e&&(d>78||(d>0&&P.face<0&&P.st!=='atk')));g.setKey('atk',!!e&&Math.abs(d)<84&&"+str(k%9<2).lower()+");"
            js+="__step();"
            if 'serang' in n:js+="__E[0].x=X;"
            js+="const c=document.querySelector('#c')||document.querySelector('canvas');return [c.toDataURL('image/jpeg',.94),(P.x-g.camX),__E[0].st,__E[0].x-g.camX,g.debris.length,c.width,c.height,__E[0].t]"
            r=pg.evaluate("()=>{"+js+"}");open(f'{out}/{n}/{k:04d}.jpg','wb').write(base64.b64decode(r[0].split(',')[1]));ev.append(r[1:])
        R[n]=dict(vt=vt,T=T,ev=ev);print(n,round(vt,2),[(i,e[1]) for i,e in enumerate(ev) if i and ev[i-1][1]!=e[1]][:14],ev[0][4:6],max(e[3] for e in ev))
        pg.evaluate("for(let i=0;i<60;i++){__g.bersih();__step()}")
    if pg.evaluate('!!window.__ac'):
        d=pg.evaluate("""async()=>{const b=await __ac.startRendering(),L=b.getChannelData(0),R=b.getChannelData(1),n=L.length,a=new Int16Array(n*2);let M=1;for(let i=0;i<n;i++)M=Math.max(M,Math.abs(L[i]),Math.abs(R[i]));for(let i=0;i<n;i++){L[i]/=M;R[i]/=M}console.log('maks '+M);for(let i=0;i<n;i++){a[2*i]=Math.max(-1,Math.min(1,L[i]))*32767;a[2*i+1]=Math.max(-1,Math.min(1,R[i]))*32767}const u=new Uint8Array(a.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}""")
        x=np.frombuffer(base64.b64decode(d),'i2').reshape(-1,2);wavfile.write(out+'/suara.wav',48000,x);print('puncak',abs(x.astype(int)).max())
    json.dump(R,open(out+'/r.json','w'));print('galat',err[:6]);b.close()
