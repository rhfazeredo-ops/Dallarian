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
    xama: { n: 'Xamã Gor', art: 'xama', desc: 'Orc dos Gor. Garras de perto, o Relâmpago Saltador que ricocheteia de inimigo em inimigo (cada vez mais fraco) e o Totem Ancestral, que cura um pouco quem fica perto dele.', ok: true },
    arcano: { n: 'Mago Arcano', art: 'arcano', desc: 'Elfo sangrento. Tiro Arcano de longe, 3 Mísseis Arcanos que juntos valem uma Bola de Fogo e o Teleporte Arcano para escapar.', ok: true },
  };
  // papel, distância, dificuldade (1-3), barras (ataque, defesa, magia) e as 3 habilidades (ícone da tira hab2, nome)
  const INFO = {
    paladino: ['Tanque', 'Corpo a corpo', 1, [3, 5, 3], [['pal_golpe', 'Golpe de Martelo'], ['pal_martelo', 'Martelo de Luz'], ['pal_escudo', 'Escudo de Luz']]],
    maga: ['Dano', 'Distância', 2, [5, 2, 5], [['mag_seta', 'Seta de Fogo'], ['mag_bola', 'Bola de Fogo'], ['mag_escudo', 'Escudo de Fogo']]],
    arqueiro: ['Dano', 'Distância', 2, [4, 2, 2], [['arq_flecha', 'Flecha'], ['arq_rede', 'Rede Mágica'], ['arq_dourado', 'Disparo Dourado']]],
    paladina: ['Tanque', 'Corpo a corpo', 2, [3, 5, 2], [['pld_golpe', 'Golpe de Espada'], ['pld_corte', 'Corte de Luz'], ['pld_escudo', 'Escudo de Luz']]],
    sacerdotisa: ['Cura', 'Distância', 1, [3, 3, 5], [['sac_luz', 'Luz Dourada'], ['sac_clarao', 'Clarão Sagrado'], ['sac_cura', 'Clarão Restaurador']]],
    druida: ['Cura', 'Distância', 2, [3, 3, 4], [['dru_magia', 'Magia Verde'], ['dru_brotar', 'Brotar'], ['dru_cura', 'Clarão Verde']]],
    orc: ['Dano', 'Corpo a corpo', 1, [5, 4, 1], [['orc_golpe', 'Espadão'], ['orc_pisao', 'Pisão Gor'], ['orc_sede', 'Golpe Sedento']]],
    xama: ['Dano', 'Corpo a corpo', 2, [4, 3, 4], [['xam_garras', 'Garras'], ['xam_raio', 'Relâmpago Saltador'], ['xam_totem', 'Totem Ancestral']]],
    arcano: ['Dano', 'Distância', 3, [4, 2, 5], [['arc_tiro', 'Tiro Arcano'], ['arc_misseis', 'Mísseis Arcanos'], ['arc_teleporte', 'Teleporte']]],
  };
  const ROLE_COR = { Tanque: '#6cb6ff', Dano: '#ff8a5a', Cura: '#7fe07f' };
  const icone = (id, s, arc) => { const T = window.HAB_TIRAS || {}; for (const t in T) { const i = T[t].indexOf(id); if (i >= 0) return `<i class="ski" style="width:${s}px;height:${s}px;background-image:url(img/${t}.png);background-size:${T[t].length * s}px ${s}px;background-position:-${i * s}px 0${arc ? ';filter:hue-rotate(255deg) saturate(1.3)' : ''}"></i>`; } return `<i class="ski" style="width:${s}px;height:${s}px"></i>`; };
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
      const np = F.querySelector('.np2'); if (np) { const sd = F.querySelector('.side2'), lim = (sd ? sd.offsetLeft : VW) - 8, w = np.offsetWidth; np.style.left = Math.max(20 + w / 2, Math.min(px, lim - w / 2)) + 'px'; }   // entre o botão de voltar e o painel
    };
    place();
  }

  function title() {
    place = null; F.className = 'scr-title';
    F.innerHTML = `<div class="bg art t1"></div><div class="shade"></div><div class="stars"></div>${LOGO}<p class="tag"><i></i>Um mundo inteiro cabe no seu bolso<i></i></p>
      <div class="menu"><button class="fbtn red big" id="go">Iniciar jogo</button><button class="fbtn blue" id="cfg">Configurações</button></div><div class="ver">versão de teste</div>`;
    particles('vaga');
    F.querySelector('#go').onclick = mundo40;   // dez/2026: o jogo é o 2.5D (pasta mundo40/); o 2D de cima ficou no commit git 2716994
    F.querySelector('#cfg').onclick = settings;
  }
  // O jogo em 2.5D (pasta mundo40/, feita em aventura40/): abre por cima, dentro do aplicativo. Save próprio: localStorage pa40_save
  let m40 = false;
  function mundo40() {
    if (m40) return; m40 = true; const b = F.querySelector('#go'), t = b.textContent; b.textContent = 'Abrindo…';
    const base = new URL('mundo40/', document.baseURI).href;
    fetch(base + 'jogo.html?v=' + (window.PA_VER || Date.now())).then(r => { if (!r.ok) throw new Error(r.status); return r.text(); }).then(h => {
      const f = document.createElement('iframe'); f.id = 'fm40'; f.allow = 'fullscreen; screen-wake-lock'; f.title = 'Mundo novo 2.5D';
      f.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;border:0;z-index:99999;background:#12161f';
      if (typeof SND !== 'undefined') SND.setPrefs(false, false);   // a música do jogo novo toca lá dentro
      f.srcdoc = h.replace(/<head>/i, '<head><base href="' + base + '">').replace(/(src="[^"]+\.js)"/g, '$1?v=' + (window.PA_VER || Date.now()) + '"');   // o Supabase entrega .html como texto: por isso srcdoc
      const sai = e => { if (e.source !== f.contentWindow || e.data !== 'mundo40-sair') return; removeEventListener('message', sai); f.remove(); m40 = false; b.textContent = t; };
      addEventListener('message', sai); document.body.appendChild(f); f.focus();
    }).catch(() => { m40 = false; b.textContent = 'Sem internet. Tente de novo'; setTimeout(() => { b.textContent = t; }, 2500); });
  }
  function settings() {
    place = null; const a = read('pa_audio', [1, 1]);
    F.className = 'scr-title';
    F.innerHTML = `<div class="bg art t1"></div><div class="shade"></div><div class="card cfg"><h2>Configurações</h2>
      <button class="fbtn blue" id="snd">Som: ${a[0] ? 'música e efeitos' : a[1] ? 'só efeitos' : 'desligado'}</button>
      <button class="fbtn blue" id="full">Tela cheia</button><button class="fbtn" id="back">‹ Voltar</button></div>`;
    F.querySelector('#snd').onclick = () => { const n = a[0] && a[1] ? [0, 1] : !a[0] && a[1] ? [0, 0] : [1, 1]; write('pa_audio', n); if (typeof SND !== 'undefined') SND.setPrefs(!!n[0], !!n[1]); settings(); };
    F.querySelector('#full').onclick = () => { const d = document.documentElement; (d.requestFullscreen || d.webkitRequestFullscreen || (() => {})).call(d); try { screen.orientation.lock('landscape').catch(() => {}); } catch (e) {} };
    voltar(title);
  }
  const bust = h => `img/ui/${artOf(h.cls, saveOf(h)) || 'paladino'}_busto.png`;
  function voltar(fn) {   // seta de voltar: responde ao soltar o dedo (no celular o clique às vezes se perdia) e não dispara duas vezes
    const b = F.querySelector('#back'); if (!b) return; let ok = false;
    const go = e => { if (ok || performance.now() - (window._voltouEm || 0) < 450) return; ok = true; window._voltouEm = performance.now(); e.preventDefault(); fn(); };
    b.addEventListener('pointerup', go); b.onclick = go;
  }
  function list() {
    if (!heroes.find(h => h.id === sel)) sel = heroes[0] && heroes[0].id;
    if (!heroes.length) return create();
    const h = heroes.find(h => h.id === sel);
    F.className = 'scr-hall';
    F.innerHTML = `<div class="bg art t2"></div><div class="shade r"></div><div class="plate">Seus heróis</div>
      <div class="np2"><b>${esc(h.name)}</b><span>${clsOf(h).n} · Nível ${lvlOf(h)}</span></div>
      <div class="side2"><h3>Escolha seu herói</h3><div class="hlist">${heroes.map(x => `<button class="hc ${x.id === sel ? 'on' : ''}" data-id="${x.id}"><span class="pt"><img src="${bust(x)}" alt=""><em>${lvlOf(x)}</em></span><div><b>${esc(x.name)}</b><span>${clsOf(x).n}</span><small style="color:${ROLE_COR[(INFO[x.cls] || INFO.paladino)[0]]}">${(INFO[x.cls] || INFO.paladino)[0]} · ${(INFO[x.cls] || INFO.paladino)[1]}</small></div>${x.id === sel ? '<i class="x" id="del" title="Apagar herói" aria-label="Apagar herói"></i>' : ''}</button>`).join('')}</div>
      ${['paladino', 'maga', 'arqueiro', 'arcano', 'paladina', 'sacerdotisa', 'druida', 'orc', 'xama'].some(k => !heroes.some(h => h.cls === k)) ? '<button class="fbtn red small" id="new">+ Criar herói</button>' : ''}<button class="fbtn gold big" id="enter">Entrar no mundo</button></div>
      <button class="fbtn back" id="back" title="Voltar" aria-label="Voltar"></button>`;
    particles('brasa'); pedestal(h.cls, saveOf(h));
    F.querySelectorAll('[data-id]').forEach(b => b.onclick = (e) => { if (e.target.id === 'del') return; sel = b.dataset.id; write('pa_last', sel); list(); });
    const nb = F.querySelector('#new'); if (nb) nb.onclick = create;
    voltar(title);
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
    const NOME = { paladino: 'Dallarian', maga: 'Ignara', arqueiro: 'Elarion', arcano: 'Vaelor', paladina: 'Lyandra', sacerdotisa: 'Aurélia', druida: 'Lunara', orc: 'Thrakar', xama: 'Kazhra' };
    const RACA = { paladino: 'Humano de Aldren', maga: 'Humana de Aldren', arqueiro: 'Elfo Sanvari', arcano: 'Elfo Sangrento', paladina: 'Elfa Sanvari', sacerdotisa: 'Humana de Aldren', druida: 'Elfa Noturna', orc: 'Orc Gor', xama: 'Orc Gor' };
    const has = k => heroes.some(h => h.cls === k);
    let cls = Object.keys(NOME).find(k => !has(k)) || 'maga';
    const draw = () => {
      const feito = has(cls);
      F.className = 'scr-hall';
      F.innerHTML = `<div class="bg art t2"></div><div class="shade r"></div><div class="plate">Criar herói</div>
        <div class="np2 big"><b>${NOME[cls]}</b><span>${CLASSES[cls].n} · ${RACA[cls]}</span><p>${CLASSES[cls].desc}</p>${(window.HISTORIAS || {})[cls] ? '<button class="hist" id="hist">Ver história</button>' : ''}</div>
        <div class="side2 cria"><h3>Escolha seu herói</h3><div class="cgrid">${Object.entries(CLASSES).map(([k, c]) => `<button class="c ${k === cls ? 'on' : ''} ${has(k) ? 'feito' : ''}" data-c="${k}" title="${NOME[k]}"><img src="img/ui/${artOf(k)}_busto.png" alt="">${has(k) ? '<em>✓</em>' : ''}</button>`).join('')}</div>
        ${(() => { const I = INFO[cls]; return `<div class="ficha"><div class="tags"><b style="color:${ROLE_COR[I[0]]};box-shadow:inset 0 0 0 1px ${ROLE_COR[I[0]]}">${I[0]}</b><b>${I[1]}</b><b class="dif" title="Dificuldade">${[1, 2, 3].map(k => `<u class="${k <= I[2] ? 'on' : ''}"></u>`).join('')}</b></div>
          ${['Ataque', 'Defesa', 'Magia'].map((n, i) => `<div class="bar"><span>${n}</span><i><u style="width:${I[3][i] * 20}%"></u></i></div>`).join('')}
          <div class="skills">${I[4].map(([ic, n]) => `<div>${icone(ic, 24, cls === 'arcano')}<span>${n}</span></div>`).join('')}</div></div>`; })()}
        <div class="err" id="err"></div><button class="fbtn red big" id="mk">${feito ? 'Jogar com ' + NOME[cls] : 'Criar ' + NOME[cls]}</button></div>
        <button class="fbtn back" id="back" title="Voltar" aria-label="Voltar"></button>`;
      particles('brasa'); pedestal(cls);
      F.querySelectorAll('[data-c]').forEach(b => b.onclick = () => { if (!CLASSES[b.dataset.c].ok) { F.querySelector('#err').textContent = CLASSES[b.dataset.c].n + ' chega em breve.'; return; } cls = b.dataset.c; draw(); });
      voltar(() => heroes.length ? list() : title());
      const hb = F.querySelector('#hist'); if (hb) hb.onclick = () => { const H = HISTORIAS[cls], c = document.createElement('div'); c.className = 'card confirm histc'; c.innerHTML = `<h2>${NOME[cls]}</h2><h4>Passado</h4><p class="desc">${esc(H[0])}</p><h4>Personalidade</h4><p class="desc">${esc(H[1])}</p><div class="yn"><button class="fbtn" id="n">Fechar</button></div>`; F.appendChild(c); c.querySelector('#n').onclick = () => c.remove(); };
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
