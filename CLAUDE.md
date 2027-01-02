# Elemental Warriors: catatan untuk Claude

Game aksi side-scroller pixel 16-bit bertema wuxia, dimainkan di HP sebagai PWA di GitHub Pages
(repo `yobbaguna-wq/elemental-warriors`, cabang `main` = situs langsung). Pengguna berbahasa Indonesia:
balas dan tulis komentar kode dalam Bahasa Indonesia. Gambar dibuat pengguna di ChatGPT, lalu Claude merapikannya.

## Peta repo
- `index.html` (~600 KB): seluruh game dalam satu file. Skrip utama dibungkus blok `{ ... }`, jadi
  variabelnya tidak global (lihat `window.__g` di bawah). Kanvas logis 640×360.
- `a/img`, `a/snd`: aset dengan sidik isi di nama file (`nama-1a2b3c4d.webp`), dicache selamanya.
- `a/pixelfx/`: salinan efek dari patch-gg/pixelfx (MIT, LICENSE + NOTICE ikut). Modul ES dimuat
  `a/pixelfx/pfx.js` ke `window.PFX`. Menambah efek = salin file efek + `_lib.js` kategorinya
  (cek dulu isinya: tidak boleh ada fetch/eval/akses jaringan), lalu daftarkan di `pfx.js`.
  Jangan jalankan `npm ci` atau build di repo pixelfx (diblokir pemeriksaan keamanan).
- `sw.js`: service worker. `CACHE='ew-vNN'`, daftar `FILES` (termasuk semua `a/pixelfx/*.js`) dan `ASSETS`.
- `pakem/`: PAKEM 6 pendekar (dikunci 18 Des 2026, JANGAN diubah). Detail di `pendekar-gambar.md`.
- `pakem/senjata/`: PAKEM 6 senjata (dikunci pengguna 31 Des 2026, JANGAN diubah), berlaku untuk semua gambar dan game. Detail & kalimat wajib untuk prompt di `pendekar-gambar.md`.
- `sumber/`: lembar mentah ChatGPT per tokoh. `prolog/` + `prolog-gambar.md`: komik prolog.
- `tools/`: skrip Python (potong lembar, bangun atlas, pasang ke index.html, rilis). Baca komentar
  baris pertama tiap skrip untuk cara pakainya.

## Hal penting di kode
- Pendekar `heroI`: 0 Naga Api (tombak), 1 Beruang Es (golok), 2 Singa Bumi (palu), 3 Pegasus Angin (panah),
  4 Kera Rimba (tongkat), 5 Cheetah Petir (kapak). Hanya Beruang terbuka dari awal, lainnya terbuka setelah babnya tamat (`applyOpen`, `PROG.u`; `#buka` membuka semua).
- Garis tanah: `GL=312` untuk lapisan latar (gerbang, kuil), `GY=GL+GD` (GD=12) untuk kaki semua
  karakter dan efek. Ubah `GD` untuk menaikkan atau menurunkan tempat berdiri.
- Bos: `BOSSES`/`BN` (pjapi, pjtanah, pjangin, pjkayu, pjpetir = penjara elemen; raja = Raja Undead;
  boss = Jenderal Tengkorak di Mode Bertahan). Kematian bos ada di `killE`, memanggil `boom(e)`.
- Bar darah HUD: kanvas `#hpc` dan `#bossc`, digambar `fbTick()` tiap frame (blok "bar darah mewah").
  Isi darah selalu merah; warna elemen dipakai di bingkai dan partikel.
- Efek pixelfx: `pfx(nama,x,detik,opsi)`, `boom(e)` (ledakan bos, palet per penjara di `BPAL`),
  `UFX` (efek tanah jurus pamungkas per pendekar, dipicu `ultFx()` dari `ult()`). Diperbarui 30 fps,
  maksimal 3 sekaligus. Ledakan besar ±9 ms/langkah, jadi jangan tambah efek berat tanpa mengukur.
- Jurus pamungkas asli (sprite) ada di `ult()` / `updUlt()`; efek pixelfx hanya tambahan visual.
- Stat pendekar (v71): objek `STAT` di atas `damage()`. Stat TETAP (tanpa naik level), skala 1-10, total 36,
  urutan STR/INT/AGI/VIT/DEX/LUK: Naga 7/10/5/5/5/4, Beruang 7/5/3/10/5/6, Singa 10/4/3/9/6/4, Pegasus 4/6/7/4/10/5,
  Kera 5/5/7/6/3/10, Cheetah 8/4/10/3/6/5. Rumus: pukulan=8+STR×2, jurus=10+INT×3 (dikali `o.dmg` serangan),
  HP=60+VIT×12 (`P.mx`), kritikal=LUK×4% (v73, LUK = stat kritikal), menghindar=AGI×1,5% (v74, `hurtP`, teks MISS), lari=2+AGI×0,2 (`P.spd`).
  v72: bar pamungkas terisi ×(1+INT×5%) (`STAT.energi`), damage diterima ×(1−VIT×2%) (`STAT.tahan`, setelah cek hindar),
  DEX: panah (`arrow()`) & kapak lempar Cheetah (`updShots`) ×(1+DEX×3%) lebih cepat dengan jangkauan panah tetap,
  v73: DEX = kecepatan serangan darat: seluruh gerak pukulan ×(1+DEX×3%) (`STAT.cepat`, `P.af` melompati 1 frame
  sesekali; `swing`/lunge dipicu sekali lewat `P.sw`/`P.lg`, bukan `P.t===`).
  Panah hujan jurus pamungkas tidak ikut DEX. Jurus = `o.j` (dipasang di `UO`), `P.st==='sp'`, atau ada `ults`. Darah musuh di `ET`
  tetap satuan lama, dikali `STAT.hpMusuh` (22) saat `spawn`. KESULITAN DIATUR DARI SISI MUSUH, bukan stat pendekar.
  Syarat: Cheetah (HP 96) tahan 5 pukulan bos terberat (18→17 setelah VIT) di Petualangan.
- Kalah musuh biasa (v71): `killE` → `dieN(e)`: pose `hurt` selama `DIE.tahan` (9 frame ≈0,15 dtk), kilat putih
  `DIE.putih` frame layar, hit-stop `DIE.stop` (3 ≈50 ms), lalu `bones(e)` (kepingan zirah/tulang dari `enemyPieces`, v58)
  + `fx('shatter')` + suara `crack` (sintesis) & `bone`. Tanpa ambruk, tanpa terpental gepeng berputar, tanpa ledakan.
  Ledakan pixelfx (`boom`) hanya untuk bos.

## Menguji di browser (wajib setelah mengubah gameplay atau tampilan)
1. Server: `cd` ke repo, lalu `setsid nohup python3 -m http.server 8765 >/tmp/srv.log 2>&1 < /dev/null &`
   (server biasa mati di antara giliran; nyalakan ulang kalau koneksi ditolak).
2. Playwright Python + `/usr/bin/google-chrome` dengan `args=['--no-proxy-server']`.
3. Buka `http://localhost:8765/index.html#uji`. Hash `#uji` membuat `window.__g` (state, P, enemies,
   spawn, spawnBoss, killE, ult, pfx, booms, setMode, openSel, setSel, selGo, modeGo, stNext, chapX, camX, ...).
4. Mulai main: `__g.openSel();__g.setSel(i);__g.selGo();__g.modeGo()`, lalu panggil `__g.stNext()`
   berulang selama `__g.state==='story'`. Setelah `spawnBoss()` di Petualangan, tunggu ±1,6 detik dan
   lewati lagi cerita bosnya sebelum menguji.
5. Ambil screenshot dan lihat hasilnya. Untuk HP, ukur juga biaya per langkah kalau menambah efek.

