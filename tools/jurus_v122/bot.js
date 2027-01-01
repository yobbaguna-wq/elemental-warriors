// ===== hanya untuk pengukuran =====
window.__uji={
 tick(){ // salinan isi loop() tanpa gambar
  if(state==='story'){ST=ST&&ST.vid?(stEnd(),ST):ST;if(state==='story')stNext();return}
  if(state!=='play')return;
  if(FIN)finTick();else if(KK)kkTick();else if(MT){mtTick();for(const q in Q)Q[q]=false}else if(chg){chgTick();for(const q in Q)Q[q]=false}else if(hitstop>0)hitstop--;else if(slowT>0&&(slowT--,(++slowC)%slowN)){}else{update();for(const q in Q)Q[q]=false}},
 seed(s){window.__s=(s*7919+17)%2147483647||1},
 mulai(h,c,md){selI=h;setHero(h);modeI=md==='surv'?1:0;mode=md;chapPick=c;PROG.pro=1;PROG.c=c||1;DT=FIN=MT=null;KK=null;state='play';startGame(1);state='play';ST=null;J2=null;j2Cd=0},
 bot(B){ // B: {j2:0 tidak pakai,1 hanya kerumunan/terdesak,2 selalu begitu cukup}
  const M=enemies.filter(e=>e.st!=='death'&&!e.skr&&!e.hide),h=heroI,rg=[104,80,84,260,84,76][h];for(const k in K)if(k!=='atk'||!(B.hd>0))K[k]=false;
  if(B.hd>0){B.hd--;K.atk=true;if(J2&&(J2.k===1||J2.k===4))B.hd=Math.max(B.hd,2);return}
  if(J2){K.atk=J2.k===1||J2.k===4;return}
  if(!M.length){if(heals.length){const x=heals[0].x;K[x>P.x?'right':'left']=Math.abs(x-P.x)>8}return}
  const near=r=>M.filter(e=>Math.abs(e.x-P.x)<r);let T=M.sort((a,b)=>Math.abs(a.x-P.x)-Math.abs(b.x-P.x))[0];const dx=T.x-P.x,ad=Math.abs(dx),f=Math.sign(dx)||1;
  // bahaya: dinilai sekali per serangan, 50% ditanggapi
  let bah=0;for(const e of M)if(e.st==='atk'){if(e.t<=1&&e.bi!==time){e.bi=time;e.bd=R()<.5}if(e.bd&&serSisa(e)<=5&&serSisa(e)>=-1&&Math.abs(P.x-e.x)<serJauh(e)+10)bah=e}
  const mk=marks.find(m=>m.t<16&&Math.abs(m.x-P.x)<(m.w||30)+12),gl=GLB.find(g=>!g.wait&&Math.abs(g.x-P.x)<52&&(P.x-g.x)*g.vx>0);
  if(gl&&P.ground&&P.st!=='sp'){setKey('jump',true);return}
  if((bah||mk)&&P.dashCd<=0&&P.st!=='dash'){const s=bah?(R()<.5?f:-f):(mk.x>P.x?-1:1);K[s>0?'right':'left']=true;Q.dash=true;return}
  const n2=near(190).length,bos=M.find(IB);
  if(P.en>=100&&(n2>=2||bos&&Math.abs(bos.x-P.x)<230||n2&&P.hp<P.mx*.5)&&P.ground){if(dx*P.face<0){K[f>0?'right':'left']=true;return}Q.sp=true;return}
  if(B.j2&&j2Bisa()&&P.ground){const dpn=r=>near(r).filter(e=>(e.x-P.x)*P.face>-10).length,ok=h===0?(near(115).length>=2||B.j2===2&&(near(90).length>=2||bos&&Math.abs(bos.x-P.x)<80)):h===4?(dpn(170)>=3||B.j2===2&&(dpn(150)>=2||bos&&Math.abs(bos.x-P.x)<130)):h===5?(dpn(250)>=3||B.j2===2&&(dpn(250)>=2||bos&&Math.abs(bos.x-P.x)<220)):h===3?(near(260).filter(e=>(e.x-P.x)*P.face>0).length>=3||B.j2===2&&(near(260).length>=2||bos&&Math.abs(bos.x-P.x)<260)):h===2?(n2>=3||(B.j2===2&&(n2>=2||bos&&Math.abs(bos.x-P.x)<170))):(near(150).length>=3||near(130).some(e=>e.st==='atk')&&(near(150).length>=2||B.j2===2)||B.j2===2&&bos&&Math.abs(bos.x-P.x)<130&&bos.st==='atk');if(ok){B.hd=J2D.tahan+4;B.pk=(B.pk||0)+1;K.atk=true;return}}
  if(h===3&&ad<95&&P.ground&&P.dashCd<=0&&R()<.06){K[f>0?'left':'right']=true;Q.dash=true;return}
  if(ad>rg+(T.w||0)*.25){K[f>0?'right':'left']=true;return}
  if(P.face!==f&&P.st!=='atk'){K[f>0?'right':'left']=true;return}
  if(time%5===0)Q.atk=true},
 // satu bos di bab c; hasil [menang,detik,sisa darah]
 bos(h,c,s,j2){this.seed(s);this.mulai(h,c,'adv');const B={j2};let n=0;MS={k:0,t:0,ok:96,x0:P.x};bossLv=c-1;P.en=50;enemies=[];boss=null;spawnBoss();while(DT&&n++<2000)this.tick();let t=0;
  while(t<60*200){if(state==='story'){this.tick();n++;if(n>9000)break;continue}if(P.hp<=0||state==='over')return[0,t/60,0,B.pk||0];if(FIN||SKR||RJ||!boss||boss.hp<=0)return[1,t/60,P.hp/P.mx,B.pk||0];if(!chg&&!MT&&!FIN)this.bot(B);this.tick();t++}return[0,t/60,0,B.pk||0]},
 // bertahan sampai kalah atau gelombang 15; hasil [gelombang, musuh kalah, detik]
 surv(h,s,j2){this.seed(s);this.mulai(h,0,'surv');const B={j2};let t=0,g=0;while(t<60*1500){g++;if(g>200000)break;if(KK){if(KK.t>15&&KK.p<0)kkPilih(Math.min(1,KK.A.length-1));this.tick();continue}if(state==='story'){this.tick();continue}if(P.hp<=0||state==='over'||wv>25)break;if(DT){this.tick();continue}if(!chg&&!MT&&!FIN)this.bot(B);this.tick();t++}return[wv,kills,t/60,B.pk||0]},
 // kerumunan terus-menerus 90 detik, darah selalu dipulihkan; hasil [musuh kalah, luka dalam kali darah penuh, pemakaian]
 ramai(h,s,j2){this.seed(s);this.mulai(h,7,'adv');const B={j2};MS={k:0,t:0,ok:0,sl:0,x0:P.x};enemies=[];boss=null;P.en=50;let t=0,g=0,luka=0,mati=0,sb=new Set();spawnT=9999;const real=90*60;let sp=0;
  while(t<real&&g++<60000){if(state==='story'){this.tick();continue}MS={k:0,t:0,ok:1,x0:P.x};spawnT=9999;orb=null;orbT=9999;heals=[];if(P.hp<P.mx){luka+=(P.mx-P.hp)/P.mx;P.hp=P.mx}
   const al=enemies.filter(e=>e.st!=='death');for(const e of enemies)if(e.st==='death'&&!sb.has(e)){sb.add(e);mati++}if(!chg&&!MT&&--sp<=0&&al.length<7){sp=34;const e=spawn(pickE(4));if(R()<.3){e.elite=true;e.hp=e.max=Math.round(e.hp*1.5)}}
   if(!chg&&!MT)this.bot(B);const sh0=P.hp;this.tick();if(P.hp<=0)P.hp=1;if(state==='over')break;t++}return[mati,luka,B.pk||0]},
 // sasaran diam: cara='biasa'|'jurus'|'j2'; n musuh; hasil [damage, tick]
 lab(h,n,cara,s){this.seed(s);this.mulai(h,2,'adv');MS={k:0,t:0,ok:1,x0:P.x};enemies=[];P.x=0;camX=-275;const L=n===1?[90]:[70,120,170,-80,-140],E=L.map(x=>{const e=spawn(n===1?'pjapi':'skel');e.x=x;e.hp=e.max=1e7;e.cd=1e9;e.fs=3;e.home=x;e.skr=0;return e});boss=null;let t=0,mulai=0;P.en=cara==='biasa'?0:100;
  const jaga=()=>{MS.ok=1;spawnT=999;nextBoss=1e9;P.hp=P.mx;orb=null;orbT=9999;enemies=E;for(const e of E){e.cd=1e9;if(e.st==='atk'){e.st='walk'}e.x+=(e.home-e.x)*.2}};
  for(let i=0;i<20;i++){jaga();this.tick()}
  if(cara==='biasa'){while(t<1200){jaga();P.en=0;this.bot({j2:0});this.tick();t++}}
  else if(cara==='jurus'){Q.sp=true;while(t<600){jaga();P.face=P.st==='sp'?P.face:1;this.tick();Q.sp=false;t++;if(t>20&&!chg&&!MT&&P.st!=='sp'&&!ults.length){mulai++;if(mulai>20)break}}}
  else{j2Mulai();J2.oto=1;while(t<400){jaga();this.tick();t++;if(J2)mulai=t;else if(t>mulai+20)break}t=mulai}
  return[E.reduce((a,e)=>a+1e7-e.hp,0),t]}};
