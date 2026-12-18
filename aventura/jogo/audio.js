// =====================================================================  DALLARIAN — áudio (chiptune gerado em tempo real, sem arquivos)
const SND = (() => {
  let ac = null, master, mus, sfx, noiseBuf, musOn = true, sfxOn = true;
  let mode = null, song = null, nextT = 0, step = 0, timer = null;
  const mf = m => 440 * Math.pow(2, (m - 69) / 12);
  const SCALES = { maior: [0, 2, 4, 5, 7, 9, 11], dorico: [0, 2, 3, 5, 7, 9, 10], mixo: [0, 2, 4, 5, 7, 9, 10], menor: [0, 2, 3, 5, 7, 8, 10],
    harm: [0, 2, 3, 5, 7, 8, 11], frigio: [0, 1, 4, 5, 7, 8, 10], lidio: [0, 2, 4, 6, 7, 9, 11], penta: [0, 2, 4, 7, 9, 12, 14] };
  function seeded(s) { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return () => { h = Math.imul(h ^ (h >>> 15), 2246822507); h = Math.imul(h ^ (h >>> 13), 3266489909); h ^= h >>> 16; return (h >>> 0) / 4294967296; }; }

  function init() {
    if (ac) { if (ac.state === 'suspended') ac.resume(); return; }
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
    ac = new AC();
    const comp = ac.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 4; comp.connect(ac.destination);
    master = ac.createGain(); master.gain.value = .9; master.connect(comp);
    mus = ac.createGain(); mus.gain.value = musOn ? .12 : 0; mus.connect(master);
    sfx = ac.createGain(); sfx.gain.value = sfxOn ? .55 : 0; sfx.connect(master);
    noiseBuf = ac.createBuffer(1, ac.sampleRate, ac.sampleRate); const d = noiseBuf.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    timer = setInterval(tick, 25);
    ensureTrack();
  }
  // ---------------------------------------------------------------- voices
  function tone(type, f, t, dur, g, o = {}) {
    const os = ac.createOscillator(), ga = ac.createGain(); os.type = type; os.frequency.setValueAtTime(f, t);
    if (o.slide) os.frequency.exponentialRampToValueAtTime(Math.max(20, o.slide), t + dur);
    if (o.detune) os.detune.value = o.detune;
    if (o.vib) { const l = ac.createOscillator(), lg = ac.createGain(); l.frequency.value = 5.5; lg.gain.value = o.vib; l.connect(lg); lg.connect(os.frequency); l.start(t); l.stop(t + dur + .3); }
    const a = o.a ?? .005, r = o.r ?? .08;
    ga.gain.setValueAtTime(0, t); ga.gain.linearRampToValueAtTime(g, t + a); ga.gain.setValueAtTime(g, t + Math.max(a, dur - r)); ga.gain.linearRampToValueAtTime(0, t + dur);
    let node = os;
    if (o.lp) { const f2 = ac.createBiquadFilter(); f2.type = 'lowpass'; f2.frequency.value = o.lp; os.connect(f2); node = f2; }
    node.connect(ga); ga.connect(o.dest || mus); os.start(t); os.stop(t + dur + .02);
  }
  function noise(t, dur, g, o = {}) {
    const s = ac.createBufferSource(), f = ac.createBiquadFilter(), ga = ac.createGain(); s.buffer = noiseBuf;
    f.type = o.type || 'highpass'; f.frequency.setValueAtTime(o.f || 6000, t); if (o.f2) f.frequency.exponentialRampToValueAtTime(o.f2, t + dur); f.Q.value = o.q || 1;
    ga.gain.setValueAtTime(g, t); ga.gain.exponentialRampToValueAtTime(.001, t + dur);
    s.connect(f); f.connect(ga); ga.connect(o.dest || mus); s.start(t, Math.random() * .5); s.stop(t + dur + .02);
  }

  // ---------------------------------------------------------------- songs (each region has its own melody, seeded by its id)
  function makeSong(key) {
    const [kind, id = ''] = key.split(':'), rnd = seeded(key);
    const S = { kind, steps: 64 };
    const pick = a => a[Math.floor(rnd() * a.length)];
    if (key === 'town:rakkgor') Object.assign(S, { bpm: 88, scale: SCALES.frigio, root: 50, prog: [0, 1, 0, 6], drums: 1, mv: .7, bass: 2 });
    else if (key === 'town:valsanthar') Object.assign(S, { bpm: 84, scale: SCALES.lidio, root: 58, prog: [0, 1, 4, 5], arp: 1, mv: .8, bass: 1 });
    else if (kind === 'town') Object.assign(S, { bpm: 92, scale: SCALES.maior, root: 55 + pick([0, 2, 5]), prog: pick([[0, 4, 5, 3], [0, 3, 4, 0], [0, 5, 3, 4]]), arp: 1, mv: .7, bass: 1 });
    else if (kind === 'boss') Object.assign(S, { bpm: 138, scale: SCALES.harm, root: 50, prog: [0, 5, 3, 4], drums: 1, mv: .8, bass: 2 });
    else if (kind === 'world') Object.assign(S, { bpm: 150, scale: SCALES.frigio, root: 48, prog: [0, 1, 0, 6], drums: 2, mv: .9, bass: 2 });
    else if (kind === 'sea') Object.assign(S, { bpm: 66, scale: SCALES.mixo, root: 53, prog: [0, 6, 3, 0], waves: 1, mv: .35, bass: 1 });
    else if (kind === 'flight') Object.assign(S, { bpm: 104, scale: SCALES.lidio, root: 57, prog: [0, 1, 4, 0], arp: 1, mv: .6, bass: 1 });
    else {
      const alem = id.startsWith('alem');
      Object.assign(S, { bpm: 70 + Math.floor(rnd() * 16), scale: alem ? pick([SCALES.harm, SCALES.frigio, SCALES.lidio, SCALES.dorico]) : pick([SCALES.dorico, SCALES.mixo, SCALES.penta, SCALES.menor]),
        root: 50 + Math.floor(rnd() * 8), prog: pick([[0, 3, 4, 0], [0, 5, 6, 4], [0, 2, 3, 4], [0, 6, 5, 4]]), mv: .45, bass: 1, sparse: 1 });
    }
    // melody: 64 sixteenth steps, motif of 2 bars repeated with variation
    const mel = Array(64).fill(null), rhythm = S.kind === 'boss' || S.kind === 'world' ? [0, 2, 3, 4, 6, 8, 10, 11, 12, 14] : S.sparse ? [0, 6, 8, 12] : [0, 3, 4, 6, 8, 11, 12, 14];
    let deg = 2;
    for (let b = 0; b < 2; b++) for (const s of rhythm) { if (rnd() < (S.sparse ? .35 : .18)) continue; deg = Math.max(-2, Math.min(9, deg + Math.round((rnd() - .5) * 4))); mel[b * 16 + s] = { deg, len: S.sparse ? pick([4, 6, 8]) : pick([1, 2, 2, 3]) }; }
    for (let i = 0; i < 32; i++) mel[32 + i] = mel[i] && (i < 24 || rnd() < .5) ? { ...mel[i], deg: mel[i].deg + (i >= 24 ? pick([-1, 1, 2]) : 0) } : null;
    S.mel = mel; S.melG = (S.mv || .5) * .1;
    return S;
  }
  const note = (S, deg, oct = 0) => { const n = S.scale.length, o = Math.floor(deg / n), i = ((deg % n) + n) % n; return S.root + S.scale[i] + 12 * (o + oct); };
  function playStep(S, t, i, night) {
    const bar = Math.floor(i / 16) % 4, s = i % 16, sp = 60 / S.bpm / 4, ch = S.prog[bar];
    const chord = [note(S, ch), note(S, ch + 2), note(S, ch + 4)];
    if (s === 0) for (const m of chord) { tone('sawtooth', mf(m), t, sp * 16, .022, { a: .4, r: .6, lp: night ? 700 : 1100, detune: rnd2() }); tone('triangle', mf(m + 12), t, sp * 16, .012, { a: .5, r: .6 }); }
    if (S.bass === 1 && (s === 0 || s === 8 || (S.kind === 'town' && s === 12))) tone('triangle', mf(chord[0] - 12), t, sp * 6, .16, { r: .1 });
    if (S.bass === 2 && s % 2 === 0) tone('triangle', mf(chord[0] - 12 + (s % 8 === 6 ? 7 : 0)), t, sp * 1.8, .17, { r: .04 });
    if (S.arp && s % 2 === 0) tone('square', mf(chord[(s / 2) % 3] + 12), t, sp * 1.6, .025, { lp: 2400 });
    const m = S.mel[i % 64];
    if (m) tone(S.kind === 'town' || S.kind === 'flight' ? 'square' : 'triangle', mf(note(S, m.deg, 1)), t, sp * m.len, S.melG * (night ? .7 : 1) * (S.kind === 'town' ? 1 : 1.6), { vib: 3, r: .06, lp: 3000 });
    if (S.drums) {
      if (s % 4 === 0) tone('sine', 120, t, .16, .32, { slide: 40, r: .1 });
      if (s % 8 === 4) noise(t, .14, .14, { type: 'bandpass', f: 1800, q: .8 });
      if (S.drums === 2 || s % 2 === 0) noise(t, .04, .05, { f: 8000 });
    }
    if (S.waves && s === 0 && bar % 2 === 0) noise(t, sp * 28, .05, { type: 'lowpass', f: 300, f2: 900 });
    if (S.sparse && s === 0 && bar === 0 && !night) noise(t, sp * 16, .012, { type: 'bandpass', f: 2400, q: 3 });   // wind
  }
  let det = 0; const rnd2 = () => (det = (det + 7) % 15) - 7;
  let night = false;
  function tick() {
    if (!ac || !song) return;
    while (nextT < ac.currentTime + .15) { playStep(song, nextT, step, night); nextT += 60 / (song.bpm * (night && song.sparse ? .88 : 1)) / 4; step = (step + 1) % 64; }
  }
  // ---------------------------------------------------------------- real music tracks (one reusable <audio>, routed through Web Audio)
  const TRACKS = { 'town:rakkgor': 'music/ironwood_keep.mp3', 'town:valsanthar': 'music/crimson_and_gold.mp3', 'reg:valsanthar': 'music/sunlit_woodland_path.mp3',
    'wild:aldren': 'music/vast_continent.mp3', 'town:vila': 'music/pixel_capital.mp3', 'town:porto': 'music/pixel_capital.mp3', 'town:amanhecer': 'music/pixel_capital.mp3',
    'town:aldeia': 'music/morning_in_the_village.mp3', 'town:folhaurea': 'music/golden_elven_forest.mp3', 'reg:bosque_dourado': 'music/sunlit_woodland_path.mp3',
    'reg:salteadores': 'music/bandit_camp_ostinato.mp3', 'reg:geleira': 'music/frozen_peak.mp3', 'reg:picos': 'music/frozen_peak.mp3',
    'reg:charco': 'music/swamp_loop.mp3', 'reg:pantano': 'music/swamp_loop.mp3', 'reg:mata': 'music/whispers_in_the_pines.mp3', 'reg:bosque': 'music/whispers_in_the_pines.mp3',
    'reg:caldeira': 'music/magma_cavern_pulse.mp3', 'reg:praia': 'music/island_exploration.mp3', 'boss': 'music/final_stand.mp3', 'world': 'music/final_stand.mp3' };   // 'reg:<mapa>' = música própria de um mapa
  const TVOL = .16;   // música de fundo: bem baixa (pedido do dono)
  let tEl = null, tGain = null, trackSrc = '', swapTimer = 0;
  function ensureTrack() {
    if (tEl || !ac) return;
    tEl = new Audio(); tEl.loop = true; tEl.preload = 'auto'; tEl.crossOrigin = 'anonymous'; tEl.setAttribute('playsinline', '');
    try { const src = ac.createMediaElementSource(tEl); tGain = ac.createGain(); tGain.gain.value = 0; src.connect(tGain); tGain.connect(master); }
    catch (e) { tGain = null; }
  }
  function tFade(to, sec) {
    if (tGain) { const t = ac.currentTime; tGain.gain.cancelScheduledValues(t); tGain.gain.setValueAtTime(tGain.gain.value, t); tGain.gain.linearRampToValueAtTime(to, t + sec); }
    else if (tEl) tEl.volume = Math.max(0, Math.min(1, to));
  }
  function tryPlay() { if (tEl && trackSrc && musOn && tEl.paused) { const p = tEl.play(); if (p && p.catch) p.catch(() => {}); } }
  function playTrack(src) {
    ensureTrack(); if (!tEl) return;
    if (src === trackSrc) { tryPlay(); if (src && musOn) tFade(TVOL, 1.2); return; }
    trackSrc = src; clearTimeout(swapTimer);
    const swap = () => {
      if (!trackSrc) { tEl.pause(); return; }
      tEl.src = trackSrc; tryPlay(); if (musOn) tFade(TVOL, 1.6);
    };
    if (tEl.paused) swap();              // nothing playing: start right away (keeps the user's tap "gesture")
    else { tFade(0, .8); swapTimer = setTimeout(swap, 820); }
  }
  // browsers only let audio start after a touch: retry on every touch until it plays
  for (const ev of ['pointerdown', 'touchend', 'keydown']) addEventListener(ev, () => { if (ac && ac.state === 'suspended') ac.resume(); tryPlay(); }, { capture: true });
  document.addEventListener('visibilitychange', () => { if (!tEl) return; if (document.hidden) tEl.pause(); else tryPlay(); });
  function setMode(key, isNight) {
    night = !!isNight; if (!ac || key === mode) return;
    mode = key; const t = ac.currentTime;
    playTrack(TRACKS[key] || '');
    if (TRACKS[key]) { mus.gain.cancelScheduledValues(t); mus.gain.setValueAtTime(mus.gain.value, t); mus.gain.linearRampToValueAtTime(0, t + .6); song = null; return; }
    mus.gain.cancelScheduledValues(t); mus.gain.setValueAtTime(mus.gain.value, t); mus.gain.linearRampToValueAtTime(0, t + .6);
    setTimeout(() => { if (mode !== key) return; song = makeSong(key); step = 0; nextT = ac.currentTime + .05; const t2 = ac.currentTime; mus.gain.cancelScheduledValues(t2); mus.gain.setValueAtTime(0, t2); mus.gain.linearRampToValueAtTime(musOn ? .12 : 0, t2 + 1.2); }, 650);
  }

  // ---------------------------------------------------------------- sound effects
  const FX = {
    swing: t => noise(t, .16, .25, { type: 'bandpass', f: 900, f2: 3800, q: 1.2, dest: sfx }),
    hit: t => { tone('square', 220, t, .08, .18, { slide: 90, dest: sfx }); noise(t, .06, .2, { f: 1500, dest: sfx }); },
    crit: t => { tone('square', 440, t, .1, .18, { slide: 120, dest: sfx }); tone('square', 880, t + .02, .12, .1, { slide: 300, dest: sfx }); noise(t, .1, .3, { f: 1200, dest: sfx }); },
    hurt: t => { tone('sawtooth', 160, t, .16, .22, { slide: 60, lp: 900, dest: sfx }); noise(t, .1, .15, { type: 'lowpass', f: 700, dest: sfx }); },
    block: t => { tone('sine', 1320, t, .2, .14, { dest: sfx }); tone('sine', 1980, t, .25, .08, { dest: sfx }); },
    shield: t => [0, 4, 7, 12].forEach((n, i) => tone('triangle', mf(72 + n), t + i * .05, .5, .1, { vib: 4, r: .3, dest: sfx })),
    hammer: t => tone('square', 1400, t, .3, .06, { slide: 300, dest: sfx }),
    boom: t => { tone('sine', 140, t, .45, .5, { slide: 35, r: .3, dest: sfx }); noise(t, .4, .35, { type: 'lowpass', f: 1600, f2: 200, dest: sfx }); [76, 79, 84].forEach((m, i) => tone('triangle', mf(m), t + .05 + i * .04, .4, .05, { dest: sfx })); },
    level: t => [60, 64, 67, 72, 76, 79, 84].forEach((m, i) => tone('square', mf(m), t + i * .07, i === 6 ? .6 : .14, .1, { r: .05, lp: 3500, dest: sfx })),
    coin: t => { tone('square', 1760, t, .05, .08, { dest: sfx }); tone('square', 2640, t + .06, .12, .08, { dest: sfx }); },
    epic: t => [72, 76, 79, 83, 88].forEach((m, i) => tone('triangle', mf(m), t + i * .06, .5, .08, { vib: 6, r: .3, dest: sfx })),
    quest: t => [67, 72, 76].forEach((m, i) => tone('square', mf(m), t + i * .09, .22, .08, { lp: 3000, dest: sfx })),
    done: t => [64, 67, 72, 79].forEach((m, i) => tone('square', mf(m), t + i * .08, i === 3 ? .5 : .16, .09, { lp: 3000, dest: sfx })),
    death: t => [67, 63, 60, 55].forEach((m, i) => tone('triangle', mf(m), t + i * .22, .4, .14, { vib: 3, dest: sfx })),
    click: t => tone('square', 900, t, .03, .05, { dest: sfx }),
    tele: t => tone('sawtooth', 220, t, .5, .07, { slide: 440, lp: 1200, dest: sfx }),
    roar: t => { tone('sawtooth', 90, t, 1.4, .3, { slide: 45, lp: 600, r: .6, dest: sfx }); tone('sawtooth', 93, t, 1.4, .2, { slide: 44, lp: 500, r: .6, dest: sfx }); noise(t, 1.2, .2, { type: 'lowpass', f: 500, f2: 120, dest: sfx }); },
    horn: t => [50, 50, 57].forEach((m, i) => tone('sawtooth', mf(m), t + i * .35, i === 2 ? 1.1 : .3, .12, { lp: 1100, a: .05, r: .2, vib: 2, dest: sfx })),
    wings: t => { for (let i = 0; i < 3; i++) noise(t + i * .25, .2, .2, { type: 'lowpass', f: 600, f2: 200, dest: sfx }); },
    eat: t => noise(t, .08, .1, { type: 'bandpass', f: 1200, dest: sfx }),
    vitoria: t => {   // fanfarra curta de vitória (chefe/raro/elite forte), melodia própria
      const N = [[72, 0, .09], [76, .09, .09], [79, .18, .09], [84, .27, .22], [81, .52, .11], [83, .64, .11], [84, .76, .9]];
      N.forEach(([m, d, l]) => { tone('square', mf(m), t + d, l, .1, { r: .08, lp: 3800, dest: sfx }); tone('triangle', mf(m - 12), t + d, l, .07, { dest: sfx }); });
      [[48, 0, .5], [43, .52, .24], [48, .76, 1.0]].forEach(([m, d, l]) => tone('triangle', mf(m), t + d, l, .14, { r: .15, dest: sfx }));
      [76, 79].forEach(m => tone('square', mf(m), t + .76, .9, .05, { r: .3, vib: 5, lp: 3000, dest: sfx }));
      if (tGain && musOn && !tEl.paused) { tFade(.08, .15); setTimeout(() => { if (musOn) tFade(TVOL, 1.2); }, 2100); }   // abaixa a música enquanto toca
    },
    // ---- habilidades dos heróis (sons próprios)
    luz: t => { tone('sine', mf(88), t, .18, .09, { slide: mf(93), r: .12, dest: sfx }); tone('triangle', mf(81), t + .02, .22, .06, { r: .15, dest: sfx }); noise(t, .2, .08, { type: 'bandpass', f: 7000, q: 3, dest: sfx }); },
    clarao: t => { noise(t, .45, .22, { type: 'bandpass', f: 1500, f2: 9000, q: 1.5, dest: sfx }); [76, 81, 84, 88].forEach((m, i) => tone('triangle', mf(m), t + .03 + i * .03, .45, .06, { vib: 6, r: .3, dest: sfx })); },
    cura: t => { [72, 76, 79, 84, 88].forEach((m, i) => tone('sine', mf(m), t + i * .07, .55, .08, { vib: 5, r: .35, dest: sfx })); noise(t + .1, .6, .06, { type: 'bandpass', f: 6000, q: 4, dest: sfx }); },
    espada: t => { noise(t, .14, .28, { type: 'bandpass', f: 1400, f2: 5200, q: 1.6, dest: sfx }); tone('sine', 2600, t + .05, .18, .04, { slide: 2300, dest: sfx }); },
    corteluz: t => { noise(t, .2, .3, { type: 'bandpass', f: 900, f2: 6000, q: 1.3, dest: sfx }); tone('sawtooth', 180, t, .25, .12, { slide: 60, lp: 1200, dest: sfx }); [84, 88, 91].forEach((m, i) => tone('triangle', mf(m), t + .08 + i * .04, .5, .05, { r: .35, dest: sfx })); },
    escudoluz: t => { tone('sine', 110, t, .6, .18, { lp: 600, r: .3, dest: sfx }); tone('sine', mf(84), t + .02, .5, .07, { vib: 4, r: .35, dest: sfx }); tone('sine', mf(91), t + .06, .45, .05, { r: .3, dest: sfx }); },
    arcano: t => { tone('sine', 900, t, .2, .1, { slide: 300, detune: 15, dest: sfx }); tone('square', 450, t, .15, .04, { slide: 160, lp: 2000, dest: sfx }); },
    misseis: t => [0, .09, .18].forEach((d, i) => { tone('sine', 1200 - i * 120, t + d, .16, .08, { slide: 420, dest: sfx }); noise(t + d, .08, .06, { type: 'bandpass', f: 4000, q: 3, dest: sfx }); }),
    teleporte: t => { tone('sine', 1400, t, .18, .1, { slide: 200, dest: sfx }); tone('sine', 250, t + .2, .16, .1, { slide: 1600, dest: sfx }); noise(t + .18, .12, .08, { type: 'bandpass', f: 3000, q: 2, dest: sfx }); },
    fogo: t => { noise(t, .22, .22, { type: 'bandpass', f: 600, f2: 2400, q: .8, dest: sfx }); tone('sawtooth', 200, t, .14, .05, { slide: 120, lp: 900, dest: sfx }); },
    bolafogo: t => { noise(t, .5, .3, { type: 'lowpass', f: 1800, f2: 300, dest: sfx }); tone('sawtooth', 110, t, .45, .12, { slide: 70, lp: 700, r: .25, dest: sfx }); },
    escudofogo: t => { noise(t, .9, .22, { type: 'bandpass', f: 500, f2: 1600, q: .7, dest: sfx }); tone('sawtooth', 90, t, .8, .08, { lp: 500, vib: 8, r: .4, dest: sfx }); },
    flecha: t => { tone('triangle', 330, t, .12, .14, { slide: 180, dest: sfx }); noise(t + .02, .12, .12, { type: 'bandpass', f: 2500, f2: 5000, q: 2, dest: sfx }); },
    folha: t => { noise(t, .18, .14, { type: 'bandpass', f: 2500, f2: 5000, q: 2, dest: sfx }); tone('sine', mf(79), t, .16, .07, { slide: mf(86), r: .1, dest: sfx }); tone('triangle', mf(91), t + .05, .18, .04, { r: .14, dest: sfx }); },
    brotar: t => { noise(t, .35, .16, { type: 'lowpass', f: 900, f2: 2600, dest: sfx }); tone('sine', 90, t, .3, .14, { slide: 200, lp: 800, dest: sfx }); [72, 76, 79].forEach((m, i) => tone('triangle', mf(m), t + .18 + i * .06, .3, .05, { r: .25, dest: sfx })); },
    curaverde: t => { [67, 71, 74, 79, 83].forEach((m, i) => tone('sine', mf(m), t + i * .06, .6, .07, { vib: 4, r: .4, dest: sfx })); noise(t + .05, .7, .05, { type: 'bandpass', f: 3500, q: 3, dest: sfx }); },
    espinho: t => { noise(t, .08, .12, { type: 'highpass', f: 3000, dest: sfx }); tone('square', 600, t, .06, .03, { slide: 250, lp: 2500, dest: sfx }); },
    rede: t => { noise(t, .3, .18, { type: 'lowpass', f: 2500, f2: 600, dest: sfx }); [79, 83].forEach((m, i) => tone('sine', mf(m), t + .1 + i * .06, .25, .05, { dest: sfx })); },
    dourado: t => { tone('triangle', 330, t, .12, .14, { slide: 160, dest: sfx }); tone('sine', mf(96), t + .02, .35, .07, { slide: mf(84), r: .2, dest: sfx }); noise(t + .02, .25, .1, { type: 'bandpass', f: 7000, q: 2, dest: sfx }); },
    martelo: t => { noise(t, .3, .2, { type: 'bandpass', f: 600, f2: 3000, q: 1, dest: sfx }); [79, 84, 88].forEach((m, i) => tone('triangle', mf(m), t + i * .05, .4, .06, { r: .3, dest: sfx })); },
    garras: t => [0, .04, .08].forEach((d, i) => noise(t + d, .1, .2, { type: 'bandpass', f: 1800 + i * 500, f2: 5200, q: 2, dest: sfx })),
    trovao: t => { noise(t, .12, .4, { type: 'highpass', f: 2200, dest: sfx }); noise(t + .05, .7, .34, { type: 'lowpass', f: 900, f2: 120, dest: sfx }); tone('sawtooth', 1400, t, .12, .08, { slide: 180, dest: sfx }); tone('sine', 60, t + .04, .55, .22, { slide: 34, r: .3, dest: sfx }); },
    salto: t => { noise(t, .07, .16, { type: 'highpass', f: 3500, dest: sfx }); tone('square', 1700, t, .07, .04, { slide: 420, dest: sfx }); },
    totem: t => { [0, .16].forEach(d => { tone('sine', 110, t + d, .2, .3, { slide: 55, dest: sfx }); noise(t + d, .06, .16, { type: 'lowpass', f: 700, dest: sfx }); }); [67, 70, 74].forEach((m, i) => tone('triangle', mf(m), t + .28 + i * .07, .5, .06, { vib: 4, r: .35, dest: sfx })); },
    sino: t => [[523, .2], [1046, .1], [1570, .06], [2510, .03]].forEach(([f, v]) => { tone('sine', f, t, 1.6, v, { r: 1.2, dest: sfx }); tone('sine', f * 1.003, t + .9, 1.4, v * .7, { r: 1, dest: sfx }); }),
    fala: t => tone('triangle', 520, t, .05, .05, { slide: 420, dest: sfx }),
    // ---- chefes
    carga: t => { tone('sawtooth', 70, t, 1.2, .14, { slide: 140, lp: 500, a: .2, r: .2, dest: sfx }); noise(t, 1.1, .08, { type: 'lowpass', f: 300, f2: 900, dest: sfx }); },
    investida: t => { for (let i = 0; i < 5; i++) { tone('sine', 70, t + i * .08, .1, .3, { slide: 40, dest: sfx }); noise(t + i * .08, .08, .12, { type: 'lowpass', f: 400, dest: sfx }); } },
    chuva: t => [0, .07, .15, .22, .3].forEach(d => { tone('sine', 1600, t + d, .25, .04, { slide: 300, dest: sfx }); noise(t + d + .2, .2, .15, { type: 'lowpass', f: 900, dest: sfx }); }),
    leque: t => [0, .04, .08].forEach(d => { noise(t + d, .12, .18, { type: 'bandpass', f: 1200, f2: 400, q: 1.2, dest: sfx }); tone('square', 300, t + d, .08, .05, { slide: 150, lp: 1500, dest: sfx }); }),
    zzz: t => [79, 76].forEach((m, i) => tone('sine', mf(m), t + i * .2, .4, .06, { r: .3, dest: sfx })),
  };
  let oEl = null;
  function oneShot(src) {
    if (!ac || !musOn) return false;
    if (!oEl) { oEl = new Audio(); oEl.preload = 'auto'; oEl.setAttribute('playsinline', ''); }
    oEl.src = src; oEl.volume = .35; const p = oEl.play(); if (p && p.catch) p.catch(() => {});
    if (tEl && !tEl.paused) { tFade(.03, .6); oEl.onended = () => { if (musOn) tFade(TVOL, 1.5); }; }
    return true;
  }
  function play(name) { if (!ac || !sfxOn || !FX[name]) return; try { FX[name](ac.currentTime + .01); } catch (e) { window.__fxErr = name + ': ' + e.message; } }
  function setPrefs(m, s) {
    musOn = m; sfxOn = s; if (tEl) { if (musOn) { tryPlay(); tFade(TVOL, .4); } else { tFade(0, .3); tEl.pause(); } } if (!ac) return; const t = ac.currentTime;
    mus.gain.cancelScheduledValues(t); mus.gain.setValueAtTime(musOn ? .12 : 0, t); sfx.gain.value = sfxOn ? .55 : 0;
  }
  return { init, play, oneShot, setMode, setPrefs, temTrack: k => !!TRACKS[k], get ready() { return !!ac; }, get track() { return tEl ? { src: trackSrc, paused: tEl.paused, t: Math.round(tEl.currentTime), err: tEl.error && tEl.error.code } : null; } };
})();
