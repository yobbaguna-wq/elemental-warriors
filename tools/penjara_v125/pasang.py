# v125: penjara 32-bit, siluet penutup baru, tampilan halus, resolusi kembali sendiri. pasang.py <folder game>. JANGAN diulang di atas hasilnya.
import sys,json,re,hashlib,subprocess
G=sys.argv[1].rstrip('/')+'/';s=open(G+'index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def aset(f,nama):
    b=open(f,'rb').read();p=f"a/img/{nama}-{hashlib.sha256(b).hexdigest()[:8]}.webp";open(G+p,'wb').write(b);return p
KS=('api','tanah','angin','kayu','petir');M={k:json.load(open(f'pj{k}.json')) for k in KS}
d=json.JSONDecoder().raw_decode(s[s.index('const AS=')+9:])[0]
for k in KS:
    t='pj'+k;r('"%s":"%s"'%(t,d['img'][t]),'"%s":"%s"'%(t,aset(f'k{t}.webp',t)))
r("const META=AS.meta;","const META=AS.meta;Object.assign(META,"+json.dumps({'pj'+k:M[k]['meta'] for k in KS},separators=(',',':'))+");")
r("for(const k of['hero','pjapi','pjtanah','pjangin','pjkayu','pjpetir'])WH[k]","for(const k of['hero'])WH[k]")
SL=json.load(open('sil.json'));SI={k:aset(f'sil_{k}.webp','sil_'+k) for k in SL}
# gerak penjara
r("function m8Langkah(e){","""// v125: penjara 32-bit. Roda berputar menurut jarak, ayunan 12 gambar, hancur jadi kepingan (k), percikan unsur (w = warna)
const PJ="""+json.dumps({'pj'+k:dict(k=M[k]['k']) for k in KS},separators=(',',':'))+""";
const PJW={pjapi:['#fff0b0','#ff9a2a','#c83208'],pjtanah:['#f4dca0','#b88440','#6a4420'],pjangin:['#ffffff','#d4e0f4','#90a4c8'],pjkayu:['#e6ff9a','#7ad03a','#2e7a1c'],pjpetir:['#ffffff','#d48aff','#7a2ae0']};
function pjGerak(e){if(e.st==='walk'){const d=Math.abs(e.x-(e.lx===undefined?e.x:e.lx));if(time!==e.lt){e.lt=time;e.lx=e.x;e.dm=d>.08?0:(e.dm||0)+1;const a=e.lf||0;e.lf=a+clamp(d/4.9,0,.55);if(!e.dm&&Math.floor(a/8)!==Math.floor(e.lf/8))xs('m_kayu',.35,.7)}if(!(e.dm>5))return['walk',Math.floor(e.lf||0)%8]}
  if(e.st==='atk'){const t=e.t,sm=e.atk==='smash',tg=e.wu>3&&t>=5;return[sm?'smash2':'sweep2',tg?1+(time>>2&1):Math.min(11,sm?t/3.5|0:t/3|0)]}
  if(e.st==='hurt')return['hurt',SKR&&SKR.e===e?(time>>2)%3:[1,0,2][Math.min(2,e.t>>3)]];if(e.st==='death')return['death',0];e.lx=e.x;return['idle',(time>>3)%8]}
function pjBara(e,x,y,n,o){const w=PJW[e.type];for(let i=0;i<n;i++)bara.push(Object.assign({x:x+(R()-.5)*20,y:y+(R()-.5)*12,vx:(R()-.5)*1,vy:-.4-R()*1.1,t:0,l:20+R()*20|0,s:1.5+R()*2,w},o||{}))}
function pjEfek(e,X){if(e.st==='death')return;const f=e.face,k=e.type;glow(X+f*-24,e.y-70,46,PJW[k][1],.16+.05*Math.sin(time*.13)+.03*Math.sin(time*.41));
  if(time!==e.pt){e.pt=time;const T=time+(e.id||0);
    if(k==='pjapi'&&T%7===0)pjBara(e,e.x+(R()-.5)*90,e.y-140-R()*14,1);if(k==='pjtanah'&&T%16===0&&e.st==='walk')pjBara(e,e.x+(R()-.5)*100,e.y-8,1,{vy:-.2});
    if(k==='pjangin'&&T%6===0)pjBara(e,e.x+f*40,e.y-20-R()*130,1,{vx:-f*(1.6+R()*1.4),vy:-.1,l:30,s:1.6});if(k==='pjkayu'&&T%14===0)pjBara(e,e.x+(R()-.5)*110,e.y-145,1,{vx:-f*.5,vy:.9+R()*.5,l:60,s:2.6});
    if(k==='pjpetir'&&T%9===0)pjBara(e,e.x+(R()-.5)*110,e.y-10-R()*140,2,{vx:(R()-.5)*3,vy:(R()-.5)*3,l:9})}
  if(e.st==='atk'&&e.atk!=='smash'){const q=e.t-16;if(q>=0&&q<10)drawF(IM[k],k,'teb',q>>1,X,e.y,f,-1,.97);if(q===2&&e.ef!==e.t){e.ef=e.t;pjBara(e,e.x+f*110,e.y-60,12,{vx:f*2});dustAt(e.x+f*80,5,0,1.4)}if(q!==2)e.ef=0}}
function m8Langkah(e){""")
r("case'walk':if(M8[e.type]){[anim,i]=m8Langkah(e);break}","case'walk':if(PJ[e.type]){[anim,i]=pjGerak(e);break}if(M8[e.type]){[anim,i]=m8Langkah(e);break}")
r("case'idle':if(M8[e.type]){","case'idle':if(PJ[e.type]){[anim,i]=pjGerak(e);break}if(M8[e.type]){")
r("case'atk':if(M8[e.type]){","case'atk':if(PJ[e.type]){[anim,i]=pjGerak(e);break}if(M8[e.type]){")
r("case'hurt':if(M8[e.type]){","case'hurt':if(PJ[e.type]){[anim,i]=pjGerak(e);break}if(M8[e.type]){")
r("  if(M8[e.type])m8Efek(e,X);","  if(PJ[e.type])pjEfek(e,X);if(M8[e.type])m8Efek(e,X);")
# kepingan
r("of M8[e.type].k){if(ramai&&","of(M8[e.type]||PJ[e.type]).k){if(ramai&&")
r("debris.push({m8:e.type,sk:'k_'+n,jn,","debris.push({m8:e.type,blk:PJ[e.type]?1:0,sk:'k_'+n,jn,")
r("life:150+R()*25|0,gr,pt,lt:0","life:(PJ[e.type]?210:150)+R()*25|0,gr,pt,lt:0")
r("kp=b.jn==='k';b.vy","kp=b.jn==='k'||b.jn==='r';b.vy");r("w:'kayu',b:'jatuh'","w:'kayu',r:'kayu',b:'jatuh'")
r("/arm|leg|chest|","/jeruji|dinding|rantai|arm|leg|chest|")
r("function drawDebris(){if(bara.length)m8BaraG();for(const b of debris){","function drawDebris(blk){if(!blk&&bara.length)m8BaraG();for(const b of debris){if(!!b.blk!==!!blk)continue;")
r("drawBB();drawDebris();","drawDebris(1);drawBB();drawDebris();")
r("ctx.fillStyle=u>.6?'#c8f6ff':u>.3?'#38b0ff':'#1a50c8'","ctx.fillStyle=q.w?q.w[u>.6?0:u>.3?1:2]:u>.6?'#c8f6ff':u>.3?'#38b0ff':'#1a50c8'")
r("if(IB(e)){pecahSnd(e);","if(IB(e)){if(PJ[e.type]){m8Pecah(e);xs('m_runtuh',1);xs('m_kaca',.8);pjBara(e,e.x,e.y-80,40,{vx:0})}pecahSnd(e);")
# siluet pukulan penutup
r("function finPotret(f){","""const SLM="""+json.dumps(SL,separators=(',',':'))+",SLS="+json.dumps(SI,separators=(',',':'))+""",SLI={};   // v125: siluet halus [utuh, terpukul], 4 px per satuan, dimuat saat bosnya datang
function silMuat(k){if(!SLS[k]||SLI[k])return;const m=SLI[k]=new Image();m.src=SLS[k]}
// bekas sabetan licin: lengkung tipis, tebal di tengah, runcing di kedua ujung
function lkSabet(x0,y0,x1,y1,b,w){const p=[],dx=x1-x0,dy=y1-y0,l=Math.hypot(dx,dy)||1;for(let i=0;i<=30;i++){const u=i/30,o=b*4*u*(1-u);p.push([x0+dx*u-dy/l*o,y0+dy*u+dx/l*o,Math.pow(Math.sin(Math.PI*u),.85)*(w||1)])}return p}
function finPotret(f){""")
r("bos=(a,i)=>finSil(bw,bh,bw/2,bh-10*z,z,()=>drawF(","bos=(a,i)=>finSil(bw,bh,bw/2,bh-10*z,z,()=>{const S=SLI[e.type];if(S&&S.naturalWidth){const q=SLM[e.type][a==='hurt'?1:0];ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';ctx.drawImage(S,q[0],q[1],q[2],q[3],-q[4]/4,-q[5]/4,q[2]/4,q[3]/4);return}drawF(")
r("Math.min(i,nFrames(e.type,a)-1),0,0,-1,-1));\n","Math.min(i,nFrames(e.type,a)-1),0,0,-1,-1)});\n")
r("l.push(lkGaris(-X,4,X*1.05,4,16,1.6,0,1.15),lkBulat(6,4,12))","l.push(lkSabet(-X,4,X*1.05,4,0,1.3))")
r("l.push(lkGaris(-c,q,c,-q,14,2,0),lkGaris(-c,-q,c,q,14,2,0))","l.push(lkSabet(-c,q,c,-q,7,1.15),lkSabet(-c,-q,c,q,-7,1.15))")
r("l.push(lkGaris(-X*.92,y-(2-i)*-1.5,X,y,10,.9,0,i===2?.85:.6))","l.push(lkSabet(-X*.92,y-(2-i)*-1.5,X,y,0,i===2?.95:.65))")
r("function spawnBoss(){boss=spawn(mode==='adv'?CHAP[chap].b:'boss');","function spawnBoss(){boss=spawn(mode==='adv'?CHAP[chap].b:'boss');silMuat(boss.type);")
# tampilan halus + resolusi kembali sendiri
r("#c{display:block;width:100%;height:100%;image-rendering:pixelated;image-rendering:crisp-edges}","#c{display:block;width:100%;height:100%;image-rendering:auto}")
r("if(slow>=90){SS=1;layout()}}","if(slow>=90){SS=1;slow=0;ssN++;ssT=0;layout()}}\n  else if(SS===1&&ssN<4&&state==='play'&&dt<200){ssT=dt<21?ssT+1:Math.max(0,ssT-4);if(ssT>=480*ssN){SS=2;slow=0;layout()}}   // v125: setelah lancar 8, 16, 24 detik resolusi penuh dicoba lagi")
r("let SS=2;","let SS=2,ssN=0,ssT=0;")
r("window.__g={LJ,","window.__g={LJ,silMuat,get SS(){return SS},")
open(G+'index.html','w').write(s)
for x in re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S):open('/tmp/s.js','w').write(x);print(subprocess.run(['node','--check','/tmp/s.js'],capture_output=True,text=True).stderr[-400:])
