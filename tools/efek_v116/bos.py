import cv2,numpy as np,glob,hashlib,re,json,io,sys,shutil,os
from PIL import Image
from scipy import ndimage as nd
R='/home/claude/elemental-warriors/';p=R+'index.html';s=open(p).read()
def g(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:70]);s=s.replace(a,b)
def simpan(im,n,**k):
  b=io.BytesIO();im.save(b,'WEBP',**k);d=b.getvalue();f=f'a/img/{n}-{hashlib.sha1(d).hexdigest()[:8]}.webp';open(R+f,'wb').write(d);return f
def hitam(im,rim=1.):  # warna efek -> hitam pekat, sorot putih -> tepi abu perak tipis
  a=np.array(im.convert('RGBA')).astype(np.float32);rgb,al=a[...,:3],a[...,3]
  mn=rgb.min(2)/255;sat=(rgb.max(2)-rgb.min(2))/255
  w=np.clip((mn-.8)/.18,0,1)*(al/255)**.7
  dark=np.array([9,6,14],np.float32);ter=np.array([206,200,218],np.float32)
  o=dark*(1-w[...,None]*rim)+ter*w[...,None]*rim
  al2=np.where(al<150,np.minimum(255,al*1.25),np.minimum(255,al*1.1));return Image.fromarray(np.dstack([o,al2]).clip(0,255).astype(np.uint8))
f={}
for n,q in(('jen1','bear1'),('jen3','singa3')):f[n]=simpan(hitam(Image.open(glob.glob(R+f'a/img/vk_{q}-*')[0])),'vk_'+n,quality=88,alpha_quality=95,method=6)
Image.open(R+f['jen1']).save('/tmp/w/jen1.png');Image.open(R+f['jen3']).save('/tmp/w/jen3.png')
# busur biru yang tergambar di sprite Jenderal dihapus (diganti efek terpisah)
bp=glob.glob(R+'a/img/boss-*')[0];im=np.array(Image.open(bp).convert('RGBA'));A=im.astype(int)
for x,y,w,h,b in((510,544,305,173,132),(0,726,295,160,66),(531,896,291,195,105),(0,1117,290,155,112),(291,1117,288,157,112)):
  z=A[y:y+h,x:x+b];m=(z[...,3]>0)&(z[...,2]>z[...,0]+12)&(z[...,2]>110);wh=(z[...,3]>0)&(z[...,:3].min(2)>205)
  l,n=nd.label(m|wh,np.ones((3,3)))
  for i in range(1,n+1):
    if (l==i).sum()>12 and (m&(l==i)).sum()>6:im[y:y+h,x:x+b][l==i]=0
nb=simpan(Image.fromarray(im),'boss',lossless=True,quality=100,method=6);s=s.replace(bp[len(R):],nb);Image.fromarray(im).crop((0,544,1024,1290)).save('/tmp/w/boss2.png')
for d in('black-hole','grasping-hands','hex-sigil'):shutil.copy(f'/home/claude/pixelfx/src/fx/shadow/{d}.js',R+'a/pixelfx/fx/shadow/')
shutil.copy('/home/claude/pixelfx/src/fx/shadow/_lib.js',R+'a/pixelfx/fx/shadow/')
j=open(R+'a/pixelfx/pfx.js').read()
if 'black-hole' not in j:
  j=j.replace('window.PFX','import * as hole from "./fx/shadow/black-hole.js";\nimport * as hands from "./fx/shadow/grasping-hands.js";\nimport * as sigil from "./fx/shadow/hex-sigil.js";\nwindow.PFX').replace('strike };','strike, hole, hands, sigil };');open(R+'a/pixelfx/pfx.js','w').write(j)
