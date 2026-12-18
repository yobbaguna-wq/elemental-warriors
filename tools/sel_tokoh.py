# Gambar layar pilih untuk satu tokoh: potret (p/pg dari pakem) + latar kartu (k)
# Pakai: python3 tools/sel_tokoh.py 1-api-naga 0 [--latar latar.png] [--potret potret.png]
#   latar  = latar kartu ChatGPT berlatar hitam (tanpa itu: efek 'ncoil' terakhir, khusus Naga)
#   potret = potret setengah badan ChatGPT berlatar hijau (tanpa itu: potongan kepala pakem)
import sys, json, re, os, hashlib, io, numpy as np, cv2
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
T, I = sys.argv[1], int(sys.argv[2]); A = sys.argv
LAT = A[A.index('--latar') + 1] if '--latar' in A else None
POT = A[A.index('--potret') + 1] if '--potret' in A else None
h = open('index.html').read()
def span(key):
    i = h.find(f'"{key}":{{'); k = h.find('{', i + len(key) + 2); d = 0
    for q in range(k, len(h)):
        if h[q] == '{': d += 1
        elif h[q] == '}':
            d -= 1
            if d == 0: return k, q + 1
def path(key): return re.search(rf'"{key}":"(a/img/{key}-[0-9a-f]{{8}}\.webp)"', h).group(1)
a, b = span('sel'); M = json.loads(h[a:b]); SI = Image.open(path('sel')).convert('RGBA')
pk = Image.open(f'pakem/{T}.png').convert('RGBA'); W, H = pk.size
if POT:
    q = np.array(Image.open(POT).convert('RGBA')); r_, g_, b_ = [q[..., j].astype(int) for j in range(3)]
    q[..., 3] = np.where((g_ > 150) & (g_ - r_ > 60) & (g_ - b_ > 60), 0, 255)
    q[..., 1] = np.minimum(q[..., 1], np.maximum(q[..., 0], q[..., 2]))
    ys, xs = np.where(q[..., 3] > 0); q = q[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; n = max(q.shape[:2])
    sq = np.zeros((n, n, 4), np.uint8); sq[n - q.shape[0]:, (n - q.shape[1]) // 2:(n - q.shape[1]) // 2 + q.shape[1]] = q
    c = Image.fromarray(sq).resize((92, 92), Image.BOX)
else:
    c = pk.crop((round(W * .2), 0, round(W * .2) + round(W * .64), round(W * .64))).resize((92, 92), Image.BOX)
al = c.getchannel('A').point(lambda v: 255 if v > 120 else 0); c.putalpha(al)
dark = Image.fromarray((np.array(c).astype(float) * [.72, .72, .72, 1]).astype(np.uint8))
if LAT:
    x = np.array(Image.open(LAT).convert('RGB')).astype(int); m = x.max(2) > 16; ys, xs = np.where(m)
    x = x[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; s = 270 / x.shape[0]
    k = Image.fromarray(x.astype(np.uint8)).resize((round(x.shape[1] * s), 270), Image.BOX)
    ka = np.array(k).astype(int); k = Image.fromarray(np.dstack([ka, (ka.max(2) > 14) * 255]).astype(np.uint8), 'RGBA'); ksc = 1
else:
    fa, fb = span(f'fx_{["n","0","s","p","k","c"][I]}'); FM = json.loads(h[fa:fb]); FI = np.array(Image.open(path(f'fx_{["n","0","s","p","k","c"][I]}')).convert('RGBA'))
    x, y, w, hh, ax, ay = FM['ncoil'][5]; cc = FI[y:y + hh, x:x + w].copy()
    mask = np.zeros((hh, w), np.uint8); mask[:, ax - 4:ax + 5] = 255
    rgb = cv2.inpaint(np.ascontiguousarray(cc[..., :3]), mask, 4, cv2.INPAINT_TELEA)
    alp = cc[..., 3].copy(); alp[:, ax - 4:ax + 5] = np.maximum(alp[:, ax - 5:ax - 4].repeat(9, 1), alp[:, ax + 5:ax + 6].repeat(9, 1))
    k = Image.fromarray(np.dstack([rgb, alp])); ksc = 1.8
new = {f'p{I}': (c, 0, 0), f'pg{I}': (dark, 0, 0), f'k{I}': (k, k.width // 2, k.height)}
y0 = SI.height + 2; X = 0; rowh = 0
canvas = Image.new('RGBA', (max(SI.width, sum(v[0].width + 2 for v in new.values())), y0 + max(v[0].height for v in new.values())))
canvas.paste(SI, (0, 0))
for key, (im, ax, ay) in new.items():
    canvas.paste(im, (X, y0)); M[key] = [X, y0, im.width, im.height, ax, ay]; X += im.width + 2
M[f'k{I}'].append(ksc)
bb = io.BytesIO(); canvas.save(bb, 'WEBP', lossless=True, method=6); data = bb.getvalue()
np_ = f'a/img/sel-{hashlib.sha1(data).hexdigest()[:8]}.webp'; open(np_, 'wb').write(data)
op = path('sel'); h = h.replace(f'"sel":"{op}"', f'"sel":"{np_}"')
a, b = span('sel'); h = h[:a] + json.dumps(M, separators=(',', ':')) + h[b:]
open('index.html', 'w').write(h); print(op, '->', np_, canvas.size)
