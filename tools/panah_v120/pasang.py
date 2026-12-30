# pasang panah baru Pegasus: python3 pasang.py FOLDER_GAME panah.webp
import sys,hashlib,shutil
D=sys.argv[1];p=D+'/index.html';s=open(p,encoding='utf8').read()
n='a/img/panah_p-%s.webp'%hashlib.md5(open(sys.argv[2],'rb').read()).hexdigest()[:8];shutil.copy(sys.argv[2],D+'/'+n)
def g(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
g('const AS={"img":{','const AS={"img":{"panah_p":"%s",'%n)
g("ctx.drawImage(ARW,-30*z,-4.5*z,44*z,9*z)}ctx.restore()}","panahP(z)}ctx.restore()}")
g("let ARW=null;","""// v120: panah Pegasus dari gambar pengguna (`panah_p`, mendatar, ujung di kanan). Ujungnya tetap di x=+14 seperti panah lama, jadi jangkauan tidak berubah.
const PNH=48;let PNS=null;
function panahP(z){const m=IM.panah_p;if(!m||!m.width){ctx.drawImage(ARW,-30*z,-4.5*z,44*z,9*z);return}
  if(z===1.5)z=1.35;const w=PNH*z,h=w*m.height/m.width,x=14*z-w,g=ctx.createLinearGradient(x-26*z,0,x+12*z,0);g.addColorStop(0,'rgba(223,240,255,0)');g.addColorStop(1,'rgba(223,240,255,.6)');ctx.fillStyle=g;ctx.fillRect(x-26*z,-1.2*z,38*z,2.4*z);
  ctx.imageSmoothingEnabled=true;ctx.drawImage(m,x,-h/2,w,h)}
// siluet putih bergaris hitam untuk adegan pukulan penutup
function panahS(){const m=IM.panah_p;if(PNS||!m||!m.width)return PNS;const c=document.createElement('canvas'),o=document.createElement('canvas');c.width=o.width=m.width+8;c.height=o.height=m.height+8;const q=o.getContext('2d'),k=c.getContext('2d'),W=(col)=>{q.globalCompositeOperation='copy';q.drawImage(m,4,4);q.globalCompositeOperation='source-in';q.fillStyle=col;q.fillRect(0,0,o.width,o.height)};
  W('#050208');for(let a=0;a<8;a++)k.drawImage(o,Math.cos(a*.785)*3,Math.sin(a*.785)*3);W('#fff');k.drawImage(o,0,0);return PNS=c}
let ARW=null;""")
g("ctx.scale(z*b,z*b);ctx.fillStyle='#fff';ctx.strokeStyle='#050208';ctx.lineWidth=2.5;ctx.beginPath();ctx.moveTo(26,0);","ctx.scale(z*b,z*b);const ps=panahS();if(ps){const w=82,h=w*ps.height/ps.width;ctx.imageSmoothingEnabled=true;ctx.drawImage(ps,26-w,-h/2,w,h);ctx.restore();return}ctx.fillStyle='#fff';ctx.strokeStyle='#050208';ctx.lineWidth=2.5;ctx.beginPath();ctx.moveTo(26,0);")
open(p,'w',encoding='utf8').write(s)
