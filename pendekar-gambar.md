# Gambar sprite pendekar baru (dibuat di ChatGPT)

Lampirkan referensi-pendekar.png di setiap prompt. Satu gambar = satu pendekar, satu jenis gerakan.
Hasil diunggah apa adanya; pemotongan frame, penghapusan latar, dan penyamaan ukuran dikerjakan Claude.

## Deskripsi tokoh (ganti [TOKOH] di prompt)

- Singa Bumi: young man, black and gold armored robe with a golden lion emblem, short black hair swept back with a spiky top, holding a large golden lion-head warhammer
- Pegasus Angin: young man, flowing black and white robe with a silver pegasus emblem, long black hair in a high ponytail tied with a white ribbon, holding a white longbow, quiver of arrows on his back
- Kera Rimba: young man, black and green robe with a monkey emblem, messy spiky black hair, holding a long wooden staff wrapped in green vines
- Cheetah Petir: young man, black and purple robe with a cheetah emblem, spiky swept-back black hair, holding a purple battle axe with lightning patterns
- Naga Api (hanya untuk lari & dash): young man, black and red robe with a red dragon emblem, short neat black hair, holding a long red spear with a red tassel
- Beruang Es (hanya untuk dash): young man, black and blue robe with a polar bear emblem and fur collar, messy black hair, holding an icy blue curved golok blade

## Aturan umum (sudah ada di setiap prompt)

16-bit pixel art, menghadap KANAN, kaki di garis yang sama, ukuran sama tiap frame, latar hijau polos #00FF00, tanpa teks.

## Tahap 1: pose diam (Singa, Pegasus, Kera, Cheetah)

Masalah sekarang: keempatnya berdiri menghadap depan, sedangkan Beruang & Naga sudah miring siap tempur.

```
16-bit pixel art sprite sheet for a 90s arcade side-scrolling action game. One horizontal row of exactly 6 frames of the same character: [TOKOH]. Idle animation: side view facing RIGHT, three-quarter combat-ready stance, knees slightly bent, weapon held ready in front, subtle breathing loop (shoulders rise and fall, robe and hair sway gently). Full body in every frame, feet on the same baseline, identical size and scale in every frame, evenly spaced, frames not touching. Match the outfit, colors and face of the attached reference exactly. Plain solid pure green background (#00FF00), no shadow, no text, no frame borders.
```

## Tahap 2: lari (Naga, Pegasus, Kera, Cheetah)

Lari Singa & Beruang sudah benar; Naga, Pegasus, Kera, Cheetah masih ditegakkan lewat kode.

```
16-bit pixel art sprite sheet for a 90s arcade side-scrolling action game. One horizontal row of exactly 8 frames of the same character: [TOKOH]. Run cycle: side view facing RIGHT, body leaning forward, long strides, arms and robe swinging, weapon carried in one hand, a smooth looping run. Full body in every frame, identical size and scale in every frame, evenly spaced, frames not touching. Match the outfit, colors and face of the attached reference exactly. Plain solid pure green background (#00FF00), no shadow, no motion lines, no text.
```

## Tahap 3: dash (keenam pendekar)

```
16-bit pixel art sprite sheet for a 90s arcade side-scrolling action game. One horizontal row of exactly 4 frames of the same character: [TOKOH]. Dash move: side view facing RIGHT. Frame 1 crouching wind-up, frame 2 and 3 low explosive forward lunge with the body almost horizontal and the robe streaming behind, frame 4 skidding to a stop. Full body in every frame, identical scale, evenly spaced, frames not touching. Match the outfit, colors and face of the attached reference exactly. Plain solid pure green background (#00FF00), no shadow, no speed lines, no text.
```

## Status

| Gambar | Singa | Pegasus | Kera | Cheetah | Naga | Beruang |
|---|---|---|---|---|---|---|
| Pose diam | belum | belum | belum | belum | sudah | sudah |
| Lari | sudah | belum | belum | belum | belum | sudah |
| Dash | belum | belum | belum | belum | belum | belum |

Layar pilih pendekar (menghadap depan) sengaja tidak diubah dulu: pose depan memang lazim di layar pilih karakter.