## Rilis
1. `python3 tools/rilis.py --naik`: menyamakan daftar aset di sw.js dan menaikkan versi
   (`'versi NN'` di index.html + `ew-vNN` di sw.js). Kalau menambah file di `a/pixelfx`, tambahkan juga
   ke `FILES` di sw.js (rilis.py hanya mengurus `a/img` dan `a/snd`).
2. Commit dengan format `vNN: ringkasan perubahan dalam Bahasa Indonesia`, lalu push ke `main`.
3. Ingatkan pengguna menekan UPDATE di menu sampai label versi baru muncul.

## Riwayat singkat
- v59 bar darah mewah · v60 ledakan bos (pixelfx) · v61 efek jurus pixelfx ·
  v62 karakter turun ke tengah jalan, bar bos pindah ke atas · v63 transisi antar bab Petualangan
  (GO, jalan ke kanan, layar gelap, bab berikutnya; `startGo`/`goUpd`/`nextChap`) · v64 pilihan Layar TV (CRT) MATI/RINGAN/KUAT.
- Deskripsi teks pendekar untuk prompt: pakai bagian "Ciri yang mengikat" di `pendekar-gambar.md` (diperbarui 19 Des) atau
  `tools/prompt/prompt-pendekar.html`; acuan utama tetap gambar `pakem/lampiran/`.
- v65 panel ending `end1` (prolog/end1.webp) di cerita w6 + lagu kemenangan `m_win` (prolog/m_win.mp3, diputar di w6 dan layar TAMAT; kalau file belum ada, game diam saja). v66: m_win dipasang (Stable Audio, 59 dtk, bagian awal pelan, puncak mulai ±36 dtk).
- v67-68 arena khusus dari gambar pengguna: `ARN[nama]` (sky, far, near, land, mid?, props, floor?, fg, br? + kotak dahan `brR`),
  dimuat `arenaLoad`/`arenaApply` saat `setScene`. Ketujuh arena (api, es, tanah, angin, kayu, petir, undead) sudah memakai gambar
  dari ZIP "Latar_Warna_Natural_Semua" (sumber mentah di sumber/arena-NAMA/, berkas ar_*.webp di a/img). Tinggi hasil: sky/fg 360,
  far 300, near 280, land 250, mid 220, props 200 (baris kosong atas dipotong, rata bawah); lantai diskalakan supaya tebal ±56 px;
  dahan skala 0,25, digambar acak `drawBranch()`. Tanah tanpa dahan, undead tanpa lantai (pakai 'ground' lama). v69: langit & gunung jauh undead diganti versi bulan merah (pilihan pengguna).
- v70 prolog 15 gambar lukisan + kamera sinematik · v71 stat tetap 6 pendekar (`STAT`) + animasi kalah musuh baru (pecah kepingan) · v72 efek tambahan INT/VIT/DEX · v73 LUK kritikal ×4%, DEX kecepatan serangan penuh · v74 menghindar pindah ke AGI, teks MISS. · v75 pamungkas Beruang (`gclaw`): golok jatuh 5 tebasan × 2 satuan (dulu 1 × 7). · v76 pamungkas Singa (`hammer`): tetap 1 hantaman, damage 8→16, duri samping 3→4.
- v77 sprite baru HD untuk Naga, Beruang, Singa, Pegasus, Kera (Cheetah masih lama): atlas `hero_*` 2x dengan `META[atlas].hd=2` (`drawF` membagi ukuran
  dengan `hd`), diam 16 frame (`idleF`), lari 18 frame. Jurus baru dengan atlas `jr_s`/`jr_p`/`jr_k`: Singa `lion` (Auman Singa Bumi), Pegasus `peg`
  (Hujan Bulu Pegasus, dimulai saat `P.t===6`, panah turun setelah `ult()`), Kera `kera` (Seribu Kera Rimba). `hammer`, `storm`, `staff` tidak dipakai lagi.
  `UFX` 2-4 dihapus karena sudah diganti efek jurus baru. Skrip perakit sprite ada di ZIP handoff milik pengguna (HANDOFF.md), bukan di repo ini.
- v78 sprite HD Cheetah (`noaxe` = tebasan terjulur tanpa kapak) + jurus baru, semua hewannya terbuat dari elemen: Naga `naga` (Murka Naga Lahar, atlas `jr_n`,
  dimulai saat `P.t===14`), Beruang `tsu` (Tsunami Beruang Kutub, `jr_a`, dimulai saat `P.t===6`), Cheetah `cht` (Kilat Cheetah Petir, `jr_c`). Damage diatur di `D_N`, `D_B`, `D_C`.
  `UFX` kini kosong, nama jurus di `UN` disamakan dengan jurusnya. Prinsip gambar jurus: tubuh hewan = elemennya, tanpa senjata raksasa.
  Damage v78 (v77) ke 1 bos: Naga 482 (475), Beruang 338 (298), Cheetah 508 (±500). Kerumunan 5 jarak: Naga 2159 (1913), Beruang 1725 (1525), Cheetah 1366 (1125).
- v79 layar pilih pendekar "Panggung Elemen" (`drawSel`, `selArena`, `selRoh`, `selPose`): pendekar besar di arenanya (`SARN`), hewan elemen dari atlas `jr_*` di belakang,
  panel stat dari `STAT.s`, deret wajah dari sprite. Terkunci = siluet + bab yang harus ditamatkan. Atlas `sel` dan bingkai kartu lama dihapus.
- v80 layar cerita digambar penuh di kanvas (`drawStory`): `stScroll` = gulungan kertas (`gulBox`, gambar `gul`) untuk semua tulisan, `stJudul` = judul bab,
  `stTokoh`/`drawTalk` = tokoh sprite besar kiri/kanan (`ST.sd`), `rantai` = pendekar yang masih dipenjara di cerita `bN`, `drawComic` = prolog/ending. Kotak HTML `stB`/`stT` dan balon komik dihapus.
- v81 lari Pegasus condong sedang (masukan anak pengguna; 56° terlalu membungkuk, dipilih tengahnya, 37° di rangka). Prolog menyatu di awal Bab 1: selalu diputar saat Bab 1 dimulai
  dari menu (`startGame()`), tidak diulang saat MAIN LAGI (`startGame(1)`); tombol PROLOG di pilih bab dihapus. Cerita maju sendiri (`stJalan`, `stOto`, tombol `#stAuto` PUTAR/JEDA):
  halaman bersuara menunggu narator selesai, yang tanpa suara menunggu waktu baca (70 + 1,9 × jumlah huruf, dalam frame).
- v82 cahaya 2D (blok "v82: cahaya 2D" di atas `render()`), setelan per arena di `CHA` [pantulan, kabut, warna bayangan, (cadangan), warna tepi, kuat pendaran]:
  `chKabut`, `chHero` (cahaya tepi), `chPantul`, `chAkhir` (pendaran + tepi gelap). Tanpa `ctx.filter` (Safari). Arena terang (es, tanah, angin, kayu) sengaja dibuat lemah supaya tidak silau.
  Tombol `chBtn`/`chBtn2` (menu, jeda), `localStorage.ew_cahaya`: 1 nyala, 2 nyala paksa, 0 mati, -1 dimatikan pengaman `chJaga` (rata-rata >28 ms/gambar selama 3 detik). Biaya ±1,7 -> ±8 ms/gambar di komputer uji.
- v83 latar hidup + sambungan mulus. Lapisan arena yang tidak menyambung (35 berkas) ditumpuk ujungnya dan dipotong di jalur paling mirip, jadi lebarnya lebih pendek dari gambar sumber.
  Gerak latar: peta `w_fg`/`w_props`/`w_land` per arena di `ARN` (R goyang mendatar px*32, G fase, B aliran ke bawah px*8, 255 = api), baris awal di `ARN[k].wY`. `hidupSiap`/`hidupKerja` menghitung
  `HN`=16 bingkai sekali saat arena dibuka (±2 detik, `HB_` baris per gambar), lalu `drawLayer` tinggal menempel; biaya main tidak bertambah, memori ±20 MB. Kalau gambar fg/props/land diganti, petanya harus dibuat ulang (ukuran harus sama).
