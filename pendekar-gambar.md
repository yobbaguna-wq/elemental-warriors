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

## Lembar gerakan (diubah 18 Des sore: 8 lembar, maks 6 frame per gambar)

Prompt lengkap siap salin per tokoh ada di artifact "Prompt gerakan pendekar" (sumber: ciri v3 di atas).
Lampiran ChatGPT: `pakem/lampiran/*.png` (potongan pakem v3 di latar hijau). Satu chat per tokoh.
Alasan maks 6 frame: frame lebih besar dan lebih konsisten daripada 8 frame dalam satu gambar.

| # | Lembar | Frame | Gerakan |
|---|--------|-------|---------|
| A | Lari | 6 | lari |
| B | Serang 1 | 4 | serang 1 |
| C | Serang 2 | 4 | serang 2 |
| D | Serang 3 | 6 | serang pamungkas |
| E | Lompat | 6 | ancang, naik/puncak, jatuh, mendarat |
| F | Serangan udara | 6 | tebas putar udara, tukik, hantam mendarat |
| G | Jurus | 6 | jurus elemen (pose saja, efek dari game) |
| H | Terkena & dash | 3+3 | terkena, dash |

Pose diam: dari pakem, dianimasikan bernapas lewat kode (cutout). Cutout hanya untuk gerak kecil;
gerak besar tetap frame gambar karena cutout terlihat kaku seperti wayang.
Efek jurus (fx_*) tetap memakai gambar lama dulu.

## Status

| Gambar | Api | Air | Tanah | Udara | Kayu | Petir |
|---|---|---|---|---|---|---|
| Lembar induk | PAKEM | PAKEM | PAKEM | PAKEM | PAKEM | PAKEM |
| A Lari | belum | belum | belum | belum | belum | belum |
| B Serang 1 | belum | belum | belum | belum | belum | belum |
| C Serang 2 | belum | belum | belum | belum | belum | belum |
| D Serang 3 | belum | belum | belum | belum | belum | belum |
| E Lompat | belum | belum | belum | belum | belum | belum |
| F Serangan udara | belum | belum | belum | belum | belum | belum |
| G Jurus | belum | belum | belum | belum | belum | belum |
| H Terkena & dash | belum | belum | belum | belum | belum | belum |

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
