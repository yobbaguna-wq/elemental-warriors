# Potong lembar gerakan ChatGPT (latar hijau, frame pertama = pose pakem sebagai patokan ukuran)
# Pakai: python3 tools/potong_gerak.py LEMBAR.png TOKOH NAMA [--tanpa-patokan]
#   TOKOH  = 1-api-naga ... 6-petir-cheetah   NAMA = run, atk1, ...
# Hasil: a/src/TOKOH/NAMA.png (strip) + NAMA.json [[x,y,w,h,ax,ay],...] + pratinjau NAMA-cek.png
import sys, json, os, numpy as np, cv2
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/..'
TINGGI = 100  # tinggi pose pakem di game (px)

def topeng(a):
    r, g, b = [a[..., i].astype(int) for i in range(3)]
    return ~((g > 150) & (g - r > 60) & (g - b > 60))

def frames(a):
    m = topeng(a).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    big = [i for i in range(1, n) if st[i][4] > 1500]
    big.sort(key=lambda i: st[i][0])
    # gabungkan potongan kecil (pita, ujung tombak) ke frame terdekat menurut x
    grp = {i: [i] for i in big}
    for i in range(1, n):
        if i in grp or st[i][4] < 12: continue
        cx = st[i][0] + st[i][2] / 2
        j = min(big, key=lambda k: abs(st[k][0] + st[k][2] / 2 - cx))
        grp[j].append(i)
    out = []
    for i in big:
        mm = np.isin(lab, grp[i])
        ys, xs = np.where(mm)
        out.append((mm, xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    return out

def main():
    src, tokoh, nama = sys.argv[1:4]
    patokan = '--tanpa-patokan' not in sys.argv
    a = np.array(Image.open(src).convert('RGBA'))
    fr = frames(a)
    if patokan:
        ref, fr = fr[0], fr[1:]
        skala = TINGGI / (ref[4] - ref[2])
    else:  # cadangan: frame tertinggi dianggap setinggi pakem
        skala = TINGGI / max(f[4] - f[2] for f in fr)
    # palet 64 warna dari potongan pakem (hanya piksel tokoh)
    pk = np.array(Image.open(f'{ROOT}/pakem/{tokoh}.png').convert('RGBA'))
    px = pk[pk[..., 3] > 0][:, :3].reshape(1, -1, 3)
    pimg = Image.fromarray(px.astype(np.uint8)).quantize(64, method=Image.Quantize.MEDIANCUT)
    lantai = max(f[4] for f in fr)  # garis kaki bersama di lembar
    tiles, meta = [], []
    for mm, x0, y0, x1, y1 in fr:
        mm = cv2.erode(mm.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)  # buang tepi bercampur hijau
        c = a.copy(); c[..., 3] = np.where(mm, 255, 0)
        g = c[..., 1].astype(int); mx = np.maximum(c[..., 0], c[..., 2]).astype(int)
        c[..., 1] = np.where(g > mx, mx, g).astype(np.uint8)  # hilangkan rona hijau
        c[..., :3] = np.where(mm[..., None], c[..., :3], 0)
        t = Image.fromarray(c).crop((x0, y0, x1, y1))
        w, h = max(1, round(t.width * skala)), max(1, round(t.height * skala))
        al = t.getchannel('A').resize((w, h), Image.BOX).point(lambda v: 255 if v > 140 else 0)
        rgb = t.convert('RGB').resize((w, h), Image.BOX).quantize(palette=pimg, dither=Image.Dither.NONE).convert('RGB')
        rgb.putalpha(al)
        cx = (x0 + x1) / 2
        tiles.append(rgb)
        # titik jangkar: tengah frame di bawah, relatif ke garis kaki bersama
        meta.append([w, h, round((cx - x0) * skala), round((lantai - y0) * skala)])
    W = sum(t.width + 2 for t in tiles); H = max(t.height for t in tiles)
    strip = Image.new('RGBA', (W, H)); x = 0; js = []
    for t, (w, h, ax, ay) in zip(tiles, meta):
        strip.paste(t, (x, 0)); js.append([x, 0, w, h, ax, ay]); x += w + 2
    d = f'{ROOT}/a/src/{tokoh}'; os.makedirs(d, exist_ok=True)
    strip.save(f'{d}/{nama}.png'); json.dump(js, open(f'{d}/{nama}.json', 'w'))
    # pratinjau: semua frame di garis kaki yang sama, diperbesar 3x
    pv = Image.new('RGBA', (len(tiles) * 110, 150), (40, 40, 52, 255))
    for i, (t, (w, h, ax, ay)) in enumerate(zip(tiles, meta)):
        pv.alpha_composite(t, (i * 110 + 55 - ax, 130 - ay))
    pv = pv.resize((pv.width * 3, pv.height * 3), Image.NEAREST)
    pv.save(f'{d}/{nama}-cek.png')
    print(f'{len(tiles)} frame, skala {skala:.3f}, tinggi', [m[1] for m in meta])

main()