- v84 padang rumput (latar awal Bertahan & menu: `SCN` kosong, lapisan `LAY` dari `IM`) ikut latar hidup dan cahaya lewat `scK()`='padang' (`ARN.padang` hanya berisi peta, `drawPadang`). Lapisannya cermin
  kiri-kanan, jadi bingkai geraknya cukup separuh. Setiap fitur arena baru WAJIB dicek juga di padang. `CHA[6]` = kuat tepi gelap. Skrip uji: masuk Bertahan lewat tombol kanan di layar mode
  (`modeGo` memakai `modeI`, jadi `__g.setMode('surv')` saja TIDAK masuk Bertahan); pastikan `#kills` bertuliskan GELOMBANG.
- v85 Tsunami Beruang menyeret musuh (`tsuSeret`, t 46-82): musuh biasa terbawa ke 320-390 px (harus < 420 supaya kena hantaman & pecahan), lalu terlempar ±80 px saat es pecah (kb 14); bos tergeser 30-60 px. Damage tetap.
- v86 ikon aplikasi: `ikon-putih-512.png` (maskable, latar putih, logo selebar 408/512; di HP pengguna terlihat ±440 px tengahnya), `ikon-192/512.png` transparan, `ikon-apple-180.png` putih. Ikon lama `icon-*.png` dibiarkan untuk pemasangan lama.
- v87 prolog animasi: video `prolog/prolog-<sidik>.mp4` (960x540, 132 dtk, ±19 MB, suara dan musik sudah menyatu) diputar di `<video id="stVid">` di dalam `#story` (`PRO_VID`, `vidMulai`, `vidTutup`).
  Gagal dimuat atau >12 detik belum jalan -> `vidGagal` memutar komik `STORY.pro` seperti sebelumnya. Selama `ST.vid`, kanvas tidak digambar dan `chJaga` dilewati. Setelah ditonton sampai habis,
  sw.js menyimpannya di cache `ew-video` (tidak terhapus saat rilis). Permintaan Range dilayani dari cache. Ganti video = ganti nama berkas + `PRO_VID`. Permintaan pengguna: WAJAH TOKOH TIDAK BOLEH DIGERAKKAN.
- v88 suara pilihan pengguna: berkas `a/snd/x_*.mp3` (racikan dari paket CC0 `game-sound-effects` di npm), diputar `xs(nama,volume,laju)` lewat kompresor `XM`; volume di `XV`, batas tumpuk di `XB`.
  Kombo: `NAMA_ayun1..3` dan `NAMA_kena1..3` mengikuti `wLangkah()`, nomor 3 = penutup = pilihan pengguna. Tulang: `retak` saat kalah, lalu `pecahSnd(e)` saat pecah (tulang/zombi/zirah). `auman()` = hewan per pendekar.
  v89: volume tulang dinaikkan ±8 dB atas permintaan pengguna ("memuaskan"), sengaja sedikit di atas pukulan penutup; ada pembatas setelah `XM`.
  Kalau berkas belum termuat, suara lama (ElevenLabs/kode) otomatis dipakai. Belum dipilih pengguna, jadi masih lama: auman Naga, elemen, dash, perisai, pulih, auman/hantaman bos, serangan musuh.
- Damage jurus v77 (v76) ke 1 bos, rata-rata jarak 90/150/210: Singa 486 (517), Pegasus 665 (517), Kera 353 (385).
  Ke kerumunan, jumlah 5 jarak: Singa 2204 (1955), Pegasus 1480 (1616), Kera 1546 (1614).
- Ukuran damage pamungkas (v75, seed tetap, 1 bos pjapi / 5 musuh): Naga 480/2240, Beruang 350/1700, Singa 352/1760 (v76),
  Pegasus 370/1342, Kera 288/1390, Cheetah 484/825. Skrip uji: spawn target hp 1e7 lalu `__g.ult()`.
- v90 Bab 1 baru "Desa Lampion" (arena padang rumput, `SCH[1]=null`, bos Jenderal Tengkorak, tidak membuka pendekar); bab lama mundur satu, jumlah bab di `BABN`=7, kunci `STORY` ikut bergeser (`w7` = ending).
  Simpanan lama dipindah sekali lewat `PROG.v`. Kesulitan bab lama dijaga: `pickE(chap-2)`, darah bos memakai `bossLv-1`; bos Bab 1 darahnya x0,7. Cerita mengikuti prolog: Beruang bersembunyi tiga hari di dasar danau.
  Layar depan hanya MAIN, SETTING, UPDATE, KELUAR. Semua setelan di `#setel` (`setTampil`), dibuka juga dari JEDA. Volume `VOL` (musik, efek, cerita; `localStorage.ew_vol`), semua suara lewat `volJalur(k)`:
  JANGAN menyambung suara baru langsung ke `a.destination`. 70 = kekuatan asli musik & efek. Bisu tersimpan di `ew_bisu`.
- v91 peta antar bab (`state='peta'`, `petaMulai/petaTick/drawPeta`, jalur `PTJ`, nama `PTA`, gambar `a/img/peta-*.webp` + `peta_pohon` yang menutupi pendekar di Hutan Rimba), dan pendekar bebas (`BBS`, `bbMulai/bbUpd/drawBB`,
  waktu di `BBT`, memakai gerakan `down`). Dilewati kalau pendekar yang dibebaskan sedang dimainkan. Menambah/menggeser bab = sesuaikan juga `PTJ` dan `PTA`.
- v92 prolog & ending video dari Google Flow (Veo 3.1 Lite, gambar awal = lukisan prolog). `VIDS={pro,end}`, `vidMulai(k)`, `ST.vid` berisi 'pro'/'end'. Di `STORY` ditulis `['V','end']`; halaman sesudahnya (panel `end1`, TAMAT)
  hanya tampil kalau video gagal. Ending 43,8 dtk, lagu `m_win` & narator Didik (satu kalimat) sudah menyatu di video; setelah ending layar selesai memakai musik `mmenu`. sw.js menyimpan kedua video (`simpan`).
  Cerita `w7`: Raja Undead tidak jadi debu, tulangnya menyatu lagi lalu disegel ulang.
  Adegan bebas (`bbFok`, `bbKunci`, `drawFok`, setelan `BBF`): sejak penjara meledak sampai percakapan dimulai, kontrol dikunci, HUD/tombol disembunyikan, kamera mendekat ke pendekar yang bebas, tanaman depan memudar. Jangan isi `P.inv` di sini (pendekar jadi putih).
- v93 pendekar yang bebas menghilang begitu percakapan selesai (`startGo` mengosongkan `BBS`), permintaan pengguna.
- v94 penjara (`pj*`, Petualangan) tidak langsung meledak saat darahnya habis, supaya jurus tidak menutupi adegan: `killE` -> `skrMulai` (`SKR`, waktu di `SKT`): layar menggelap, `skrPotong` membersihkan jurus/efek/musuh dan
  menempatkan pendekar 230 px dari penjara, penjara bergetar & retak (`drawSkr`), lalu `killE` sungguhan -> `boom` -> `BBS`. Fokus kamera & kunci kontrol kini memakai `FK` (hidup sampai `startGo`). Orb dan kotak nyawa tidak digambar selama `FK`.
  Uji jurus lewat tombol (`__g.setKey('sp',true)`), bukan `__g.ult()`.
- v95-96 gambar kelima pendekar di balik jeruji satu layar penuh saat ia berbicara di cerita `bN` (`TWN`, `tawanMuat`, `drawTawan`), dari gambar 16:9 buatan pengguna, WebP lebar 1440. Pendekar tanpa gambar di `TWN` tetap memakai sprite + `rantai`.
  Tulisan menutupi ±40% bawah layar HP, jadi wajah harus di separuh atas gambar; cahaya tambahan jangan kena wajah.
