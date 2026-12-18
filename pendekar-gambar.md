# Buat ulang 6 pendekar (mulai 18 Des 2026)

Tujuan: keenam pendekar konsisten (tinggi, bentuk tubuh, potongan baju, arah, ukuran senjata).
Urutan: Api (Naga) → Air (Beruang) → Tanah (Singa) → Udara (Pegasus) → Kayu (Kera) → Petir (Cheetah).
Gambar dibuat pengguna di ChatGPT, diunggah apa adanya. Claude memotong frame, membuang latar hijau,
menyamakan tinggi & garis kaki, dan mengunci warna ke palet lembar induk.

## Masalah versi lama
- Pose diam campur: Naga & Beruang miring, empat lainnya menghadap depan
- Sprite lari Naga/Pegasus/Kera/Cheetah lebih kecil dari pose diam
- Bentuk tubuh & baju beda-beda (Singa berzirah tebal, Beruang lebih ramping, jubah Pegasus berubah-ubah)
- Ukuran senjata tidak seimbang (palu & kapak terlalu besar)

## PAKEM (dikunci 18 Des 2026, jangan diubah)

Lembar induk: `pakem/lembar-induk.png` (sudah diperbaiki Claude: lambang naga & beruang digambar ulang sebagai kepala, kepala palu singa dibuat lurus tegak lurus gagang; versi asli ChatGPT di `pakem/lembar-induk-asli.png`). Lambang dada (18 Des) diganti dengan gambar pengguna di `pakem/lambang/`, dipasang lewat `python3 tools/pakem_lambang.py`. Potong ulang dengan `python3 tools/pakem_potong.py`. Potongan per tokoh (latar transparan) untuk dilampirkan di ChatGPT:
`pakem/1-api-naga.png`, `2-air-beruang`, `3-tanah-singa`, `4-udara-pegasus`, `5-kayu-kera`, `6-petir-cheetah`.
Palet 32 warna per tokoh: `pakem/palet.json` (semua gambar baru dikunci ke palet ini).
Tinggi pakem ±466 px di lembar induk = 100 px di game, satu skala yang sama untuk keenamnya.

Ciri yang mengikat (tulis persis seperti ini di prompt):
- Api / Naga: short neat black hair, black coat with orange-red trim and sash, chest emblem: fiery red-gold Chinese dragon head in profile with flowing flame mane, long spear with orange-red tassel
- Air / Beruang: messy shoulder-length dark blue-black hair, dark navy coat with icy blue trim and sash, white fur collar, chest emblem: roaring white polar bear head with a blue outline, curved glowing icy blue golok
- Tanah / Singa: short spiky black hair swept back, black coat with gold trim and sash, chest emblem: roaring golden lion head with a full mane, large golden warhammer with a straight barrel-shaped head set exactly perpendicular to the handle, lion face on its side, gold bands at both ends
- Udara / Pegasus: long black hair in a high ponytail with long white ribbons, black coat with white and silver trim and sash, chest emblem: white winged horse head (pegasus) in profile, quiver of arrows on his back, white curved longbow
- Kayu / Kera: spiky reddish-brown hair and light stubble, black coat with lime-green trim and sash, chest emblem: roaring brown monkey king head with a golden headband framed by green vines, long bamboo staff wrapped in vines with leaves
- Petir / Cheetah: spiky swept-back black hair, black coat with purple trim and sash, chest emblem: roaring spotted cheetah head with purple eyes and purple lightning, purple battle axe with lightning patterns
Semua: same body template, black trousers, black boots with colored wraps, same height.

## Lembar per tokoh (diubah 18 Des sore: 18 lembar)

Prompt lengkap siap salin: artifact "Prompt gerakan pendekar" (sumber `tools/prompt/prompt-pendekar.html`, gambar mini diisi saat dibuat).
Lampiran ChatGPT: `pakem/lampiran/*.png`. Satu chat per tokoh. Maks 8 frame (lari), lainnya 6.

Gerakan (latar hijau): A Lari 8 · B Serang 1 · C Serang 2 · D Serang 3 · E Lompat · F Serangan udara · G Dash khas · H Terkena & bangkit · I Kalah & menang.
Efek: FX1 jejak serangan · FX2 hantaman tanah · FX3 percikan kena · FX4 jejak dash · FX5 aura tenaga.
Latar efek: api, udara, petir = hitam (digambar aditif); air, tanah, kayu = magenta #FF00FF (dibuang seperti hijau).
Jurus pamungkas: U0 pose pendekar + U1–U3 efek hewan.
- Naga: TOMBAK NAGA MEMBARA — naga api melilit tombak, tombak dilempar jadi naga terbang mendatar, barisan tiang api
- Beruang: TEBASAN GOLOK GLETSER — roh beruang kutub es bangkit di belakang (U1), golok gletser 1 gambar lurus diputar oleh kode (U2), hantaman: 3 bekas cakar es + duri es (U3). Versi lembar tebasan pertama ditolak karena bilahnya melengkung (sumber/2-air-beruang/U-tebas-v1-bengkok.png)
- Singa: AUMAN SINGA BUMI — singa batu bangkit dari tanah, menerkam, auman memunculkan pilar batu + gempa
- Pegasus: HUJAN BULU PEGASUS — pegasus angin di langit, kepakan sayap jadi hujan panah bulu
- Kera: SERIBU KERA RIMBA — roh kera daun bergantian menghantam, akar berduri menjerat
- Cheetah: KILAT CHEETAH SERIBU SAYATAN — cheetah petir zig-zag mencakar, lalu sambaran petir ke tiap musuh

