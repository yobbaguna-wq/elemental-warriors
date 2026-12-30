src=open('/tmp/w/bos.py').read();exec(src[:src.index("f={}")]);s=open('/tmp/w/index_v117d.html').read()
a=np.array(Image.open(glob.glob(R+'a/img/vk_naga3-*')[0]).convert('RGBA')).astype(np.float32);mx=a[...,:3].max(2)/255;mn=a[...,:3].min(2)/255
C=np.array([[8,4,16],[58,20,120],[126,66,226],[196,158,255],[250,244,255]],np.float32);v=np.clip(mx*.62+mn*.42,0,1);P_=[0,.3,.58,.8,1]
im=Image.fromarray(np.dstack([np.interp(v,P_,C[:,i]) for i in range(3)]+[a[...,3]]).clip(0,255).astype(np.uint8));im.save('/tmp/w/rjl.png')
for o in glob.glob(R+'a/img/vk_rjl-*'):os.remove(o)
f=simpan(im,'vk_rjl',quality=88,alpha_quality=95,method=6)
g('const VKF={','const VKF={"rjl":"'+f+'",');g("const p=[...VKH[heroI],'parry','dash','aura'];","const p=[...VKH[heroI],'parry','dash','aura'];if(mode==='adv'&&chap===BABN)p.push('rjl');")
g("pfx('hole',q.x,(GRT.ledak-GRT.buka)/60,{});const o=booms[booms.length-1];if(o){o.g=1;o.s=1.55}","")
g("pfx('sigil',b.x+b.face*78,2.2,{})","pfx('sigil',b.x+b.face*78,.62,{})");g("if(t===GRT.buka){","if(t===GRT.buka){booms=[];")
g("  if(t===GRT.ledak-44)pfx('dark',q.x,1.5);\n","")
g("hancur(q.x,1.3,'#9d5cec');flash=9;","vkB('rjl',q.x,GRT.y,560,1,{v:2.1,i0:0});q.led=t;hancur(q.x,1.3,'#9d5cec');flash=9;")
g("const GRT={","const GRT={y:GY-96,")
g("// gelap + arwah terseret ke lubang","""// satu lubang hitam: membuka, berputar, bergetar, menyusut ke titik, lalu cincin ledakan di titik yang sama
function grhLubang(){const q=GRH;if(!q||q.t<GRT.buka)return;const t=q.t,X=q.x-camX,Y=GRT.y;ctx.save();ctx.translate(X,Y);
  if(t<GRT.ledak){const a=Math.min(1,(t-GRT.buka)/30),b=GRT.ledak-t;let k=1-Math.pow(1-a,3);if(b<54)k*=b>16?1+.22*(54-b)/38+Math.sin(t*1.7)*.025:Math.max(.06,1.22*b/16);
    ctx.scale(k,k);ctx.globalCompositeOperation='lighter';glow(0,0,165,'#6a2cd8',.75);ctx.globalCompositeOperation='source-over';ctx.rotate(-.16);
    const cak=(dep)=>{ctx.save();ctx.beginPath();ctx.rect(-170,dep?2:-80,340,82);ctx.clip();ctx.scale(1,.33);if(!dep){const G=ctx.createRadialGradient(0,0,34,0,0,132);G.addColorStop(0,'rgba(20,6,44,.95)');G.addColorStop(.7,'rgba(30,8,70,.75)');G.addColorStop(1,'rgba(30,8,70,0)');ctx.fillStyle=G;ctx.beginPath();ctx.arc(0,0,132,0,7);ctx.fill()}
      ctx.globalCompositeOperation='lighter';ctx.lineCap='round';for(let i=0;i<66;i++){const u=hs(i*2.3+1),r=44+u*80,sp=.034+.075*(1-u),A=hs(i*5.1)*6.283+t*sp,L=.45+hs(i*3.3)*.95;ctx.globalAlpha=(.45+.55*hs(i*7.7))*(1-u*.45);ctx.strokeStyle=u<.2?'#fff2ff':u<.45?'#d3a8ff':u<.75?'#9450f0':'#5a24c0';ctx.lineWidth=u<.3?3.2:4.6;ctx.beginPath();ctx.arc(0,0,r,A,A+L);ctx.stroke()}ctx.restore()};
    cak(0);ctx.globalCompositeOperation='lighter';for(const[r,w,c,al]of[[42,9,'#7a34e0',.5],[38,4.5,'#c99bff',.85],[35.5,2,'#ffffff',1]]){ctx.globalAlpha=al;ctx.strokeStyle=c;ctx.lineWidth=w;ctx.beginPath();ctx.arc(0,0,r,0,7);ctx.stroke()}
    ctx.globalCompositeOperation='source-over';ctx.globalAlpha=1;ctx.fillStyle='#030108';ctx.beginPath();ctx.arc(0,0,35,0,7);ctx.fill();cak(1)}
  else{const u=(t-GRT.ledak)/(GRT.habis-GRT.ledak),e=1-Math.pow(1-u,3);ctx.globalCompositeOperation='lighter';for(const[r,w,c]of[[230,16,'#9d5cec'],[170,8,'#ffffff'],[290,6,'#6f2cc0']]){ctx.globalAlpha=(1-u)*.85;ctx.strokeStyle=c;ctx.lineWidth=w*(1-u)+.5;ctx.beginPath();ctx.ellipse(0,0,r*e,r*e*.62,0,0,7);ctx.stroke()}}
  ctx.restore()}
// gelap + arwah terseret ke lubang""")
g("drawDust();drawBoom();","drawDust();grhLubang();drawBoom();")
g("camX+=clamp(P.x-(P.ox===undefined?P.x:P.ox),-6,6);P.ox=P.x;{const d=(FK?","if(!GRH)camX+=clamp(P.x-(P.ox===undefined?P.x:P.ox),-6,6);P.ox=P.x;{const d=(GRH?clamp(P.x*.4+GRH.x*.6,P.x-VW*.36,P.x+VW*.36)-VW/2:FK?")
open(p,'w').write(s)
