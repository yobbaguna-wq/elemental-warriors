# Bingkai 9-slice gaya wuxia (emas + pernis hitam + garis merah, sudut pola 'hui')
# Hasil: /tmp/fr/bingkai.png (48x48, irisan 16) dan /tmp/fr/bingkai_btn.png (24x24, irisan 8)
from PIL import Image
G1, G2, G3 = (255, 214, 120), (214, 150, 52), (122, 74, 22)   # emas terang, emas, emas gelap
K, R, BG = (10, 6, 4), (168, 30, 26), (16, 12, 30)
def bingkai(N, S, sudut=True, isi=BG):
    im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); p = im.load()
    def px(x, y, c, a=255):
        if 0 <= x < N and 0 <= y < N: p[x, y] = c + (a,)
    for y in range(N):
        for x in range(N):
            d = min(x, y, N - 1 - x, N - 1 - y)
            if d == 0: px(x, y, K)
            elif d == 1: px(x, y, G1 if (x == 1 or y == 1) and not (x == N - 2 or y == N - 2) else G3)
            elif d == 2: px(x, y, G2)
            elif d == 3: px(x, y, K)
            elif d == 4: px(x, y, R)
            elif d == 5: px(x, y, K, 230)
            else: px(x, y, isi, 238)
    if sudut:
        # pola 'hui' (meander) 9x9 di tiap sudut, di atas bingkai
        P = ['GGGGGGGGG', 'GKKKKKKKG', 'GKGGGGGKG', 'GKGKKKGKG', 'GKGKGKGKG', 'GKGKKGGKG', 'GKGGGGKKG', 'GKKKKKKGG', 'GGGGGGGGG']
        for (ox, oy, fx, fy) in [(0, 0, 1, 1), (N - 1, 0, -1, 1), (0, N - 1, 1, -1), (N - 1, N - 1, -1, -1)]:
            for j in range(11):
                for i in range(11):
                    px(ox + fx * i, oy + fy * j, K)
            for j, row in enumerate(P):
                for i, ch in enumerate(row):
                    c = G1 if ch == 'G' and (i + j) < 6 else G2 if ch == 'G' else K
                    px(ox + fx * (i + 1), oy + fy * (j + 1), c)
    return im
bingkai(48, 16).save('/tmp/fr/bingkai.png')
bingkai(24, 8, sudut=False, isi=(14, 10, 26)).save('/tmp/fr/bingkai_btn.png')
im = Image.open('/tmp/fr/bingkai.png'); im.resize((192, 192), Image.NEAREST).save('/tmp/fr/cek.png')
