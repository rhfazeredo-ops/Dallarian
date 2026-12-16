// =====================================================================  DALLARIAN — efeitos do pixelfx no jogo (dez/2026)
// pixelfx (MIT, github.com/patch-gg/pixelfx, de Patch; partes de Hugo Duprez e Hollow Crown, MIT) roda ao vivo: cada efeito
// desenha no seu próprio quadro de pixels (cor + luz), que vira um canvas pequeno e é desenhado no mundo, atrás ou na frente
// dos personagens. Uso no jogo: PFXJ.add('holy/smite', x, y, { pal: 'gold', flip, ang, sc, max, loop: () => cond })
(function () {
  const L = window.PFXLIB; if (!L) { window.PFXJ = { add() {}, update() {}, draw() {}, clear() {}, stop() {} }; return; }
  const lista = []; let N = 0;
  const PALS = Object.assign({}, L.PAL);
  function add(id, x, y, o = {}) {
    const mod = L.FX[id]; if (!mod || lista.length > 24) return null;
    const M = mod.meta || {}, [w, h] = M.size || [128, 128], [ox, oy] = M.origin || [w / 2, h / 2];
    const op = { x: ox, y: oy, seed: (++N * 7919) % 100000 };
    if (o.flip) op.flip = true; if (o.ang) op.angle = o.ang; if (o.pal) op.palette = Array.isArray(o.pal) ? o.pal : PALS[o.pal]; if (o.opts) Object.assign(op, o.opts);
    let fx; try { fx = L.createFx(mod, op); } catch (e) { console.warn('pfx', id, e); return null; }
    const mk1 = () => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }, mk = () => ({ c: mk1(), l: mk1(), luz: false });
    const e = { id, fx, x, y, w, h, ox, oy, sc: o.sc || 1, t: 0, max: o.max || (M.loop ? 1e9 : (M.duration || 1.5)), fade: o.fade ?? .35, loop: o.loop || null,
      seg: o.seg || null, frame: L.createFrame(w, h), img: new ImageData(w, h), img2: new ImageData(w, h), cb: mk(), cf: mk(), ate: o.ate || 0 };
    lista.push(e); return e;
  }
  function update(dt) {
    for (let i = lista.length - 1; i >= 0; i--) {
      const e = lista[i]; e.t += dt;
      if (e.seg) { const p = e.seg(); if (p) { e.x = p[0]; e.y = p[1]; } }
      if (e.loop && !e.parando && !e.loop()) { e.parando = true; e.max = e.t + e.fade; }
      try { e.fx.update(dt); } catch (err) { lista.splice(i, 1); continue; }
      e.sujoback = e.sujofront = true;
      if (e.t >= e.max || (!e.loop && e.fx.done && e.fx.done())) lista.splice(i, 1);
    }
  }
  function pinta(e, camada, cv) {   // um quadro do efeito numa camada → 2 canvas: cor (normal) e luz (somada por cima, 'lighter')
    L.clearFrame(e.frame); e.fx.draw(e.frame, camada);
    const C = e.frame.color, Lu = e.frame.light, d = e.img.data, d2 = e.img2.data, n = e.w * e.h; let temLuz = false;
    for (let i = 0, j = 0; i < n; i++, j += 4) {
      const c = C[i]; d[j] = c & 255; d[j + 1] = (c >>> 8) & 255; d[j + 2] = (c >>> 16) & 255; d[j + 3] = c >>> 24;
      const l = Lu[i]; if (l & 0xffffff) { d2[j] = l & 255; d2[j + 1] = (l >>> 8) & 255; d2[j + 2] = (l >>> 16) & 255; d2[j + 3] = 255; temLuz = true; } else d2[j + 3] = 0;
    }
    cv.c.getContext('2d').putImageData(e.img, 0, 0); cv.luz = temLuz; if (temLuz) cv.l.getContext('2d').putImageData(e.img2, 0, 0);
  }
  function draw(ctx, cx, cy, camada) {
    if (!lista.length) return;
    ctx.save(); ctx.imageSmoothingEnabled = false;
    for (const e of lista) {
      const cv = camada === 'back' ? e.cb : e.cf;
      if (e['sujo' + camada] !== false) { pinta(e, camada, cv); e['sujo' + camada] = false; }
      const a = e.t > e.max - e.fade ? Math.max(0, (e.max - e.t) / e.fade) : 1; ctx.globalAlpha = a;
      const X = Math.round(e.x - cx - e.ox * e.sc), Y = Math.round(e.y - cy - e.oy * e.sc), W = Math.round(e.w * e.sc), H = Math.round(e.h * e.sc);
      ctx.globalCompositeOperation = 'source-over'; ctx.drawImage(cv.c, X, Y, W, H);
      if (cv.luz) { ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = a * .85; ctx.drawImage(cv.l, X, Y, W, H); }
    }
    ctx.restore();
  }
  window.PFXJ = { add, update, draw, clear() { lista.length = 0; }, get n() { return lista.length; } };
})();