Patokan ukuran: setiap lembar gerakan diawali 1 frame salinan pose pakem. Pemotong menskalakan seluruh lembar supaya frame itu = 100 px, lalu membuangnya, jadi ukuran badan sama di semua lembar (jongkok/lompat tidak ikut membesar/mengecil).
Potong: `python3 tools/potong_gerak.py LEMBAR.png 1-api-naga run` → `a/src/1-api-naga/run.png` + `run.json` + `run-cek.png` (palet 64 warna dari pakem, tepi hijau dibuang).

Bangun & pasang satu tokoh: simpan lembar di `sumber/TOKOH/` (nama seperti 1-api-naga), lalu
`python3 tools/bangun_tokoh.py 1-api-naga n` (cek /tmp/ew/cek_hero_n.png) → `python3 tools/pasang_atlas.py n` → kode jurus/efek tokoh → `python3 tools/rilis.py --naik`.
Beruang (hero_a/fx_a, HX[1]={k:'a'}): semua gerakan, efek es (latar magenta, digambar biasa), jurus TEBASAN GOLOK GLETSER (roh beruang di belakang 'bspirit', golok 1 gambar 'gglac' diputar kode, hantaman 'claw'), layar pilih (potret P1, latar sementara dari roh beruang, bingkai es). Belum: P2 latar beruang khusus.
Naga (v39): semua gerakan, efek (latar hitam, digambar aditif), jurus TOMBAK NAGA MEMBARA, terpental bila kena ≥14, pose tumbang saat gugur. Layar pilih (v40): tokoh dengan pose menang tampil baru — tidak dipilih = diam biasa (berwarna, agak redup), dipilih = berapi + pose menang + latar hewan.
Kartu terpilih: bingkai berapi (warna per elemen, FPAL), tokoh pose menang. Font seluruh game: Pixelify Sans (OFL, tertanam base64). Kotak percakapan: bingkai piksel kayu-emas (pxBox/pxTip).
Potret lama untuk prompt P1: `pakem/potret-lama/`.
Gambar layar pilih: `python3 tools/sel_tokoh.py 1-api-naga 0 --latar latar.png --potret potret.png` (keduanya opsional; Naga sementara memakai naga lilit & potongan kepala pakem).

Pose diam: dari pakem, napas lewat kode (cutout). Gerak besar tetap frame gambar.

## Status

| Gambar | Api | Air | Tanah | Udara | Kayu | Petir |
|---|---|---|---|---|---|---|
| Lembar induk | PAKEM | PAKEM | PAKEM | PAKEM | PAKEM | PAKEM |
| A Lari | TERPASANG | belum | belum | belum | belum | belum |
| B Serang 1 | TERPASANG | belum | belum | belum | belum | belum |
| C Serang 2 | TERPASANG | belum | belum | belum | belum | belum |
| D Serang 3 | TERPASANG | belum | belum | belum | belum | belum |
| E Lompat | TERPASANG | belum | belum | belum | belum | belum |
| F Serangan udara | TERPASANG | belum | belum | belum | belum | belum |
| G Dash khas | TERPASANG | belum | belum | belum | belum | belum |
| H Terkena & bangkit | TERPASANG | belum | belum | belum | belum | belum |
| I Kalah & menang | TERPASANG | belum | belum | belum | belum | belum |
| FX1–FX5 Efek | TERPASANG | belum | belum | belum | belum | belum |
| U0–U3 Jurus | TERPASANG | belum | belum | belum | belum | belum |

## Kekhasan per tokoh (18 Des) — selesai, pakem v3

Pakem v3 (`pakem/lembar-induk.png`, 18 Des sore) memuat kekhasan di bawah. v2 disimpan di `pakem/lembar-induk-v2.png`.
Selisih dari rencana: syal Cheetah polos tanpa totol; daun Kera menutup lengan, badan & rok (bukan hanya lengan bawah).
Saat membuat lembar gerakan, ciri berikut paling rawan berubah antar-frame, jadi sebut eksplisit di prompt: lidah api ujung jubah Naga, kristal es lengan Beruang, kepala singa di kedua bahu, sayap bahu + 2 pita Pegasus, daun Kera, gerigi petir + cakar kiri Cheetah.

Pakem v2 seragam, hanya Beruang yang punya ciri tambahan (kerah bulu).
Tiap tokoh diberi satu ciri siluet (kepala/bahu/pinggang) + satu ciri kecil, supaya tetap dikenali di ukuran 100 px.
- Naga: pelindung bahu sisik naga merah-emas, ikat kepala merah berekor panjang, ujung jubah berpola lidah api
- Beruang: kerah bulu (tetap), sarung tangan berlapis es, kalung cakar beruang
- Singa: bahu batu besar bermotif kepala singa emas, sarung tangan logam tebal, sabuk lebar berpaku emas
- Pegasus: mantel bahu dari bulu sayap putih, pelindung lengan pemanah, pita sabuk putih panjang berkibar
- Kera: lingkar kepala emas (seperti Sun Wukong), lilitan sulur & daun di lengan bawah, ujung jubah compang-camping bentuk daun
- Cheetah: syal bulu cheetah bertotol di leher, sarung tangan bercakar logam, ujung jubah bergerigi bentuk petir
