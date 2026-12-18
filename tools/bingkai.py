# Pasang bingkai kartu pilih (gambar ChatGPT, latar hitam atau magenta) ke atlas 'sel' sebagai f{I}
# Pakai: python3 tools/bingkai.py sumber/1-api-naga/P3-bingkai.png 0
import sys, json, re, hashlib, io, os, numpy as np
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
src, I = sys.argv[1], int(sys.argv[2]); LEBAR = 176  # 2x lebar kartu+tepi (digambar setengah)
h = open('index.html').read()
def span(key):
    i = h.find(f'"{key}":{{'); k = h.find('{', i + len(key) + 2); d = 0
    for q in range(k, len(h)):
        if h[q] == '{': d += 1
        elif h[q] == '}':
            d -= 1
            if d == 0: return k, q + 1
path = lambda key: re.search(rf'"{key}":"(a/img/{key}-[0-9a-f]{{8}}\.webp)"', h).group(1)
a = np.array(Image.open(src).convert('RGB')).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]
bg = (a.max(2) < 16) | ((r > 190) & (b > 190) & (g < 90))
ys, xs = np.where(~bg); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; bg = bg[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
rgba = np.dstack([a, np.where(bg, 0, 255)]).astype(np.uint8)
im = Image.fromarray(rgba); s = LEBAR / im.width
im = Image.fromarray(np.dstack([np.array(im.convert('RGB').resize((LEBAR, round(im.height * s)), Image.BOX)),
                                np.array(im.getchannel('A').resize((LEBAR, round(im.height * s)), Image.BOX).point(lambda v: 255 if v > 110 else 0))]))
H = im.height; cap = round(H * .11)  # bagian atas/bawah (hiasan sudut) tidak direntang
a0, b0 = span('sel'); M = json.loads(h[a0:b0]); SI = Image.open(path('sel')).convert('RGBA')
# taruh di kolom kanan atlas (atlas dilebarkan bila perlu)
X = SI.width + 2; canvas = Image.new('RGBA', (X + im.width, max(SI.height, H))); canvas.paste(SI, (0, 0)); canvas.paste(im, (X, 0))
M[f'f{I}'] = [X, 0, im.width, H, cap, cap]
bb = io.BytesIO(); canvas.save(bb, 'WEBP', lossless=True, method=6); data = bb.getvalue()
np_ = f'a/img/sel-{hashlib.sha1(data).hexdigest()[:8]}.webp'; open(np_, 'wb').write(data)
op = path('sel'); h = h.replace(f'"sel":"{op}"', f'"sel":"{np_}"')
a0, b0 = span('sel'); h = h[:a0] + json.dumps(M, separators=(',', ':')) + h[b0:]
open('index.html', 'w').write(h); print(op, '->', np_, im.size, 'cap', cap)
