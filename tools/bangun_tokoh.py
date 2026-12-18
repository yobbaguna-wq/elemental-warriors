# Bangun atlas pendekar + efek dari lembar ChatGPT di sumber/TOKOH/
# Pakai: python3 tools/bangun_tokoh.py 1-api-naga n
#   hasil: /tmp/ew/hero_X.png + hero_X.json (anim -> [[x,y,w,h,ax,ay],...])
#          /tmp/ew/fxnew_X.png + fxnew_X.json (efek baru, digabung ke fx_X oleh skrip pasang)
#          /tmp/ew/cek_*.png (pratinjau)
import sys, json, os, numpy as np, cv2
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/..'
TOKOH, K = sys.argv[1], sys.argv[2]
SRC = f'{ROOT}/sumber/{TOKOH}'
OUT = '/tmp/ew'; os.makedirs(OUT, exist_ok=True)
TINGGI = 100

def hijau(a):
    r, g, b = [a[..., i].astype(int) for i in range(3)]
    return ~((g > 150) & (g - r > 60) & (g - b > 60))

def komponen(a):
    m = hijau(a).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    big = sorted([i for i in range(1, n) if st[i][4] > 1500], key=lambda i: st[i][0])
    grp = {i: [i] for i in big}
    for i in range(1, n):
        if i in grp or st[i][4] < 12: continue
        cx = st[i][0] + st[i][2] / 2
        j = min(big, key=lambda k: abs(st[k][0] + st[k][2] / 2 - cx)); grp[j].append(i)
    out = []
    for i in big:
        mm = np.isin(lab, grp[i]); ys, xs = np.where(mm)
        out.append(dict(m=mm, x0=xs.min(), y0=ys.min(), x1=xs.max() + 1, y1=ys.max() + 1))
    return out

pk = np.array(Image.open(f'{ROOT}/pakem/{TOKOH}.png').convert('RGBA'))
PAL = Image.fromarray(pk[pk[..., 3] > 0][:, :3].reshape(1, -1, 3).astype(np.uint8)).quantize(64, method=Image.Quantize.MEDIANCUT)

def badan(f, s):
    """titik tengah & bawah badan (tanpa gagang senjata tipis)"""
    k = max(5, round(5.25 / s))  # ~5 px di ukuran game
    m = cv2.morphologyEx(f['m'][f['y0']:f['y1'], f['x0']:f['x1']].astype(np.uint8), cv2.MORPH_OPEN, np.ones((k, k), np.uint8))
    ys, xs = np.where(m)
    if len(xs) == 0: return (f['x1'] - f['x0']) / 2, f['y1'] - f['y0']
    return xs.mean(), ys.max() + 1

