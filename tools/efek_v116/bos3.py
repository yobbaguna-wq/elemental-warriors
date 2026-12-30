import re
src=open('/tmp/w/bos.py').read();exec(src[:src.index("f={}")])
s=open(p).read()
def api(im):  # kobaran: inti hitam, tepi abu perak
  a=np.array(im.convert('RGBA')).astype(np.float32);al=a[...,3];mx=a[...,:3].max(2)/255
  w=np.clip((mx-.5)/.45,0,1)**1.3*(al/255)**.6
  o=np.array([7,5,11])*(1-w[...,None])+np.array([44,112,220])*w[...,None]
  return Image.fromarray(np.dstack([o,np.minimum(255,np.where(al<120,al*1.1,al*1.15))]).clip(0,255).astype(np.uint8))
f={}
exec(open('/tmp/w/biru.py').read())
for n,q,fn in(('jen1','bear1',lambda i:biru(i,(132,205),.2)),('jen3','singa3',lambda i:biru(i,(128,205),.3)),('jen2','naga2',lambda i:biru(i,(128,40),.16)),('jenx','bear3',lambda i:biru(i,(128,128),.05)),('jenapi','aura',api)):
  im=fn(Image.open(glob.glob(R+f'a/img/vk_{q}-*')[0]));im.save(f'/tmp/w/{n}.png');f[n]=simpan(im,'vk_'+n,quality=88,alpha_quality=95,method=6)
for o in('jen1','jen3'):s=re.sub(r'"'+o+r'":"[^"]+",','',s,count=1)
g('const VKF={','const VKF={'+''.join(f'"{k}":"{v}",' for k,v in f.items()))
g("p.push('jen1','jen3')","p.push('jen1','jen2','jen3','jenx','jenapi')")
g("vkB('jen1',e.x+f*62,GY-92,270,f,{rot:1.15});vkB('jen3',e.x+f*96,GY-34,250,f,{d:3});","jenHantam(e,f);")
g("if(e.type==='boss'&&e.t===fd*T.hitF)vkB('jen1',e.x+e.face*74,GY-78,290,e.face,{rot:.35,v:2});","if(e.type==='boss'&&e.t===fd*T.hitF)jenAyun(e);")
g("/* Gerhana Arwah:","""// ayunan Jenderal bergantian tiga macam: sabit turun, sabit naik, silang; semuanya disusul busur api hitam. Hanya gambar, jangkauan & damage tetap
function jenAyun(e){const f=e.face,n=e.ay=((e.ay||0)%3)+1,x=e.x+f*96;
  if(n===1){vkB('jen1',x,GY-96,430,f,{rot:.35,v:2});vkB('jen2',x+f*6,GY-88,400,f,{d:4,v:2.1,rot:.2,fv:1})}
  else if(n===2){vkB('jen1',x,GY-74,430,f,{rot:-.3,fv:1,v:2});vkB('jen2',x+f*6,GY-84,400,f,{d:4,v:2.1,rot:-.15})}
  else{vkB('jenx',x+f*8,GY-92,430,f,{v:2.2});vkB('jen1',x,GY-96,400,f,{rot:.7,v:1.9});vkB('jen1',x,GY-80,400,f,{d:5,rot:-.7,fv:1,v:1.9})}
  shake(3,8);for(let i=0;i<3;i++)jenApi(e.x+f*(70+i*52),6+i*4,150-i*16)}
function jenHantam(e,f){vkB('jen1',e.x+f*78,GY-122,440,f,{rot:1.05,v:1.9});vkB('jen2',e.x+f*92,GY-104,400,f,{d:3,rot:.95,fv:1,v:2});vkB('jen3',e.x+f*108,GY-48,380,f,{d:3,v:2});for(let i=0;i<5;i++)jenApi(e.x+f*(64+i*62),6+i*5,215-i*20)}
function jenApi(x,d,s){vkB('jenapi',x,GY-s*.36,s,R()<.5?1:-1,{d,v:2.3,i0:0,blk:1})}
/* Gerhana Arwah:""")
g("ctx.translate(X,Y);ctx.scale(s.f,1);for(const[o,c,a]of","for(let q=2;q>=0;q--){ctx.globalAlpha=.85-q*.22;vkGambar('jenapi',(s.t>>2)+q*4&15,X-s.f*(16+q*26),Y-4+q*3,120-q*20,s.f,0)}ctx.globalAlpha=1;ctx.translate(X,Y);ctx.scale(s.f*1.35,1.3);for(const[o,c,a]of")
g("function vkAura(){if(DT||FK)return;","function vkAura(){if(DT||FK)return;for(const e of enemies)if(e.type==='boss'&&e.st!=='death'&&!e.hide){vkGambar('jenapi',Math.floor(time/4)%16,e.x-camX-e.face*14,GY-88,235,1,0)}")
g('for(const q of vks){if(q.t<0)continue;const i=','for(const q of vks){if(q.t<0||q.blk)continue;const i=')
g("for(const e of enemies)if(e.type==='boss'&&e.st","for(const q of vks)if(q.blk&&q.t>=0){const i=Math.floor(q.t/q.v),u=q.t/(16*q.v);if(i<16){ctx.save();ctx.globalAlpha=Math.min(1,q.t/4,(1-u)*3);vkGambar(q.n,i,q.x-camX,q.y+q.s*.36-q.s*.36*(.55+.45*Math.min(1,q.t/7)),q.s*(.55+.45*Math.min(1,q.t/7)),q.f,0);ctx.restore()}}for(const e of enemies)if(e.type==='boss'&&e.st")
g("[0,'#d3ccdf',1]","[0,'#55a0eb',1]");g("ctx.fillStyle='#08050c';ctx.beginPath();ctx.moveTo(-3,-32)","ctx.fillStyle='#08050c';ctx.beginPath();ctx.moveTo(-5,-34)")
g('d[i]=9+190*w;d[i+1]=6+186*w;d[i+2]=14+196*w','d[i]=9+76*w;d[i+1]=6+154*w;d[i+2]=14+221*w')
open(p,'w').write(s)
T=Image.new('RGB',(5120,768),(70,62,110))
for i,n in enumerate(f):
  z=Image.open(f'/tmp/w/{n}.png').crop((0,0,1024,768));T.paste(z,(i*1024,0),z)
T.resize((2000,300)).save('/tmp/w/jen.png')
