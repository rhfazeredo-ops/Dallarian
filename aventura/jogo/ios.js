// Ajustes para iPhone e iPad (Safari, tela de início e app). Carrega antes de tudo, no início (index.html) e no jogo (mundo40/jogo.html).
// 1) música: no iOS cada Audio novo precisa de um toque e o volume não obedece; aqui dois tocadores são liberados no primeiro toque e o volume passa pelo WebAudio.
// 2) sons: o Safari antigo não lê .ogg, então usa sfx.mp3 (SFX_ATRASO corrige o silêncio que o mp3 põe no começo).
// 3) bordas: recorte da câmera (a página de dentro não enxerga env(safe-area), então mede na de fora) e tela em pé, que o jogo gira sozinho.
// Para testar fora do iPhone: localStorage.pa_ios=1 (ou 62 para fingir o recorte)
(() => {
  const n = navigator; let forca = 0; try { forca = localStorage.getItem('pa_ios'); } catch (e) {}
  const EH = window.EH_IOS = !!forca || /iPhone|iPad|iPod/.test(n.userAgent) || (/Mac/.test(n.platform) && n.maxTouchPoints > 1); if (!EH) return;
  for (const t of ['gesturestart', 'gesturechange', 'dblclick']) document.addEventListener(t, e => e.preventDefault(), { passive: false });
  // ---- bordas
  let topo = window; try { while (topo.parent !== topo && topo.parent.document) topo = topo.parent; } catch (e) {}
  const mede = () => {
    const d = topo.document, p = d.createElement('div'); p.style.cssText = 'position:fixed;visibility:hidden;padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)'; d.documentElement.appendChild(p);
    const c = topo.getComputedStyle(p), v = k => parseFloat(c['padding' + k]) || 0, pe = topo.innerHeight > topo.innerWidth, B = window.IOS_BORDA = forca > 1 ? { l: +forca, r: +forca } : pe ? { l: v('Top'), r: v('Bottom') } : { l: v('Left'), r: v('Right') }; p.remove();
    document.documentElement.style.setProperty('--sl', B.l + 'px'); document.documentElement.style.setProperty('--sr', B.r + 'px');
  };
  mede(); addEventListener('resize', mede); addEventListener('orientationchange', () => setTimeout(() => { mede(); dispatchEvent(new Event('resize')); }, 350));
  // ---- música
  const Velho = window.Audio, MUDO = 'data:audio/wav;base64,UklGRjQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YRAAAACAgICAgICAgICAgICAgICA';
  let ctx = null, livre = false; const T = [0, 1].map(() => { const e = new Velho(); e.crossOrigin = 'anonymous'; e.preload = 'auto'; e.setAttribute('playsinline', ''); return { e, g: null, dono: null }; });
  class Som {
    constructor(s) { this.s = s; this.v = 1; this.loop = false; this.paused = true; }
    get volume() { return this.v; } set volume(v) { this.v = v; const t = this.t(); if (t) nivel(t, v); }
    t() { return T.find(t => t.dono === this); }
    play() { this.paused = false; const t = T[this.loop ? 0 : 1]; if (t.dono !== this) { if (t.dono) t.dono.paused = true; t.dono = this; t.e.src = this.s; } if (!livre) return Promise.resolve(); t.e.loop = this.loop; nivel(t, this.v); return t.e.play(); }
    pause() { this.paused = true; const t = this.t(); if (t) t.e.pause(); }
  }
  const nivel = (t, v) => { if (t.g) t.g.gain.value = v; else t.e.volume = v; };
  window.Audio = Som;
  const abre = () => {
    if (ctx && ctx.state !== 'running') ctx.resume().catch(() => {});
    if (livre) return; livre = true;
    try { ctx = new (window.AudioContext || window.webkitAudioContext)(); for (const t of T) { const s = ctx.createMediaElementSource(t.e); t.g = ctx.createGain(); s.connect(t.g).connect(ctx.destination); } ctx.resume().catch(() => {}); } catch (e) {}
    for (const t of T) { const d = t.dono; if (d && !d.paused) d.play().catch(() => { livre = false; }); else { const u = t.e.src; t.e.src = MUDO; t.e.play().then(() => { if (!t.dono || t.dono.paused) { t.e.pause(); if (u) t.e.src = u; } }).catch(() => {}); } }
  };
  for (const t of ['touchend', 'pointerup', 'click']) addEventListener(t, abre, true);
  document.addEventListener('visibilitychange', () => { if (document.hidden) T.forEach(t => t.e.pause()); else { ctx && ctx.resume().catch(() => {}); T.forEach(t => t.dono && !t.dono.paused && t.dono.loop && t.e.play().catch(() => {})); } });
})();
