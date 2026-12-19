const CACHE = 'ew-v67';
// aset game (nama file berisi sidik isi) disimpan di cache tetap; rilis baru hanya mengunduh file yang berubah
const ACACHE = 'ew-aset';
const FILES = ['./', 'index.html', 'manifest.webmanifest', 'a/pixelfx/core/act.js', 'a/pixelfx/core/actor.js', 'a/pixelfx/core/chain.js', 'a/pixelfx/core/color.js', 'a/pixelfx/core/font.js', 'a/pixelfx/core/fx.js', 'a/pixelfx/core/index.js', 'a/pixelfx/core/math.js', 'a/pixelfx/core/painter.js', 'a/pixelfx/core/particles.js', 'a/pixelfx/core/poses.js', 'a/pixelfx/core/rig.js', 'a/pixelfx/core/scene.js', 'a/pixelfx/core/shapes.js', 'a/pixelfx/core/sim.js', 'a/pixelfx/fx/explosions/_lib.js', 'a/pixelfx/fx/explosions/big-explosion.js', 'a/pixelfx/fx/fire/_lib.js', 'a/pixelfx/fx/fire/flame-pillar.js', 'a/pixelfx/fx/ice/_lib.js', 'a/pixelfx/fx/ice/ice-spikes.js', 'a/pixelfx/fx/lightning/_lib.js', 'a/pixelfx/fx/lightning/lightning-strike.js', 'a/pixelfx/fx/nature/_lib.js', 'a/pixelfx/fx/nature/earth-spike.js', 'a/pixelfx/fx/nature/thorns.js', 'a/pixelfx/fx/nature/tornado.js', 'a/pixelfx/fx/shadow/_lib.js', 'a/pixelfx/fx/shadow/dark-explosion.js', 'a/pixelfx/pfx.js', 'icon-192.png', 'icon-512.png', 'icon-maskable-512.png', 'apple-touch-icon.png'];
const ASSETS = /*ASET*/["a/img/arch-642655c4.webp", "a/img/boss-b7a3fa6d.webp", "a/img/crit-d72c6ce7.webp", "a/img/dnum-bffdc955.webp", "a/img/dog-4f653c40.webp", "a/img/f_angin-c32d07bb.webp", "a/img/f_api-4454b4da.webp", "a/img/f_es-16e7ffd3.webp", "a/img/f_kayu-1ae1e1f9.webp", "a/img/f_petir-ee47ebf0.webp", "a/img/f_tanah-41fa690f.webp", "a/img/f_undead-02f36c23.webp", "a/img/fg-3d223d34.webp", "a/img/fx-7fa6be25.webp", "a/img/fx_a-bdb9e4ce.webp", "a/img/fx_b-76c7ca4c.webp", "a/img/fx_c-10771570.webp", "a/img/fx_k-94f3dc11.webp", "a/img/fx_n-a7adfed9.webp", "a/img/fx_p-fa0d8741.webp", "a/img/fx_s-f3f24fe7.webp", "a/img/gate-9e3f98b5.webp", "a/img/gen-cb8ce27f.webp", "a/img/ground-71701a21.webp", "a/img/gul-2b53b8db.webp", "a/img/ham-ff10c9ef.webp", "a/img/hero-964acb25.webp", "a/img/hero_a-39f74d7b.webp", "a/img/hero_c-8aec2ba2.webp", "a/img/hero_cr-7ed3240f.webp", "a/img/hero_cx-f592444a.webp", "a/img/hero_k-c85c94c5.webp", "a/img/hero_kr-b1205d93.webp", "a/img/hero_n-d9fc3185.webp", "a/img/hero_p-a25c7ba6.webp", "a/img/hero_pr-40d7f468.webp", "a/img/hero_s-27fcc00a.webp", "a/img/logo-72259917.webp", "a/img/logofx-ca9b144b.webp", "a/img/mage-13e62056.webp", "a/img/monk-e177ba00.webp", "a/img/mtnA-5805f233.webp", "a/img/mtnB-e5fe4484.webp", "a/img/pjangin-ecd36375.webp", "a/img/pjapi-5ffc544a.webp", "a/img/pjkayu-d2379626.webp", "a/img/pjpetir-7cd04c1c.webp", "a/img/pjtanah-31cee90e.webp", "a/img/raja-6ea3debc.webp", "a/img/sel-c98e1994.webp", "a/img/skel-e6815b93.webp", "a/img/sky-6d75177a.webp", "a/img/temple-66663834.webp", "a/img/ud_br-18862218.webp", "a/img/ud_far-722cdbaa.webp", "a/img/ud_fg-095421f0.webp", "a/img/ud_land-6bd10d4e.webp", "a/img/ud_near-ce59d2f5.webp", "a/img/ud_props-416a3562.webp", "a/img/ud_sky-d7ec5d1e.webp", "a/img/zomb-9dd71ecc.webp", "a/snd/bgm-c5a595c5.mp3", "a/snd/mmenu-bf800a6c.mp3", "a/snd/msel-cb491d19.mp3", "a/snd/s01-1eadcd5e.mp3", "a/snd/s02-6a10d22e.mp3", "a/snd/s03-d95b602a.mp3", "a/snd/s04-bfce4a8c.mp3", "a/snd/s05-cd6230fc.mp3", "a/snd/s06-25d4ba8c.mp3", "a/snd/s07-0875fc2f.mp3", "a/snd/s08-d5c9469f.mp3", "a/snd/s09-f13df486.mp3", "a/snd/s10-080c3923.mp3", "a/snd/s11-c661330d.mp3", "a/snd/s12-b0fafc84.mp3", "a/snd/s13-920aba64.mp3", "a/snd/s14-c270d152.mp3", "a/snd/s15-97e7b37c.mp3", "a/snd/s16-70043d94.mp3", "a/snd/s17-eccc9019.mp3", "a/snd/s18-b15e57ca.mp3", "a/snd/s19-a79e1b7c.mp3", "a/snd/s20-1121312a.mp3"]/*/ASET*/;
self.addEventListener('install', e => {
  self.skipWaiting();
  e.waitUntil(Promise.all([
    caches.open(CACHE).then(c => Promise.all(FILES.map(f => c.add(f).catch(() => {})))),
    caches.open(ACACHE).then(c => Promise.all(ASSETS.map(f => c.match(f).then(r => r || c.add(f).catch(() => {})))))
  ]));
});
self.addEventListener('activate', e => {
  const keep = new Set(ASSETS.map(f => new URL(f, self.registration.scope).href));
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE && k !== ACACHE).map(k => caches.delete(k))))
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
