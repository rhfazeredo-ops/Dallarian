// Guarda no aparelho o que já foi baixado: abre mais rápido e, sem internet, abre o que já foi visitado.
// Arquivo com ?v=N é daquela versão do jogo (nunca muda): vem do guardado. O resto busca na internet primeiro.
const JOGO = '/storage/v1/object/public/aventura/', CASCA = 'casca-1', SOLTO = 'pa-solto';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(CASCA).then(c => c.addAll(['./', 'manifest.webmanifest', 'icone-180.png', 'almendra.woff2'])).catch(() => {})); });
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('message', e => { const v = e.data && e.data.versao; if (v) e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('pa-') && n !== SOLTO && n !== 'pa-' + v).map(n => caches.delete(n))))); });
const guarda = (nome, url, r) => { if (r.ok && r.status === 200) { const c = r.clone(); caches.open(nome).then(k => k.put(url, c)).catch(() => {}); } return r; };
self.addEventListener('fetch', e => {
  const q = e.request, u = new URL(q.url); if (q.method !== 'GET' || q.headers.has('range') || /\.(mp3|m4a|ogg|wav)$/.test(u.pathname) || u.pathname.endsWith('versao.json')) return;   // música toca direto da internet
  const jogo = u.pathname.includes(JOGO); if (!jogo && u.origin !== location.origin) return;
  const pede = () => jogo ? fetch(q.url, { mode: 'cors', credentials: 'omit' }) : fetch(q), v = jogo && u.searchParams.get('v');
  if (v && /^\d+$/.test(v)) e.respondWith(caches.open('pa-' + v).catch(() => null).then(async c => (c && await c.match(q.url)) || guarda('pa-' + v, q.url, await pede())));
  else { const n = jogo ? SOLTO : CASCA; e.respondWith(pede().then(r => guarda(n, q.url, r)).catch(async x => { const r = await caches.match(q.url, { ignoreSearch: !jogo }); if (r) return r; throw x; })); }
});
