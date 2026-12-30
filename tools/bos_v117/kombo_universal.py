# TIDAK DIPAKAI: versi kombo 'Enam Elemen' yang sama untuk semua pendekar. Pengguna memilih versi per pendekar; disimpan sebagai cadangan (ditulis untuk ditempel pada index.html v116).
# v117: penghitung kombo "Enam Elemen", sama untuk semua pendekar (menggantikan tulisan #combo). Jalankan SETELAH topeng.py. Hanya gambar & bunyi; aturan kombo, damage, dan skor tetap.
import sys;p=sys.argv[1]+'/index.html';s=open(p).read()
def g(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
g("combo++;comboT=150;","combo++;comboT=150;kbKena(e,o.dmg);",2)
g("P.ground=false;combo=0;comboT=0;shake(5,12)","P.ground=false;kbHabis(1);combo=0;comboT=0;shake(5,12)")
g("if(comboT>0){comboT--;if(comboT===0)combo=0}","kbTick();if(comboT>0){comboT--;if(comboT===0){kbHabis(0);combo=0}}")
g("if(combo>=2&&!DT&&!FIN&&!MT){c.innerHTML=","if(0){c.innerHTML=")
g("if(state==='play'){drawPK();","if(state==='play'){drawPK();drawKB();")
g("function hsCek(){",r"""/* ---------- v117: penghitung kombo "Enam Elemen" (satu tampilan untuk semua pendekar, permintaan pengguna) ----------
   Tiap pukulan melepas serpihan roh musuh ke lingkaran kuas (enso) di kanan atas. Tiap naik tingkat, satu lagi dari enam mustika elemen menyala
   (api, air, tanah, udara, kayu, petir) dan warnanya memanas: putih -> emas -> jingga -> merah -> emas putih. Lingkaran kuas menyusut = sisa waktu kombo.
   Kombo selesai = cap merah berisi jumlah & total damage; terputus karena terkena pukulan = angkanya terbelah jatuh. */
const KBL=[2,5,10,20,35,50],KBN=['KOMBO','BAGUS','HEBAT','DAHSYAT','MENGAMUK','ENAM BERSATU'],KBF=[['#5a5040','#b8ae98','#f3ecdc','#fffaf0'],['#4a3206','#c88a1a','#ffd45a','#fff6d0'],['#5a2a04','#e07a12','#ffae32','#fff0b8'],['#6a1604','#e8480e','#ff8424','#ffe79a'],['#5a0408','#d81a1a','#ff5a3a','#ffd08a'],['#7a3a04','#ffa81a','#ffdf70','#ffffff']],KB={n:0,lv:0,t:99,lt:99,tot:0,sd:1,ink:[],roh:[],ak:null,rek:0};
try{KB.rek=+localStorage.getItem('ew_kombo')||0}catch(e){}
const kbX=()=>VW-88,KBY=108;
function kbKena(e,d){if(combo<2||KB.ak&&combo<=2)KB.ak=null;if(combo<=1){KB.tot=0;KB.lv=0}KB.n=combo;KB.tot+=d||0;KB.t=0;KB.sd=-KB.sd;let l=0;while(l<5&&combo>=KBL[l+1])l++;
  if(l>KB.lv){KB.lt=0;tone(300+l*90,600+l*160,.16,.05,'triangle');if(l===5){sfx('special');shake(4,16)}}KB.lv=l;
  const x=clamp(e.x-camX,20,VW-20),y=e.y-e.h*.6;for(let i=0;i<(l>2?3:2);i++)if(KB.roh.length<26)KB.roh.push({x:x+(R()-.5)*30,y:y+(R()-.5)*40,t:-i*3,n:20+R()*9,b:(R()-.5)*150});
  if(combo>1)for(let i=0;i<5+l*2;i++){const a=R()*6.283,v=1+R()*2.6+l*.25;KB.ink.push({x:Math.cos(a)*14,y:16+Math.sin(a)*9,vx:Math.cos(a)*v,vy:Math.sin(a)*v-1,r:1+R()*2.3,t:0,n:16+R()*14,c:R()<.45})}if(KB.ink.length>90)KB.ink.splice(0,KB.ink.length-90)}
function kbHabis(putus){if(combo>=5){const r=combo>KB.rek;if(r){KB.rek=combo;try{localStorage.setItem('ew_kombo',combo)}catch(e){}}KB.ak={n:combo,tot:KB.tot,lv:KB.lv,t:0,putus,r:r&&combo>=10};if(!putus)later(7,()=>{tone(150,60,.12,.14,'square')})}KB.lv=0}
function kbTick(){KB.t++;KB.lt++;for(const q of KB.ink){q.t++;q.x+=q.vx;q.y+=q.vy;q.vy+=.16;q.vx*=.95}KB.ink=KB.ink.filter(q=>q.t<q.n);for(const q of KB.roh)q.t++;KB.roh=KB.roh.filter(q=>q.t<q.n);if(KB.ak&&++KB.ak.t>(KB.ak.putus?46:92))KB.ak=null}
// lambang kecil tiap elemen: 0 api, 1 air/es, 2 tanah, 3 udara (bulu), 4 kayu (daun), 5 petir
function kbLambang(h,z,c){ctx.fillStyle=c;ctx.beginPath();
  if(h===0){ctx.moveTo(0,-z);ctx.bezierCurveTo(z*.3,-z*.3,z*.85,0,z*.6,z*.55);ctx.quadraticCurveTo(0,z*1.15,-z*.6,z*.55);ctx.bezierCurveTo(-z*.8,.1*z,-z*.35,0,-z*.3,-z*.35);ctx.quadraticCurveTo(-.05*z,-z*.4,0,-z)}
  else if(h===1){ctx.moveTo(0,-z);ctx.bezierCurveTo(z*.25,-z*.35,z*.72,z*.05,z*.62,z*.42);ctx.bezierCurveTo(z*.5,z,-z*.5,z,-z*.62,z*.42);ctx.bezierCurveTo(-z*.72,z*.05,-z*.25,-z*.35,0,-z)}
  else if(h===2){ctx.moveTo(-z*.95,z*.7);ctx.lineTo(-z*.25,-z*.75);ctx.lineTo(z*.12,-z*.05);ctx.lineTo(z*.4,-z*.42);ctx.lineTo(z*.95,z*.7)}
  else if(h===3){ctx.moveTo(-z*.75,z*.85);ctx.quadraticCurveTo(-z*.75,-z*.4,z*.8,-z*.9);ctx.quadraticCurveTo(z*.75,z*.35,-z*.35,z*.5)}
  else if(h===4){ctx.moveTo(-z*.8,z*.8);ctx.quadraticCurveTo(-z,-z*.7,z*.8,-z*.8);ctx.quadraticCurveTo(z*.8,z*.8,-z*.8,z*.8)}
  else{ctx.moveTo(z*.25,-z);ctx.lineTo(-z*.6,z*.15);ctx.lineTo(-z*.05,z*.15);ctx.lineTo(-z*.3,z);ctx.lineTo(z*.6,-z*.25);ctx.lineTo(z*.05,-z*.25)}
  ctx.closePath();ctx.fill();if(h===4||h===3){ctx.strokeStyle='rgba(8,5,14,.75)';ctx.lineWidth=.8;ctx.beginPath();ctx.moveTo(-z*.7,z*.75);ctx.lineTo(z*.5,-z*.55);ctx.stroke()}}
// enam mustika di setengah atas lingkaran. Tingkat akhir: keenamnya berputar mengelilingi angka & sinarnya bertemu di tengah
function kbMustika(r,lv,pk_){const pu=lv>4,q=pu?KB.lt/26:1,lp=pu?Math.sin(clamp(q,0,1)*3.14)*26:0;
  for(let i=0;i<6;i++){const on=i<=lv,baru=i===lv&&KB.lt<18,a=pu?-2.75+i*1.047+Math.max(0,KB.lt)*.028:-2.86+i*.514,R_=r+1.5+lp,x=Math.cos(a)*R_,y=Math.sin(a)*R_,F=FPAL[i],z=on?(baru?1+1.3*Math.pow(1-KB.lt/18,2):1+.12*pk_):.72;
    if(pu){ctx.save();ctx.globalCompositeOperation='lighter';const s=ctx.createLinearGradient(x,y,0,0);s.addColorStop(0,F[2]);s.addColorStop(1,'transparent');ctx.strokeStyle=s;ctx.globalAlpha=.5+.25*Math.sin(time*.2+i);ctx.lineWidth=2.6;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(0,0);ctx.stroke();ctx.restore()}
    if(on)glow(x,y,(13+3*Math.sin(time*.13+i))*z,F[1],.8);
    ctx.save();ctx.translate(x,y);ctx.scale(z,z);ctx.beginPath();ctx.arc(0,0,7.4,0,7);ctx.fillStyle='#0a0612';ctx.fill();ctx.lineWidth=1.5;ctx.strokeStyle=on?F[2]:'rgba(190,180,200,.45)';ctx.stroke();kbLambang(i,4.3,on?(baru&&KB.lt<5?'#fff':F[2]):'rgba(190,180,200,.4)');if(on){ctx.fillStyle='rgba(255,255,255,.55)';ctx.beginPath();ctx.ellipse(-2.6,-4,2.2,1.1,-.6,0,7);ctx.fill()}ctx.restore()}}
// sinar kuas berputar di belakang angka, makin banyak & panas mengikuti tingkat; tingkat 4-5 ditambah lidah api
function kbPanas(r,lv,F,pk_){const n=5+lv*2;ctx.save();ctx.beginPath();ctx.arc(0,0,r-1,0,7);ctx.clip();ctx.rotate(time*.006*(1+lv*.4));for(let i=0;i<n;i++){const a=i/n*6.283,w=.09+.07*hs(i*3+lv);ctx.fillStyle=i%2?F[1]:F[0];ctx.globalAlpha=.5+.1*lv*.5+.3*pk_;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(Math.cos(a-w)*r,Math.sin(a-w)*r);ctx.lineTo(Math.cos(a+w)*r,Math.sin(a+w)*r);ctx.fill()}ctx.restore()}
function kbApi(r,lv,F){const n=lv>4?18:13;for(let i=0;i<n;i++){const s=hs(i*3.7),a=Math.PI*(1.02+.96*(i+.5)/n)+(s-.5)*.12,l=(9+s*12)*(1+.3*Math.sin(time*.3+i*2))*(lv>4?1.35:1),w=4+hs(i*1.9)*2.6,k=Math.sin(time*.22+i)*3;ctx.save();ctx.translate(Math.cos(a)*r,Math.sin(a)*r+2);for(const[m,c]of[[1.25,'rgba(8,3,10,.7)'],[1,F[1]],[.62,F[2]],[.3,F[3]]]){ctx.fillStyle=c;ctx.beginPath();ctx.moveTo(-w*m,3);ctx.quadraticCurveTo(-w*m*1.2,-l*m*.45,k*m,-l*m);ctx.quadraticCurveTo(w*m*1.2,-l*m*.45,w*m,3);ctx.fill()}ctx.restore()}}
// lingkaran kuas: u = bagian yang tersisa; tebal-tipis, ujung menipis, serat kuas kering
function kbEnso(r,u,c,tb){if(u<=.01)return;const a0=-2.05,A=6.05*u,n=Math.max(6,Math.ceil(46*u)),lb=q=>tb*(.42+.58*Math.pow(Math.sin(Math.min(1,q*u*1.02+.1)*2.9),.7)||.3)*Math.min(1,(1-q)*n/5+.12)*(.9+.2*hs(q*17|0)),jl=(k,o)=>{ctx.beginPath();for(let i=0;i<=n;i++){const q=i/n,a=a0+A*q,R_=r+o+lb(q)*k+Math.sin(q*u*5)*1.6;ctx.lineTo(Math.cos(a)*R_,Math.sin(a)*R_)}for(let i=n;i>=0;i--){const q=i/n,a=a0+A*q,R_=r+o-lb(q)*k+Math.sin(q*u*5)*1.6;ctx.lineTo(Math.cos(a)*R_,Math.sin(a)*R_)}ctx.closePath()};
  jl(1.45,0);ctx.fillStyle='rgba(6,3,12,.85)';ctx.fill();jl(1,0);ctx.fillStyle=c;ctx.fill();
  ctx.save();ctx.lineCap='butt';ctx.strokeStyle='rgba(6,3,12,.55)';ctx.lineWidth=.7;for(const[o,d]of[[-1.6,[19,9]],[.4,[31,14]],[2.1,[12,17]]]){ctx.setLineDash(d);ctx.beginPath();ctx.arc(0,0,r+o,a0+A*.35,a0+A*.97);ctx.stroke()}ctx.restore()}
function kbAngka(n,sz,F,lv,putih){const t=''+n;ctx.font=sz+'px Kuas,Cinzel,serif';ctx.textAlign='center';ctx.lineJoin='round';ctx.strokeStyle='#07030c';ctx.lineWidth=sz*.2;ctx.strokeText(t,0,0);if(lv>2){ctx.strokeStyle=F[0];ctx.lineWidth=sz*.09;ctx.strokeText(t,0,0)}
  if(putih)ctx.fillStyle='#fff';else{const q=ctx.createLinearGradient(0,-sz*.74,0,sz*.06);if(lv<1){q.addColorStop(0,'#fffaf0');q.addColorStop(1,'#cfc6b4')}else{q.addColorStop(0,'#fff');q.addColorStop(.42,F[3]);q.addColorStop(.62,F[2]);q.addColorStop(1,lv>1?F[1]:F[2])}ctx.fillStyle=q}ctx.fillText(t,0,0)}
function drawKB(){if(DT||FIN||MT||SKR||RJ||FK||KK){KB.roh.length=0;return}const F=KBF[KB.ak&&combo<2?KB.ak.lv:KB.lv],cx=kbX(),k=KB.ak;ctx.save();ctx.imageSmoothingEnabled=true;
  if(combo>=2){const lv=KB.lv,t=KB.t,pk_=t<14?Math.pow(1-t/14,2.2):0,nk=KB.lt<16?Math.pow(1-KB.lt/16,2):0,r=33+lv*3,u=clamp(comboT/150,0,1),gt=lv>3?(lv-3)*.7:0,c=F[2];
    ctx.translate(cx+(R()-.5)*(gt+pk_*3),KBY+(R()-.5)*(gt+pk_*3));
    // noda tinta gelap supaya terbaca di arena terang
    ctx.fillStyle='rgba(6,3,14,'+(.42+.09*Math.min(4,lv))+')';ctx.beginPath();for(let i=0;i<=26;i++){const a=i/26*6.283,q=r*(1.02+.1*Math.sin(i*2.4)+.06*Math.sin(i*5.1+time*.05));ctx.lineTo(Math.cos(a)*q,Math.sin(a)*q)}ctx.fill();
    if(lv>1){glow(0,0,r*1.5,F[1],.25+.1*lv+.3*pk_)}
    if(lv>3)kbApi(r,lv,F);if(lv>0)kbPanas(r,lv,F,pk_);
    if(lv===5&&KB.lt<30){const v=KB.lt/30;ctx.save();ctx.globalCompositeOperation='lighter';for(let i=0;i<6;i++){ctx.strokeStyle=FPAL[i][2];ctx.globalAlpha=(1-v)*.8;ctx.lineWidth=5*(1-v);ctx.beginPath();ctx.arc(0,0,r+(20+i*9)*lerpO(v),0,7);ctx.stroke()}ctx.restore()}
    kbEnso(r,u*(1-.0*pk_),u<.3&&(time>>2)&1?'#ff6a4a':c,(lv<2?3.4:2.5+lv*.12)+pk_*1.8);
    kbMustika(r,lv,pk_);
    if(nk>0){const v=KB.lt/16;ctx.strokeStyle=F[3];ctx.globalAlpha=1-v;ctx.lineWidth=7*(1-v);ctx.beginPath();ctx.arc(0,0,r+52*lerpO(v),0,7);ctx.stroke();ctx.globalAlpha=1}
    for(const q of KB.ink){const v=1-q.t/q.n;ctx.fillStyle=q.c?'#07030c':c;ctx.beginPath();ctx.ellipse(q.x,q.y,q.r*v*(1+Math.abs(q.vx)*.16),q.r*v,Math.atan2(q.vy,q.vx),0,7);ctx.fill()}
    // angka: membesar saat kena, miring bergantian kiri-kanan, putih sekejap
    ctx.save();ctx.translate(0,17+lv*.5);ctx.rotate(-.06+KB.sd*.17*pk_);const z=1+.62*pk_;ctx.scale(z,z*(1-.12*pk_));kbAngka(KB.n,37+lv*1.7,F,lv,t<3);ctx.restore();
    // nama tingkat ditebas masuk
    const v=clamp(KB.lt/8,0,1),nz=1+[.8,.8,.8,.7,.45,.2][lv]*Math.pow(1-v,2);ctx.save();ctx.translate(0,44+lv*3);ctx.rotate(-.05);ctx.scale(nz,nz);const sz=[13,17,19,20,21,20][lv];ctx.globalAlpha=.25+.75*v;
    ctx.font=sz+'px Kuas,Cinzel,serif';const w=ctx.measureText(KBN[lv]).width*.56+5;if(lv){ctx.fillStyle=lv>3?F[1]:F[0];ctx.beginPath();ctx.moveTo(-w,-sz*.28);ctx.quadraticCurveTo(0,-sz*.62,w+7,-sz*.44);ctx.lineTo(w,sz*.08);ctx.quadraticCurveTo(0,sz*.3,-w-7,sz*.12);ctx.closePath();ctx.fill()}kuas(KBN[lv],0,0,sz,lv?KB.lt<6?'#fff':F[3]:'#f3ecdc','center');ctx.restore()}
  else if(k){const t=k.t;ctx.translate(cx,KBY);
    if(k.putus){const v=t/46,q=37+k.lv*1.7;for(const s of[-1,1]){ctx.save();ctx.globalAlpha=clamp(1.5-v*1.6,0,1);ctx.translate(s*(3+t*.7),20+t*t*.045);ctx.rotate(s*t*.016);ctx.beginPath();if(s<0){ctx.moveTo(-90,-70);ctx.lineTo(9,-70);ctx.lineTo(-3,-28);ctx.lineTo(6,-16);ctx.lineTo(-8,40);ctx.lineTo(-90,40)}else{ctx.moveTo(90,-70);ctx.lineTo(9,-70);ctx.lineTo(-3,-28);ctx.lineTo(6,-16);ctx.lineTo(-8,40);ctx.lineTo(90,40)}ctx.clip();kbAngka(k.n,q,['#1a1a22','#4a4a56','#8a8a96','#d0d0d8'],2,t<3);ctx.restore()}ctx.globalAlpha=clamp(1.6-v*1.7,0,1);kuas('TERPUTUS',0,46,16,'#ff8a7a')}
    else{const a=clamp((92-t)/14,0,1),v=clamp((t-2)/6,0,1),z=v<1?2.3-1.3*v*v:1+.05*Math.max(0,1-(t-8)/8);ctx.globalAlpha=a*v;if(t<8){ctx.save();ctx.globalAlpha=1-t/8;kbEnso(33+k.lv*3,1,F[3],3);ctx.restore()}ctx.rotate(-.1);ctx.scale(z,z);
      // cap merah
      ctx.beginPath();const B=[[-45,-31],[-12,-33],[20,-31],[46,-32],[45,-6],[47,17],[44,31],[8,33],[-22,31],[-46,32],[-45,8],[-47,-12]];B.forEach((q,i)=>i?ctx.lineTo(q[0],q[1]):ctx.moveTo(q[0],q[1]));ctx.closePath();ctx.lineJoin='round';ctx.strokeStyle='rgba(20,2,2,.8)';ctx.lineWidth=4;ctx.stroke();ctx.fillStyle='#b3201a';ctx.fill();ctx.strokeStyle='#ffe6c4';ctx.lineWidth=1.3;ctx.strokeRect(-41,-27.5,82,55);
      ctx.fillStyle='#ffe6c4';ctx.textAlign='center';ctx.font='30px Kuas,Cinzel,serif';ctx.fillText(k.n+' HIT',0,2);ctx.font='bold 8px Cinzel,serif';ctx.fillText('TOTAL DAMAGE',0,11.5);ctx.font='bold 12px Cinzel,serif';ctx.fillText(Math.round(k.tot).toLocaleString('id-ID'),0,23);
      ctx.fillStyle='rgba(179,32,26,.9)';for(let i=0;i<16;i++)ctx.fillRect(-42+hs(i*3)*84,-29+hs(i*5+1)*58,1+hs(i)*2.4,1);   // bercak cap
      if(v>=1&&t<22){const q=(t-8)/14;ctx.globalAlpha=a*(1-q);ctx.strokeStyle='#ffe6c4';ctx.lineWidth=3*(1-q);ctx.strokeRect(-45-18*q,-31-14*q,90+36*q,62+28*q)}
      if(k.r&&t>16){ctx.globalAlpha=a*clamp((t-16)/6,0,1);ctx.rotate(.02);kuas('REKOR BARU',2,50,17,'#ffe08a')}}}
  ctx.restore();
  // serpihan roh terbang dari musuh ke lingkaran
  if(KB.roh.length){ctx.save();ctx.globalCompositeOperation='lighter';for(const q of KB.roh){if(q.t<0)continue;for(let i=0;i<4;i++){const v=clamp((q.t-i*1.1)/q.n,0,1),e=v*v,X=q.x+(cx-q.x)*e+q.b*Math.sin(v*3.14)*.5,Y=q.y+(KBY-6-q.y)*e-Math.abs(q.b)*.35*Math.sin(v*3.14);glow(X,Y,(6-i)*(1-.35*v),i?F[1]:F[3],.85-i*.18)}}ctx.restore()}}
function hsCek(){""")
g("window.__g={","window.__g={KB,hurtP,get combo(){return combo},set combo(v){combo=v},set comboT(v){comboT=v},")
open(p,'w').write(s)
