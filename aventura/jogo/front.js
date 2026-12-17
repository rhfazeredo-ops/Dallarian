// =====================================================================  PEQUENA AVENTURA — tela inicial, seus heróis e criação (hub novo, dez/2026)
(() => {
  const box = document.getElementById('g');
  const HKEY = 'pa_heroes';
  const CLASSES = {
    paladino: { n: 'Paladino', art: 'paladino', desc: 'Proteção e poder sagrado. Golpe de martelo, Martelo de Luz e Escudo de Luz.', ok: true },
    maga: { n: 'Maga de Fogo', art: 'maga', desc: 'Ataca de longe com Setas de Fogo, explode inimigos com a Bola de Fogo e se protege com o Escudo de Fogo.', ok: true },
    arqueiro: { n: 'Arqueiro Élfico', art: 'arqueiro', desc: 'Flechas de longe, a Rede Mágica que prende o inimigo para você fugir e o Disparo Dourado que atravessa todos em linha.', ok: true },
    paladina: { n: 'Paladina', art: 'paladina', desc: 'Elfa de espada e escudo. Golpe de espada, Corte de Luz vertical que corre à frente e Escudo de Luz que bloqueia tudo o que vem pela frente (parada enquanto ergue).', ok: true },
    sacerdotisa: { n: 'Sacerdotisa', art: 'sacerdotisa', desc: 'Humana do Sol. Luz Dourada que surge em cima do inimigo, Clarão Sagrado em cone à frente e Clarão Restaurador que cura a si mesma.', ok: true },
    druida: { n: 'Druida', art: 'druida', desc: 'Elfa noturna. Magia verde de longe com o cajado, Brotar (duas plantas nascem ao lado dela e atacam por alguns segundos) e Clarão Verde que cura a si mesma.', ok: true },
    orc: { n: 'Guerreiro Gor', art: 'orc', desc: 'Orc vermelho dos Gor. Espadão de perto, Pisão Gor que racha o chão, causa dano e atordoa quem está em volta, e Golpe Sedento, um golpe pesado que devolve parte da vida.', ok: true },
    arcano: { n: 'Mago Arcano', art: 'arcano', desc: 'Elfo sangrento. Tiro Arcano de longe, 3 Mísseis Arcanos que juntos valem uma Bola de Fogo e o Teleporte Arcano para escapar.', ok: true },
  };
  const clsOf = h => CLASSES[h.cls] || CLASSES.paladino;
  const read = (k, d) => { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } };
  const write = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  let heroes = read(HKEY, null);
  if (!heroes) {   // primeira vez: o save antigo vira o herói "Dallarian"
    heroes = [];
    const old = localStorage.getItem('dallarian_v2');
    if (old) { heroes.push({ id: 'h1', name: 'Dallarian', cls: 'paladino' }); try { localStorage.setItem('pa_hero_h1', old); } catch (e) {} }
    write(HKEY, heroes);
  }
  let sel = read('pa_last', heroes[0] && heroes[0].id);
  const saveOf = h => read('pa_hero_' + h.id, null) || {};
  const lvlOf = h => saveOf(h).lvl || 1;

  // ---- tela deitada (mesma regra do jogo)
  const F = document.createElement('div'); F.id = 'front'; box.appendChild(F);
  let S = 1, VW = 0, VH = 320;
  function layout() {
    const w = innerWidth, h = innerHeight, rot = h > w, GW = rot ? h : w, GH = rot ? w : h;
    box.style.width = GW + 'px'; box.style.height = GH + 'px'; box.style.transform = rot ? 'rotate(90deg) translateY(-100%)' : 'none';
    S = Math.max(1, GH / 320); VW = Math.ceil(GW / S); VH = Math.ceil(GH / S);
    F.style.width = VW + 'px'; F.style.height = VH + 'px'; F.style.transform = `scale(${S})`;
  }
  addEventListener('resize', () => { layout(); if (place) place(); }); layout();

  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const music = () => { if (typeof SND !== 'undefined') { SND.init(); const a = read('pa_audio', null); if (a) SND.setPrefs(!!a[0], !!a[1]); SND.setMode('town:vila', false); } };
  F.addEventListener('pointerdown', music, { once: true });
  const LOGO = `<div class="logo"><span class="gem"></span><h1>Pequena Aventura</h1><span class="gem"></span></div>`;

  // ---- partículas por cima do fundo: vagalumes/estrelas na tela inicial, brasas no salão
  let raf = 0;
  function particles(kind) {
    const cv = document.createElement('canvas'); cv.className = 'fx'; F.appendChild(cv);
    const g = cv.getContext('2d'), P = [];
    const W = () => cv.width = Math.round(VW * 2), H = () => cv.height = Math.round(VH * 2); W(); H();
    const spawn = (init) => {
      if (kind === 'brasa') { const side = Math.random() < .5 ? .08 : .58; return { x: (side + Math.random() * .1) * cv.width, y: init ? Math.random() * cv.height : cv.height * (.55 + Math.random() * .1), vy: -(20 + Math.random() * 40), vx: (Math.random() - .5) * 10, l: 0, L: 2 + Math.random() * 2, s: Math.random() < .3 ? 3 : 2 }; }
      return { x: Math.random() * cv.width, y: cv.height * (.45 + Math.random() * .5), vy: -(4 + Math.random() * 8), vx: (Math.random() - .5) * 8, l: init ? Math.random() * 4 : 0, L: 4 + Math.random() * 3, s: 2 };
    };
    for (let i = 0; i < (kind === 'brasa' ? 26 : 34); i++) P.push(spawn(true));
    let last = performance.now();
    const step = (now) => {
      if (!cv.isConnected) return; const dt = Math.min(.05, (now - last) / 1000); last = now;
      g.clearRect(0, 0, cv.width, cv.height);
      for (let i = 0; i < P.length; i++) { const p = P[i]; p.l += dt; p.x += p.vx * dt; p.y += p.vy * dt; if (p.l > p.L) { P[i] = spawn(false); continue; }
        const a = Math.sin(Math.PI * p.l / p.L);
        g.globalAlpha = a; g.fillStyle = kind === 'brasa' ? (p.s === 3 ? '#ffd27a' : '#ff8a3a') : '#fff2a8';
        g.fillRect(Math.round(p.x), Math.round(p.y), p.s, p.s); }
      g.globalAlpha = 1; raf = requestAnimationFrame(step);
    };
    cancelAnimationFrame(raf); raf = requestAnimationFrame(step);
  }

  // ---- herói grande de frente sobre o pedestal do fundo do salão (a imagem do salão é 1914x822; o pedestal fica em ~x 655, chão ~y 585)
  let place = null;
  // visual inicial (roupa simples) até o nível 30; depois o herói pode usar o visual de nível 30 (o de sempre)
  const artOf = (cls, sv) => { const X = ((window.VISUAL_EXTRA || {})[cls] || []).find(v => sv && sv.visual === v.id && (sv.lvl || 1) >= v.nv); if (X) return X.art; const V = window.VISUAL_INI && VISUAL_INI[cls]; return V && !(sv && sv.visual === 'lv30' && (sv.lvl || 1) >= 30) ? V.art : (CLASSES[cls] || CLASSES.paladino).art; };
  function pedestal(cls, sv) {
    const art = artOf(cls, sv);
    const glow = document.createElement('div'); glow.className = 'heroglow';
    const im = document.createElement('img'); im.className = 'hero3d'; im.src = 'img/ui/' + (art || 'paladino') + '_corpo.png'; im.alt = '';
    F.appendChild(glow); F.appendChild(im);
    place = () => {
      const k = Math.max(VW / 1914, VH / 822), ox = (VW - 1914 * k) / 2, oy = (VH - 822 * k) / 2;
      const px = ox + 655 * k, py = oy + 590 * k, hh = VH * .66;
      im.style.left = px + 'px'; im.style.top = (py - hh) + 'px'; im.style.height = hh + 'px';
      glow.style.left = px + 'px'; glow.style.top = (py - 6) + 'px'; glow.style.width = (hh * .9) + 'px'; glow.style.height = (hh * .28) + 'px';
      const np = F.querySelector('.np2'); if (np) np.style.left = px + 'px';
    };
    place();
  }

  function title() {
    place = null; F.className = 'scr-title';
    F.innerHTML = `<div class="bg art t1"></div><div class="shade"></div>${LOGO}<p class="tag">Um mundo inteiro cabe no seu bolso</p>
      <div class="menu"><button class="fbtn red big" id="go">Iniciar jogo</button><button class="fbtn blue" id="cfg">Configurações</button></div><div class="ver">versão de teste</div>`;
    particles('vaga');
    F.querySelector('#go').onclick = () => { music(); heroes.length ? list() : create(); };
    F.querySelector('#cfg').onclick = settings;
  }
  function settings() {
    place = null; const a = read('pa_audio', [1, 1]);
    F.className = 'scr-title';
    F.innerHTML = `<div class="bg art t1"></div><div class="shade"></div><div class="card cfg"><h2>Configurações</h2>
      <button class="fbtn blue" id="snd">Som: ${a[0] ? 'música e efeitos' : a[1] ? 'só efeitos' : 'desligado'}</button>
      <button class="fbtn blue" id="full">Tela cheia</button><button class="fbtn" id="back">‹ Voltar</button></div>`;
    F.querySelector('#snd').onclick = () => { const n = a[0] && a[1] ? [0, 1] : !a[0] && a[1] ? [0, 0] : [1, 1]; write('pa_audio', n); if (typeof SND !== 'undefined') SND.setPrefs(!!n[0], !!n[1]); settings(); };
    F.querySelector('#full').onclick = () => { const d = document.documentElement; (d.requestFullscreen || d.webkitRequestFullscreen || (() => {})).call(d); try { screen.orientation.lock('landscape').catch(() => {}); } catch (e) {} };
    F.querySelector('#back').onclick = title;
  }
  const bust = h => `img/ui/${artOf(h.cls, saveOf(h)) || 'paladino'}_busto.png`;
  function list() {
    if (!heroes.find(h => h.id === sel)) sel = heroes[0] && heroes[0].id;
    if (!heroes.length) return create();
    const h = heroes.find(h => h.id === sel);
    F.className = 'scr-hall';
    F.innerHTML = `<div class="bg art t2"></div><div class="shade r"></div><div class="plate">Seus heróis</div>
      <div class="np2"><b>${esc(h.name)}</b><span>${clsOf(h).n} · Nível ${lvlOf(h)}</span></div>
      <div class="side2"><h3>Escolha seu herói</h3><div class="hlist">${heroes.map(x => `<button class="hc ${x.id === sel ? 'on' : ''}" data-id="${x.id}"><img src="${bust(x)}" alt=""><div><b>${esc(x.name)}</b><span>${clsOf(x).n} · Nível ${lvlOf(x)}</span></div>${x.id === sel ? '<i class="x" id="del" title="Apagar herói">✕</i>' : ''}</button>`).join('')}</div>
      ${['paladino', 'maga', 'arqueiro', 'arcano', 'paladina', 'sacerdotisa', 'druida', 'orc'].some(k => !heroes.some(h => h.cls === k)) ? '<button class="fbtn red small" id="new">+ Criar herói</button>' : ''}<button class="fbtn gold big" id="enter">Entrar no mundo</button></div>
      <button class="fbtn back" id="back">‹ Voltar</button>`;
    particles('brasa'); pedestal(h.cls, saveOf(h));
    F.querySelectorAll('[data-id]').forEach(b => b.onclick = (e) => { if (e.target.id === 'del') return; sel = b.dataset.id; write('pa_last', sel); list(); });
    const nb = F.querySelector('#new'); if (nb) nb.onclick = create;
    F.querySelector('#back').onclick = title;
    F.querySelector('#enter').onclick = () => enter(h);
    F.querySelector('#del').onclick = (e) => {
      e.stopPropagation();
      const c = document.createElement('div'); c.className = 'card confirm';
      c.innerHTML = `<h2>Apagar herói?</h2><p class="desc">${esc(h.name)} (${clsOf(h).n}, nível ${lvlOf(h)}) será apagado para sempre.</p><div class="yn"><button class="fbtn red" id="y">Apagar</button><button class="fbtn" id="n">Cancelar</button></div>`;
      F.appendChild(c);
      c.querySelector('#y').onclick = () => { heroes = heroes.filter(x => x !== h); write(HKEY, heroes); try { localStorage.removeItem('pa_hero_' + h.id); } catch (e) {} sel = heroes[0] && heroes[0].id; heroes.length ? list() : create(); };
      c.querySelector('#n').onclick = () => c.remove();
    };
  }
  function create() {   // heróis prontos: cada classe é um herói do dono, com nome fixo (Dallarian, Ignara)
    const NOME = { paladino: 'Dallarian', maga: 'Ignara', arqueiro: 'Elarion', arcano: 'Vaelor', paladina: 'Lyandra', sacerdotisa: 'Aurélia', druida: 'Lunara', orc: 'Thrakar' };
    const RACA = { paladino: 'Humano de Aldren', maga: 'Humana de Aldren', arqueiro: 'Elfo Sanvari', arcano: 'Elfo Sangrento', paladina: 'Elfa Sanvari', sacerdotisa: 'Humana de Aldren', druida: 'Elfa Noturna', orc: 'Orc Gor' };
    const has = k => heroes.some(h => h.cls === k);
    let cls = Object.keys(NOME).find(k => !has(k)) || 'maga';
    const draw = () => {
      const feito = has(cls);
      F.className = 'scr-hall';
      F.innerHTML = `<div class="bg art t2"></div><div class="shade r"></div><div class="plate">Criar herói</div>
        <div class="np2"><b>${NOME[cls]}</b><span>${CLASSES[cls].n} · ${RACA[cls]}</span></div>
        <div class="side2"><h3>Escolha seu herói</h3><div class="ccls">${Object.entries(CLASSES).map(([k, c]) => `<button class="c ${k === cls ? 'on' : ''} ${c.ok ? '' : 'lock'}" data-c="${k}">${c.art ? `<img src="img/ui/${artOf(k)}_busto.png" alt="">` : '<i></i>'}<div><b>${NOME[k] || c.n}</b><span>${c.ok ? c.n + (has(k) ? ' · já criado' : '') : 'em breve'}</span></div></button>`).join('')}</div>
        <p class="desc">${CLASSES[cls].desc}</p><div class="err" id="err"></div><button class="fbtn red big" id="mk">${feito ? 'Já criado' : 'Criar ' + NOME[cls]}</button></div>
        <button class="fbtn back" id="back">‹ Voltar</button>`;
      particles('brasa'); pedestal(cls);
      F.querySelectorAll('[data-c]').forEach(b => b.onclick = () => { if (!CLASSES[b.dataset.c].ok) { F.querySelector('#err').textContent = CLASSES[b.dataset.c].n + ' chega em breve.'; return; } cls = b.dataset.c; draw(); });
      F.querySelector('#back').onclick = () => heroes.length ? list() : title();
      F.querySelector('#mk').onclick = () => {
        if (has(cls)) { sel = heroes.find(h => h.cls === cls).id; write('pa_last', sel); return list(); }
        const id = 'h' + Date.now().toString(36); heroes.push({ id, name: NOME[cls], cls }); write(HKEY, heroes); sel = id; write('pa_last', id); list();
      };
    };
    draw();
  }
  function enter(h) {
    write('pa_last', h.id); place = null;
    window.HERO = { id: h.id, key: 'pa_hero_' + h.id, name: h.name, cls: h.cls, audio: read('pa_audio', null) };
    F.className = 'scr-load'; F.innerHTML = `<div class="bg art t1"></div><div class="shade"></div>${LOGO}<p class="tag">Entrando no mundo…</p>`;
    const s = document.createElement('script'); s.src = 'game.js';
    s.onload = () => setTimeout(() => { F.style.transition = 'opacity .5s'; F.style.opacity = '0'; setTimeout(() => { cancelAnimationFrame(raf); F.remove(); }, 520); }, 900);
    document.body.appendChild(s);
  }
  title();
})();