- v97 akhir Raja Undead (`RJ`, waktu `RJT`, tempat berdiri `RJP`): `killE` -> `rjMulai` -> gelap -> meledak & tumbang -> hening -> tertawa, darah terisi lagi, bangkit -> cerita `r7` -> lima pendekar mendarat -> berlutut -> cerita `w7`
  dengan lukisan `KPG` (kamera ke wajah pembicara, `KPX`) -> `['S','']` = TAHAN SERANG (`segelTick`, tidak bisa gagal) -> video segel. `r7`/`w7` berupa FUNGSI karena pembicaranya mengikuti pendekar yang dimainkan. `BABN` tersimpan (`chapWin`) sejak darah habis.
  Raja digambar `drawRj`, tidak ada di `enemies`. Lukisan dirapikan dari hasil ChatGPT (busur Pegasus diperbaiki dengan OpenCV).
- v98 tawa Raja Undead `x_tawa_raja` (diputar saat `RJT.tawa`, 2,5 dtk): dari "Evil Laugh" karya AntumDeluge (CC0, opengameart.org/node/81237), diturunkan 5 semitone + gema. v99: tiga lapis pilihan pengguna (A -5 semitone + B -2 semitone + "Evil Laugh 2" node/129475 pelan). Tanpa berkas ini, tawa buatan kode dipakai.
- v100 bola energi saat mengisi jurus: atlas `a/img/isi_<heroI>` (`ISI`, `isiMuat`, `isiGambar`, dari video pengguna, dipercepat 8x, diwarnai per elemen), hanya milik pendekar yang dimainkan yang dimuat; belum termuat = garis energi lama.
  Semua pendekar berjongkok (`down` bingkai 2) selama `chg`; titik tengah bola per pendekar di `ISX`/`ISY`. Suara `x_isi_energi` (dari berkas pengguna "powerful energy ball", dipas ke 0,93 dtk = `chg.n` 56 tick; mengubah `chg.n` = suara dan atlas dibuat ulang).
  Aura orb memulihkan darah (`PLH`, `pulihAura`): 1,5% darah penuh per detik, paling banyak 15% per orb, berhenti 2 dtk setelah terkena pukulan, tidak terpakai saat darah penuh.
- v101 pendekar yang bebas terlempar MENJAUH dari pemain (`bbMulai`: `x1` di belakang penjara, lalu terseret 26 px), permintaan pengguna. Pemain kini 185 px dari penjara (`skrPotong`); kamera (`fokX`) ke tengah-tengah keduanya sejak `BBT.lutut`.
- v102 visual epic (blok "v102: visual epic" di dekat `TICK`), semua disetujui pengguna lewat video contoh. Tiap adegan menahan permainan:
  `DT` = kedatangan bos (`dtMulai/dtUpd/drawDtB/drawDtN`, waktu `DTT`; Raja bangkit dari tanah, lainnya jatuh; cerita `bN` dimulai SETELAH adegan, bukan lewat setTimeout). `spawnBoss` menunggu jurus selesai.
  `FIN` = pukulan penutup bos berupa siluet (`drawFin`, `FNT` tick), dijalankan `killE` sekali (`e.fin`) sebelum `skrMulai`/`rjMulai`.
  `MT` = pita mata (`drawCut`, waktu `MTT`): mata pendekar -> menyala -> mata arwah hewan menyatu -> baru `chg` (bola energi, `chg.mt`). Gambar `mata_N` & `arwah_N` 1280x853, titik mata di `MTH`/`MTA`
  [tengah x, y, jarak]; gambar arwah berlatar hitam dan ditempel 'screen'. Ganti gambar = ukur ulang titik matanya. Pengguna TIDAK suka versi layar penuh; tinggi pita 148 supaya ikat kepala Kera terlihat.
  `RTK`/`hancur` = lantai retak + bongkahan dari gambar lantai arena. `rimE` = garis tepi musuh per arena (`RIM`). `semakSalin/semakTempel` = semak depan memudar di depan petarung. Jarak antar musuh .35 -> .62.
  Biaya di komputer uji +20-30% saat bertarung; kalau HP tersendat, ringankan `rimE` dan `semakSalin` dulu.
- v103 pukulan penutup bos sesuai senjata (`FN2` = [waktu robek, lama, pose siluet, sisi akhir pendekar], `FNS` = suara per tick, `finPotret`, `finLuka`, `drawFin`), menggantikan `FNT` 46 tick di v102. Lama 128-146 tick.
  Naga tusukan lurus + api di belakang, Beruang tebasan silang X (dua kali lewat), Singa lompat-hantam + badan retak berkeping, Pegasus satu panah pecah lima, Kera tiga pukulan bayangan + sulur tumbuh, Cheetah belah dari atas ke bawah.
  `finLuka` membuat garis luka `l` (`lkGaris`/`lkBulat`, digambar `lkIsi`) dan potongan badan `pc`. Luka yang sama digambar lagi oleh `drawRobek` di penjara yang bergetar (`e.robek`). Setelah adegan `P.x` dipindah ke sisi `FN2[h][3]`.
  Digambar seolah pendekar datang dari kiri, lalu dicermin (`f.d`). Siluet dipotret sekali ke kanvas kecil di gambar pertama, jadi murah.
- v104 cara main (blok "v104: cara main" di dekat `TICK`), disetujui pengguna lewat video:
  `HS`/`HSB` = hindar sempurna. Musuh menahan ancang-ancang (`e.wu`, 17 tick; bos 14), berkilat merah lalu kuning (`serSisa` <= `HSW`). `hsCek` dipanggil `startDash`. Selama `HS` musuh & bos hanya jalan 1 dari 4 tick; pukulan berikutnya = `balas`.
  `FS` = fase bos di 60% dan 30% (`fsUpd`): `ombak` (gelombang tanah `GLB`, harus dilompati) dan `hujanEl` (fase 3, selalu ada celah dua lajur). Selama ganti fase `e.skr=1`.
  `KK`/`PK` = pilih 1 dari 3 kekuatan tiap selesai gelombang di Bertahan (daftar `KP`, maksimal tingkat 3), hilang saat main ulang. `pkKena`/`pkMati` memakai `o.pk` supaya tidak berulang tanpa akhir.
  `MS` = misi tiap bab (`MSN`, `msMulai/msUpd`): 1 lampion, 2 lahar, 3 tugu (tipe musuh `tugu`), 4 badai, 5 kapten (`e.kpt`), 6 petir, 7 kepungan. Bab 1-6 butuh `KLM`=25 musuh, bab 7 `KLP`=40.
  Kalau misi selesai sebelum 25, `m.sl` = habisi sisa pasukan dulu, lalu `m.ok` dan bos datang. `nextBoss` tidak dipakai lagi untuk memanggil bos di Petualangan.
  Lampion & tugu dipotong dari gambar `gate` dan `ar_tanah_props` saat dipakai (`msPotong`). Bos yang tertinggal > 240 px mengejar lebih cepat.
  Pemain otomatis menamatkan semua misi. Arena Bos sudah pernah dibuat contohnya dan DITOLAK pengguna.
- v105: `finSambung()` memotong siluet langsung ke SKR/RJ, meledak `SMB`=16 tick kemudian. Misi lampion, lahar, badai memakai waktu `MSW`=3600 tick (bukan jarak, dash tidak mempercepat).
- v105 misi lampion: `LPI` porsi musuh yang mengincar lampion (.82), `LPD` kerusakan lampion (.2), `LPM`/`LPJ` jumlah musuh dan jeda datang per 20 detik. Ayunan ke lampion juga melukai pendekar di dekatnya; penunjuk arah ada di `drawMsN`.
- v106 warna per momen (blok "v106: warna per momen" sebelum `render()`), disetujui pengguna lewat video: `WG.k` darah <=25% (latar merah; abu-abu di arena `WGA` = api & undead karena sudah merah/gelap), `WG.f` bos fase 3 (latar menggelap), `WG.m` setelah menang sampai peta (senja, kekuatan per arena `WGM`).
  `wgLatar` digambar sebelum tokoh (kuat), `wgAkhir` sesudahnya (tipis), supaya petarung & kilatan serangan tetap jelas. Ikut tombol Cahaya (`chOn`). Biaya nol kalau tidak ada momen; kalau HP tersendat, ringankan lapisan `overlay`/`saturation` dulu.