g('const VKF={','const VKF={'+''.join(f'"{k}":"{v}",' for k,v in f.items()))
g("function vkMuat(){const p=[...VKH[heroI],'parry','dash','aura'];","function vkMuat(){const p=[...VKH[heroI],'parry','dash','aura'];if(mode==='surv'||chap===1)p.push('jen1','jen3');")
g("const BA={boss:['fx_0','#5ab8ff']","const BA={boss:['jx','#b9b2c6']")
# tebasan hitam
g("case'boss':efx(at,'spikes',e.x+f*90,GY+2,f,3);","case'boss':jenAtlas();vkB('jen1',e.x+f*62,GY-92,270,f,{rot:1.15});vkB('jen3',e.x+f*96,GY-34,250,f,{d:3});")
g("[[-16,'#1c50d0',.35],[-8,'#3a8cff',.6],[0,'#9fe4ff',1]]","[[-18,'#1a1424',.4],[-9,'#0d0914',.75],[0,'#d3ccdf',1]]")
g("ctx.fill()}ctx.fillStyle='#fff';ctx.beginPath();ctx.moveTo(0,-26)","ctx.fill()}ctx.fillStyle='#08050c';ctx.beginPath();ctx.moveTo(-3,-32)")
g("function bossSmash(e){","""// ---- v117: tebasan hitam Jenderal & Gerhana Arwah Raja ----
// salinan atlas efek air yang dihitamkan (duri & gelombang tanah Jenderal), dibuat sekali saat dipakai
function jenAtlas(){if(IM.jx)return;const c=document.createElement('canvas'),q=IM.fx_0;c.width=q.width;c.height=q.height;const x=c.getContext('2d');x.drawImage(q,0,0);const D=x.getImageData(0,0,c.width,c.height),d=D.data;
  for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;const m=Math.min(d[i],d[i+1],d[i+2]),v=Math.max(d[i],d[i+1],d[i+2]),w=Math.max(0,Math.min(1,(m-175)/60));d[i]=9+190*w;d[i+1]=6+186*w;d[i+2]=14+196*w;d[i+3]=Math.min(255,d[i+3]*Math.min(1,v/150))}x.putImageData(D,0,0);IM.jx=c;META.jx=META.fx_0||HB.m&&HB.f||META.fx}
function vkB(n,x,y,s,f,o){const q=Object.assign({n,ox:0,oy:0,s,f,x,y,tetap:1,v:1.8,rot:0,i0:1},o||{});q.t=-(q.d||0);vks.push(q)}
/* Gerhana Arwah: segel kutukan -> lubang hitam menarik pendekar -> tangan arwah -> meledak ke dalam. Selalu bisa dihindari: lari/dash menjauh, lompati tangan, atau hindar sempurna saat meledak. */
let GRH=null,grhCd=300;const GRT={buka:46,tarik:62,ledak:236,habis:262,r:104,jauh:330};
function grhMulai(b){const x=clamp((P.x+b.x)/2,camX+150,camX+VW-150);GRH={b,t:0,x};booms=[];pfx('sigil',b.x,2.2,{});sfx('bossroar');b.st='idle';b.t=0;b.kvx=0;$('banner').style.opacity=0;texts.push({x:b.x,y:GY-206,n:'GERHANA ARWAH',col:'#cfa6ff',life:80})}
function grhTangan(x,b){mark(x,34,'#6f2cc0',30,()=>{shake(3,6);sfx('boom');hitAt(x,30,GY-58,Math.round(10*b.dmgM))});later(12,()=>{if(GRH)pfx('hands',x,2.1)})}
function grhUpd(){const b=boss;if(!GRH){if(grhCd>0)grhCd--;if(b&&b.type==='raja'&&b.hp>0&&!b.skr&&(b.fs||1)>=2&&!FS&&!DT&&!FIN&&!SKR&&!RJ&&!ults.length&&!chg&&!HS&&grhCd<=0&&b.st!=='atk'&&b.st!=='hurt'&&!b.air&&P.hp>0)grhMulai(b);return}
  const q=GRH,t=++q.t;if(!b||b.hp<=0||FIN||RJ||FS||b!==q.b){GRH=null;grhCd=600;booms=booms.filter(o=>!o.g);return}
  b.st='idle';b.cd=Math.max(b.cd,40);
  if(t===GRT.buka){pfx('hole',q.x,(GRT.ledak-GRT.buka)/60,{});const o=booms[booms.length-1];if(o){o.g=1;o.s=1.55}sfx('wave');shake(3,16);mark(q.x,GRT.ledak-GRT.buka,'#9d5cec',GRT.r,()=>{hitAt(q.x,GRT.r,GY-170,Math.round(24*b.dmgM));hancur(q.x,1.3,'#9d5cec');flash=9;flashC='#cfa6ff';shake(9,26);sfx('bossslam');sfx('boom')})}
  if(t>GRT.tarik&&t<GRT.ledak){const d=q.x-P.x,a=Math.abs(d);if(a<GRT.jauh&&a>4&&P.st!=='dash'&&P.st!=='sp'&&P.st!=='death')P.x+=Math.sign(d)*(.7+.95*(t-GRT.tarik)/(GRT.ledak-GRT.tarik))*(1-.35*a/GRT.jauh)}
  if(t===96||t===138||t===178){const s=Math.sign(P.x-q.x)||1;grhTangan(P.x+P.vx*9+(t===138?s*26:0),b)}
  if(t===GRT.ledak-44)pfx('dark',q.x,1.5);
  if(t>=GRT.habis){GRH=null;grhCd=b.fs===3?660:900;b.cd=70}}
// gelap + arwah terseret ke lubang, digambar di belakang petarung
function grhLatar(){if(!GRH)return;const q=GRH,t=q.t,k=Math.min(1,t/30,(GRT.habis-t)/18),X=q.x-camX;ctx.save();ctx.fillStyle='rgba(6,2,16,'+.62*k+')';ctx.fillRect(-80,-80,VW+160,VH+160);
  if(t>GRT.buka&&t<GRT.ledak){ctx.globalCompositeOperation='lighter';for(let i=0;i<16;i++){const u=((t*(.011+hs(i)*.006)+hs(i*3.7))%1),s=i&1?1:-1,r=(1-u)*(1-u)*(190+hs(i+5)*130)+14,x=X+s*r,y=GY-94+(hs(i*7.1)-.5)*190*(1-u),x2=X+s*(r+20+34*(1-u)),y2=y+(hs(i*7.1)-.5)*22;ctx.globalAlpha=k*Math.min(1,u*4)*.75;ctx.strokeStyle=i%3?'#9d5cec':'#e6d6ff';ctx.lineWidth=i%3?2:1.4;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x2,y2);ctx.stroke()}}ctx.restore()}
function bossSmash(e){""")
g("function clearBoss(){bsh=[];marks=[];GLB=[];FS=null}","function clearBoss(){bsh=[];marks=[];GLB=[];FS=null;GRH=null;grhCd=300}")
g("if(booms.length>=3)booms.shift();","if(booms.length>=(GRH?5:3))booms.shift();")
g("for(const b of booms)ctx.drawImage(b.cv,Math.round(b.x-camX-b.OX),Math.round(GY-b.OY))","for(const b of booms){const s=b.s||1;ctx.drawImage(b.cv,Math.round(b.x-camX-b.OX*s),Math.round(GY-(b.OY-(b.g?6:0))*s),b.cv.width*s,b.cv.height*s)}")
g("updEnemies();fsUpd();","updEnemies();fsUpd();if(!HS||time%4===0)grhUpd();")
g("if(FS&&FS.e===e){e.t++;","if(FS&&FS.e===e||GRH&&GRH.b===e&&e.st!=='death'){e.t++;")
g("drawMsB();vkAura();","drawMsB();grhLatar();vkAura();")
g("case'idle':anim=IB(e)?'idle':'walk';i=Math.floor(e.t/10)%nFrames(e.type,anim);break;","case'idle':anim=IB(e)?'idle':'walk';i=Math.floor(e.t/10)%nFrames(e.type,anim);if(GRH&&GRH.b===e){anim='smash';i=GRH.t<14?0:3+(GRH.t>>4)%2}break;")
g("else if(e.atk!=='smash'&&(e.t===fd*T.hitF||(IB(e)&&e.t===fd*3))){","else if(e.atk!=='smash'&&(e.t===fd*T.hitF||(IB(e)&&e.t===fd*3))){if(e.type==='boss'&&e.t===fd*T.hitF)vkB('jen1',e.x+e.face*74,GY-78,290,e.face,{rot:.35,v:2});")
g("if(/uji/.test(location.hash))window.__g={","if(/uji/.test(location.hash))window.__g={get GRH(){return GRH},set grhCd(v){grhCd=v},")
open(p,'w').write(s)
