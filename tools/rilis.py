# Jalankan sebelum push: python3 tools/rilis.py [--naik]
#  - daftar aset di sw.js disamakan dengan file a/ yang dipakai index.html
#  - --naik: nomor versi (CACHE 'ew-vNN' & label 'versi NN') dinaikkan 1
#  - file a/ yang tidak dipakai lagi dihapus
import re,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
h=open('index.html').read();w=open('sw.js').read()
used=sorted(set(re.findall(r'a/(?:img|snd)/[A-Za-z0-9_]+-[0-9a-f]{8}\.(?:webp|png|mp3)',h)))
for p in used: assert os.path.exists(p),'file hilang: '+p
for d in ('a/img','a/snd'):
  for f in os.listdir(d):
    if d+'/'+f not in used: os.remove(d+'/'+f);print('hapus',d+'/'+f)
w=re.sub(r'/\*ASET\*/.*?/\*/ASET\*/','/*ASET*/'+repr(used).replace("'",'"')+'/*/ASET*/',w,flags=re.S)
v=int(re.search(r"ew-v(\d+)",w).group(1))
if '--naik' in sys.argv:
  assert f"'versi {v}'" in h
  w=w.replace(f'ew-v{v}',f'ew-v{v+1}');h=h.replace(f"'versi {v}'",f"'versi {v+1}'");v+=1
  open('index.html','w').write(h)
open('sw.js','w').write(w)
print('versi',v,'| aset',len(used),'| index.html',os.path.getsize('index.html')//1024,'KB')
