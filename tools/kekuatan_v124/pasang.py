# v124: lari Anjing Undead, logo & bintang kekuatan, tombol baru (tanpa tombol bawah). pasang.py <folder game>. JANGAN diulang di atas hasilnya.
import sys,json,re,hashlib,subprocess
G=sys.argv[1].rstrip('/')+'/';s=open(G+'index.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
def aset(f,nama):
    b=open(f,'rb').read();p=f"a/img/{nama}-{hashlib.sha256(b).hexdigest()[:8]}.webp";open(G+p,'wb').write(b);return p
m=re.search(r'"dog":"a/img/dog-[0-9a-f]+\.webp"',s);r(m[0],'"dog":"%s"'%aset('dog.webp','dog'))
lama=json.load(open('/home/claude/m8/m_dog.json'))['meta'];r('"dog":'+json.dumps(lama,separators=(',',':')),'"dog":'+json.dumps(json.load(open('dog.json')),separators=(',',':')))
m=re.search(r'("?dog"?:\{"?a"?:)([\d.]+)',s);r(m[0],m[1]+'0.22')
# tapak: kaki belakang mendarat di gambar 2, kaki depan di gambar 8, dengan debu kecil
r("const k=f=>Math.floor((f%12)/6);","const k=f=>Math.floor(((f+(D?10:0))%12)/6);if(D&&!e.dm&&k(a)!==k(e.lf))dustAt(e.x+e.face*(k(e.lf)?-26:34),2,-e.face,.8);")
# logo & bintang
r("function kIkon(k,x,y,r,c){","""const KLG=new Image(),KBT=new Image();KLG.src='%s';KBT.src='%s';   // v124: logo kekuatan (5x2 @192, urutan KP) & bintang [menyala, kosong] @128
function kLogo(k,x,y,d){const i=KP.findIndex(q=>q[0]===k);if(i<0||!KLG.naturalWidth)return false;ctx.save();ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';ctx.drawImage(KLG,i%%5*192,(i/5|0)*192,192,192,x-d/2,y-d/2,d,d);ctx.restore();return true}
function kBintang(x,y,d,on){if(!KBT.naturalWidth){ctx.fillStyle=on?'#ffd040':'#33344c';ctx.beginPath();ctx.arc(x,y,d*.32,0,7);ctx.fill();return}ctx.save();ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='high';ctx.drawImage(KBT,on?0:128,0,128,128,x-d/2,y-d/2,d,d);ctx.restore()}
function kIkon(k,x,y,r,c){"""%(aset('kekuatan.webp','kekuatan'),aset('bintang.webp','bintang')))
r("kIkon(q[0],x+w/2,y+60,25,'#ffffff');kIkon(q[0],x+w/2,y+60,23,c);","if(!kLogo(q[0],x+w/2,y+57,92)){kIkon(q[0],x+w/2,y+60,25,'#ffffff');kIkon(q[0],x+w/2,y+60,23,c)}")
r("for(let j=0;j<3;j++){ctx.fillStyle=j<pk(q[0])+(on?1:0)?c:'#33344c';ctx.beginPath();ctx.arc(x+w/2+(j-1)*16,y+190,4.5,0,7);ctx.fill()}","for(let j=0;j<3;j++){const n=pk(q[0]),baru=on&&j===n;kBintang(x+w/2+(j-1)*24,y+188,baru?22+2.5*Math.sin(k.t*.14):20,j<n||baru)}")
r("const x=20+i*25;ctx.fillStyle='rgba(8,8,20,.7)';ctx.beginPath();ctx.arc(x,y,11,0,7);ctx.fill();ctx.strokeStyle=k[4];ctx.lineWidth=1.2;ctx.stroke();kIkon(k[0],x,y,6.5,k[4]);for(let j=0;j<pk(k[0]);j++){ctx.fillStyle='#fff';ctx.fillRect(x-5+j*4,y+13,3,2)}",
"const x=23+i*31;if(!kLogo(k[0],x,y+2,28)){ctx.fillStyle='rgba(8,8,20,.7)';ctx.beginPath();ctx.arc(x,y,11,0,7);ctx.fill();ctx.strokeStyle=k[4];ctx.lineWidth=1.2;ctx.stroke();kIkon(k[0],x,y,6.5,k[4])}const n=pk(k[0]);for(let j=0;j<n;j++)kBintang(x+(j-(n-1)/2)*9,y+20,10.5,1)")
# tombol
for k in('left','right','atk','jump','dash','sp'):
    s,n=re.subn(r'(\[data-k=%s\]\{background-image:url\()data:[^)]+'%k,lambda m:m[1]+aset(f'tmb_{k}.webp','tmb_'+k),s);assert n==1
s,n=re.subn(r'#pad \.k\[data-k=down\]\{background-image:url\([^)]+\)\}','',s);assert n==1
r('    <div class="k sm" data-k="down" style="grid-area:d">▼</div>\n','')
r('grid-template-areas:"l . r" ". d ."','grid-template-areas:"l . r"')
r("▼+⚔ di udara = hantaman","serang 3x di udara = hantaman",2)
r('#pad .k.on{filter:brightness(1.6);background-color:transparent}','#pad .k{opacity:.8}#pad .k.on{opacity:1;filter:brightness(1.35);background-color:transparent}')
open(G+'index.html','w').write(s)
for x in re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S):open('/tmp/s.js','w').write(x);print(subprocess.run(['node','--check','/tmp/s.js'],capture_output=True,text=True).stderr[-300:])
print(len(s)//1024,'KB')
