# Buat uji_j2.html (index.html + pemain otomatis bot.js) untuk mengukur keseimbangan. JANGAN di-commit, hapus setelah dipakai.
# Jalankan dari akar repo: python3 tools/jurus_v122/buat_uji.py ; server di 8765 ; lalu q.py '[[hero,mode,{}],...]' bos,raja,ramai seed
# mode 0 tanpa jurus menengah, 1 hanya saat ramai, 2 dipakai sesering mungkin.
s=open('index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
i=s.index("if(/uji/.test(location.hash))window.__g=");s=s[:i]+"window.__J2D=J2D;\n"+open('tools/jurus_v122/bot.js').read()+s[i:]
r("function pfx(k,x,end,o){","function pfx(k,x,end,o){if(window.__cepat)return;")
r("function bongkah(x,n,sp){","function bongkah(x,n,sp){if(window.__cepat)return;")
r("function bones(e){","function bones(e){if(window.__cepat)return;")
open('uji_j2.html','w').write(s)