- Latihan/tutorial hindar sempurna ditawarkan, pemilik memilih tidak memakainya.
- Ide yang sudah dibahas dan sengaja tidak dikerjakan: sprite digambar lewat kode 32×32 (merusak PAKEM);
  alat pemeriksa konsistensi terpisah (sudah tercakup `tools/potong_gerak.py`).
- v107 efek tebasan tambahan (blok "v107" di atas `swing`), disetujui pengguna lewat video. PERMINTAAN PENGGUNA: hanya menambah, efek lama (batu, sulur, es, api, petir, puff) TIDAK BOLEH dihilangkan.
  Digambar `vkDraw` di belakang `drawFx` supaya efek tanah tetap di depan. Gambar `a/img/vk_*.webp` (lembar 4x4, 256 px, sebagian diubah warnanya) dari "Katana & Anime 2D VFX Pack" Tsukasa VFX
  (gratis, boleh komersial, berkas mentah tidak boleh dibagikan sebagai paket aset; jangan masukkan ZIP aslinya ke repo). Dimuat per pendekar oleh `vkMuat` (dipanggil `isiMuat`). Isi: `vkSwing` (kombo), `vkTanah` (hentakan Singa, petir Cheetah), dash, `parry` (hindar sempurna), `vkAura` (Raja Undead).
- v108 penyeimbang Beruang Es: `STAT.imbang[heroI]` = pengali [pukulan, jurus] (Beruang 1.1/1.15, lainnya 1) dan `KOKOH` (pukulan musuh saat kombo darat tidak memutus kombo; darah tetap berkurang, kebal sesaat tetap 60 tick).
  Uji pemain otomatis, v107 -> v108, bab 1-6 (144 laga): menang 86% -> 98%, waktu bos 83 -> 71 dtk; Raja Undead 1/24 -> 10/24 (pendekar lain 8-11, Pegasus 22). Damage 1.25/1.3 + kokoh terlalu kuat (tidak pernah kalah).
- v109 penyeimbang Singa: pukulan x0,72 (`STAT.imbang`), duri tanah penutup kombo 2 -> 1 (`DURI`); jurus, darah, kecepatan, dan efek tetap. Satu ayunan palu 41 (dulu 56), pendekar lain 16-25.
  Uji pemain otomatis v108 -> v109: damage/detik 1 bos 260 -> 174, kerumunan 796 -> 476, waktu bos bab 1-6 42 -> 50 dtk, menang 99% -> 96%, Raja Undead 9/24 -> 10/24.
- v110 penyeimbang Kera (pukulan x1,1, jurus x1,25) dan Cheetah (pukulan x1,03, permintaan pengguna) lewat `STAT.imbang`.
  Uji pemain otomatis v109 -> v110: Kera damage/detik 1 bos 154 -> 173, jurus 1 bos 348 -> 433 dan 5 musuh 1408 -> 1676, waktu bos bab 1-6 72 -> 61 dtk, menang tetap 139/144, Raja Undead 9/24 -> 14/24.
  Cheetah damage/detik 146 -> 151, waktu bos 69 -> 68 dtk, menang 131 -> 133/144, Raja 7 -> 8/24.
- v111 jurus Naga ke BOS x1,3 (`STAT.jurusBos`), kerumunan tetap. Uji: jurus 1 bos 490 -> 644, waktu bos bab 1-6 65 -> 57 dtk, menang 123 -> 129/144, Raja 12 -> 9/24 (selisih kecil, bisa kebetulan). Jurus Pegasus jangan diturunkan.
  Pukulan ke-3 Naga: contoh efek api di tanah DITOLAK pengguna, efek lama (panah datar `naga1`) dipertahankan; yang diminta diganti gerakan badannya supaya tidak menghunjam tanah.
- v112 pukulan ke-3 Naga memakai `META.hero_n.atk3n` (lompat, tarik tombak, tusuk lurus di udara, mendarat), dipilih pengguna lewat video (pilihan B; A = terjangan melayang mirip dash). Waktu, damage, jangkauan, dan efek tetap. `atk3` lama masih ada di atlas dan dipakai siluet `FN2`.
- v113 bar pendekar dari lembar HUD buatan pengguna (mentah di `sumber/hud/`, hasil potong `a/img/hud_N` 989x185): satu kanvas `#hpc` berisi latar celah, isi darah & jurus, bingkai, angka (`hdDraw`, blok "v113" di atas `fbTick`).
  `HDG` = letak celah bar dalam piksel gambar asli; ganti gambar = ukur ulang. Logika lama (`fbSet/fbStep`: jejak kerusakan, partikel, getar) tetap dipakai, `fbDraw` kini hanya untuk bar bos. Nama pendekar tidak ditulis lagi (ada potret).
  Bar bos digeser ke kanan (`body.land #boss`) supaya tidak menimpa bingkai. Ikon kekuatan Bertahan (`drawPK`) selalu di bawah bar: `pkY` dihitung dari ukuran nyata `.bars`.
  Orb darah tetap bisa diambil saat darah DAN perisai penuh (hilang tanpa efek pulih); darah penuh tetapi perisai belum = tetap menambah perisai.
- v114 tulisan DASH tidak terpotong lagi: `.abxy{margin-bottom:9px}` (tombol meluber .09×`--kb` + tulisan 9px di bawahnya).
- v115 gerak lari halus keenam pendekar (blok "v115" di atas `runF`), disetujui pengguna lewat video. `GH` hanya keadaan GAMBAR (diam, mulai, lari, rem, balik): `P.face`/`P.vx` tetap langsung mengikuti tombol, jadi jangan dipakai untuk logika serangan.
  Bingkai lari maju menurut jarak saat kaki menapak (`GHK`, bingkai 3-6 & 12-15; `run2` = paruh kedua tiap tapakan), jadi kaki tidak meluncur. Cheetah memakai irama lama (`GHK` 0) karena sudah pas.
  `GHL` = pengali kecepatan lari (Beruang x1,115, Singa x1,077) supaya langkah tidak terasa berat (keluhan pengguna: 0,8 dtk per putaran terlalu berat; sekarang ±0,63).
  Gerak baru di atlas: `run2`, `mul`, `rem`, `put`, `mpn`, dan `amb` (hanya Beruang, golok pindah ke depan). Menggambar pendekar pakai `ghD()` (arah) dan `ghS()` (skala), bukan `P.face` langsung.
  Atlas dirakit ulang oleh `tools/gerak_v115/panggang.py` dari atlas v114 + gambar pengguna (`J-`/`K-`/`L-` di `sumber/`); ayunan badan sudah menyatu di gambar, jadi JANGAN dijalankan dua kali di atas atlas v115.
