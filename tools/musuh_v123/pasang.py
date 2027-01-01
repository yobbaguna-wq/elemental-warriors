# v123: pasang 8 musuh 32-bit ke index.html v122. SUDAH dijalankan, JANGAN diulang. (dijalankan dari folder kerja berisi uji/, m_*.json, xv.json)
import json,os,re,shutil
G='/home/claude/elemental-warriors/';U='/home/claude/m8/uji/'
import hashlib,subprocess,glob
def aset(src,d,nama):   # salin dengan sidik isi di nama berkas
    b=open(src,'rb').read();h=hashlib.sha256(b).hexdigest()[:8];p=f"{d}/{nama}-{h}.{src.rsplit('.',1)[1]}";open(G+p,'wb').write(b);return p
s=open(G+'index.html').read();lama=s
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
T=['skel','elit','zomb','monk','dog','mage','arch','gen'];M={k:json.load(open(f'm_{k}.json')) for k in T}
for k in T:
    if k=='elit':continue
    m=re.search(r'"%s":"a/img/%s-[0-9a-f]+\.webp"'%(k,k),s);r(m[0],'"%s":"%s"'%(k,aset(U+f'm8_{k}.webp','a/img',k))+(',"elit":"%s"'%aset(U+'m8_elit.webp','a/img','elit') if k=='skel' else ''))
r("const META=AS.meta;","const META=AS.meta;Object.assign(META,"+json.dumps({k:M[k]['meta'] for k in T},separators=(',',':'))+");")
r("for(const k of['skel','zomb','hero','mage','monk','gen','arch','pjapi','pjtanah','pjangin','pjkayu','pjpetir','dog'])","for(const k of['hero','pjapi','pjtanah','pjangin','pjkayu','pjpetir'])")
r("for(const k of['skel','zomb','mage','monk','gen','arch','dog'])WH['el_'+k]=eliteTint(IM[k]);","")
r("drawF(WH.el_zomb||IM.zomb,'zomb','walk',(f+2)%6","drawF(IM.zomb,'zomb','walk',(f+2)%12")
r("drawF(IM.skel,'skel','walk',f%6","drawF(IM.skel,'skel','walk',f%12",2)
r("drawF(IM.skel,'skel','walk',(f+3)%6","drawF(IM.skel,'skel','walk',(f+3)%12")
# elite & garis tepi diwarnai per gambar, bukan menyalin seluruh atlas
r("e.face,-1,al,mulSc(1,e.st==='death'?0:e.sq||0),'#ffffff')","e.face,-1,al,mulSc(e.kpt?1.28:1,e.st==='death'?0:e.sq||0),'#ffffff')")
r("e.elite?WH['el_'+e.type]:IM[e.type]","e.elite&&!M8[e.type]?WH['el_'+e.type]:IM[e.type]")
r("if(rt)ctx.restore();if(e.frz>0","if(e.elite&&M8[e.type]&&!wfl&&!(e.flash>0&&e.flash%2))drawFT(e.type,anim,i,X,e.y,e.face,-1,al*.42,mulSc(e.kpt?1.28:1,e.sq||0),'#ff2a1a');if(rt)ctx.restore();if(e.frz>0")
r("function rimE(e,anim,i,X){","""function m8Tepi(e,anim,i,X,c,S){const[fx,fy,w,h,ax,ay]=frame(e.type,anim,i);if(TFC.width<w||TFC.height<h){TFC.width=Math.max(w,TFC.width);TFC.height=Math.max(h,TFC.height)}TFX.globalCompositeOperation='copy';TFX.drawImage(IM[e.type],fx,fy,w,h,0,0,w,h);TFX.globalCompositeOperation='source-in';TFX.fillStyle=c;TFX.fillRect(0,0,w,h);const sx=S.length?S[0]:S,sy=S.length?S[1]:S;ctx.save();ctx.globalAlpha=.8;ctx.imageSmoothingEnabled=true;ctx.translate(snap(X),snap(e.y));ctx.scale((e.face!==-1?-1:1)*sx,sy);for(const[x,y]of[[-1.3,0],[1.3,0],[0,-1.3]])ctx.drawImage(TFC,0,0,w,h,-ax/2+x,-ay/2+y,w/2,h/2);ctx.restore()}
function rimE(e,anim,i,X){if(M8[e.type])return m8Tepi(e,anim,i,X,e.elite?'#ff3a2a':RIM[scK()]||'#ffb870',mulSc(e.kpt?1.28:1,e.sq||0));""")
# Pasukan Elite: jarang di kerumunan akhir, dua sebagai pengawal sebelum bos bab 2-7
r("if(lv>=3)p.push('gen','monk');return p","if(lv>=3)p.push('gen','monk');if(lv>=5)p.push('elit');return p")
r("if(m.ok){m.ok++;return}","if(m.ok){m.ok++;m8Kawal(m);return}")
r("function msHud(){const m=MS;if(!m)return'';return ","function msHud(){const m=MS;if(!m)return'';return m.pg&&m8Sisa(m)?'PENGAWAL '+m8Sisa(m)+' / 2':")
r("function msUpd(){","""const m8Sisa=m=>m.pg?m.pg.filter(e=>e.st!=='death').length:0;
function m8Kawal(m){if(chap<2||boss)return;if(!m.pg&&m.ok>=45&&m.ok<90){m.pg=[1,-1].map(s=>{const e=spawn('elit');e.x=s>0?camX+VW+50:camX-50;e.face=-s;return e});banner(chap===BABN?'PENGAWAL SANG RAJA':'PENGAWAL PENJARA','#c8a0ff');sfx('enemy')}
  if(m.pg){if(m8Sisa(m))m.ok=46;else if(!m.pgh){m.pgh=1;dropHeal(m.pg.reduce((a,e)=>Math.abs(e.x-P.x)<Math.abs(a.x-P.x)?e:a).x,1)}}}
function msUpd(){""")
r("const ET={skel:","const ET={elit:{w:38,h:112,hp:9,sp:.8,range:98,fd:6,hitF:2,dmg:11,cd:105},skel:")
V=json.load(open('xv.json'));SS={}
import os;os.makedirs('/tmp/mp3',exist_ok=True)
for k in V:
    o=f'/tmp/mp3/{k}.mp3';subprocess.run(['ffmpeg','-v','error','-y','-i',U+'snd/'+k[4:]+'.wav','-c:a','libmp3lame','-b:a','96k','-map_metadata','-1',o],check=True);SS[k]=aset(o,'a/snd',k)
