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

## Langkah 0: lembar induk (1 gambar untuk keenamnya)

Lampirkan referensi-pendekar.png. Hasil ini menjadi referensi semua gambar berikutnya.

```
16-bit pixel art character lineup for a 90s arcade side-scrolling action game, ancient Chinese wuxia fantasy. Six young male warriors standing in one row from left to right, evenly spaced, all in the SAME idle pose: side view facing RIGHT, three-quarter combat-ready stance, knees slightly bent, weapon held ready in front, arms clearly separated from the body.
All six share exactly the same body template: same height, same slim athletic build, same head size and face shape (about 20 years old), same outfit cut: black long-sleeved wuxia coat with high collar, waist sash, coat tails split and falling to the knees, black trousers, black boots with wrapped shins. Only the trim color, chest emblem, hair and weapon differ. Weapons are similar in overall size, no taller than the warrior.
1. Fire: red trim and sash, red dragon emblem, short neat black hair, long red spear with red tassel.
2. Water: icy blue trim and sash, white fur collar, polar bear emblem, messy shoulder-length black hair, curved icy blue golok sword.
3. Earth: gold trim and sash, golden lion emblem, short black hair swept back with spiky top, golden lion-head warhammer with a long handle.
4. Wind: white and silver trim and sash, pegasus emblem, long black hair in a high ponytail with a white ribbon, white longbow, quiver on his back.
5. Wood: green trim and sash, monkey emblem, messy spiky black hair, long wooden staff wrapped in green vines.
6. Lightning: purple trim and sash, cheetah emblem, spiky swept-back black hair, purple battle axe with lightning patterns.
Crisp pixels, limited palette, consistent lighting from the upper left. Plain solid pure green background (#00FF00), no shadow, no text, no labels.
```

## Langkah 1–6: per pendekar (6 gambar tiap pendekar)

Lampirkan potongan tokoh dari lembar induk (Claude yang menyiapkan). Ganti [TOKOH] dengan baris tokohnya di atas.
Awalan setiap prompt:

```
16-bit pixel art sprite sheet for a 90s arcade side-scrolling action game, same style as the attached reference. The character is exactly the one in the attached reference: same face, hair, outfit, colors, proportions and weapon size. One horizontal row of evenly spaced frames, frames not touching, side view facing RIGHT, full body in every frame, identical scale in every frame. Plain solid pure green background (#00FF00), no shadow, no motion lines, no text.
```

Lalu tambahkan isi gerakan:

| # | Gerakan | Isi prompt |
|---|---------|-----------|
| A | Lari | Exactly 8 frames: smooth looping run cycle, body leaning forward, long strides, coat tails and hair swinging, weapon carried in one hand. |
| B | Serang 1+2 | Exactly 8 frames: frames 1–4 a fast horizontal strike with the weapon (wind-up, swing, full extension, recover); frames 5–8 a rising diagonal strike (wind-up, upward swing, weapon high, recover). |
| C | Serang 3 | Exactly 6 frames: a powerful finishing blow, big wind-up, leaping overhead smash down to the ground, crouched impact pose, then return to stance. |
| D | Lompat & udara | Exactly 8 frames: crouch, take-off, rising, peak, spinning mid-air weapon slash (2 frames), downward plunge strike, landing crouch. |
| E | Jurus & terkena | Exactly 8 frames: frames 1–5 the elemental ultimate move: gathering power, weapon raised to the sky, dramatic strike pose; frames 6–8 getting hit: recoil backward, staggered, recovering. |
| F | Dash | Exactly 4 frames: crouching wind-up, low explosive forward lunge with body almost horizontal and coat streaming behind (2 frames), skidding stop. |

Pose diam tidak perlu gambar tambahan: diambil dari lembar induk dan dianimasikan bernapas lewat kode (teknik potongan / cutout).
Efek jurus (fx_*) tetap memakai gambar lama dulu.

## Status

| Gambar | Api | Air | Tanah | Udara | Kayu | Petir |
|---|---|---|---|---|---|---|
| Lembar induk | belum | belum | belum | belum | belum | belum |
| A Lari | belum | belum | belum | belum | belum | belum |
| B Serang 1+2 | belum | belum | belum | belum | belum | belum |
| C Serang 3 | belum | belum | belum | belum | belum | belum |
| D Lompat & udara | belum | belum | belum | belum | belum | belum |
| E Jurus & terkena | belum | belum | belum | belum | belum | belum |
| F Dash | belum | belum | belum | belum | belum | belum |