- v116 (disetujui pengguna lewat video): terbang, aura, dan dua bos.
  Terbang: gerak `lyg` (0-1 naik, 2-3 melayang, 4-5 turun) dan `dtb` (dash) di atlas `hero_*`, dari `sumber/*/M-terbang.png`; dirakit `tools/gerak_v115/pasangterbang.py`. Hanya gambar: tinggi lompat, jarak dash, dan damage tetap. `jump`/`dash` lama masih dipakai `atk3n`, `FN2`, jongkok awal, dan mendarat.
  Aura: `AUS[heroI]` menyamakan tinggi gambar aura (Singa/Pegasus/Kera/Cheetah dulu hanya setinggi dada).
  Jenderal (`boss`): efek hitam bertepi api biru, warnanya diambil dari api mata/bahunya (rona 205; JANGAN mirip air Beruang, rona 187). `jenAyun` (3 macam bergantian), `jenHantam`, `jenApi`; gambar `vk_jen1/jen2/jen3/jenx/jenapi` dari paket Katana + lidah api buatan (`tools/efek_v116/biru.py`), dimuat hanya di Bab 1 & Bertahan.
  Atlas `jx` = salinan `fx_0` yang dihitamkan, dibuat `jenAtlas()` saat pertama dipakai (dipanggil dari `efx`). Jangkauan ayunan Jenderal 120 -> 165 (permintaan pengguna). Efek `vks` dengan `blk` digambar di belakang petarung oleh `vkAura`.
  Raja (`raja`): jurus Gerhana Arwah (`GRH`, waktu `GRT`, `grhMulai/grhUpd/grhLatar/grhLubang`), mulai fase 2, jeda 15 dtk (fase 3: 11 dtk). Tidak pernah bersamaan dengan `ombak`/`hujanEl`. Hanya boleh ada SATU lubang hitam di layar (keluhan pengguna). Kamera ditahan di antara pendekar dan lubang selama jurus.
  Uji pemain otomatis: Raja dengan jurus 33/36 menang (63 dtk), tanpa jurus 33/36 (56 dtk). Jenderal v115 30/30 (33 dtk) -> 29/30 (35 dtk).
- v117 (semua disetujui pengguna lewat video): kedua bos 32-bit, efek keliling bos, siluet penutup, kombo.
  Atlas `boss`/`raja` kini 2x (`hd:2`) dari 12 pose per bos (`sumber/bos-jenderal`, `sumber/bos-raja`), dirakit `tools/bos_v117/potong.py` lalu `rakit.py` (napas, condong, ayunan kain lewat pelengkungan gambar; hasil di /tmp/ew, dipasang sebagai WebP kualitas 93).
  Jalan 8 gambar mengikuti jarak (`bosLangkah`). Raja punya gerak `cast` (dipakai Gerhana Arwah). Atlas bos TIDAK disalin utuh jadi putih/gelap (boros memori): kilat putih, es, dan bayangan cerita lewat `drawFT`. Peluru tengkorak = gambar `tkr`.
  Cakaran Raja = `rajaCakar` (`vk_cakar`, buatan sendiri `cakar.py`). Efek keliling badan = `bosLingkar(e,dep)` (0 belakang, 1 depan): api hitam bertepi biru di kaki Jenderal sampai lutut (`vk_jenkaki`) dan sulur melilit Raja (`vk_rajalilit`);
  `vk_jenapi` (semburan serangan) kini api, bukan sulur. Bentuk api diadaptasi dari "Shadow flames" pixelfx (MIT), dibuat `apisulur.py`. Hitam harus dominan, biru hanya tepi luar.
  Siluet penutup (`drawFin`): Beruang lompat-tebas ke bawah dua kali berlawanan arah (total 140 tick), silang & luka Naga ditipiskan, retakan Singa 12 utama + cabang + sambungan yang menjalar.
  PERMINTAAN PENGGUNA: bekas serangan tidak boleh keluar dari siluet musuh -> semua lewat `topeng(isi,bentuk)`; berlaku juga untuk `drawRobek`. Efek bekas baru di `drawFin` wajib dibungkus `sil(()=>{...})`. `ctx` kini `let` karena `topeng` menukarnya sementara.
  Kombo "Arwah Bangun" (`KB`, `kbKena/kbHabis/kbTick/drawKB`), menggantikan tulisan `#combo`: lingkaran kuas = sisa waktu, arwah hewan pendekar terbangun bertahap di 2/5/10/20/35/50 hit (`KBL`,`KBN`), hiasan per elemen (`kbHias`), cap merah di akhir, angka terbelah kalau kena serang, rekor di `ew_kombo`.
  Versi universal "Enam Elemen" sudah dibuat lalu DITOLAK pengguna (`tools/bos_v117/kombo_universal.py`). Hanya gambar & bunyi: damage, skor, aturan kombo tetap.
  Beban komputer uji: Jenderal kurang lebih sama dengan v116, Raja diam ±21 -> 28 ms, kombo tingkat akhir +2-4 ms. Kalau HP tersendat: kurangi `vk_aura` Raja dulu, lalu `kbHias`.
  Saat merekam video uji jangan isi `P.inv` terus-menerus: pendekar kebal digambar berkedip sehingga tampak putih.
  (7 musuh biasa 32-bit selesai di v123.)
- v118 adegan TAHAN SERANG baru "Segel Langit" (disetujui pengguna lewat video), menggantikan lukisan `KPG` HANYA di halaman `['S','']` (lukisan tetap dipakai di percakapan `w7`).
  `segelTick`: lama tahan `SGL`=200 tick, penutup menurut `SGF` (satu = segel menyatu, jatuh = tiang cahaya, turun, cap = mengunci di tanah, habis -> video ending). `drawSegel`: kamera mundur (`Z` 1 -> .74, latar tidak ikut mengecil),
  sinar partikel per elemen LURUS menuju SATU titik `yT` = pusat cincin merah (cincin teratas, `Yr(0)`), digambar di belakang tokoh supaya wajah tidak tertutup. Permintaan pengguna: jangan garis-garis tipis, jangan melengkung, jangan tegak lurus, segel jauh di atas kepala Raja.
  Gambar: `segel` (6 segel + Segel Langit, `SGI`) dan `segelfx` (partikel, `SFI`, dipakai `sfT`/`sfG`/`sfTiang`), dimuat saat adegan dimulai (`segelMuat`). Dibuat `tools/segel_v118/segel.py` & `partikel.py`.
  Lisensi di `a/LISENSI-segel.md`: kredit "CELESTIAL JUDGMENT — Dotmoss" WAJIB tetap ada di SETTING. Partikel Kenney CC0. Beban komputer uji 20-24 ms/gambar; kalau HP tersendat kurangi `N`=34 (partikel per sinar).
- v119 lompat & mendarat (blok "v119: lompat & mendarat berbobot" -> `LJ`, `ljTick/ljNaik/ljDebu/ljDarat/drawCinc`), disetujui pengguna lewat video. Hanya gambar: `P.y`, waktu, dan tombol tetap sama.
  Ancang-ancang: gambar menapak & jongkok `LJA`=4 tick lalu mengejar posisi asli `LJK`=5 tick (`ljNaik`, `P.y` digeser sementara di pembungkus `render()` -> `render0()`). Awan debu `dust` dengan `p:1` (gambar `awan()`), cincin `cinc` warna elemen, bobot per pendekar `LJB`.
  PERMINTAAN PENGGUNA: tanpa ghost, tanpa getar kamera, memanjang/gepeng JANGAN ditambah (cukup yang sudah ada), dan kepulan mendarat berwarna debu biasa (`fx_debu`), bukan warna elemen. `__g.LJ.on=0` = cara lama untuk membandingkan.
  Skrip di `tools/lompat_v119/`: `pasang.py` (sudah dijalankan, JANGAN diulang), `rec.py` perekam, `uji.py` pembanding gerak.
- v120 panah Pegasus dari gambar pengguna (`panah_p`, mentah di `sumber/pegasus-panah/`, dibersihkan `tools/panah_v120/potong.py`), disetujui lewat video. Digambar `panahP(z)` di `drawShots` (ujung tetap di x=+14, `PNH`=48 panjang, panah besar x1,35) dan `panahS()` (siluet putih) di `drawFin`.
  Hanya gambar: damage, jangkauan, waktu kena sama. Panah jurus (`jr_p` `panah`, cahaya biru) dan panah yang dipegang di sprite sengaja tetap. `ARW` lama = cadangan kalau gambar belum termuat.