def tile(a, f, s):
    mm = cv2.erode(f['m'].astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    c = a.copy(); c[..., 3] = np.where(mm, 255, 0)
    g = c[..., 1].astype(int); mx = np.maximum(c[..., 0], c[..., 2]).astype(int)
    c[..., 1] = np.where(g > mx, mx, g).astype(np.uint8)
    c[..., :3] = np.where(mm[..., None], c[..., :3], 0)
    t = Image.fromarray(c).crop((f['x0'], f['y0'], f['x1'], f['y1']))
    w, h = max(1, round(t.width * s)), max(1, round(t.height * s))
    al = t.getchannel('A').resize((w, h), Image.BOX).point(lambda v: 255 if v > 140 else 0)
    rgb = t.convert('RGB').resize((w, h), Image.BOX).quantize(palette=PAL, dither=Image.Dither.NONE).convert('RGB')
    rgb.putalpha(al); return rgb

def lembar(nama, udara=False, patokan=True):
    a = np.array(Image.open(f'{SRC}/{nama}.png').convert('RGBA'))
    fr = komponen(a)
    ref = fr[0]
    s = TINGGI / (ref['y1'] - ref['y0'])
    if patokan: fr = fr[1:]
    res = []
    for f in fr:
        bx, by = badan(f, s)
        gy = (by if udara else ref['y1'] - f['y0'])  # garis kaki
        res.append((tile(a, f, s), round(bx * s), round(gy * s)))
    return res, s

H = {}
# pose diam: dari pakem
pf = dict(m=pk[..., 3] > 0); ys, xs = np.where(pf['m']); pf.update(x0=xs.min(), y0=ys.min(), x1=xs.max() + 1, y1=ys.max() + 1)
sp = TINGGI / (pf['y1'] - pf['y0']); bx, by = badan(pf, sp)
idle = (tile(pk, pf, sp), round(bx * sp), TINGGI)
H['idle'] = [idle] * 6
A, _ = lembar('A-lari'); H['run'] = A
B, _ = lembar('B-serang1'); H['atk1'] = B
C, _ = lembar('C-serang2'); H['atk2'] = C
D, _ = lembar('D-serang3'); H['atk3'] = [D[0], D[1], D[2], D[3], D[4], D[4], D[5]]
E, _ = lembar('E-lompat', udara=True); H['jump'] = E
F, _ = lembar('F-udara', udara=True); H['air'] = [F[0], F[1], F[2], F[0], F[1], F[2]]
Fg, _ = lembar('F-udara'); H['plunge'] = [F[3], F[4], Fg[5], Fg[5], B[0]]
G, _ = lembar('G-dash'); H['dash'] = G
Hh, _ = lembar('H-terkena'); H['hurt'] = [Hh[0], Hh[0], Hh[1], Hh[1]]; H['down'] = [Hh[2], Hh[3], Hh[4], Hh[5]]
I, _ = lembar('I-kalah-menang'); H['lose'] = I[:3]; H['win'] = I[3:]
U, _ = lembar('U0-pose', patokan=False); H['special'] = [U[0], U[1], U[2], U[3], U[3], U[3], U[4], U[5]]

def atlas(groups, path, gap=2, maxw=1400):
    # groups: {anim: [(img,ax,ay),...]}; frame identik dipakai ulang
    seen = {}; x = y = rowh = 0; place = []; meta = {}
    for an, lst in groups.items():
        meta[an] = []
        for (im, ax, ay) in lst:
            key = id(im)
            if key not in seen:
                if x + im.width > maxw: x = 0; y += rowh + gap; rowh = 0
                seen[key] = (x, y); place.append((im, x, y)); x += im.width + gap; rowh = max(rowh, im.height)
            px, py = seen[key]; meta[an].append([px, py, im.width, im.height, int(ax), int(ay)])
    W = max(p[1] + p[0].width for p in place); Hh_ = max(p[2] + p[0].height for p in place)
    img = Image.new('RGBA', (W, Hh_))
    for im, px, py in place: img.paste(im, (px, py))
    img.save(path + '.png'); json.dump(meta, open(path + '.json', 'w'))
    return img, meta

img, meta = atlas(H, f'{OUT}/hero_{K}')
print('hero', img.size, {k: len(v) for k, v in meta.items()})

# ---------- efek (latar hitam = aditif) ----------
def potong_rata(nama, n):
    a = np.array(Image.open(f'{SRC}/{nama}.png').convert('RGB')).astype(int)
    m = a.max(2) > 24
    col = m.sum(0).astype(float); W = a.shape[1]
    cuts = [0]
    for k in range(1, n):
        c = int(k * W / n); w = int(W / n / 2.5)
        lo, hi = max(1, c - w), min(W - 1, c + w)
        cuts.append(lo + int(np.argmin(col[lo:hi])))
    cuts.append(W)
    out = []
    for i in range(n):
        sub = m[:, cuts[i]:cuts[i + 1]]; ys, xs = np.where(sub)
        out.append((a, cuts[i] + xs.min(), ys.min(), cuts[i] + xs.max() + 1, ys.max() + 1))
    return out

def efek(nama, n, target, ukur='w', jangkar='c', idx=None, s=None):
    fr = potong_rata(nama, n)
    if s is None:
        s = target / max((f[3] - f[1]) if ukur == 'w' else (f[4] - f[2]) for f in fr)
    dasar = max(f[4] for f in fr)
    res = []
    for k, (a, x0, y0, x1, y1) in enumerate(fr):
        if idx is not None and k not in idx: continue
        t = Image.fromarray(a[y0:y1, x0:x1].astype(np.uint8))
        w, h = max(1, round(t.width * s)), max(1, round(t.height * s))
        t = t.resize((w, h), Image.BOX)
        arr = np.array(t).astype(int); al = (arr.max(2) > 14).astype(np.uint8) * 255
        im = Image.fromarray(np.dstack([arr, al]).astype(np.uint8), 'RGBA')
        if jangkar == 'c': ax, ay = w / 2, h / 2
        elif jangkar == 'kanan': ax, ay = w - 2, h / 2
        elif jangkar == 'bawah': ax, ay = w / 2, (dasar - y0) * s
        res.append((im, round(ax), round(ay)))
    return res, s

X = {}
X['slash1'], s1 = efek('FX1-jejak', 6, 120, idx=[0, 1, 2], jangkar='kanan')
X['slash2'], _ = efek('FX1-jejak', 6, 0, idx=[3, 4, 5], s=s1 * .9)
X['spikes'], _ = efek('FX2-hantaman', 6, 150, jangkar='bawah')
X['slash3'] = X['spikes']
X['spark'], s3 = efek('FX3-percikan', 6, 78, idx=[0, 1, 2])
X['sparkb'], _ = efek('FX3-percikan', 6, 0, idx=[3, 4, 5], s=s3)
X['trail'], _ = efek('FX4-dash', 6, 140, jangkar='kanan')
au, _ = efek('FX5-aura', 6, 150, ukur='h', jangkar='bawah')
X['aura'] = au; X['aura_in'] = au[:4]; X['aura_out'] = au[2:]
X['geyser'], _ = efek('U3-tiang', 6, 96, ukur='h', jangkar='bawah')
X['ncoil'], _ = efek('U1-lilit', 6, 150, ukur='h', jangkar='bawah')
X['ndrag'], _ = efek('U2-naga', 6, 230, jangkar='kanan')
img2, meta2 = atlas(X, f'{OUT}/fxnew_{K}')
print('fx', img2.size, {k: len(v) for k, v in meta2.items()})

# pratinjau pendekar: semua anim, garis kaki sama, 2x
rows = [(k, v) for k, v in meta.items()]
pv = Image.new('RGBA', (12 * 130, len(rows) * 150), (40, 40, 52, 255))
for r, (k, v) in enumerate(rows):
    for i, (x, y, w, h, ax, ay) in enumerate(v[:12]):
        pv.alpha_composite(img.crop((x, y, x + w, y + h)), (i * 130 + 50 - ax, r * 150 + 130 - ay))
pv.resize((pv.width * 2, pv.height * 2), Image.NEAREST).save(f'{OUT}/cek_hero_{K}.png')