r("function xs(n,v,rt){","const M8S="+json.dumps(SS,separators=(",",":"))+";Object.assign(XV,"+json.dumps(V,separators=(",",":"))+");for(const k of "+json.dumps(list(V))+")SND[k]=M8S[k];for(const k in XV)if(/^x_m_.*jalan/.test(k))XB[k]=1;else if(/^x_m_/.test(k)&&!XB[k])XB[k]=2;\nfunction xs(n,v,rt){")
r("case'walk':anim='walk';i=META[e.type].hd?bosLangkah(e):","case'walk':if(M8[e.type]){[anim,i]=m8Langkah(e);break}anim='walk';i=META[e.type].hd?bosLangkah(e):")
r("case'idle':anim=IB(e)?'idle':'walk';","case'idle':if(M8[e.type]){anim='idle';i=(time>>3)%8;break}anim=IB(e)?'idle':'walk';")
r("case'atk':anim=e.atk;","case'atk':if(M8[e.type]){anim='atk2';i=m8Ayun(e);break}anim=e.atk;")
r("case'hurt':anim='hurt';","case'hurt':if(M8[e.type]){anim='hurt';i=e.air?1:[2,1,1,0,0][Math.min(4,e.t>>2)];break}anim='hurt';")
r("  if(IB(e))bosLingkar(e,1);if(!IB(e)","  if(M8[e.type])m8Efek(e,X);if(IB(e))bosLingkar(e,1);if(!IB(e)")
r("  if(e.hp<=0)killE(e)}","  if(e.hp<=0)killE(e);else if(M8[e.type])xs('m_'+e.type+'_sakit')}")
r("function pecahSnd(e){","function pecahSnd(e){if(M8[e.type]){const t=e.type;if(/skel|elit|arch|gen|monk/.test(t))xs('tulang',t==='monk'?.6:.9);if(t==='zomb'){xs('zombi');xs('m_daging')}if(/gen|elit/.test(t))xs('zirah',t==='gen'?1.1:.7);if(/dog|monk/.test(t))xs('m_runtuh',t==='dog'?1:.8);if(t==='dog')xs('m_padam');if(t==='mage'){xs('m_hantu');later(4,()=>xs('m_kaca',.7))}return}")
r("function bones(e){","""// delapan musuh 32-bit: langkah mengikuti jarak, ayunan 10 gambar, hancur menjadi kepingan yang lepas berurutan dari posisi tubuhnya
const M8="""+json.dumps({k:dict(a=M[k]['adv'],k=M[k]['kp']) for k in T},separators=(',',':'))+""";
function m8Langkah(e){e.s1=e.s2=0;const g=e.type==='mage',D=e.type==='dog';if(time!==e.lt){const d=Math.abs(e.x-(e.lx===undefined?e.x:e.lx));e.lt=time;e.lx=e.x;e.dm=d>.12?0:(e.dm||0)+1;const a=e.lf||0;e.lf=a+(g?.16:Math.min(d,2.6)*M8[e.type].a);const k=f=>Math.floor((f%12)/6);if(!g&&!e.dm&&k(a)!==k(e.lf)&&Math.abs(e.x-P.x)<260)xs('m_'+e.type+'_jalan'+(1+k(e.lf)));if(D&&time%4===0)m8Bara(e.x-e.face*(20+R()*14),e.y-50-R()*16,1)}
  return e.dm>6?['idle',((time+(e.cd|0))>>3)%8]:['walk',Math.floor(e.lf||0)%12]}
function m8Ayun(e){const t=e.t,T=ET[e.type],H=T.fd*T.hitF,A=nFrames(e.type,'atk')*T.fd,h=T.fd-1;if(!e.s1){e.s1=1;xs('m_'+e.type+'_siap')}if(t>=Math.max(h,H-4)&&!(e.wu>3)&&!e.s2){e.s2=1;xs('m_'+e.type+'_serang')}
  return t<2?0:t<4?1:t<=h?(e.wu>3?2+((time>>2)&1):4):t<H-3?4:t<H-1?5:t<H+5?6:t<H+11?7:t<A-7?8:9}
function m8Bara(x,y,n){for(let i=0;i<n;i++)bara.push({x:x+(R()-.5)*14,y:y+(R()-.5)*10,vx:(R()-.5)*.9,vy:-.5-R()*1.1,t:0,l:16+R()*16|0,s:1.5+R()*2})}
let bara=[];
function m8Efek(e,X){if(e.st!=='atk'){e.ef=0;return}const T=ET[e.type],H=T.fd*T.hitF,t=e.t-H,f=e.face,k=e.type,S=e.kpt?1.28:1,F=(a,i,x,y,al,s)=>drawF(IM[k],k,a,i,X+f*x*S,e.y-y*S,f,-1,al,(s||1)*S);if(e.wu>0&&t<0){if(k==='mage')glow(X+f*66,e.y-96,26+4*Math.sin(time*.5),'#4ac8ff',.5);if(k==='dog')glow(X+f*34,e.y-58,20+3*Math.sin(time*.6),'#4ac8ff',.5);return}
  if(k==='arch'){if(t>=-3&&t<6){const q=(t+3)/9;F('anak',0,62+q*205,60,1);ctx.save();ctx.globalCompositeOperation='lighter';const a=X+f*(62+q*205),b=a-f*Math.min(90,q*205);const g=ctx.createLinearGradient(b,0,a,0);g.addColorStop(0,'rgba(160,140,255,0)');g.addColorStop(1,'rgba(214,204,255,.8)');ctx.fillStyle=g;ctx.fillRect(Math.min(a,b),e.y-61.5,Math.abs(a-b),3);ctx.restore()}return}
  if(k==='mage'){if(t>=-6&&t<1)F('bola',(time>>1)&3,66+(t+6)/6*138,62-(t+6)*1.4,1);else if(t>=1&&t<16){F('ledak',Math.min(4,(t-1)/3|0),206,52,1);if(t===1&&!e.ef){e.ef=1;m8Bara(e.x+f*206,e.y-52,14);shake(3,8)}}return}
  if(k==='dog'){if(t>=-1&&t<23){F('teb',Math.min(7,(t+1)/3|0),0,0,.97);if(time%2===0)m8Bara(e.x+f*(70+R()*90),e.y-38,1)}return}
  if(t<-2||t>9)return;F('teb',Math.min(META[k].teb.length-1,(t+2)>>1),0,0,.96);
  if(t>=0&&!e.ef&&(k==='gen'||k==='zomb')){e.ef=1;shake(k==='gen'?5:3,9);bongkah(e.x+f*(k==='gen'?84:70),k==='gen'?5:3,.7);dustAt(e.x+f*74,k==='gen'?8:6,0,1.6)}}
function m8Pecah(e){const S=e.kpt?1.28:1,s=(e.face===-1?1:-1)*S,ramai=debris.length>46;if(e.type==='dog')for(const[n,x,y]of[['surai',-4,-58],['ekor',36,-34]]){debris.push({m8:'dog',sk:'a_'+n,jn:'api',x:e.x+x*s,y:e.y+y*S,fl:Math.sign(s),sc:S,rot:0,life:20,vx:0,vy:0});for(let i=0;i<12;i++)m8Bara(e.x+(x+R()*26)*s,e.y+y-R()*26,1);for(let i=0;i<5;i++)later(6+i*3,()=>dust.push({x:e.x+(x+R()*22)*s,y:e.y+y-10-R()*14,vx:(R()-.5)*.5,vy:-.7-R()*.5,r:5+R()*5,life:34,max:34}))}
  if(e.type==='mage')m8Bara(e.x-46*s,e.y-96,12);
  for(const[n,jn,x,y,rt,dl,vx,vy,ra,gr,pt]of M8[e.type].k){if(ramai&&/rib|spine|bahu|kerikil|jamur|jari|sobek|kertas|tali|lumut|ikat/.test(n))continue;
   debris.push({m8:e.type,sk:'k_'+n,jn,x:e.x+x*s,y:Math.min(GY-3,e.y+y*S),fl:Math.sign(s),sc:S,rot:rt*Math.PI/180,ra:ra*Math.PI/180,dl,vx:vx*s/S*(.8+R()*.45)+e.kvx*.35,vy:vy*(.85+R()*.35),spin:(vx*.05+(R()-.5)*.09)*(jn==='c'?.35:/[sSM]/.test(jn)?.5:1),life:150+R()*25|0,gr,pt,lt:0})}}
function m8Keping(b){b.life--;if(b.jn==='api'){b.y-=.5;return}if(b.dl>0){b.dl--;return}const kn=b.jn==='c',kp=b.jn==='k';b.vy+=kn?.17:.34;if(kn)b.vx*=.97;b.x+=b.vx;b.y+=b.vy;const gl=GY-b.gr;if(b.y<gl){b.rot+=b.spin*(b.lt?.5:1);if(!b.lt)return}
  if(b.y>=gl){b.y=gl;if(b.vy>1.3){const v=b.vy,q=Math.min(1,v/6.5);b.lt++;const n={k:'kepala',K:'daging',d:'daging',s:'batu',S:'batu',m:'logam',M:'logam',g:'kaca',l:'lonceng',w:'kayu',b:'jatuh'+(1+(R()*3|0))}[b.jn];if(n&&(b.jn!=='g'||b.lt<2))xs('m_'+n,q);if(/[SM]/.test(b.jn)&&b.lt<2)shake(2,5);b.vy=-v*b.pt;b.vx*=.68;b.spin=kp?b.vx*b.fl*.09:b.spin*.4;if(v>3)dustAt(b.x,1,0,.5)}else{b.vy=0;b.vx*=kp?.95:.8;b.lt=b.lt||1;if(kp)b.rot+=b.vx*b.fl/11}}
  if(!kp||Math.abs(b.vx)<.25){const H=/arm|leg|chest|rusuk|pedang|saber|mata|gagang|busur|panah|tongkat|bendera|^k_k[jb]/.test(b.sk)?Math.PI:2*Math.PI,t=b.ra+Math.round((b.rot-b.ra)/H)*H;b.rot+=(t-b.rot)*(kp?.06:.2)}}
function m8Gambar(b){const X=b.x-camX;if(X<-70||X>VW+70)return;const[fx,fy,w,h,ax,ay]=META[b.m8][b.sk][0];ctx.save();ctx.imageSmoothingEnabled=true;ctx.translate(X,b.y);ctx.scale(b.fl*b.sc,b.sc);if(b.jn==='api'){const u=b.life/20;ctx.globalAlpha=u*.95;ctx.translate(0,h/4);ctx.scale(.6+.4*u,u*.9+.1);ctx.drawImage(IM[b.m8],fx,fy,w,h,-w/4,-h/2,w/2,h/2)}else{ctx.globalAlpha=Math.min(1,b.life/24);ctx.rotate(b.rot);ctx.drawImage(IM[b.m8],fx,fy,w,h,-ax/2,-ay/2,w/2,h/2)}ctx.restore()}
function m8BaraG(){ctx.save();ctx.globalCompositeOperation='lighter';for(const q of bara){if(q.tk!==time){q.tk=time;q.t++;q.x+=q.vx;q.y+=q.vy}const u=1-q.t/q.l;if(u<=0)continue;ctx.globalAlpha=u;ctx.fillStyle=u>.6?'#c8f6ff':u>.3?'#38b0ff':'#1a50c8';const s=q.s*(.5+u*.5);ctx.fillRect(Math.round(q.x-camX),Math.round(q.y),s,s)}ctx.restore();bara=bara.filter(q=>q.t<q.l)}
function bones(e){if(M8[e.type]){m8Pecah(e);for(let i=0;i<8;i++)dust.push({x:e.x+(R()-.5)*40,y:GY-3,vx:(R()-.5)*2.6,vy:-R()*.8,r:4+R()*5,life:30,max:30});return}""")
r("function drawDebris(){for(const b of debris){","function drawDebris(){if(bara.length)m8BaraG();for(const b of debris){if(b.m8){m8Gambar(b);continue}")
r("  for(const b of debris){b.life--;","  for(const b of debris){if(b.m8){m8Keping(b);continue}b.life--;")
open(G+'index.html','w').write(s)
m=re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S);import subprocess
for i,x in enumerate(m):open('/tmp/s.js','w').write(x);print(i,subprocess.run(['node','--check','/tmp/s.js'],capture_output=True,text=True).stderr[-400:])