- v121 kapak Cheetah sesuai pakem senjata, disetujui pengguna lewat video. Kepala kapak di 14 gambar serangan (`atk1` 0,1,3,4 · `atk2` 0,1,4 · `atk3` 0-5 · `plunge` 1-4) diganti potongan `pakem/senjata/potongan/6-kapak.png`, dan kapak lempar (`jr_c` `kapak`) memakai kapak pakem utuh.
  Bilah besar SELALU di sisi searah jarum jam dari arah kapak. Hanya gambar: gerakan, waktu, damage tetap. Skrip `tools/kapak_v121/kapak.py` dan `lempar.py` sudah dijalankan, JANGAN diulang di atas atlas v121.
- v122 jurus menengah keenam pendekar (blok "v122: jurus menengah", `J2`, angka di `J2D`), disetujui pengguna lewat video. Cara: TAHAN SERANG `J2D.tahan`=20 tick, memakai `J2D.en`=50 dari bar jurus, jeda 150 tick (pilihan pengguna).
  0 Naga Menjulang, 1 Cangkang Es, 2 Cincin Batu, 3 Mata Badai, 4 Perisai Tongkat, 5 Sambaran Berantai (`j2Naga`, `j2Beruang`, `j2Singa`, `j2Pegasus`, `j2Kera`, `j2Cheetah`). Cangkang Es & Perisai Tongkat: lepas tombol = penutup lebih cepat.
  `P.st='j2'`, `updP` menyerahkan ke `j2Upd`; kena pukul tidak memutus jurus (`j2Pukul` = ditahan/dipantulkan, `kebal` = pengali luka). JANGAN menaikkan `kebal`: tanpa perlindungan, pendekar yang sering memakai jurus justru jauh lebih sering kalah (Singa 54 -> 12 dari 64 lawan Raja).
  Gambar: `j2Blk0` (belakang musuh), `j2Blk` (belakang pendekar), `j2Dpn` (depan), efek pixelfx sendiri `j2Pfx` maksimal `J2N`=3 (terpisah dari `booms`), batu Singa `j2Batu`, dihangatkan `j2Hangat`. Musuh beku dengan `e.es` digambar `j2Blok`. Tongkat = `tongkat` dari pakem senjata, pose `META.hero_k.kput`.
  Penanda: garis di bar jurus (separuh), cincin `j2Isi` saat tombol ditahan, tulisan BUTUH SETENGAH BAR.
  Uji pemain otomatis tanpa -> sering memakai jurus (48 laga bos bab 1-6, 100 laga Raja): waktu bos Naga 57->50, Beruang 68->56, Singa 48->41, Pegasus 59->62, Kera 59->51, Cheetah 68->56 dtk; menang Raja 56->59, 56->58, 85->74, 99->69, 57->62, 34->31.
  Alat ukur di `tools/jurus_v122/` (baca `buat_uji.py`). Beban komputer uji: rata-rata +0-3 ms/gambar. Kartu kekuatan Bertahan tidak macet lagi kalau sisa pilihannya kurang dari dua (`kkPilih`).
- v123 delapan musuh biasa 32-bit, disetujui pengguna lewat video: `skel` Prajurit Tengkorak, `elit` Pasukan Elite Tengkorak (BARU), `zomb`, `monk`, `dog` Anjing Undead, `mage`, `arch`, `gen` = **Kapten Undead** (pengguna mengganti nama "Jenderal Undead").
  Blok "delapan musuh 32-bit" (`M8`): `m8Langkah` (12 gambar jalan mengikuti jarak), `m8Ayun` (10 gambar `atk2`), `m8Efek`, `m8Pecah/m8Keping/m8Gambar` (12 kepingan per musuh, bunyi jatuh per bahan), `m8Bara`. Surai & ekor anjing = API: padam saat kalah, tidak ikut jadi kepingan (permintaan pengguna).
  Angka tujuh musuh lama di `ET` TETAP; `META[k].atk` hanya menentukan lama serangan (jumlah gambar x `fd`), jangan dihapus. Atlas 2x TIDAK disalin untuk putih/merah elite/garis tepi: diwarnai per gambar (`drawFT`, `m8Tepi`) supaya hemat memori.
  Pasukan Elite: muncul jarang di kerumunan (`pickE` lv>=5) dan berdua sebagai pengawal sebelum bos bab 2-7 (`m8Kawal`, `m.pg`, darah x1,6, bos menunggu keduanya kalah, menjatuhkan 1 kotak nyawa). Uji pemain otomatis: pengawal habis 7-10 dtk hampir tanpa luka, kerumunan lv5 setara lv4.
  Suara `x_m_*` (`M8S`, racikan kode + paket CC0 `game-sound-effects`). Beban gambar komputer uji: 7 musuh 21 (v122) -> 16 ms. Belum diukur di HP; kalau tersendat ringankan `m8Tepi` dulu.
  Sumber di `sumber/musuh-32bit/`, skrip `tools/musuh_v123/` (urutan potong -> jadi -> suara -> pasang; `pasang.py` JANGAN diulang). Lari anjing diganti di v124.
  (5 penjara 32-bit selesai di v125.) Berikutnya: sistem level/aura, musuh tambahan.
- v124 (disetujui pengguna lewat video; gambar buatan pengguna di `sumber/musuh-32bit/dog-lari`, `sumber/kekuatan/`, `sumber/tombol/`, skrip `tools/kekuatan_v124/`, `pasang.py` JANGAN diulang):
  Lari Anjing Undead dari 6 pose (`walk` 12 gambar, tiap pose dua kali dengan putaran & tinggi sedikit beda), `M8.dog.a`=.22. Kaki belakang mendarat di gambar 2, depan di gambar 8 (bunyi + debu). Kecepatan anjing TETAP, jadi langkah sedikit meluncur.
  Logo 10 kekuatan `KLG`/`kLogo` (5x2 @192, urutan = `KP`; menambah kekuatan = menambah logo), bintang level `KBT`/`kBintang` [menyala, kosong] menggantikan kotak putih (`drawPK`) dan titik di kartu (`drawKK`). `kIkon` lama = cadangan kalau gambar belum termuat.
  Tombol layar baru `tmb_*` (berkas, bukan base64 lagi), 80% tembus pandang dan penuh saat ditekan. Tombol BAWAH dihapus atas permintaan pengguna (jarang terpakai); hantaman = serangan ketiga di udara, keyboard S masih berfungsi.
- v125 (disetujui pengguna lewat video; sumber `sumber/penjara-32bit/`, `sumber/siluet/`, skrip `tools/penjara_v125/`: `rig.py` -> `jadi.py` -> `pasang.py`, JANGAN diulang):
  Lima penjara 32-bit mengikuti bentuk di prolog, SATU tangan (pilihan pengguna). Atlas `pj*` `hd:2`: `idle`/`walk` 8, `sweep2`/`smash2` 12, `hurt` 3, `teb` (sabetan), `k_*` (kepingan). `sweep`/`smash` 6 gambar hanya menentukan lama serangan, jangan dihapus.
  `PJ`, `pjGerak` (roda menurut jarak), `pjEfek` (cahaya kurungan, percikan `PJW`, sabetan), kepingan lewat `m8Pecah` dengan `blk` = digambar di belakang pendekar yang bebas. Angka `ET` tetap.
  Siluet `sil_*` (`SLM/SLS/SLI`, `silMuat` saat `spawnBoss`): [utuh, terpukul], 4 px per satuan. Jenderal & Raja dari gambar pengguna; penjara dari rangka, jeruji/tawanan/mulut/roda berlubang. Luka tombak, golok, panah kini licin (`lkSabet`).
  Bekas tebasan dari gambar pengguna SUDAH DICOBA lalu DITOLAK pengguna (lebih suka buatan kode); versinya di `pasang_dengan_luka.py`.
  Kanvas `#c` kini `image-rendering:auto` (dulu crisp-edges, bergerigi di pembesaran 1,5x). Resolusi turun (`SS`=1) saat berat kini dicoba kembali setelah lancar 8/16/24 detik, paling banyak 3 kali (`ssN`, `ssT`).
  Di HP pengguna v125 lancar.
