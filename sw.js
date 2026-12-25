const CACHE = 'ew-v101';
// aset game (nama file berisi sidik isi) disimpan di cache tetap; rilis baru hanya mengunduh file yang berubah
const ACACHE = 'ew-aset';
// video prolog & ending: disimpan terpisah supaya tidak diunduh ulang tiap rilis (nama file berisi sidik isi)
const VCACHE = 'ew-video';
let vidJalan = false;
async function video(req) {
  const c = await caches.open(VCACHE), url = req.url.split('?')[0], rg = /bytes=(\d+)-(\d*)/.exec(req.headers.get('range') || '');
  const a = rg ? +rg[1] : 0, ada = await c.match(url);
  if (ada) {
    const b = await ada.blob(), z = rg && rg[2] ? Math.min(+rg[2], b.size - 1) : b.size - 1;
    if (!rg) return new Response(b, { headers: { 'Content-Type': 'video/mp4', 'Content-Length': b.size, 'Accept-Ranges': 'bytes' } });
    return new Response(b.slice(a, z + 1), { status: 206, headers: { 'Content-Type': 'video/mp4', 'Content-Length': z - a + 1, 'Content-Range': `bytes ${a}-${z}/${b.size}`, 'Accept-Ranges': 'bytes' } });
  }
  return fetch(req);
}
// dipanggil halaman setelah prolog selesai ditonton: simpan utuh untuk pemutaran berikutnya
async function simpanVideo(url, simpan) {
  if (vidJalan) return; vidJalan = true;
  try {
    const c = await caches.open(VCACHE);
    if (!(await c.match(url))) { const r = await fetch(url); if (r.status === 200) await c.put(url, r); }
    for (const k of await c.keys()) if (k.url !== url && !simpan.includes(k.url)) await c.delete(k);
  } catch (e) {} vidJalan = false;
}
self.addEventListener('message', e => { if (e.data && e.data.video) { const u = f => new URL(f, self.registration.scope).href; e.waitUntil(simpanVideo(u(e.data.video), (e.data.simpan || []).map(u))); } });
const FILES = ['./', 'index.html', 'manifest.webmanifest', 'a/pixelfx/core/act.js', 'a/pixelfx/core/actor.js', 'a/pixelfx/core/chain.js', 'a/pixelfx/core/color.js', 'a/pixelfx/core/font.js', 'a/pixelfx/core/fx.js', 'a/pixelfx/core/index.js', 'a/pixelfx/core/math.js', 'a/pixelfx/core/painter.js', 'a/pixelfx/core/particles.js', 'a/pixelfx/core/poses.js', 'a/pixelfx/core/rig.js', 'a/pixelfx/core/scene.js', 'a/pixelfx/core/shapes.js', 'a/pixelfx/core/sim.js', 'a/pixelfx/fx/explosions/_lib.js', 'a/pixelfx/fx/explosions/big-explosion.js', 'a/pixelfx/fx/fire/_lib.js', 'a/pixelfx/fx/fire/flame-pillar.js', 'a/pixelfx/fx/ice/_lib.js', 'a/pixelfx/fx/ice/ice-spikes.js', 'a/pixelfx/fx/lightning/_lib.js', 'a/pixelfx/fx/lightning/lightning-strike.js', 'a/pixelfx/fx/nature/_lib.js', 'a/pixelfx/fx/nature/earth-spike.js', 'a/pixelfx/fx/nature/thorns.js', 'a/pixelfx/fx/nature/tornado.js', 'a/pixelfx/fx/shadow/_lib.js', 'a/pixelfx/fx/shadow/dark-explosion.js', 'a/pixelfx/pfx.js', 'ikon-192.png', 'ikon-512.png', 'ikon-putih-512.png', 'ikon-apple-180.png'];
const ASSETS = /*ASET*/["a/img/ar_angin_br-41cafda0.webp", "a/img/ar_angin_far-f968b70c.webp", "a/img/ar_angin_fg-d9fa717f.webp", "a/img/ar_angin_floor-cee8cf0a.webp", "a/img/ar_angin_land-c5fd27e1.webp", "a/img/ar_angin_near-af1d0ad8.webp", "a/img/ar_angin_props-05f57b0c.webp", "a/img/ar_angin_sky-32f6e2de.webp", "a/img/ar_angin_wfg-43fe84c2.webp", "a/img/ar_angin_wland-65c01d2f.webp", "a/img/ar_angin_wprops-195435c6.webp", "a/img/ar_api_br-402d103f.webp", "a/img/ar_api_far-f0ecc6fb.webp", "a/img/ar_api_fg-ffb8d10b.webp", "a/img/ar_api_floor-f2fb5011.webp", "a/img/ar_api_land-ec330d68.webp", "a/img/ar_api_near-058ed539.webp", "a/img/ar_api_props-853fba5c.webp", "a/img/ar_api_sky-6b750a4c.webp", "a/img/ar_api_wfg-9b4f6295.webp", "a/img/ar_api_wland-7786da68.webp", "a/img/ar_api_wprops-5b1be238.webp", "a/img/ar_es_br-5c4cab7f.webp", "a/img/ar_es_far-ca23a487.webp", "a/img/ar_es_fg-eabd1c4d.webp", "a/img/ar_es_floor-084e9962.webp", "a/img/ar_es_land-185d7092.webp", "a/img/ar_es_near-51c98636.webp", "a/img/ar_es_props-52219de4.webp", "a/img/ar_es_sky-056b0d22.webp", "a/img/ar_es_wfg-cb4b18d5.webp", "a/img/ar_es_wland-d5863749.webp", "a/img/ar_es_wprops-867e3c86.webp", "a/img/ar_kayu_br-012ccc97.webp", "a/img/ar_kayu_far-7d57c75f.webp", "a/img/ar_kayu_fg-727debf0.webp", "a/img/ar_kayu_floor-a91580c9.webp", "a/img/ar_kayu_land-ce5fd2c4.webp", "a/img/ar_kayu_near-7dc6d5ad.webp", "a/img/ar_kayu_props-100e81f5.webp", "a/img/ar_kayu_sky-f4079505.webp", "a/img/ar_kayu_wfg-01840053.webp", "a/img/ar_kayu_wland-900917de.webp", "a/img/ar_kayu_wprops-7016e6b1.webp", "a/img/ar_padang_wfg-177b57b2.webp", "a/img/ar_padang_wgate-1dd363d2.webp", "a/img/ar_padang_wtemple-689d8e85.webp", "a/img/ar_petir_br-dae41f53.webp", "a/img/ar_petir_far-3f8817e3.webp", "a/img/ar_petir_fg-2fde7b8e.webp", "a/img/ar_petir_floor-69f35833.webp", "a/img/ar_petir_land-c8a6f79e.webp", "a/img/ar_petir_near-5d3c83d8.webp", "a/img/ar_petir_props-f26f9592.webp", "a/img/ar_petir_sky-feb6b276.webp", "a/img/ar_petir_wfg-92f96aee.webp", "a/img/ar_petir_wland-32d69330.webp", "a/img/ar_petir_wprops-651d2365.webp", "a/img/ar_tanah_far-701b750d.webp", "a/img/ar_tanah_fg-8424a69f.webp", "a/img/ar_tanah_floor-5d420df4.webp", "a/img/ar_tanah_land-fb339a56.webp", "a/img/ar_tanah_near-2c02ff6b.webp", "a/img/ar_tanah_props-fb89ced2.webp", "a/img/ar_tanah_sky-eda5cca9.webp", "a/img/ar_tanah_wfg-6eb82226.webp", "a/img/ar_tanah_wland-582040bb.webp", "a/img/ar_tanah_wprops-bc5da610.webp", "a/img/ar_undead_br-18862218.webp", "a/img/ar_undead_far-11a74d04.webp", "a/img/ar_undead_fg-9b558845.webp", "a/img/ar_undead_land-580fbff7.webp", "a/img/ar_undead_mid-cb8c66e8.webp", "a/img/ar_undead_near-e3c76abb.webp", "a/img/ar_undead_props-4e72cd8d.webp", "a/img/ar_undead_sky-dfd9790d.webp", "a/img/ar_undead_wfg-c2ba953d.webp", "a/img/ar_undead_wland-559073ae.webp", "a/img/ar_undead_wprops-6e8ca8e0.webp", "a/img/arch-642655c4.webp", "a/img/boss-b7a3fa6d.webp", "a/img/crit-d72c6ce7.webp", "a/img/dnum-bffdc955.webp", "a/img/dog-4f653c40.webp", "a/img/f_angin-c32d07bb.webp", "a/img/f_api-4454b4da.webp", "a/img/f_es-16e7ffd3.webp", "a/img/f_kayu-1ae1e1f9.webp", "a/img/f_petir-ee47ebf0.webp", "a/img/f_tanah-41fa690f.webp", "a/img/f_undead-02f36c23.webp", "a/img/fg-3d223d34.webp", "a/img/fx-7fa6be25.webp", "a/img/fx_a-bdb9e4ce.webp", "a/img/fx_b-76c7ca4c.webp", "a/img/fx_c-10771570.webp", "a/img/fx_k-94f3dc11.webp", "a/img/fx_n-a7adfed9.webp", "a/img/fx_p-fa0d8741.webp", "a/img/fx_s-f3f24fe7.webp", "a/img/gate-9e3f98b5.webp", "a/img/gen-cb8ce27f.webp", "a/img/ground-71701a21.webp", "a/img/gul-2b53b8db.webp", "a/img/ham-ff10c9ef.webp", "a/img/hero-964acb25.webp", "a/img/hero_a-1490cda0.webp", "a/img/hero_c-c2f873f7.webp", "a/img/hero_k-ad7fe5c9.webp", "a/img/hero_kr-b1205d93.webp", "a/img/hero_n-15d1e3b6.webp", "a/img/hero_p-4f11f181.webp", "a/img/hero_pr-40d7f468.webp", "a/img/hero_s-075710b1.webp", "a/img/isi_0-57bd8caf.webp", "a/img/isi_1-81b1bda1.webp", "a/img/isi_2-d8b0b4bd.webp", "a/img/isi_3-3118c944.webp", "a/img/isi_4-b841b53b.webp", "a/img/isi_5-12740769.webp", "a/img/jr_a-59bf9589.webp", "a/img/jr_c-ecdaca29.webp", "a/img/jr_k-317c268c.webp", "a/img/jr_n-da1c9508.webp", "a/img/jr_p-513f0701.webp", "a/img/jr_s-67a7071a.webp", "a/img/kepung-6a004017.webp", "a/img/logo-72259917.webp", "a/img/logofx-ca9b144b.webp", "a/img/mage-13e62056.webp", "a/img/monk-e177ba00.webp", "a/img/mtnA-5805f233.webp", "a/img/mtnB-e5fe4484.webp", "a/img/peta-0129fa0c.webp", "a/img/peta_pohon-01d2991b.webp", "a/img/pjangin-ecd36375.webp", "a/img/pjapi-5ffc544a.webp", "a/img/pjkayu-d2379626.webp", "a/img/pjpetir-7cd04c1c.webp", "a/img/pjtanah-31cee90e.webp", "a/img/raja-6ea3debc.webp", "a/img/skel-e6815b93.webp", "a/img/sky-6d75177a.webp", "a/img/tawan_0-1bd3a6ca.webp", "a/img/tawan_2-e4cbcc6d.webp", "a/img/tawan_3-14be73eb.webp", "a/img/tawan_4-4e2d41ab.webp", "a/img/tawan_5-160352ed.webp", "a/img/temple-66663834.webp", "a/img/zomb-9dd71ecc.webp", "a/snd/bgm-c5a595c5.mp3", "a/snd/mmenu-bf800a6c.mp3", "a/snd/msel-cb491d19.mp3", "a/snd/s01-1eadcd5e.mp3", "a/snd/s02-6a10d22e.mp3", "a/snd/s03-d95b602a.mp3", "a/snd/s04-bfce4a8c.mp3", "a/snd/s05-cd6230fc.mp3", "a/snd/s06-25d4ba8c.mp3", "a/snd/s07-0875fc2f.mp3", "a/snd/s08-d5c9469f.mp3", "a/snd/s09-f13df486.mp3", "a/snd/s10-080c3923.mp3", "a/snd/s11-c661330d.mp3", "a/snd/s12-b0fafc84.mp3", "a/snd/s13-920aba64.mp3", "a/snd/s14-c270d152.mp3", "a/snd/s15-97e7b37c.mp3", "a/snd/s16-70043d94.mp3", "a/snd/s17-eccc9019.mp3", "a/snd/s18-b15e57ca.mp3", "a/snd/s19-a79e1b7c.mp3", "a/snd/s20-1121312a.mp3", "a/snd/x_auman_beruang-0a871c8f.mp3", "a/snd/x_auman_cheetah-8f1713a8.mp3", "a/snd/x_auman_singa-1e1e4a62.mp3", "a/snd/x_aura-13b99bf0.mp3", "a/snd/x_beruang_ayun1-28402790.mp3", "a/snd/x_beruang_ayun2-003f272f.mp3", "a/snd/x_beruang_ayun3-e7a258bd.mp3", "a/snd/x_beruang_kena1-3cefc651.mp3", "a/snd/x_beruang_kena2-fe515e00.mp3", "a/snd/x_beruang_kena3-7ca62f80.mp3", "a/snd/x_cheetah_ayun1-56505330.mp3", "a/snd/x_cheetah_ayun2-d7c29192.mp3", "a/snd/x_cheetah_ayun3-c1187fe7.mp3", "a/snd/x_cheetah_kena1-9b0b0111.mp3", "a/snd/x_cheetah_kena2-a6d9e8b3.mp3", "a/snd/x_cheetah_kena3-20313779.mp3", "a/snd/x_isi_energi-4157e630.mp3", "a/snd/x_jurus_mulai-692a1220.mp3", "a/snd/x_kera_ayun1-6f3225b3.mp3", "a/snd/x_kera_ayun2-816d765c.mp3", "a/snd/x_kera_ayun3-2528fc36.mp3", "a/snd/x_kera_kena1-a53849ee.mp3", "a/snd/x_kera_kena2-1b8d79bf.mp3", "a/snd/x_kera_kena3-6cba43df.mp3", "a/snd/x_kritikal-1753586e.mp3", "a/snd/x_langkah-9ed94f20.mp3", "a/snd/x_ledakan-92de7940.mp3", "a/snd/x_lompat-c8a2d935.mp3", "a/snd/x_menang-083310f0.mp3", "a/snd/x_mendarat-a5ab1c6d.mp3", "a/snd/x_naga_ayun1-7a908cfd.mp3", "a/snd/x_naga_ayun2-24a287ac.mp3", "a/snd/x_naga_ayun3-fe235d3d.mp3", "a/snd/x_naga_kena1-86e30ef3.mp3", "a/snd/x_naga_kena2-23059e0c.mp3", "a/snd/x_naga_kena3-afa9c65a.mp3", "a/snd/x_pegasus_ayun1-e8b15396.mp3", "a/snd/x_pegasus_ayun2-c88542b6.mp3", "a/snd/x_pegasus_ayun3-3a23fe08.mp3", "a/snd/x_pegasus_kena1-eabfc183.mp3", "a/snd/x_pegasus_kena2-0742f3d4.mp3", "a/snd/x_pegasus_kena3-987bc9a3.mp3", "a/snd/x_retak-d088d97b.mp3", "a/snd/x_singa_ayun1-452ae5c8.mp3", "a/snd/x_singa_ayun2-7593ee05.mp3", "a/snd/x_singa_ayun3-5bd071d7.mp3", "a/snd/x_singa_kena1-9695dc01.mp3", "a/snd/x_singa_kena2-f40971f7.mp3", "a/snd/x_singa_kena3-8b7d9d50.mp3", "a/snd/x_suara_kera-5116ebf1.mp3", "a/snd/x_suara_pegasus-e8d10dca.mp3", "a/snd/x_tawa_raja-c7ef52bf.mp3", "a/snd/x_terluka-8787089e.mp3", "a/snd/x_tombol-36bfca91.mp3", "a/snd/x_tulang-87384c4c.mp3", "a/snd/x_zirah-e3f46312.mp3", "a/snd/x_zombi-c5f8e6da.mp3"]/*/ASET*/;
self.addEventListener('install', e => {
  self.skipWaiting();
  e.waitUntil(Promise.all([
    caches.open(CACHE).then(c => Promise.all(FILES.map(f => c.add(f).catch(() => {})))),
    caches.open(ACACHE).then(c => Promise.all(ASSETS.map(f => c.match(f).then(r => r || c.add(f).catch(() => {})))))
  ]));
});
self.addEventListener('activate', e => {
  const keep = new Set(ASSETS.map(f => new URL(f, self.registration.scope).href));
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE && k !== ACACHE && k !== VCACHE).map(k => caches.delete(k))))
    .then(() => caches.open(ACACHE)).then(c => c.keys().then(rs => Promise.all(rs.filter(r => !keep.has(r.url.split('?')[0])).map(r => c.delete(r)))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  if (e.request.mode === 'navigate') {
    // selalu cek versi terbaru ke server (lewati cache browser 10 menit GitHub Pages)
    e.respondWith(fetch(e.request, { cache: 'no-cache' }).then(r => { const c = r.clone(); caches.open(CACHE).then(x => x.put('index.html', c)); return r; }).catch(() => caches.match('index.html')));
    return;
  }
  const u = e.request.url;
  if (u.includes('/prolog/') && u.split('?')[0].endsWith('.mp4')) { e.respondWith(video(e.request)); return; }
  if (u.includes('/a/')) {
    e.respondWith(caches.open(ACACHE).then(c => c.match(e.request, { ignoreSearch: true }).then(r => r || fetch(e.request).then(res => {
      if (res.ok) c.put(e.request.url.split('?')[0], res.clone());
      return res;
    }))));
    return;
  }
  // gambar & suara prolog: simpan ke cache saat pertama diunduh
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).then(res => {
    if (res.ok && u.includes('/prolog/')) { const c = res.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); }
    return res;
  })));
});
