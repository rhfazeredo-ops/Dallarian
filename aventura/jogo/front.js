// =====================================================================  PEQUENA AVENTURA — title screen, hero list, hero creation
(() => {
  const box = document.getElementById('g');
  const HKEY = 'pa_heroes';
  const CLASSES = {
    paladino: { n: 'Paladino', desc: 'Proteção e poder sagrado. Escudo de luz e martelo divino.', ok: true },
    mago: { n: 'Mago', desc: 'Fogo, gelo e arcano. Em breve.', ok: false },
    guerreiro: { n: 'Guerreiro', desc: 'Aço e fúria. Em breve.', ok: false },
  };
  const read = (k, d) => { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch (e) { return d; } };
  const write = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  let heroes = read(HKEY, null);
  if (!heroes) {   // first run of the new front-end: keep the old save as the hero "Dallarian"
    heroes = [];
    const old = localStorage.getItem('dallarian_v2');
    if (old) { heroes.push({ id: 'h1', name: 'Dallarian', cls: 'paladino' }); try { localStorage.setItem('pa_hero_h1', old); } catch (e) {} }
    write(HKEY, heroes);
  }
  let sel = read('pa_last', heroes[0] && heroes[0].id);
  const lvlOf = h => { const s = read('pa_hero_' + h.id, null); return s ? s.lvl || 1 : 1; };

  // ---- landscape layout (same rule as the game)
  const F = document.createElement('div'); F.id = 'front'; box.appendChild(F);
  let S = 1, VW = 0, VH = 320;
  function layout() {
    const w = innerWidth, h = innerHeight, rot = h > w, GW = rot ? h : w, GH = rot ? w : h;
    box.style.width = GW + 'px'; box.style.height = GH + 'px'; box.style.transform = rot ? 'rotate(90deg) translateY(-100%)' : 'none';
    S = Math.max(1, GH / 320); VW = Math.ceil(GW / S); VH = Math.ceil(GH / S);
    F.style.width = VW + 'px'; F.style.height = VH + 'px'; F.style.transform = `scale(${S})`;
  }
  addEventListener('resize', layout); layout();

  // ---- animated hero on the pedestal
  const hero = new Image(); hero.src = 'img/paladino_idle.png';
  let raf = 0;
  function animHero(cv) {
    const g = cv.getContext('2d'); g.imageSmoothingEnabled = false; let t0 = performance.now();
    const step = (now) => { if (!cv.isConnected) return; g.clearRect(0, 0, cv.width, cv.height);
      if (hero.complete) g.drawImage(hero, (Math.floor((now - t0) / 160) % 6) * 128, 0, 128, 128, 0, 0, cv.width, cv.height);
      raf = requestAnimationFrame(step); };
    cancelAnimationFrame(raf); raf = requestAnimationFrame(step);
  }
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const music = () => { if (typeof SND !== 'undefined') { SND.init(); const a = read('pa_audio', null); if (a) SND.setPrefs(!!a[0], !!a[1]); SND.setMode('town:vila', false); } };
  F.addEventListener('pointerdown', music, { once: true });

  const LOGO = `<div class="logo"><span class="gem"></span><h1>Pequena Aventura</h1><span class="gem"></span></div>`;

  function title() {
    F.className = 'scr-title';
    F.innerHTML = `<div class="bg"></div><div class="vig"></div>${LOGO}<p class="tag">Um mundo inteiro cabe no seu bolso</p>
      <button class="fbtn red big" id="go">Iniciar jogo</button><button class="fbtn blue" id="cfg">Configurações</button><div class="ver">versão de teste</div>`;
    F.querySelector('#go').onclick = () => { music(); list(); };
    F.querySelector('#cfg').onclick = settings;
  }
  function settings() {
    const a = read('pa_audio', [1, 1]);
    F.className = 'scr-title';
    F.innerHTML = `<div class="bg"></div><div class="vig"></div><div class="card cfg"><h2>Configurações</h2>
      <button class="fbtn blue" id="snd">Som: ${a[0] ? 'música e efeitos' : a[1] ? 'só efeitos' : 'desligado'}</button>
      <button class="fbtn blue" id="full">Tela cheia</button><button class="fbtn" id="back">‹ Voltar</button></div>`;
    F.querySelector('#snd').onclick = () => { const n = a[0] && a[1] ? [0, 1] : !a[0] && a[1] ? [0, 0] : [1, 1]; write('pa_audio', n); if (typeof SND !== 'undefined') SND.setPrefs(!!n[0], !!n[1]); settings(); };
    F.querySelector('#full').onclick = () => { const d = document.documentElement; (d.requestFullscreen || d.webkitRequestFullscreen || (() => {})).call(d); try { screen.orientation.lock('landscape').catch(() => {}); } catch (e) {} };
    F.querySelector('#back').onclick = title;
  }
  function list() {
    if (!heroes.find(h => h.id === sel)) sel = heroes[0] && heroes[0].id;
    if (!heroes.length) return create();
    const h = heroes.find(h => h.id === sel);
    F.className = 'scr-hall';
    F.innerHTML = `<div class="bg hall"></div><div class="vig"></div><div class="plate">Seus heróis</div>
      <div class="ped"><div class="ring"></div><canvas id="hc" width="128" height="128"></canvas></div>
      <div class="nameplate"><b>${esc(h.name)}</b><span>${CLASSES[h.cls].n} · Nível ${lvlOf(h)}</span><button class="del" id="del" aria-label="Apagar herói">✕</button></div>
      <div class="card side"><div class="heroes">${heroes.map(x => `<button class="hero ${x.id === sel ? 'on' : ''}" data-id="${x.id}"><canvas width="40" height="40" data-p="1"></canvas><div><b>${esc(x.name)}</b><span>${CLASSES[x.cls].n} · Nível ${lvlOf(x)}</span></div></button>`).join('')}</div>
      ${heroes.length < 6 ? '<button class="fbtn red" id="new">+ Criar herói</button>' : ''}<button class="fbtn gold big" id="enter">Entrar no mundo</button></div>
      <button class="fbtn back" id="back">‹ Voltar</button>`;
    animHero(F.querySelector('#hc'));
    F.querySelectorAll('canvas[data-p]').forEach(c => { const g = c.getContext('2d'); g.imageSmoothingEnabled = false; const draw = () => g.drawImage(hero, 47, 35, 34, 34, 0, 0, 40, 40); hero.complete ? draw() : hero.addEventListener('load', draw); });
    F.querySelectorAll('[data-id]').forEach(b => b.onclick = () => { sel = b.dataset.id; list(); });
    const nb = F.querySelector('#new'); if (nb) nb.onclick = create;
    F.querySelector('#back').onclick = title;
    F.querySelector('#enter').onclick = () => enter(h);
    F.querySelector('#del').onclick = () => {
      const p = F.querySelector('.nameplate'); p.innerHTML = `<span>Apagar <b>${esc(h.name)}</b> para sempre?</span><div class="yn"><button class="fbtn red" id="y">Apagar</button><button class="fbtn" id="n">Cancelar</button></div>`;
      p.querySelector('#y').onclick = () => { heroes = heroes.filter(x => x !== h); write(HKEY, heroes); try { localStorage.removeItem('pa_hero_' + h.id); } catch (e) {} sel = heroes[0] && heroes[0].id; heroes.length ? list() : create(); };
      p.querySelector('#n').onclick = list;
    };
  }
  function create() {
    let cls = 'paladino';
    F.className = 'scr-hall';
    const draw = () => {
      F.innerHTML = `<div class="bg hall"></div><div class="vig"></div><div class="plate">Criar herói</div>
        <div class="ped"><div class="ring"></div><canvas id="hc" width="128" height="128"></canvas></div>
        <div class="card side"><label>Nome do herói</label><input id="nm" maxlength="14" autocomplete="off" placeholder="Digite um nome">
        <label>Classe</label><div class="cls">${Object.entries(CLASSES).map(([k, c]) => `<button class="c ${k === cls ? 'on' : ''} ${c.ok ? '' : 'lock'}" data-c="${k}"><i class="ci ${k}"></i>${c.n}${c.ok ? '' : '<small>em breve</small>'}</button>`).join('')}</div>
        <p class="desc">${CLASSES[cls].desc}</p><div class="err" id="err"></div><button class="fbtn red big" id="mk">Criar herói</button></div>
        <button class="fbtn back" id="back">‹ Voltar</button>`;
      animHero(F.querySelector('#hc'));
      F.querySelectorAll('[data-c]').forEach(b => b.onclick = () => { if (!CLASSES[b.dataset.c].ok) { F.querySelector('#err').textContent = CLASSES[b.dataset.c].n + ' chega em breve.'; return; } cls = b.dataset.c; });
      F.querySelector('#back').onclick = () => heroes.length ? list() : title();
      F.querySelector('#mk').onclick = () => {
        const name = F.querySelector('#nm').value.trim().replace(/\s+/g, ' ');
        if (name.length < 3) { F.querySelector('#err').textContent = 'O nome precisa de pelo menos 3 letras.'; return; }
        if (heroes.some(h => h.name.toLowerCase() === name.toLowerCase())) { F.querySelector('#err').textContent = 'Você já tem um herói com esse nome.'; return; }
        const id = 'h' + Date.now().toString(36); heroes.push({ id, name, cls }); write(HKEY, heroes); sel = id; list();
      };
    };
    draw();
  }
  function enter(h) {
    write('pa_last', h.id);
    window.HERO = { id: h.id, key: 'pa_hero_' + h.id, name: h.name, cls: h.cls, audio: read('pa_audio', null) };
    F.className = 'scr-load'; F.innerHTML = `<div class="bg hall"></div><div class="vig"></div>${LOGO}<p class="tag">Entrando no mundo…</p>`;
    const s = document.createElement('script'); s.src = 'game.js';
    s.onload = () => setTimeout(() => { F.style.transition = 'opacity .5s'; F.style.opacity = '0'; setTimeout(() => { cancelAnimationFrame(raf); F.remove(); }, 520); }, 900);
    document.body.appendChild(s);
  }
  title();
})();