- v126 cuaca (blok "v126: cuaca" sebelum `render()`), disetujui pengguna lewat video. Hanya gambar & suara: damage, lari, dan kesulitan tetap.
  `CU` = keadaan sekarang, `CUJ` = tujuan: p partikel arena (bara, salju, pasir, angin), g mendung, f kabut, r hujan, b badai kilat, n malam, s senja. Jadwal per arena di `CUB` [kemajuan, cuaca]: Petualangan memakai `msMaju()` (tidak pernah mundur),
  Bertahan memakai gelombang 1-5 tiap arena; setelah bos kalah cuaca reda (malam tetap malam). Bab baru/arena baru = tambah `CUB`, warna kabut `CUK`, warna mendung `CUGW`.
  Urutan gambar: `cuLangit` (setelah langit), `cuSela` (kabut di antara bangunan), `cuLatar` (satu lapis warna + `cuMalam` bulan/lampu + hujan), `cuTokoh` (siluet saat kilat), `cuLantai` (percikan, kunang-kunang), `cuDepan`.
  Kabut Desa Lampion sengaja tebal (permintaan pengguna), tetapi lapisan depan tokoh tipis. Hujan/pasir = ubin yang digeser (`cuUbin`, `cuTabur`), JANGAN diputar/dimiringkan lewat transform dan jangan pakai campuran 'saturation': beratnya dua kali lipat.
  Lampu dicari otomatis dari piksel hangat (`cuLampu`), jadi ganti gambar arena tidak perlu menandai lampu. Langit Es, Petir, Undead, dan padang dilukis malam, jadi tidak bisa dibuat siang tanpa gambar baru.
  Tombol `cuBtn` di SETTING (`localStorage.ew_cuaca`: 2 penuh, 1 ringan, 0 mati). `cuJaga` menurunkan `cuT` kalau rata-rata >22,5 ms/gambar, sebelum resolusi (`SS`) dan cahaya (`chJaga`) ikut turun; 7 detik pertama arena tidak dinilai; dicoba naik lagi setelah lancar 12 dan 24 detik (`cuN`, `cuY`), dan kembali penuh di arena berikutnya.
  Beban komputer uji 17-24 -> 23-36 ms/gambar, gerimis berkabut 42. Suara `cu_*` dari paket CC0 `game-sound-effects`. Alat rekam & uji di `tools/cuaca_v126/`; untuk uji manual isi `__g.CU.uji=1` lalu ubah `__g.CUJ`.
- v127 kombo di badan pendekar (blok "v127: kombo di badan pendekar", `KO`) dan orb (`OJ`), disetujui pengguna. Kombo HANYA tampilan (pilihan pengguna): damage, lari, dan bar tetap.
  Tahap = `KB.lv`: 2 tepi bercahaya, 5 senjata menyala + jejak (`koSil(...,1)` = hanya bagian terang gambar), 10 serpihan elemen (`koKeping`), 20 lidah aura + jejak kaki (`KO.kaki`), 35 satu after image, 50 tiga after image (`koBayang`).
  After image = gerakan pendekar 7/14/21 tick sebelumnya (`KOH`), menyatu ke badan saat diam (`koM`), ikut melompat, saat menyerang selalu di belakang badan, digambar di belakang musuh. Hewan besar & kepala hewan di belakang pendekar DITOLAK pengguna.
  Urutan gambar: `koArwah` (belakang musuh), `koBlk` (tepat di belakang pendekar), `koDpn` (depan). Resolusi rendah (`SS`=1) = garis tepi after image tidak digambar. Beban komputer uji +2-5 ms di tahap tertinggi.
  Orb: kalau lebih dari `OJ.mulai`=300 dari pendekar, terbang menyusul sampai `OJ.henti`=150 (`orbSusul`), tetap harus didatangi. Petunjuk arah di atas kepala (`orbTunjuk`), tulisan "ORB" lama dihapus. Teleport ke orb ditimbang dan tidak dipakai.
  Uji pemain otomatis (mengambil orb yang terlihat), tanpa -> dengan pengejaran: bos bab 1-6 286/288 -> 288/288, Raja 209/240 -> 211/240.
- v128 suara musuh kalah kembali ke pilihan pengguna (v88): `pecahSnd` = `x_zombi` untuk zombie, `x_tulang` volume PENUH untuk semua musuh lain (jangan dipelankan, pengguna menyukainya keras). Bunyi kepingan jatuh musuh biasa DITOLAK pengguna; di `m8Keping` hanya penjara (`b.blk`) yang berbunyi.
  Zombie: semua suara `x_m_zomb_*` (jalan, siap, serang, sakit) dihapus karena tidak disukai. Satu-satunya tambahan: `x_m_ambruk`, sekali saat `k_badan` menyentuh tanah (rekaman `mud_19` dari "25 CC0 mud sfx", CC0), dipilih pengguna dari enam contoh.
  Alat pembanding di `tools/suara_v128/`. Ganti suara yang sudah dipilih pengguna = tanyakan dulu secara terpisah.
- v129 hewan arena dan dua suasana warna, keduanya disetujui pengguna.
  Hewan (blok "v129: hewan arena", `HW`, daftar per arena di `HWA` & `HWB`): seluruhnya digambar kode (`hwSpr`, 2 piksel = 1 satuan), tanpa berkas gambar. Hanya hiasan: tidak bisa dipukul, memakai `Math.random` sendiri, bergerak hanya saat `state==='play'`.
  Jauh: angsa V terbalik, gagak, kelelawar (`hwJauh`), elang & bangau (`hwLangit2`). Lantai: pipit, katak, kucing, kelinci, kadal, salamander. Bertengger di lapisan latar: tupai, burung hantu, gagak, laba-laba (`hwLapis`, tinggi dicari otomatis `hwAtas`; kalau gambar `props`/`land` diganti, cek lagi kolom x di `HWB` dan jalur tupai `HWJ`).
  Hujan: kupu-kupu hilang, kucing lari, katak dua kali lipat. Hewan arwah pendekar (kera, beruang, singa, naga, cheetah, pegasus) sengaja TIDAK dipakai. Kalau pengguna merasa kekecilan di HP: hewan lantai boleh diperbesar 20-25%.
  Suasana (blok "v129: dua suasana warna", `WS`): 0 dominan = warna lama, 1 alami = gambar `al_*` + warna kabut/cahaya/mendung/tepi di `WSC`. Permintaan pengguna: keduanya disimpan dan bergantian seperti cuaca. Undead hanya satu.
  `wsMasuk(k)` dipanggil SEBELUM `setScene` (startGame, nextChap, endWave): kunjungan pertama diundi, berikutnya kebalikan yang terakhir (`ew_warna_t`). Tidak pernah berganti di tengah pertarungan. Tombol `wsBtn` di SETTING: ACAK/ALAMI/DOMINAN (`ew_warna`), berlaku saat masuk arena berikutnya.
  Gambar alami dibuat `tools/suasana_v129/alami.py` dari gambar lama; kalau gambar arena diganti, jalankan lagi supaya pasangannya ikut. Peta gerak `w_*` dipakai bersama, jadi ukurannya harus sama.
  Uji: `uji_bab.py` (7 bab x 2 suasana), `uji_cuaca_bos.py`, `beban.py` (sama dengan v128). Di Playwright pakai `service_workers='block'`, kalau tidak gambar arena diambil dari cache.
- Cahaya serangan yang menyinari musuh (Jan 2027) sudah dibuat contohnya dan TIDAK dipakai (kata pengguna tidak jauh berbeda).
