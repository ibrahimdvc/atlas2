const CACHE_NAME = 'atlas-v3-cache-30';
const ASSETS = [
  './',
  './index.html',
  './atlas-oyunu-v3.html',
  './manifest.webmanifest',
  './atlas_sfx_pack.mp3',
  './atlas-esneme.mp3',
  './susama-sesi.mp3',
  './sesler/magnific_kopek-su-icme-sesi_mCpPIq8hJQ.mp3',
  './sesler/magnific_kopek-mama-yeme-sesi_nT65AzhYQD.mp3',
  './sesler/magnific_poddle-kopek-cis-yapma-se_62wC2poiJO.mp3',
  './sesler/magnific_poddle-kopek-kosma-sesi-p_rlQ0kn5xtc.mp3',
  './sesler/pati hareketi yaparken sesi.mp3',
  './sesler/atlas-tek-hav.mp3',
  './atlas_sprite_8_portre.png',
  './atlas_icon_192.png',
  './atlas_icon_512.png',
  './top.webp',
  './pelus.webp',
  './park-zemin-final.png',
  './yol-agac.png',
  './yuruyus-yurume1.png',
  './yuruyus-yurume2.png',
  './yuruyus-yurume3.png',
  './yuruyus-koklama.png',
  './yuruyus-tetikte.png',
  './atlas-cis-pozu.png',
  './sprites/atlas_pee_walkgame.png',
  './sahip/sahip_walk1.png',
  './sahip/sahip_walk2.png',
  './sahip/sahip_idle.png',
  './sahip/sahip_run.png',
  './sprites/walk_pair_walk1.png',
  './sprites/walk_pair_walk2.png',
  './sprites/walk_pair_flee1.png',
  './sprites/walk_pair_flee2.png',
  './sprites/walk_pair_v2_walk1.png',
  './sprites/walk_pair_v2_walk2.png',
  './sprites/walk_pair_v2_sniff.png',
  './sprites/walk_pair_v2_pee.png',
  './sprites/walk_pair_v2_run1.png',
  './sprites/walk_pair_v2_run2.png',
  './sprites/walk_pair_v2_idle.png',
  './sprites/walk_pair_v2_pickup.png',
  './sprites/walk_pair_v2_pickup_safe.png',
  './sprites/walk_pair_v3_walk1.png',
  './sprites/walk_pair_v3_walk2.png',
  './sprites/walk_pair_v3_walk3.png',
  './sprites/walk_pair_v3_walk4.png',
  './sprites/walk_pair_v3_sniff.png',
  './sprites/walk_pair_v3_pee.png',
  './sprites/walk_pair_v3_run1.png',
  './sprites/walk_pair_v3_run2.png',
  './sprites/walk_pair_v3_run3.png',
  './sprites/walk_pair_v3_run4.png',
  './sprites/walk_pair_v3_fear.png',
  './sprites/walk_pair_v3_comfort.png',
  './sprites/walk_pair_cat_scared_v1.png',
  './sprites/walk_pair_cat_run1_v1.png',
  './sprites/walk_pair_cat_run2_v1.png',
  './sprites/walk_pair_cat_run3_v1.png',
  './sprites/walk_atlas_hurt_v1.png',
  './sprites/walk_atlas_cry_v1.png',
  './sprites/walk_pair_comfort_v1.png',
  './sprites/walk_pair_reassured_v1.png',
  './sprites/walk_cats_idle_v1.png',
  './sprites/walk_cats_angry_v1.png',
  './sprites/walk_cats_chase_v1.png',
  './sprites/walk_cats_behind_v1.png',
  './sprites/walk_tree_v3.png',
  './sprites/walk_car_side_v3.png',
  './sprites/walk_shrub_green_v3.png',
  './sprites/walk_shrub_flowers_v3.png',
  './sprites/walk_human_a_idle_v3.png',
  './sprites/walk_human_a_angry_v3.png',
  './sprites/walk_human_b_idle_v3.png',
  './sprites/walk_human_b_angry_v3.png',
  './sprites/walk_trash_v3.png',
  './sprites/walk_bone_v3.png',
  './sprites/walk_car_side_clean.png',
  './sprites/walk_car_front_clean.png',
  './sprites/walk_shrub_green_clean.png',
  './sprites/walk_shrub_flowers_clean.png',
  './sprites/walk_human_a_idle_clean.png',
  './sprites/walk_human_a_angry_clean.png',
  './sprites/walk_human_b_idle_clean.png',
  './sprites/walk_human_b_angry_clean.png',
  './sprites/walk_human_c_idle_clean.png',
  './sprites/walk_human_c_angry_clean.png'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(ASSETS)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys => Promise.all(
      keys.filter(key => key !== CACHE_NAME).map(key => caches.delete(key))
    )).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET') return;
  const url = new URL(event.request.url);
  const isMedia = /\.(mp4|mp3|webp|png|jpe?g)$/i.test(url.pathname);

  if (event.request.mode === 'navigate') {
    event.respondWith(
      fetch(event.request).then(response => {
        const copy = response.clone();
        caches.open(CACHE_NAME).then(cache => cache.put('./atlas-oyunu-v3.html', copy));
        return response;
      }).catch(() => caches.match('./atlas-oyunu-v3.html'))
    );
    return;
  }

  event.respondWith(
    caches.match(event.request).then(cached => cached || fetch(event.request).then(response => {
      const copy = response.clone();
      caches.open(CACHE_NAME).then(cache => cache.put(event.request, copy));
      return response;
    }).catch(() => isMedia ? Response.error() : caches.match('./atlas-oyunu-v3.html')))
  );
});
