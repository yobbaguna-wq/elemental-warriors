# Pasang atlas baru dari /tmp/ew ke index.html (gambar & META)
# Pakai: python3 tools/pasang_atlas.py n
#   hero_X  <- /tmp/ew/hero_X.png/json (diganti penuh)
#   fx_X    <- frame lama fx_X + /tmp/ew/fxnew_X (kunci baru menimpa kunci lama)
import sys, json, re, os, hashlib, io
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
K = sys.argv[1]
h = open('index.html').read()

def obj_span(s, key):
    i = s.find(f'"{key}":{{'); assert i >= 0, key
    k = s.find('{', i + len(key) + 2); d = 0
    for q in range(k, len(s)):
        if s[q] == '{': d += 1
        elif s[q] == '}':
            d -= 1
            if d == 0: return k, q + 1
    raise Exception(key)

def simpan(img, nama):
    b = io.BytesIO(); img.save(b, 'WEBP', lossless=True, quality=100, method=6)
    data = b.getvalue(); p = f'a/img/{nama}-{hashlib.sha1(data).hexdigest()[:8]}.webp'
    open(p, 'wb').write(data); return p

def ganti(s, key, img, meta):
    global h
    p = simpan(img, key)
    m = re.search(rf'"{key}":"(a/img/{key}-[0-9a-f]{{8}}\.webp)"', s)
    if m: lama = m.group(1); s = s.replace(f'"{key}":"{lama}"', f'"{key}":"{p}"')
    else:  # kunci baru: tambahkan ke AS.img dan AS.meta
        lama = '-'; s = s.replace('const AS={"img":{', f'const AS={{"img":{{"{key}":"{p}",', 1)
        s = s.replace('"meta":{', f'"meta":{{"{key}":{{}},', 1)
    a, b = obj_span(s, key)
    s = s[:a] + json.dumps(meta, separators=(',', ':')) + s[b:]
    print(key, lama, '->', p, img.size); return s

# pendekar
hi = Image.open(f'/tmp/ew/hero_{K}.png'); hm = json.load(open(f'/tmp/ew/hero_{K}.json'))
h = ganti(h, f'hero_{K}', hi, hm)

# tanpa fxnew: hanya atlas pendekar yang diganti (v115)
if not os.path.exists(f'/tmp/ew/fxnew_{K}.png'):
    open('index.html', 'w').write(h); sys.exit()

# efek: gabung lama + baru
fk = f'fx_{K}'
if f'"{fk}":"a/img/' in h:
    a, b = obj_span(h, fk); om = json.loads(h[a:b])
    op = re.search(rf'"{fk}":"(a/img/{fk}-[0-9a-f]{{8}}\.webp)"', h).group(1); oi = Image.open(op).convert('RGBA')
else: om = {}; oi = None
ni = Image.open(f'/tmp/ew/fxnew_{K}.png').convert('RGBA'); nm = json.load(open(f'/tmp/ew/fxnew_{K}.json'))
tiles = []  # (key, [(img,ax,ay)])
for k, v in om.items():
    if k in nm: continue
    tiles.append((k, [(oi.crop((x, y, x + w, y + hh)), ax, ay) for x, y, w, hh, ax, ay in v]))
for k, v in nm.items():
    tiles.append((k, [(ni.crop((x, y, x + w, y + hh)), ax, ay) for x, y, w, hh, ax, ay in v]))
cache = {}; X = Y = rowh = 0; place = []; meta = {}; MAXW = 1600
for k, lst in tiles:
    meta[k] = []
    for im, ax, ay in lst:
        key = im.tobytes() + bytes(str(im.size), 'ascii')
        if key not in cache:
            if X + im.width > MAXW: X = 0; Y += rowh + 2; rowh = 0
            cache[key] = (X, Y); place.append((im, X, Y)); X += im.width + 2; rowh = max(rowh, im.height)
        px, py = cache[key]; meta[k].append([px, py, im.width, im.height, ax, ay])
W = max(p[1] + p[0].width for p in place); H = max(p[2] + p[0].height for p in place)
atl = Image.new('RGBA', (W, H))
for im, px, py in place: atl.paste(im, (px, py))
h = ganti(h, fk, atl, meta)
open('index.html', 'w').write(h)
