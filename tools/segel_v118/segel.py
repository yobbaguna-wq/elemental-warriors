# Lembar 7 segel (6 elemen + Segel Langit), putih di alfa, 4x2 @512 -> /tmp/ew/segel.png. Geometri tengah dari "CELESTIAL JUDGMENT — Dotmoss" (Seal*.png), ditebalkan;
# cincin rune Barat diganti gelombang meander, awan ruyi, dan lambang elemen.
import cairosvg,io,numpy as np,cv2,math,sys
from PIL import Image
D=sys.argv[1];S=1024;C=S/2
def svg(b):return np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-512 -512 1024 1024" width="{S}" height="{S}"><g fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round">{b}</g></svg>'.encode()))))[...,3].astype(np.float32)/255
P=lambda a,r:f'{math.cos(a)*r:.1f},{math.sin(a)*r:.1f}'
c=lambda r,w,x=0,y=0,f='none':f'<circle cx="{x}" cy="{y}" r="{r}" stroke-width="{w}" fill="{f}"/>'
def meander(r0,r1,n,w):       # pita meander (hui wen) melingkar
  s='';h=r1-r0
  for i in range(n):
    a=i/n*2*math.pi;d=2*math.pi/n;K=[(0,0),(0,1),(.8,1),(.8,.28),(.32,.28),(.32,.66),(.56,.66)]
    s+=f'<polyline points="{" ".join(P(a+u*d,r0+v*h) for u,v in K)}" stroke-width="{w}"/>'
    s+=f'<path d="M{P(a,r0)} A{r0} {r0} 0 0 1 {P(a+d,r0)}" stroke-width="{w}"/>'
  return s
def awan(r,n,z,w,o=0):        # awan ruyi: dua gulungan + ekor
  s=''
  for i in range(n):
    a=(i+o)/n*360;s+=f'<g transform="rotate({a}) translate({r},0) rotate(90) scale({z})"><path d="M-30,6 C-34,-10 -14,-16 -10,-3 C-8,6 -20,8 -20,0 M-10,-3 C-6,-24 8,-24 11,-3 C14,-15 33,-10 30,6 C27,13 17,8 20,1 M-30,6 C-18,16 18,16 30,6" stroke-width="{w/z}"/></g>'
  return s
L=['M0,-46 C14,-14 39,0 28,25 C14,52 -14,52 -28,25 C-37,5 -16,0 -14,-16 C-2,-18 0,-30 0,-46Z M0,34 C10,22 8,14 1,4 C-1,16 -12,18 0,34Z',
 'M0,-46 C12,-16 33,2 28,20 C23,46 -23,46 -28,20 C-33,2 -12,-16 0,-46Z M-14,16 C-12,30 0,32 6,30',
 'M-44,32 L-12,-35 L6,-2 L18,-19 L44,32Z M-24,32 L-10,4 L2,32',
 'M-34,40 C-34,-18 -2,-34 38,-42 C36,16 8,24 -16,24 M-34,40 L22,-26',
 'M-37,37 C-46,-32 6,-38 37,-37 C38,28 -8,38 -37,37 M-37,37 L20,-22 M-8,8 L-10,-14 M4,-4 L26,-2',
 'M12,-46 L-28,7 L-3,7 L-14,46 L28,-11 L3,-11Z']
lam=lambda i,x,y,z,w:f'<g transform="translate({x:.1f},{y:.1f}) scale({z})"><path d="{L[i]}" stroke-width="{w/z}" fill="#fff" fill-opacity=".28"/></g>'
def inti(i,rin,rout,skala,tebal):    # ambil geometri tengah dari segel asli
  a=np.array(Image.open(f'{D}/Seal{i}.png').convert('L')).astype(np.float32)/255;n=a.shape[0];R=n/2*rout
  M=np.float32([[skala*C/R*1,0,C-n/2*skala*C/R],[0,skala*C/R,C-n/2*skala*C/R]]);b=cv2.warpAffine(a,M,(S,S),flags=cv2.INTER_AREA if skala*C/R<1 else cv2.INTER_CUBIC)
  b=cv2.dilate(b,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(tebal,tebal)));y,x=np.mgrid[0:S,0:S];r=np.hypot(x-C,y-C)/C;b*=np.clip((skala-r)*90,0,1)*np.clip((r-rin)*90,0,1);return np.clip(b*1.25,0,1)
O=np.zeros((1024,2048),np.float32);N=[12,10,8,6,9,14]
for i in range(6):
  n=N[i];b=c(500,9)+c(484,3)+meander(424,470,[36,32,24,28,30,40][i],5)+c(410,6)+c(300,6)+c(290,2.5)+awan(355,n if n<11 else n//2+2,1.18,5.2)+c(118,6)+c(106,2.5)+lam(i,0,0,1.55,7)
  m=np.maximum(svg(b),inti([0,1,2,3,4,5][i],.25,.52,.565,3)*.9);O[i//4*512:i//4*512+512,i%4*512:i%4*512+512]=cv2.resize(m,(512,512),interpolation=cv2.INTER_AREA)
# Segel Langit: enam lambang terhubung, ruang ketujuh di tengah kosong (sesuai cerita)
b=c(502,11)+c(484,3)+meander(420,470,42,5.5)+c(404,7)+awan(362,12,.95,5,.5)+c(322,4)
for i in range(6):
  a=-math.pi/2+i*math.pi/3;x,y=math.cos(a)*230,math.sin(a)*230;b+=c(72,7,x,y)+c(62,2.5,x,y)+lam(i,x,y,.88,6)
  for k in(1,2):
    q=a+k*math.pi/3;d=math.hypot(math.cos(q)*230-x,math.sin(q)*230-y);ux,uy=(math.cos(q)*230-x)/d,(math.sin(q)*230-y)/d;b+=f'<line x1="{x+ux*74}" y1="{y+uy*74}" x2="{x+ux*(d-74)}" y2="{y+uy*(d-74)}" stroke-width="{6 if k==1 else 3}"/>' if k==1 else ''
b+=c(118,8)+c(104,3)+awan(142,6,.55,4,.5)
O[512:1024,1024:1536]=cv2.resize(svg(b),(512,512),interpolation=cv2.INTER_AREA)
A=(np.clip(O,0,1)*255).astype(np.uint8);im=Image.fromarray(np.dstack([np.full_like(A,255)]*3+[A]));im.save('/tmp/ew/segel.png')
T=Image.new('RGBA',im.size,(16,10,34,255));T.alpha_composite(im);T.convert('RGB').resize((1600,800)).save('/tmp/o/segel.png')
