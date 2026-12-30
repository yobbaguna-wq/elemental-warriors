# pasang lompat & mendarat berbobot: python3 pasang.py FOLDER_GAME
import sys
p=sys.argv[1]+'/index.html';s=open(p,encoding='utf8').read()
def g(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
g("/* ---------- update pemain ---------- */","""/* ---------- v119: lompat & mendarat berbobot ----------
   Hanya gambar: lompatan (P.y) mulai seketika, tapi GAMBAR pendekar menapak & jongkok dulu LJA tick lalu mengejar posisi asli LJK tick, jadi tombol tidak terasa telat.
   Mendarat: awan debu ke dua sisi dan cincin warna elemen di tanah. Memanjang & gepeng TIDAK ditambah (sudah ada sejak sebelumnya, permintaan pengguna). Permintaan pengguna: TANPA bayangan ganda (ghost) dan TANPA getar kamera. */
const LJ={on:1},LJA=4,LJK=5,LJB=[1,1.15,1.3,.8,.95,.85];  // LJB = bobot per pendekar
let cinc=[],AWN=null;
// gumpalan debu piksel (dibuat sekali): benjolan terang, bawahnya teduh, tepi agak gelap
function awan(){if(AWN)return AWN;const c=document.createElement('canvas');c.width=30;c.height=20;const g=c.getContext('2d'),B=[[8,13,6],[15,9,8],[22,13,6],[15,14,6]],D=(m,x,y,q)=>{g.fillStyle=m;for(let j=0;j<20;j++)for(let i=0;i<30;i++)if(B.some(b=>(i-b[0]-x)**2+(j-b[1]-y)**2<(b[2]+q)**2)&&j<18)g.fillRect(i,j,1,1)};
  D('#a8967c',0,0,.4);D('#d6c8ae',0,-1,-.6);D('#f6eedc',-1,-3,-2.4);return AWN=c}
const ljT=()=>LJ.on&&P.st==='jump'&&P.lj!==undefined&&time-P.lj<LJA+LJK?time-P.lj:-1;
const ljNaik=()=>{const t=ljT();if(t<0)return 0;const k=t<LJA?1:1-(t-LJA+1)/(LJK+1);return (GY-P.y)*k*k};
function ljDebu(n,v,r){for(const d of[-1,1])for(let i=0;i<n;i++)dust.push({x:P.x+d*(20+i*9),y:GY-3-R()*2,vx:d*(v*(.55+i*.3)+R()*.4),vy:-(.25+R()*.45),r:r*(1-i*.16)+R(),life:24+i*4,max:30,p:1,f:d})}
function ljTick(){const t=ljT();if(t>=0){if(t<LJA)P.sq=P.sqv=0;else if(t===LJA){P.sq=-.22;P.sqv=0;ljDebu(2,1.1,3)}}  // memanjang tetap milik v117 (-.22), hanya menunggu jongkok selesai
  for(const c of cinc)c.t++;cinc=cinc.filter(c=>c.t<c.n)}
function ljDarat(){const b=LJB[heroI],k=Math.min(1,Math.max(0,P.lvy||0)/8);if(!LJ.on||k<.45)return;ljDebu(3,2.9*k*Math.sqrt(b),5.4*Math.sqrt(b));cinc.push({x:P.x,t:0,n:20,r:88*Math.sqrt(b)*k,c:CH[heroI].c})}
function drawCinc(){for(const c of cinc){const u=c.t/c.n,o=1-(1-u)*(1-u)*(1-u),r=14+(c.r-14)*o,a=1-u;ctx.save();ctx.translate(c.x-camX,GY+1);ctx.scale(1,.2);ctx.globalAlpha=Math.min(1,a*1.3)*.7;ctx.strokeStyle=c.c;ctx.lineWidth=12*a+3;ctx.beginPath();ctx.arc(0,0,r,0,7);ctx.stroke();ctx.globalAlpha=Math.min(1,a*1.3);ctx.strokeStyle='#fffbe6';ctx.lineWidth=5*a+1.5;ctx.beginPath();ctx.arc(0,0,r,0,7);ctx.stroke();ctx.restore()}}

/* ---------- update pemain ---------- */""")
g("P.st='jump';P.t=0;P.sq=-.22;P.sqv=0;sfx('jump')}}","P.st='jump';P.t=0;P.lj=time;P.sq=-.22;P.sqv=0;sfx('jump')}}")
g("sqSpring(P,tg,.32,.62)}","sqSpring(P,tg,.32,.62)}ljTick();")
g("if(st==='air'||st==='jump'){P.st='landj';P.t=0}","if(st==='air'||st==='jump'){P.st='landj';P.t=0;ljDarat()}")
g("case'jump':if(META.hero.lyg)","case'jump':{const j=ljT();if(j>=0&&j<LJA)return['jump',0]}if(META.hero.lyg)")
g("drawDebris();drawDust();grhLubang()","drawDebris();drawCinc();drawDust();grhLubang()")
g("function render(){if(!loaded)return;","function render(){const n=state==='play'&&!FIN?ljNaik():0;if(!n)return render0();const y=P.y;P.y=y+n;try{render0()}finally{P.y=y}}\nfunction render0(){if(!loaded)return;")
g("function drawDust(){for(const d of dust){","function drawDust(){for(const d of dust){if(d.p){const w=d.r*3.6;ctx.globalAlpha=Math.min(1,d.life/d.max*1.5)*.92;ctx.drawImage(awan(),snap(d.x-camX-w/2),snap(d.y-w*.6),w,w*.67);continue}")
g("window.__g={KB,","window.__g={LJ,KB,")
# kepulan tengah saat mendarat: warna debu biasa, bukan warna elemen (permintaan pengguna)
g("function ljDarat(){","""// salinan kepulan mendarat dengan tiga warna debu yang sama dengan awan samping
function debuFx(){if(META.fx_debu)return;const F=RC0.puff||META.fx.puff,c=document.createElement('canvas');let X=0,H=0;const P2=F.map(f=>{const q=[X,0,f[2],f[3],f[4],f[5]];X+=f[2]+2;H=Math.max(H,f[3]);return q});c.width=X;c.height=H;const g=c.getContext('2d');F.forEach((f,i)=>g.drawImage(IM[f[6]||'fx'],f[0],f[1],f[2],f[3],P2[i][0],0,f[2],f[3]));
  const D=g.getImageData(0,0,X,H),d=D.data,W=[[168,150,124],[214,200,174],[246,238,220]];for(let i=0;i<d.length;i+=4){if(!d[i+3])continue;const v=(d[i]*.3+d[i+1]*.59+d[i+2]*.11)/255,a=d[i+3]*Math.min(1,v*2.2),u=W[v>.72?2:v>.45?1:0];d[i]=u[0];d[i+1]=u[1];d[i+2]=u[2];d[i+3]=a*.95}g.putImageData(D,0,0);IM.fx_debu=c;META.fx_debu={puff:P2}}
function ljDarat(){""")
g("P.t=0;ljDarat()}fx('puff',P.x,GY+1,P.face,3);","P.t=0;ljDarat()}if(LJ.on){debuFx();fx('puff',P.x,GY+1,P.face,3,{at:'fx_debu'})}else fx('puff',P.x,GY+1,P.face,3);")
g("if(f.at==='fx_s'||f.at==='fx_k'","if(f.at==='fx_debu'||f.at==='fx_s'||f.at==='fx_k'")
open(p,'w',encoding='utf8').write(s)
