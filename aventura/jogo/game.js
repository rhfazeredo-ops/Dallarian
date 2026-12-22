{
'use strict';
if (window.NPC_SHEET && window.NPC_IDS_EXTRA) for (const k in NPC_IDS_EXTRA) { const v = NPC_IDS_EXTRA[k]; NPC_SHEET.ids[k] = typeof v === 'string' ? (NPC_SHEET.ids[v] ?? 0) : v; }
// =====================================================================  DALLARIAN — engine
const CELL = 128, ROWS = ['down', 'left', 'right', 'up'];
const celOf = im => (im && im.height ? im.height / 4 : CELL);   // célula da folha do herói (o orc usa células maiores para o espadão não cortar)
const PA_WALK2 = { n: 12, fps: 12, loop: 1 };   // 12 quadros = uma passada inteira (heroi_anim2.py)
const PA = { idle: { n: 6, fps: 6, loop: 1 }, walk: { n: 12, fps: 15, loop: 1 }, attack: { n: 8, fps: 16, loop: 0 } };
const MA = { idle: { row: 0, n: 4, fps: 4 }, walk: { row: 4, n: 8, fps: 10 }, attack: { row: 8, n: 6, fps: 10 } };
const FWDV = { down: [0, 1], up: [0, -1], left: [-1, 0], right: [1, 0] };
const QCOL = { p: '#9d9d9d', c: '#ffffff', u: '#3fdc4a', r: '#4a8cff', e: '#b768f0', q: '#f4c542', l: '#ff8000' };
const box = document.getElementById('g'), cv = document.getElementById('c'), ctx = cv.getContext('2d'), UI = document.getElementById('ui');
// texto nítido: nomes, números e balões vão para uma tela na resolução real do celular (a do jogo é pequena e ampliada)
const hc = document.createElement('canvas'); hc.style.cssText = 'position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;image-rendering:auto';
cv.after(hc); const hx = hc.getContext('2d'); const TXQ = [];
const FONT = "Nunito,sans-serif";
const shade = document.createElement('canvas'), sctx = shade.getContext('2d');

// ---------------------------------------------------------------- assets
const IM = {};
const ARC = !!(window.HERO && window.HERO.cls === 'arcano');   // Mago Arcano (elfo sangrento): usa a base da maga, magias roxas
const PLD = !!(window.HERO && window.HERO.cls === 'paladina');   // Paladina (elfa de espada e escudo): corpo a corpo como o paladino
const MAGA = !!(window.HERO && (window.HERO.cls === 'maga' || ARC));   // classe do herói: Paladino (padrão), Maga de Fogo ou Arqueiro Élfico
const ARQ = !!(window.HERO && window.HERO.cls === 'arqueiro');
const SAC = !!(window.HERO && window.HERO.cls === 'sacerdotisa');   // Sacerdotisa (humana do Sol): luz dourada no alvo, clarão em cone, clarão que cura
const DRU = !!(window.HERO && window.HERO.cls === 'druida');   // Druida (elfa noturna): magia verde, plantas que atacam, clarão verde que cura
const ORC = !!(window.HERO && window.HERO.cls === 'orc');   // Guerreiro Gor (orc vermelho): espadão, Pisão que atordoa, Golpe Sedento que cura
const XAM = !!(window.HERO && window.HERO.cls === 'xama');   // Xamã Gor: garras, relâmpago que ricocheteia, totem que cura
const GOR = ORC || XAM;
const HSPR = XAM ? 'xam' : ORC ? 'orc' : DRU ? 'dru' : SAC ? 'sac' : PLD ? 'pld' : ARC ? 'arc' : MAGA ? 'maga' : ARQ ? 'arq' : 'paladino';
const VINI = window.HERO && window.VISUAL_INI && VISUAL_INI[window.HERO.cls];   // visual inicial desta classe (data17.js)
const imgList = { anjo: 'anjo', idle: HSPR + '_idle', walk: HSPR + '_walk', attack: HSPR + '_attack', bub: 'fx_escudo_luz', ham: 'fx_martelo_luz', gnd: 'fx_terra_santa',
  npcs: 'npcs', mounts: 'mounts', perg: 'perg', tabua: 'tabua', grifo2: 'grifo2', mantic: 'mantic', hipo: 'hipo', flame: 'chama_azul', erva: 'erva', cogumelo: 'cogumelo', cristal: 'cristal', rede: 'rede', grifo: 'grifo', icons: 'icones', hab: 'hab', hab2: 'hab2', hab3: 'hab3', hab4: 'hab4', hab5: 'hab5', hab6: 'hab6', hab7: 'hab7', art: 'art', ico2: 'ico2', montarias: 'montarias' };
for (const k in MOBS) imgList[MOBS[k].img] = MOBS[k].img;
for (const k of (window.PETS || [])) imgList['pet_' + k] = 'pet_' + k;
let toLoad = 0, loadedN = 0;
function loadImg(key, src) { toLoad++; const i = new Image(); i.crossOrigin = 'anonymous'; i.onload = () => loadedN++; i.onerror = () => loadedN++; i.src = src; IM[key] = i; }
for (const k of ['altar', 'esqueleto', 'celeiro', 'tumulo', 'portao', 'ninho']) imgList['hsp_' + k] = 'hsp_' + k;   // cenário da história (data23.js)
Object.assign(imgList, { bauD0: 'bau_dourado_fechado', bauD1: 'bau_dourado_aberto', bauM0: 'bau_maldito_fechado', bauM1: 'bau_maldito_aberto', dgE: 'dg_entrada', dgR: 'dg_raide', dgS: 'dg_saida' });   // arte do dono (gpt/baus_entradas.py)
if (VINI) Object.assign(imgList, { idle0: VINI.spr + '_idle', walk0: VINI.spr + '_walk', attack0: VINI.spr + '_attack' });
if (VINI && VINI.spr === 'pla0') Object.assign(imgList, { escudo0: 'pla0_escudo', golpe0: 'pla0_golpe' });
if (window.HERO && window.HERO.cls === 'orc') imgList.pisao0 = 'orc_pisao';
if (XAM) Object.assign(imgList, { garra0: 'xam_garra', raio0: 'xam_raio', totem: 'xam_totem' });
for (const k of ['portao', 'parede', 'canto', 'camas', 'tumulo', 'armario', 'sino']) imgList['pdp_' + k] = 'pdp_' + k;   // cenário das missões pessoais (data25.js)
const VEXT = (window.HERO && window.VISUAL_EXTRA && VISUAL_EXTRA[window.HERO.cls]) || [];   // skins extras de visual (data17.js)
for (const v of VEXT) { for (const k of ['idle', 'walk', 'attack']) imgList[k + '_' + v.id] = v.spr + '_' + k; if (imgList.pisao0) imgList['pisao_' + v.id] = v.spr + '_pisao'; if (imgList.golpe0) imgList['golpe_' + v.id] = v.spr + '_golpe'; }   // orc: Pisão batendo o pé (gpt/heroi_anim2.py orc pisao)   // paladina: batida de escudo e golpe vertical do Corte de Luz
for (const k in imgList) loadImg(k, 'img/' + imgList[k] + '.png');
let WORLD = null;
// Níveis reequilibrados (pedido do dono, dez/2026): o canto nordeste (Rakk'Gor e Lunária) vira terra de começo (1–9)
// e o fim de jogo (50–60) fica no meio de Além. Monstros seguem o nível novo; missões dadas ali andam junto (lvShift).
// Dungeons e chefes de mundo mantêm o nível deles.
const LV_NOVO = { outono: '1-5', cristal: '3-7', cemiterio: '5-9', selva: '31-34', vidro: '33-36', recife: '35-38', mangue: '37-40',
  ossos: '40-43', fungos: '43-46', abismo: '50-53', partidas: '54-57', trono: '57-60' };
const LV_VILA = { rakkgor: 'outono' };   // Lunária mudou para o oeste (dez/2026): não anda mais com a Floresta de Cristal   // vila anda junto com o mapa vizinho
function aplicarNiveis(w) {
  for (const id in LV_NOVO) { const r = w.regions[id]; if (!r || !r.lvl) continue; r.lvShift = +LV_NOVO[id].split('-')[0] - +r.lvl.split('-')[0]; r.lvl = LV_NOVO[id]; }
  for (const v in LV_VILA) if (w.regions[v]) w.regions[v].lvShift = w.regions[LV_VILA[v]].lvShift || 0;
  const onde = {}; for (const id in w.regions) for (const n of w.regions[id].npcs || []) onde[n.id] = id;
  for (const e of window.ESCONDIDOS || []) if (!onde[e.id]) onde[e.id] = e.region;
  for (const q of QUESTS) { if (q.esp === 'main' || q.lvFixo) continue; const rg = w.regions[q.av] && w.regions[q.av].lvShift != null ? q.av : onde[q.giver], s = rg && w.regions[rg] && w.regions[rg].lvShift;
    if (s) q.lv = Math.max(1, q.lv + s); }
}
fetch('data/world.json').then(r => r.json()).then(w => { WORLD = w; aplicarNiveis(w);
  for (const id in window.NPC_MUDA || {}) { const [rg, x, y, gryph] = NPC_MUDA[id]; for (const k in w.regions) w.regions[k].npcs = (w.regions[k].npcs || []).filter(n => n.id !== id); if (w.regions[rg]) w.regions[rg].npcs.push(gryph ? { id, x, y, gryph } : { id, x, y }); }   // vendedores de montaria em cada vila (data22.js)
  { let k = 0; for (const id in w.regions) for (const s of w.regions[id].spawns || []) if (s.elite && k++ % 5 >= 3) s.elite = false; }   // menos elites (pedido do dono): fica 3 de cada 5
  for (const id in w.regions) loadImg('mini_' + id, 'img/world/mini/' + id + '.png'); boot(); });
const TILE = 2048, tiles = new Map();
function tileImg(id, tx, ty) {
  const k = id + '/' + tx + '_' + ty; let t = tiles.get(k);
  if (!t) { t = new Image(); t.crossOrigin = 'anonymous'; t.src = 'img/world/' + id + '/' + tx + '_' + ty + '.' + ((WORLD.regions[id.replace(/_top$/, '')] || {}).ext || 'png'); tiles.set(k, t);
    if (tiles.size > 20) { for (const [kk, im] of tiles) { if (!kk.startsWith(id + '/')) { tiles.delete(kk); if (tiles.size <= 14) break; } } } }
  return t.complete && t.naturalWidth ? t : null;
}
// draw the map of region `id` placed at (ox, oy) in screen space, for the view rectangle [vx, vy, vw, vh] in region coords
function drawRegionView(id, vx, vy, vw, vh, ox, oy, comTopo) {
  const r = WORLD.regions[id], mini = IM['mini_' + id], ms = mini && mini.naturalWidth ? mini.naturalWidth / r.w : 0;
  const tx0 = Math.max(0, Math.floor(vx / TILE)), ty0 = Math.max(0, Math.floor(vy / TILE)), tx1 = Math.min(Math.ceil(r.w / TILE) - 1, Math.floor((vx + vw) / TILE)), ty1 = Math.min(Math.ceil(r.h / TILE) - 1, Math.floor((vy + vh) / TILE));
  for (let ty = ty0; ty <= ty1; ty++) for (let tx = tx0; tx <= tx1; tx++) {
    const im = tileImg(id, tx, ty), X = tx * TILE - vx + ox, Y = ty * TILE - vy + oy;
    if (im) { ctx.drawImage(im, X, Y); if (comTopo && r.flat) { const t = tileImg(id + '_top', tx, ty); if (t) ctx.drawImage(t, X, Y); } }
    else if (ms) { const w2 = Math.min(TILE, r.w - tx * TILE), h2 = Math.min(TILE, r.h - ty * TILE); ctx.drawImage(mini, tx * TILE * ms, ty * TILE * ms, w2 * ms, h2 * ms, X, Y, w2, h2); }
  }
}
function prefetchAround(id, x, y) { const r = WORLD.regions[id]; for (let ty = Math.floor((y - 700) / TILE); ty <= Math.floor((y + 700) / TILE); ty++) for (let tx = Math.floor((x - 900) / TILE); tx <= Math.floor((x + 900) / TILE); tx++) if (tx >= 0 && ty >= 0 && tx * TILE < r.w && ty * TILE < r.h) tileImg(id, tx, ty); }

// ---------------------------------------------------------------- screen (always landscape)
let rotated = false, GW = 0, GH = 0, S = 2, VW = 0, VH = 0;
function layout() {
  const w = innerWidth, h = innerHeight; rotated = h > w;
  GW = rotated ? h : w; GH = rotated ? w : h;
  box.style.width = GW + 'px'; box.style.height = GH + 'px';
  box.style.transform = rotated ? 'rotate(90deg) translateY(-100%)' : 'none';
  S = Math.max(1, GH / 320); VW = Math.ceil(GW / S); VH = Math.ceil(GH / S);
  cv.width = shade.width = VW; cv.height = shade.height = VH; ctx.imageSmoothingEnabled = false;
  const dpr = Math.min(3, devicePixelRatio || 1); hc.width = Math.round(GW * dpr); hc.height = Math.round(GH * dpr); hc.K = GW * dpr / VW;
}
addEventListener('resize', layout); layout();
function toGame(cx, cy) { let gx = cx, gy = cy; if (rotated) { gx = cy; gy = innerWidth - cx; } return [gx / S, gy / S]; }

// ---------------------------------------------------------------- save / state
const SAVE_KEY = (window.HERO && window.HERO.key) || 'dallarian_v2';
const HERO_NAME = (window.HERO && window.HERO.name) || 'Dallarian';
const ARQ_SV = !!(window.HERO && (window.HERO.cls === 'arqueiro' || window.HERO.cls === 'arcano' || window.HERO.cls === 'paladina' || window.HERO.cls === 'druida'));
// vila onde cada raça nasce (pedido do dono): orc em Rakk'Gor, elfa noturna em Lunária, elfos do sol e sangrentos em Folháurea, humanos em Ribeira
const CASA = !window.HERO ? 'aldeia' : GOR ? 'rakkgor' : window.HERO.cls === 'druida' ? 'lunaria' : ARQ_SV ? 'folhaurea' : 'aldeia', LESTE = CASA === 'rakkgor' || CASA === 'lunaria';
const inicioCasa = () => CASA === 'rakkgor' ? { region: 'rakkgor', x: 2640, y: 1580 } : CASA === 'lunaria' ? { region: 'lunaria', x: (WORLD.regions.lunaria.statue || [2400, 1440])[0], y: (WORLD.regions.lunaria.statue || [2400, 1440])[1] + 110 } : CASA === 'folhaurea' && WORLD.startElfo ? WORLD.startElfo : WORLD.start;   // elfo (o ARQ de verdade é declarado mais abaixo)
function freshSave() {
  return { lvl: 1, xp: 0, money: 0, bags: [], inv: [{ id: 'pedra_regresso', q: 1 }, { id: 'pocao', q: 3 }, { id: 'mana1', q: 2 }, { id: 'pao', q: 4 }, { id: 'agua', q: 4 }].concat(Array(11).fill(null)),
    eq: Array(6).fill(null), quests: {}, region: null, x: 0, y: 0, flights: LESTE ? [CASA, 'vila'] : [CASA], home: CASA, hearthAt: 0, hp: null, mp: null, tal: {}, clock: 0.3, mapv: 2, resp: {}, rest: 0, restAt: Date.now(), restTown: true, audio: [1, 1], wbAnn: {}, lang: { sanvari: ARQ_SV ? 100 : 0, gor: 0, humano: ARQ_SV ? 0 : 100 }, rep: { sanvari: ARQ_SV ? 3000 : 1000, gor: 0, humano: 1000 }, scrolls: [] };
}
let SV = freshSave();
try { const raw = localStorage.getItem(SAVE_KEY); if (raw) SV = Object.assign(freshSave(), JSON.parse(raw)); } catch (e) {}
while (SV.eq.length < 6) SV.eq.push(null);
if (window.HERO && window.HERO.audio) SV.audio = window.HERO.audio;
if (SV.mapv !== 2) { SV.x *= 2; SV.y *= 2; if (SV.region === 'vila' || SV.region === 'valsanthar') SV.x = -1; SV.mapv = 2; }   // maps doubled in size
if (SV.talv !== 2) { if (Object.keys(SV.tal || {}).length) setTimeout(() => { try { msg('Os talentos foram refeitos para cada herói: seus pontos voltaram, distribua de novo!', '#f4b840'); } catch (e) {} }, 6000); SV.tal = {}; SV.talv = 2; }
if (SV.capv !== 1) { if (SV.region === 'vila') SV.x = -1; SV.capv = 1; }   // a Vila de Aldren virou a Cidade Real (mapa novo)
if (SV.cidv !== 1) { if (SV.region === 'valsanthar' || SV.region === 'rakkgor') SV.x = -1; SV.cidv = 1; }   // Valsanthar virou floresta e Rakk'Gor virou acampamento (dono, dez/2026)
if (SV.portov !== 1) { if (SV.region === 'porto') SV.x = -1; SV.portov = 1; }   // o Porto de Brumamar foi refeito (mapa novo)
SV.lang = Object.assign({ sanvari: 0, gor: 0, humano: ARQ_SV ? 0 : 100 }, SV.lang); SV.rep = Object.assign({ sanvari: 1000, gor: GOR ? 3000 : 0, humano: 1000 }, SV.rep);
if (ARQ_SV) SV.lang.sanvari = 100;   // elfo já nasce falando Sanvarês
if (SV.corpo) setTimeout(() => { P.fantasma = true; }, 0);   // saiu do jogo como espírito: continua espírito
function save() { if (!R) return; try { SV.region = R.id; SV.x = Math.round(P.x); SV.y = Math.round(P.y); SV.hp = Math.round(P.hp); SV.mp = Math.round(P.mp); SV.clock = clock; SV.restAt = Date.now(); SV.restTown = !!R.safe; localStorage.setItem(SAVE_KEY, JSON.stringify(SV)); } catch (e) {} }

// ---------------------------------------------------------------- stats
const xpNext = l => 60 * l + 12 * l * l;
const qXP = q => Math.round(xpNext(q.lv) * .33);   // classic pace
const qMoney = q => Math.round(30 * Math.pow(q.lv, 1.35));
const T = id => SV.tal[id] || 0;
function talentPoints() { return Math.max(0, SV.lvl - 9); }
function spentPoints() { return Object.values(SV.tal).reduce((a, b) => a + b, 0); }
function bonus() { let hp = 0, dmg = 0, mp = 0; for (const id of SV.eq) if (id && ITEMS[id]) { hp += ITEMS[id].hp || 0; dmg += ITEMS[id].dmg || 0; mp += ITEMS[id].mp || 0; } if (window.__conjOk) { const c = bonusConjuntos(); hp += c.hp; dmg += c.dmg; mp += c.mp; } return { hp, dmg, mp }; }
const fraco = () => SV.fraco && SV.fraco > Date.now();   // enfraquecido por reviver na estátua (5 min)
const maxHp = () => Math.round((100 + 24 * (SV.lvl - 1) + bonus().hp) * (1 + .04 * T('pele')) * (fraco() ? .75 : 1));
const maxMp = () => Math.round((80 + 14 * (SV.lvl - 1) + bonus().mp) * (1 + .05 * T('devocao')));
const atkDmg = () => (18 + 5 * (SV.lvl - 1) + bonus().dmg) * (1 + .03 * T('braco'));
const spellPow = () => (1 + .06 * T('luz')) * (1 + .3 * bonus().mp / (100 + 14 * SV.lvl));
const critCh = () => .05 + .02 * T('certeiro');
const critMul = () => 1.5 + .25 * T('furia');
const BASE_SPD = 115;   // a pé (era 74: atravessar o mapa demorava demais)
const moveSpd = () => (P && P.escudo ? .8 : 1) * BASE_SPD * (1 + .04 * T('impeto')) * (P && P.mt != null ? 1 + ITEMS[P.mtId].spd : 1);
const dmgTaken = () => 1 - .02 * T('bastiao');
const resist = () => Math.min(.6, .1 * T('resel'));
const cdMul = () => 1 - .08 * T('rapida');
const costMul = () => T('graca') ? .75 : 1;
function fmtMoney(c) {
  const o = Math.floor(c / 10000), p = Math.floor(c / 100) % 100, b = c % 100; const out = [];
  if (o) out.push(`<span>${o}<i class="co"></i></span>`); if (p || o) out.push(`<span>${p}<i class="cp"></i></span>`); out.push(`<span>${b}<i class="cb"></i></span>`);
  return `<span class="coin">${out.join('')}</span>`;
}
function moneyParts(c) { return [Math.floor(c / 10000), Math.floor(c / 100) % 100, c % 100]; }
function plainMoney(c) { const [o, p, b] = moneyParts(c); return [o && o + ' ouro', p && p + ' prata', b && b + ' bronze'].filter(Boolean).join(', ') || '0 bronze'; }

// ---------------------------------------------------------------- inventory (bags)
function slotCount() { return 16 + SV.bags.reduce((a, b) => a + ITEMS[b].slots, 0); }
function fixInv() { const n = slotCount(); while (SV.inv.length < n) SV.inv.push(null); }
function countItem(id) { return SV.inv.reduce((a, s) => a + (s && s.id === id ? s.q : 0), 0); }
function addItem(id, q = 1) {
  if (!ITEMS[id]) return false; if (ITEMS[id].type === 'mount' && SV.colM) SV.colM[id] = 1;
  const st = ITEMS[id].stack || 1; fixInv();
  for (const s of SV.inv) if (s && s.id === id && s.q < st) { const t = Math.min(q, st - s.q); s.q += t; q -= t; if (!q) return true; }
  for (let i = 0; i < SV.inv.length && q > 0; i++) if (!SV.inv[i]) { const t = Math.min(q, st); SV.inv[i] = { id, q: t }; q -= t; }
  if (q > 0) { msg('Suas bolsas estão cheias.', '#ff8a7a'); return false; }
  return true;
}
function removeItem(id, q) { for (let i = SV.inv.length - 1; i >= 0 && q > 0; i--) { const s = SV.inv[i]; if (s && s.id === id) { const t = Math.min(q, s.q); s.q -= t; q -= t; if (!s.q) SV.inv[i] = null; } } }
function freeSlots() { fixInv(); return SV.inv.filter(s => !s).length; }
function lootMsg(id) { const I = ITEMS[id]; msg('Saque: [' + I.n + ']', QCOL[I.q || (I.type === 'quest' ? 'q' : 'p')]); }

// ---------------------------------------------------------------- quests
// LÍNGUAS DESLIGADAS (pedido do dono, dez/2026): todo mundo entende todo mundo. Com LINGUAS = true volta tudo:
// texto embaralhado, % de fluência, missões que pedem q.fl, pergaminhos de língua e as missões de aprender língua.
const LINGUAS = false;
// história principal: quem nasce entre os elfos (Folháurea) começa por lá — as 4 primeiras missões trocam (data16.js, HS_ELFO)
if (LESTE && window.HS_LESTE) { for (const q of (CASA === 'lunaria' && window.HS_LUNAR ? HS_LUNAR : HS_LESTE)) { const i = QUESTS.findIndex(o => o.id === q.id); if (i >= 0) QUESTS[i] = q; } QUESTS.find(q => q.id === 'hs_1').giver = CASA === 'lunaria' ? 'aelyra' : 'thrakka'; const q5 = QUESTS.find(q => q.id === 'hs_5'); if (q5) q5.giver = CASA === 'lunaria' ? 'lyssa_lua' : 'lyssa_outono'; }
else if (ARQ_SV && window.HS_ELFO) { for (const q of HS_ELFO) { const i = QUESTS.findIndex(o => o.id === q.id); if (i >= 0) QUESTS[i] = q; } const q5 = QUESTS.find(q => q.id === 'hs_5'); if (q5) q5.giver = 'lyssa_dourado'; }
if (!LINGUAS) {
  const L = QUESTS.filter(q => q.obj.type === 'lang'), ids = new Set(L.map(q => q.id)), antes = id => { while (ids.has(id)) id = L.find(q => q.id === id).req; return id; };
  for (const q of QUESTS) if (ids.has(q.req)) q.req = antes(q.req);
  for (let i = QUESTS.length - 1; i >= 0; i--) if (ids.has(QUESTS[i].id)) QUESTS.splice(i, 1);
}
const MINHA_CLASSE = (window.HERO && window.HERO.cls) || 'paladino';
for (let i = QUESTS.length - 1; i >= 0; i--) if (QUESTS[i].cls && QUESTS[i].cls !== MINHA_CLASSE) QUESTS.splice(i, 1);   // missões pessoais: só as do herói (data25.js)
const QBY = Object.fromEntries(QUESTS.map(q => [q.id, q]));
const qst = id => SV.quests[id] && SV.quests[id].st;
function qProg(q) {
  const s = SV.quests[q.id]; if (!s) return 0;
  if (q.obj.type === 'kill') return s.c || 0;
  if (q.obj.type === 'loot' || q.obj.type === 'collect') return Math.min(q.obj.n, countItem(q.obj.item));
  if (q.obj.type === 'lang') return Math.min(q.obj.n, Math.floor(SV.lang[q.obj.lang] || 0));
  if (q.obj.type === 'inspect' || q.obj.type === 'wave' || q.obj.type === 'escort' || q.obj.type === 'hold') return s.c || 0;
  return 0;
}
function qReady(q) { if (qst(q.id) !== 'a') return false; if (q.obj.type === 'talk') return true; return qProg(q) >= q.obj.n; }
function qTurnIn(q) { return q.obj.type === 'talk' ? q.obj.npc : (q.vai || q.giver); }
const npcRace = N => N && (N.race || (ARQ_SV ? 'humano' : undefined));   // para o elfo, quem não é Sanvari/Gor fala a Língua Comum
const qRace = q => npcRace(NPCS[q.giver]);
function qOpen(q) { return (!SV.quests[q.id] || (q.rpt && qst(q.id) === 'd')) && (!q.req || qst(q.req) === 'd') && (!q.req2 || qst(q.req2) === 'd') && SV.lvl >= (q.cls ? q.lv : q.lv - 2); }
function qFluent(q) { return !LINGUAS || !q.fl || (SV.lang[qRace(q)] || 0) >= q.fl; }
function qAvail(q) { return qOpen(q) && qFluent(q); }
function npcMark(id) {
  if (QUESTS.some(q => qTurnIn(q) === id && qReady(q))) return 'ready';
  if (QUESTS.some(q => q.giver === id && qAvail(q))) return 'avail';
  if (QUESTS.some(q => qTurnIn(q) === id && qst(q.id) === 'a')) return 'prog';
  return null;
}
function objText(q, fresh) {
  const o = q.obj, p = fresh ? 0 : qProg(q);
  if (o.type === 'kill') return `${MOBS[o.mob].n}: ${p}/${o.n}`;
  if (o.type === 'inspect') return `${o.rot || 'Pistas encontradas'}: ${p}/${o.n}`;
  if (o.type === 'escort') return p ? `${NPCS[o.npc].n} chegou em segurança` : `Escolte ${NPCS[o.npc].n} até o destino`;
  if (o.type === 'hold') return p ? 'Vigília cumprida' : `Resista no local: ${Math.floor((SV.quests[q.id] || {}).t || 0)}/${o.seg}s`;
  if (o.type === 'wave') return p ? 'Local defendido' : 'Defenda o local';
  if (o.type === 'loot' || o.type === 'collect') return `${ITEMS[o.item].n}: ${p}/${o.n}`;
  if (o.type === 'lang') return `Fluência em ${FACTIONS[o.lang].lang}: ${p}/${o.n}%`;
  return `Fale com ${NPCS[o.npc].n}`;
}
function needsItem(item) { return QUESTS.some(q => qst(q.id) === 'a' && (q.obj.type === 'loot' || q.obj.type === 'collect') && q.obj.item === item && countItem(item) < q.obj.n); }

// ---------------------------------------------------------------- world
let R = null, mobs = [], nodes = [], npcs = [];
const fxs = [], grounds = [], nums = [], msgs = [], teles = [];
let banner = { t: 9, text: '', sub: '' }, fade = 0, fadeCb = null, fadeDir = 0, clock = SV.clock || .3;
function msg(t, c = '#fbe4a0') { msgs.push({ t: 0, s: t, c }); if (msgs.length > 5) msgs.shift(); }
function num(x, y, s, c, big) { nums.push({ x, y, t: 0, s: String(s), c, big }); }
function rnd(a, b) { return a + Math.random() * (b - a); }
function regionRange(r) { if (!r.lvl) return [1, 1]; const [a, b] = r.lvl.split('-').map(Number); return [a, b]; }
function mobStats(k, lv, elite) {
  const D = MOBS[k];
  // toughness: about 6-7 swings for a mob of your level (expected artifact damage included), ~15 for an elite
  let hp = (18 + 5 * (lv - 1) + 2.2 * lv) * 6.2 * D.hpM, dmg = (100 + 24 * (lv - 1)) / 13 * D.dmgM;
  if (elite) { hp *= 2.6; dmg *= 1.5; }
  return { hp: Math.round(hp), dmg: Math.round(dmg) };
}
function mkMob(sp) {
  const D = MOBS[sp.k], [a, b] = regionRange(R);
  let lv = D.lv || (a + Math.floor(Math.random() * (b - a + 1)));
  if (D.lv && R.lvShift && !D.world && !R.dg && !D.lvNovo) lv = Math.max(1, D.lv + R.lvShift);   // monstro de nível fixo num mapa que mudou de nível
  if (D.rare) lv = b + 1;
  const elite = !!sp.elite && !D.boss && !D.rare; if (elite) lv += 1;
  const st = mobStats(sp.k, lv, elite);
  if (R && R.dg && SV.dgDifAtual === 'dificil') { st.hp = Math.round(st.hp * 1.6); st.dmg = Math.round(st.dmg * 1.35); }   // dungeon no Difícil: +60% vida, +35% dano
  return { k: sp.k, x: sp.x, y: sp.y, sx: sp.x, sy: sp.y, lv, elite, rare: !!D.rare, mhp: st.hp, hp: st.hp, dmg: st.dmg, sp,
    dir: 'down', st: 'idle', t: Math.random(), flash: 0, cd: 0, dead: 0, resp: 0, wx: sp.x, wy: sp.y, wt: Math.random() * 3, hitDone: false, show: 0, agg: false, evade: false };
}
// chão livre mais perto (mapas redesenhados podem ter posto pedra/árvore em cima de um ponto antigo)
function portalSpot(x, y) {   // clareira para a porta da dungeon: nada bloqueando, sem água e sem copa de árvore por cima num raio de ~75
  const ok = (a, b) => { if (a < 120 || b < 120 || a > R.w - 120 || b > R.h - 120) return false;
    if (R.id === 'charco' && window.PD_POS && Math.abs(a - PD_POS.mosteiro[0]) < 340 && Math.abs(b - PD_POS.mosteiro[1]) < 300) return false;   // o Mosteiro do Leão fica livre para a missão pessoal
    for (let k = 0; k < 13; k++) { const r = k ? 75 : 0, an = k / 12 * 6.283, X = a + Math.cos(an) * r, Y = b + Math.sin(an) * r * .8;
      if (blockedAt(X, Y, 8) || waterAt(R, X, Y) || underTop(X, Y)) return false; } return true; };
  for (let d = 0; d < 1400; d += 24) for (let k = 0; k < (d ? 24 : 1); k++) { const a = k / 24 * 6.283, X = x + Math.cos(a) * d, Y = y + Math.sin(a) * d; if (ok(X, Y)) return [Math.round(X), Math.round(Y)]; }
  return freeSpot(x, y, 46);
}
function freeSpot(x, y, r = 16) {
  const ok = (a, b) => a > 40 && b > 40 && a < R.w - 40 && b < R.h - 40 && !blockedAt(a, b, r) && !waterAt(R, a, b);
  if (ok(x, y)) return [x, y];
  for (let d = 16; d < 900; d += 16) for (let k = 0; k < 16; k++) { const a = k / 16 * 6.283, X = x + Math.cos(a) * d, Y = y + Math.sin(a) * d; if (ok(X, Y)) return [Math.round(X), Math.round(Y)]; }
  return [x, y];
}
// missão especial (chefe): ! e ? vermelhos
const qCor = q => q.esp === 'main' ? '#ffd23a' : q.esp === 'dg' ? '#4ade5a' : q.esp === 'pessoal' ? '#c89cff' : q.esp ? '#ff3b3b' : '#4aa8ff';   // principal dourada, dungeon verde, chefe do mundo vermelha, secundária azul
function npcEsp(id) { const q = QUESTS.find(q => qTurnIn(q) === id && qReady(q)) || QUESTS.find(q => q.giver === id && qAvail(q)); return q ? qCor(q) : ''; }
function enterRegion(id, x, y, silent) { PFXJ.clear(); shots.length = 0; if (typeof mshots !== 'undefined') mshots.length = 0;
  R = WORLD.regions[id];
  const sps = R.safe ? [] : R.spawns.map((sp, i) => ({ ...sp, key: R.id + ':' + i }));
  for (const id in WBOSS) if (WBOSS[id].region === R.id) { const [fx, fy] = freeSpot(WBOSS[id].x, WBOSS[id].y, 30); sps.push({ k: id, x: fx, y: fy, key: 'wb:' + id }); }
  mobs = sps.map(mkMob); const now = Date.now();
  if (R.dg) { for (const k in SV.resp) if (k.startsWith(R.id + ':')) delete SV.resp[k]; }   // na dungeon tudo volta ao entrar de novo (o chefe também)
  bauDG = null;
  for (const m of mobs) { const due = SV.resp[m.sp.key]; if (due && due > now) { m.dead = 99; m.hp = 0; m.resp = (due - now) / 1000; } }
  teles.length = 0;
  if (R.safe && !silent && SV.lvl < LEVEL_CAP) { msg('Você está numa cidade: descansando (XP descansado acumula).', '#8cc8ff'); }
  nodes = R.nodes.map(n => ({ ...n, gone: 0 }));
  if (LINGUAS) for (const L of LANG_NODES) if (L.region === R.id && !SV.scrolls.includes(L.id)) { const [fx, fy] = freeSpot(L.x, L.y, 14); nodes.push({ item: L.lang === 'gor' ? 'tabua' : 'perg', x: fx, y: fy, sid: L.id, scroll: FACTIONS[L.lang].scroll, gone: 0 }); }
  SV.pgAchou = SV.pgAchou || {}; for (const G of window.PERGAMINHOS || []) if (G.onde === R.id && !SV.pgAchou[G.id]) {   // pergaminhos das Crônicas no chão (data24.js)
    let h = 0; for (const c of G.id) h = (h * 31 + c.charCodeAt(0)) >>> 0; const [fx, fy] = freeSpot(R.w * (.18 + .64 * (h % 997) / 997), R.h * (.18 + .64 * ((h >> 10) % 991) / 991), 14);
    nodes.push({ item: 'perg', x: fx, y: fy, pg: G.id, gone: 0 }); }
  totens.length = 0; pdCols(); anjo = lugarAnjo(); if (anjo && !anjo.cidade && !R.cols.some(c => c.anjo)) { const c = [anjo.x, anjo.y + 4, 30]; c.anjo = 1; R.cols.push(c); }
  portais = R.dg ? [{ id: '__sair', x: R.saida[0] - 10, y: R.saida[1] - 90 }] : Object.entries(window.DUNGEONS || {}).filter(([id, D]) => D.region === R.id && (!D.raid || dgPode(id))).map(([id, D]) => { const [fx, fy] = portalSpot(D.x, D.y); return { id, x: fx, y: fy }; });
  const escondidos = (window.ESCONDIDOS || []).filter(e => e.region === R.id && !(typeof avOculto === 'function' && avOculto(e.id))).map(e => { if (e.gryph) return { id: e.id, x: e.x, y: e.y, gryph: e.gryph }; const [fx, fy] = e.fx != null ? portalSpot(e.fx * R.w, e.fy * R.h) : freeSpot(e.x, e.y, 20); return { id: e.id, x: fx, y: fy }; });
  npcs = R.npcs.concat(escondidos).map(n => { const N = NPCS[n.id] || {}; return { ...n, hx: n.x, hy: n.y, dir: n.guard || 'down', st: 'idle', t: rnd(1, 4), an: 0, soldier: !!(n.guard || n.patrol), pi: 1, pd: 1,
    stat: !!(N.shop || N.inn || N.flight || N.ship || n.gryph || n.guard) }; });
  for (const n of npcs) if (n.gryph) { n.x = n.hx = n.gryph[0] - 95; n.y = n.hy = n.gryph[1] + 14; n.dir = 'right'; }   // mestre dos grifos sempre ao lado do grifo
  settleOnRoads(); arrumarNpcs(); spawnTownLife(); spawnAventureiros(); spawnPets(); spawnRoadPatrol(); EV = null; evCd = /[?&]ev=1/.test(location.search) ? 2 : 45 + Math.random() * 60;
  grounds.length = 0; fxs.length = 0;
  P.x = x; P.y = y; P.st = 'idle'; P.t = 0; P.eat = null; P.cast = null;
  if (blockedAt(P.x, P.y, 12)) { let ok = false;   // landed inside a wall/house: find the nearest free spot
    for (let rr = 16; rr < 900 && !ok; rr += 16) for (let a = 0; a < 6.28 && !ok; a += .35) { const tx = x + Math.cos(a) * rr, ty = y + Math.sin(a) * rr; if (tx > 30 && ty > 30 && tx < R.w - 30 && ty < R.h - 30 && !blockedAt(tx, ty, 12)) { P.x = tx; P.y = ty; ok = true; } } }
  if (!silent) banner = { t: 0, text: R.name, sub: R.lvl ? 'Nível ' + R.lvl : R.faction ? FACTIONS[R.faction].n + (REPUTACAO ? ' — ' + REP_TIERS[repTier(R.faction)].n : '') : (R.safe ? (R.capital ? 'Capital do Reino — área segura' : 'Vilarejo — área segura') : '') };
  save();
}
const CONT = () => WORLD.continents[R.cont || 'aldren'];
// ---------------------------------------------------------------- town life: NPCs walk, citizens chat
// mounted patrols on the roads around the cities
const ROAD_PATROL = { pradaria: 'mt_h1', floresta: 'mt_h3', pantano: 'mt_h2', desfiladeiro: 'mt_h4', savana: 'mt_e3', porto: 'mt_h2' };
// ---------------------------------------------------------------- city roads: NPCs and soldiers only stand and walk on the streets
function prepRoad(r) {
  const M = r.road; if (!M || M.G) return; const raw = atob(M.data), G = new Uint8Array(M.w * M.h);
  for (let i = 0; i < G.length; i++) G[i] = (raw.charCodeAt(i >> 3) >> (7 - (i & 7))) & 1; M.G = G;
}
function roadAt(x, y) { const M = R.road; if (!M) return true; const cx = Math.floor(x / M.cell), cy = Math.floor(y / M.cell); return cx >= 0 && cy >= 0 && cx < M.w && cy < M.h && M.G[cy * M.w + cx] === 1; }
function nearestRoad(x, y, maxR = 80, pad = 0) {   // pad: how many street cells must surround the spot
  const M = R.road; if (!M) return [x, y]; const C = M.cell, cx = Math.floor(x / C), cy = Math.floor(y / C);
  for (let r = 0; r <= maxR; r++) for (let dy = -r; dy <= r; dy++) for (let dx = -r; dx <= r; dx++) {
    if (Math.max(Math.abs(dx), Math.abs(dy)) !== r) continue; const X = cx + dx, Y = cy + dy;
    if (X < pad || Y < pad || X >= M.w - pad || Y >= M.h - pad || !M.G[Y * M.w + X]) continue;
    let ok = true; for (let v = -pad; v <= pad && ok; v++) for (let u = -pad; u <= pad; u++) if (!M.G[(Y + v) * M.w + X + u]) { ok = false; break; }
    if (ok) return [X * C + C / 2, Y * C + C / 2];
  }
  return null;
}
function roadLine(x0, y0, x1, y1) { const d = Math.hypot(x1 - x0, y1 - y0), n = Math.ceil(d / 8); for (let i = 0; i <= n; i++) { const t = n ? i / n : 0; if (!roadAt(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t)) return false; } return true; }
function roadPath(a, b) {   // BFS on the street grid; returns waypoints, straightened where the street allows
  const M = R.road, C = M.cell, W = M.w, s = Math.floor(a[1] / C) * W + Math.floor(a[0] / C), g = Math.floor(b[1] / C) * W + Math.floor(b[0] / C);
  const prev = new Int32Array(W * M.h).fill(-1), q = new Int32Array(W * M.h); let h = 0, t = 0; q[t++] = s; prev[s] = s;
  while (h < t) { const i = q[h++]; if (i === g) break; const x = i % W;
    for (const j of [x > 0 ? i - 1 : -1, x < W - 1 ? i + 1 : -1, i - W, i + W]) if (j >= 0 && j < W * M.h && prev[j] < 0 && M.G[j]) { prev[j] = i; q[t++] = j; } }
  if (prev[g] < 0) return [b];
  const pts = []; for (let i = g; i !== s; i = prev[i]) pts.push([(i % W) * C + C / 2, Math.floor(i / W) * C + C / 2]); pts.push(a); pts.reverse();
  const out = [pts[0]]; let k = 0;
  while (k < pts.length - 1) { let j = pts.length - 1; while (j > k + 1 && !roadLine(pts[k][0], pts[k][1], pts[j][0], pts[j][1])) j--; out.push(pts[j]); k = j; }
  return out;
}
// NPCs e grifos que caíram embaixo de telhado, dentro de casa ou colados em parede vão para o chão livre mais perto
function chaoLimpo(x, y, rad) { if (x < 60 || y < 60 || x > R.w - 60 || y > R.h - 60 || blockedAt(x, y, rad) || waterAt(R, x, y)) return false;
  for (const [dx, dy] of [[0, 0], [0, -30], [0, -50], [-rad, -15], [rad, -15], [0, 14]]) if (underTop(x + dx, y + dy)) return false; return true; }
function lugarLivre(x, y, ok, max = 700) { if (ok(x, y)) return [x, y]; for (let d = 12; d < max; d += 12) for (let k = 0; k < 24; k++) { const a = k / 24 * 6.283, X = Math.round(x + Math.cos(a) * d), Y = Math.round(y + Math.sin(a) * d); if (ok(X, Y)) return [X, Y]; } return [x, y]; }
// NPCs de loja/quest e bichos de voo sempre acessíveis (dono, dez/2026): nada embaixo de telhado/copa, em cima de casa, asset, água ou estrada,
// e o herói tem de conseguir chegar até eles (alcance calculado por inundação a partir de onde o herói entrou)
let ALC = null;
function calcAlcance() {
  const C = 24, W = Math.ceil(R.w / C), H = Math.ceil(R.h / C), A = new Uint8Array(W * H), V = new Uint8Array(W * H), q = [];
  const livre = (cx, cy) => { const i = cy * W + cx; if (!V[i]) { const x = cx * C + C / 2, y = cy * C + C / 2; V[i] = (x > 30 && y > 30 && x < R.w - 30 && y < R.h - 30 && !blockedAt(x, y, 9) && !waterAt(R, x, y)) ? 1 : 2; } return V[i] === 1; };
  let sx = Math.floor(P.x / C), sy = Math.floor(P.y / C);
  if (!(sx >= 0 && sy >= 0 && sx < W && sy < H && livre(sx, sy))) { const p = R.statue || [R.w / 2, R.h / 2], [x, y] = lugarLivre(p[0], p[1], (a, b) => chaoLimpo(a, b, 10)); sx = Math.floor(x / C); sy = Math.floor(y / C); }
  if (sx < 0 || sy < 0 || sx >= W || sy >= H) return ALC = null;
  A[sy * W + sx] = 1; q.push(sx, sy);
  for (let h = 0; h < q.length; h += 2) { const x = q[h], y = q[h + 1];
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = x + dx, Y = y + dy; if (X < 0 || Y < 0 || X >= W || Y >= H || A[Y * W + X] || !livre(X, Y)) continue; A[Y * W + X] = 1; q.push(X, Y); } }
  return ALC = { C, W, H, A };
}
const alcanca = (x, y) => { if (!ALC) return true; const cx = Math.floor(x / ALC.C), cy = Math.floor(y / ALC.C); for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { const X = cx + dx, Y = cy + dy; if (X >= 0 && Y >= 0 && X < ALC.W && Y < ALC.H && ALC.A[Y * ALC.W + X]) return true; } return false; };
const foraDaRua = (x, y, r = 14) => !R.road || ![[0, 0], [r, 0], [-r, 0], [0, -r], [0, r * .6]].some(([dx, dy]) => roadAt(x + dx, y + dy));
const npcOk = (x, y) => chaoLimpo(x, y, 20) && foraDaRua(x, y) && alcanca(x, y + 22);
const grifoOk = (x, y) => chaoLimpo(x, y, 40) && chaoLimpo(x, y - 30, 30) && chaoLimpo(x - 60, y + 14, 18) && chaoLimpo(x + 4, y + 76, 14)
  && foraDaRua(x, y, 44) && foraDaRua(x, y - 40, 30) && foraDaRua(x - 60, y + 14, 14) && alcanca(x - 60, y + 40);
function arrumarNpcs() {
  calcAlcance();
  for (const n of npcs) {
    if (n.gryph) { const [gx, gy] = lugarLivre(n.gryph[0], n.gryph[1], grifoOk, 1800); n.gryph = [gx, gy]; n.x = n.hx = gx - 60; n.y = n.hy = gy + 14; }
    else if (n.porta) { const [x, y] = lugarLivre(n.x, n.y, npcOk); n.x = n.hx = x; n.y = n.hy = y; }   // vendedor na porta da loja (na calçada, fora da rua e do telhado)
    else if (n.horses) { const H = n.horses.map(h => [h[0] - n.x, h[1] - n.y]), ok = (a, b) => npcOk(a, b) && H.every(([dx, dy]) => chaoLimpo(a + dx, b + dy, 16) && foraDaRua(a + dx, b + dy, 30));   // estábulo: dono e cavalos juntos
      const [x, y] = lugarLivre(n.x, n.y, ok); n.horses.forEach((h, i) => { h[0] = x + H[i][0]; h[1] = y + H[i][1]; }); n.x = n.hx = x; n.y = n.hy = y; }
    else if ((n.soldier || n.guard || n.patrol === null) && (waterAt(R, n.x, n.y) || blockedAt(n.x, n.y, 12) || underTop(n.x, n.y - 10))) { const [x, y] = lugarLivre(n.x, n.y, (a, b) => chaoLimpo(a, b, 16)); n.x = n.hx = x; n.y = n.hy = y; }   // guarda nunca dentro d'água nem dentro de parede
    else if (!n.patrol && !n.cit && !n.soldier && (window.NPC_FIXO || []).includes(n.id)) { const [x, y] = lugarLivre(n.x, n.y, (a, b) => chaoLimpo(a, b, 20) && alcanca(a, b + 22)); n.x = n.hx = x; n.y = n.hy = y; }   // posto a dedo numa praça calçada (pode pisar no calçamento)
    else if (!n.patrol && !n.cit && !n.soldier) { let [x, y] = lugarLivre(n.x, n.y, npcOk, 1000); if (!npcOk(x, y)) [x, y] = lugarLivre(n.x, n.y, (a, b) => chaoLimpo(a, b, 20) && alcanca(a, b + 22)); n.x = n.hx = x; n.y = n.hy = y; }   // sem lugar fora da rua (cais): pelo menos livre e alcançável
  }
}
function settleOnRoads() {   // nobody stands on roofs, flower beds or water: vendors, guards and patrols go to the street
  if (!R.road) return; prepRoad(R); const taken = [];
  for (const n of npcs) {
    if (n.patrol) {
      const P2 = n.patrol.map(p => nearestRoad(p[0], p[1], 80, 1) || nearestRoad(p[0], p[1]) || p), full = [P2[0]];
      for (let i = 1; i < P2.length; i++) full.push(...roadPath(P2[i - 1], P2[i]).slice(1));
      const uniq = full.filter((p, i) => !i || Math.hypot(p[0] - full[i - 1][0], p[1] - full[i - 1][1]) > 4);
      n.x = uniq[0][0]; n.y = uniq[0][1];
      if (uniq.length < 2) { n.patrol = null; n.stat = true; n.dir = 'down'; } else { n.patrol = uniq; n.pi = 1; n.pd = 1; }
    } else if (n.gryph || n.horses || n.porta) { taken.push([n.x, n.y]);   // vendedor na porta da loja: fica onde foi posto   // mestre dos grifos e estábulo: lugar escolhido a dedo (na estrada, ao lado do bicho)
    } else if (false) {   // (antigo: vendedores iam para o meio da rua; agora ficam na beira — arrumarNpcs)
      let p = null;
      for (const [ox, oy] of [[0, 0], [40, 0], [-40, 0], [0, 40], [0, -40], [60, 40], [-60, 40], [60, -40], [-60, -40], [90, 0], [-90, 0]]) {   // no two people on the same spot
        const q = nearestRoad(n.x + ox, n.y + oy, 14, 2) || nearestRoad(n.x + ox, n.y + oy, 14, 1) || nearestRoad(n.x + ox, n.y + oy, 14);
        if (q && !taken.some(t => Math.hypot(t[0] - q[0], t[1] - q[1]) < 34)) { p = q; break; }
      }
      if (p) { n.x = p[0]; n.y = p[1]; n.hx = p[0]; n.hy = p[1]; } taken.push([n.x, n.y]); }
  }
}
function roadTarget(n, R0) {   // a street spot near home, reachable in a straight line along the street
  for (let k = 0; k < 24; k++) {
    const a = Math.random() * 6.283, r = 60 + Math.random() * R0, p = nearestRoad(n.hx + Math.cos(a) * r, n.hy + Math.sin(a) * r, 6, 1);
    if (p && roadLine(n.x, n.y, p[0], p[1])) return p;
  }
  return null;
}
function spawnRoadPatrol() {
  const id = ROAD_PATROL[R.id]; if (!id || R.exits.length < 2) return;
  const gp = s => ({ W: [90, R.h / 2], E: [R.w - 90, R.h / 2], N: [R.w / 2, 90], S: [R.w / 2, R.h - 90] }[s]);
  const a = gp(R.exits[0].side), b = gp(R.exits[1].side), c = [R.w / 2, R.h / 2];
  npcs.push({ id, x: a[0], y: a[1], patrol: [a, c, b], soldier: true, pi: 1, pd: 1, dir: 'down', st: 'idle', t: 0, an: 0 });
}
// ---------------------------------------------------------------- aventureiros (NPCs 90° armados do dono): andam pelas cidades e pelo mundo
function spawnLua(L) {   // Lunária: sentinelas elfas noturnas paradas no acampamento (os aventureiros vêm misturados do spawnAventureiros)
  const A = R.acamp; if (A) [[90, -50], [-80, 50]].forEach(([dx, dy], i) => {   // sentinelas paradas no acampamento, de olho na fogueira
    npcs.push({ id: ['n90_l2_03', 'n90_l2_07', 'n90_e4', 'n90_l2_09'][i], cit: true, still: true, fixo: true, x: A[0] + dx, y: A[1] + dy, hx: A[0] + dx, hy: A[1] + dy, dir: dy < 0 ? 'down' : dy > 100 ? 'up' : dx < 0 ? 'right' : 'left', st: 'idle', t: rnd(0, 4), an: 0 });
  });
}
function spawnAventureiros() {
  const A = window.AVENTUREIROS; if (!A || R.dg || /^dg_/.test(R.id)) return;
  const L = TOWN_LIFE[R.id], rc = L && L.race;
  if (rc === 'lua') spawnLua(L);
  const pool = A.h.concat(A.e, A.g);   // nunca heróis jogáveis nem skins no mundo (dono): só os aventureiros NPC   // aventureiros: qualquer raça em qualquer lugar (civis é que são da raça da vila — dono, dez/2026)
  const N = R.vivo ? 12 : rc === 'lua' ? 6 : L ? 4 : 2;
  for (let i = 0; i < N; i++) for (let k = 0; k < 80; k++) {
    let o = R.id === 'rakkgor' ? { x: 2640 + rnd(-330, 330), y: 1400 + rnd(-240, 240) } : { x: rnd(160, R.w - 160), y: rnd(160, R.h - 160) };   // no acampamento Gor todo mundo fica dentro da clareira
    if (R.road && R.id !== 'rakkgor') { const p = nearestRoad(o.x, o.y, 10, 1); if (!p) continue; o = { x: p[0], y: p[1] }; }
    const x0 = o.x, y0 = o.y; collideCircle(o, 14); if (Math.hypot(o.x - x0, o.y - y0) > .1) continue;
    if (!L && mobs.some(m => Math.hypot(m.x - o.x, m.y - o.y) < 260)) continue;
    const pk = pool[(i * 5 + k + Math.floor(Math.random() * pool.length)) % pool.length], hs = pk.startsWith('hs:') ? pk.slice(3) : null;
    npcs.push({ id: hs ? 'n90_l2_00' : pk, hs, cit: true, avent: true, still: R.id === 'rakkgor' && i % 2 === 0, viaj: !!R.vida && R.id !== 'rakkgor', x: o.x, y: o.y, hx: o.x, hy: o.y, dir: 'down', st: 'idle', t: rnd(0, 4), an: 0 }); break;
  }
}
function spawnTownLife() {
  const L = TOWN_LIFE[R.id]; if (!L) return;
  const cx = R.statue ? R.statue[0] : R.w / 2, cy = R.statue ? R.statue[1] : R.h / 2;
  if (R.vida && R.vida.casas) R.vida.casas.forEach(([x, y], i) => {
    for (let k = 0; k < 1; k++) { if (i % 3 === 2) continue; const p = nearestRoad(x + rnd(-220, 220), y + rnd(-80, 200), 16, 0); if (!p) continue;   // 2 moradores a cada 3 casas (dono pediu menos: jogo travando)
      const still = i % 7 === 3;
      npcs.push({ id: L.ids[(i * 2 + k) % L.ids.length], cit: true, still, viaj: !still && (i + k) % 2 === 0, x: p[0] + rnd(-10, 10), y: p[1] + rnd(-10, 10), hx: p[0], hy: p[1], dir: ['down', 'left', 'right', 'up'][(i + k) % 4], st: 'idle', t: rnd(0, 6), an: 0 }); }
  });
  const ids = [], REP = R.vivo ? 0 : 1; for (let rep = 0; rep < REP; rep++) L.ids.slice(0, L.max || 8).forEach((sid, i) => ids.push([sid, i + rep * 7, i % 3 === 1]));   // vilarejo: poucos civis (no máximo 8); cidade grande usa as casas   // 2x: andando, parada ou conversando (espalhados)
  ids.forEach(([sid, i, still]) => {
    for (let k = 0; k < 120; k++) {
      const o = R.id === 'rakkgor' ? { x: 2640 + rnd(-330, 330), y: 1400 + rnd(-240, 240) } : R.vivo ? { x: cx + rnd(-3000, 3000), y: cy + rnd(-3000, 2600) } : R.plan ? { x: cx + rnd(-2000, 2000), y: cy + rnd(-1750, 1750) } : { x: cx + rnd(-900, 900), y: cy + rnd(-600, 600) };
      if (R.road && R.id !== 'rakkgor') { const p = nearestRoad(o.x, o.y, 10, 1); if (!p) continue; o.x = p[0]; o.y = p[1]; }
      const x0 = o.x, y0 = o.y;
      if (o.x < 80 || o.y < 80 || o.x > R.w - 80 || o.y > R.h - 80) continue;
      collideCircle(o, 14); if (Math.hypot(o.x - x0, o.y - y0) > .1) continue;
      if (k < 100 && npcs.some(q => Math.hypot(q.x - o.x, q.y - o.y) < 160)) continue;   // ninguém nasce amontoado
      npcs.push({ id: sid, cit: true, still, viaj: R.id !== 'rakkgor' && !!(R.vida && !still && i % 3 !== 1), x: o.x, y: o.y, hx: R.vivo || R.id === 'rakkgor' ? o.x : cx, hy: R.vivo || R.id === 'rakkgor' ? o.y : cy, dir: ['down', 'left', 'right', 'up'][i % 4], st: 'idle', t: rnd(0, 5), an: 0 }); break;
    }
  });
  const V = R.vida; if (!V) return;   // capital: barracas com vendedor (e às vezes um freguês negociando) e pares conversando
  const pk = i => L.ids[(i * 7 + 3) % L.ids.length];
  V.vend.forEach((v, i) => {
    const ven = { id: window.VEND_IDS ? VEND_IDS[i % VEND_IDS.length] : pk(i), cit: true, fixo: true, vend: v.t, x: v.x, y: v.y, hx: v.x, hy: v.y, dir: 'down', st: 'fixo', t: 0, an: 0, ct: rnd(1, 8) }; npcs.push(ven);
  });
  if (!R.vivo) V.conv.forEach(([x, y], i) => {
    const p = nearestRoad(x, y, 14, 1) || [x, y], a = { id: pk(i + 5), cit: true, fixo: true, x: p[0] - 18, y: p[1], hx: p[0] - 18, hy: p[1], dir: 'right', st: 'fixo', t: 0, an: 0, ct: rnd(1, 9) },
      b = { id: pk(i + 17), cit: true, fixo: true, x: p[0] + 18, y: p[1], hx: p[0] + 18, hy: p[1], dir: 'left', st: 'fixo', t: 0, an: 0, ct: 999 };
    a.par = b; b.par = a; a.conv = true; npcs.push(a, b);
  });
}
function vidaFala(n, dt) {   // vendedores, fregueses e pares da capital: diálogos curtos, um de cada vez
  n.ct -= dt; if (n.ct > 0) return;
  if (Math.hypot(P.x - n.x, P.y - n.y) > 1000) { n.ct = rnd(2, 4); return; }
  const T = window.VIDA_TALK, one = a => a[Math.floor(Math.random() * a.length)];
  if (n.seq) {
    if (!n.par || n.par.st !== (n.vend ? 'compra' : 'fixo')) { n.seq = null; n.par = null; n.ct = rnd(3, 6); return; }
    const quem = n.si % 2 === 0 ? (n.vend ? n.par : n) : (n.vend ? n : n.par);
    quem.say = { text: n.seq[n.si], t: 2.7 }; n.si++; n.ct = 2.9;
    if (n.si >= n.seq.length) { n.seq = null; n.ct = rnd(4, 9); if (n.vend) { const c = n.par; n.par = null; n.reserva = null; c.vai = null; c.st = 'idle'; c.t = .8; c.still = false; c.chatCd = gt + rnd(40, 80); } }
    return;
  }
  if (n.vend && !n.par) { n.say = { text: one(T.grito[n.vend] || T.voceVend), t: 3 }; n.ct = rnd(5, 10); return; }
  if (n.par) { n.seq = one(n.vend ? T.negocio : T.conversa); n.si = 0; n.ct = .2; return; }
  n.ct = 999;
}
function speakPlain(t, race) { return race ? speak(t, race).replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'") : t; }
function npcSay(n, pool) { if (n.avent && window.AVENT_FALA) { n.say = { text: AVENT_FALA[Math.floor(Math.random() * AVENT_FALA.length)], t: 3 }; return; }
  if (n.fixo && window.VIDA_TALK) { const T = VIDA_TALK, a = n.vend ? T.voceVend : T.voceCid; n.say = { text: a[Math.floor(Math.random() * a.length)], t: 3 }; return; }
  if (R.vivo && n.cit && pool === 'you' && window.VIDA_TALK && Math.random() < .5) { const a = VIDA_TALK.voceCid; n.say = { text: a[Math.floor(Math.random() * a.length)], t: 3 }; return; }
  const L = TOWN_LIFE[R.id] || {}, T = n.soldier ? TOWN_TALK[n.id.endsWith && n.id.includes('_e') ? 'guarda_e' : 'guarda'] : (TOWN_TALK[L.talk] || TOWN_TALK.humano); n.say = { text: speakPlain(T[pool][Math.floor(Math.random() * T[pool].length)], L.race || (ARQ_SV ? 'humano' : undefined)), t: 3 }; }
function faceTo(n, x, y) { n.dir = dirTo(x - n.x, y - n.y); }
function updNpcs(dt) {
  for (const n of npcs) {
    if (n.say) { n.say.t -= dt; if (n.say.t <= 0) n.say = null; }
    if (n.patrol) {
      n.moving = false; if (Math.hypot(P.x - n.x, P.y - n.y) < 52) { faceTo(n, P.x, P.y); continue; }
      if (n.pi < 0 || n.pi >= n.patrol.length) { n.pi = 0; n.pd = 1; }
      const tg = n.patrol[n.pi], dx = tg[0] - n.x, dy = tg[1] - n.y, d = Math.hypot(dx, dy), sp = 46 * dt;
      if (d <= sp) { n.x = tg[0]; n.y = tg[1]; if (n.pi + n.pd >= n.patrol.length || n.pi + n.pd < 0) n.pd = -n.pd; n.pi += n.pd; }
      else { n.x += dx / d * sp; n.y += dy / d * sp; n.dir = dirTo(dx, dy); n.moving = true; n.an += dt; }
      continue;
    }
    if (n.cit && R.vivo && (Math.abs(n.x - P.x) > 1300 || Math.abs(n.y - P.y) > 900)) continue;   // capital: só mexe quem está perto
    if (n.fixo) { vidaFala(n, dt); continue; }
    if (n.stat) continue;
    const dp = Math.hypot(P.x - n.x, P.y - n.y);
    if (dp < 46 && n.st !== 'chat' && n.st !== 'compra' && n.st !== 'rota') { n.st = 'idle'; n.t = Math.max(n.t, 1.5); n.moving = false; faceTo(n, P.x, P.y); continue; }
    n.t -= dt; n.moving = false;
    if (n.st === 'idle' && n.t <= 0) {
      if (n.cit && !(n.chatCd > gt) && Math.random() < (R.vivo ? .18 : n.still ? .3 : .6)) {   // look for someone to chat with
        const m = npcs.find(o => o !== n && o.cit && !o.soldier && !o.fixo && !(o.chatCd > gt) && o.st === 'idle' && Math.hypot(o.x - n.x, o.y - n.y) < 260 && (!R.road || roadLine(n.x, n.y, o.x, o.y)));
        const livre = m && !npcs.some(q => q !== n && q !== m && Math.hypot(q.x - (n.x + m.x) / 2, q.y - (n.y + m.y) / 2) < 110);   // conversa só a dois, longe de outros
        if (m && livre) { const mx = (n.x + m.x) / 2, my = (n.y + m.y) / 2, sd = n.x < m.x ? -1 : 1;
          n.st = m.st = 'meet'; n.pal = m; m.pal = n; n.tx = mx + sd * 17; n.ty = my; m.tx = mx - sd * 17; m.ty = my; n.t = m.t = 10; continue; }
      }
      if (n.cit && npcs.some(q => q !== n && Math.hypot(q.x - n.x, q.y - n.y) < 70)) n.still = false;   // apertado: sai andando
      if (n.still) { n.t = rnd(3, 9); n.dir = ['down', 'left', 'right', 'up'][Math.floor(Math.random() * 4)]; if (Math.random() < .2 && Math.hypot(P.x - n.x, P.y - n.y) < 400) npcSay(n, 'chat'); continue; }   // parado: olha em volta, fala sozinho
      if (R.vivo && n.cit && n.still && Math.random() < .3) n.still = false;
      if (n.cit && R.vida && R.road && Math.random() < .3 && !(window._rotaCd > gt)) {   // vai comprar / pechinchar numa barraca livre
        const vs = npcs.filter(v => v.vend && !v.par && !v.reserva && Math.hypot(v.x - n.x, v.y - n.y) < (n.viaj ? 2600 : 1100));
        if (vs.length) { const v = vs[Math.floor(Math.random() * vs.length)], b = nearestRoad(v.x + 30, v.y + 24, 4, 0) || [v.x + 30, v.y + 24];
          window._rotaCd = gt + .4; v.reserva = n; n.vai = v; n.rota = roadPath([n.x, n.y], b).concat([[v.x + 30, v.y + 24]]); n.ri = 0; n.st = 'rota'; n.t = 300; continue; }
      }
      if (n.viaj && R.road && Math.random() < .6 && !(window._rotaCd > gt)) {
        window._rotaCd = gt + .4; const pt = R.vida.pontos[Math.floor(Math.random() * R.vida.pontos.length)], b = nearestRoad(pt[0] + rnd(-160, 160), pt[1] + rnd(-160, 160), 12, 1);
        if (b && Math.hypot(b[0] - n.x, b[1] - n.y) > 400) { n.rota = roadPath([n.x, n.y], b); n.ri = 0; n.st = 'rota'; n.t = 300; continue; }
      }
      const R0 = n.cit ? (R.id === 'rakkgor' ? 260 : R.plan ? 900 : 420) : 70, a = Math.random() * 6.283, r = Math.random() * R0;
      if (R.road && R.id !== 'rakkgor') { const p = roadTarget(n, n.cit ? 700 : 60); if (!p) { n.t = rnd(2, 5); continue; } n.tx = p[0]; n.ty = p[1]; }
      else { n.tx = n.hx + Math.cos(a) * r; n.ty = n.hy + Math.sin(a) * r * .7; }
      n.st = 'walk'; n.t = 14;
    }
    if (n.st === 'rota') {
      const tg = n.rota[n.ri];
      if (!tg && n.vai && n.t > 0) { const v = n.vai; n.st = 'compra'; n.t = 60; faceTo(n, v.x, v.y); faceTo(v, n.x, n.y); v.par = n; v.seq = VIDA_TALK.negocio[Math.floor(Math.random() * VIDA_TALK.negocio.length)]; v.si = 0; v.ct = .4; continue; }
      if (!tg || n.t <= 0) { if (n.vai) { n.vai.reserva = null; n.vai = null; } n.st = 'idle'; n.t = R.vivo ? rnd(1, 4) : rnd(3, 9); n.hx = n.x; n.hy = n.y; continue; }
      const dx = tg[0] - n.x, dy = tg[1] - n.y, d = Math.hypot(dx, dy), sp = 34 * dt;
      if (d <= sp) { n.x = tg[0]; n.y = tg[1]; n.ri++; continue; }
      let ux = dx / d, uy = dy / d;
      if (Math.hypot(n.x + ux * sp - P.x, n.y + uy * sp - P.y) < 34) { const sd = (P.x - n.x) * uy - (P.y - n.y) * ux > 0 ? -1 : 1; ux = -uy * sd; uy = dx / d * sd; }   // desvia do herói em vez de parar
      else { const tr = npcs.find(q => q !== n && Math.abs(q.x - n.x - ux * 18) < 30 && Math.abs(q.y - n.y - uy * 18) < 30 && Math.hypot(q.x - n.x - ux * 18, q.y - n.y - uy * 18) < 30);
      if (tr) { const sd = (tr.x - n.x) * uy - (tr.y - n.y) * ux > 0 ? -1 : 1; const vx = -uy * sd, vy = ux * sd; ux = ux * .4 + vx; uy = uy * .4 + vy; const m = Math.hypot(ux, uy); ux /= m; uy /= m; } }   // desvia de outro NPC
      n.x += ux * sp; n.y += uy * sp; n.dir = dirTo(dx, dy); n.moving = true; n.an += dt; continue;
    }
    if (n.st === 'compra') { if (n.t <= 0) { if (n.vai) { n.vai.par = null; n.vai.reserva = null; n.vai.seq = null; } n.vai = null; n.st = 'idle'; n.t = 1; } continue; }
    if (n.st === 'walk' || n.st === 'meet') {
      const dx = n.tx - n.x, dy = n.ty - n.y, d = Math.hypot(dx, dy), sp = n.cit ? 30 : 24;
      if (d < 3 || n.t <= 0) {
        if (n.st === 'meet') { n.arrived = true; faceTo(n, n.pal.x, n.pal.y);
          if (n.pal.arrived || n.t <= 0) { const m = n.pal; n.st = m.st = 'chat'; n.t = m.t = R.vivo ? 30 : rnd(8, 13); n.ct = 0; m.ct = 1.3; if (R.vivo && window.VIDA_TALK) { n.seq = VIDA_TALK.conversa[Math.floor(Math.random() * VIDA_TALK.conversa.length)]; n.si = 0; m.seq = null; } n.arrived = m.arrived = false; faceTo(n, m.x, m.y); faceTo(m, n.x, n.y); } }
        else { n.st = 'idle'; n.t = rnd(2, 6); }
        continue;
      }
      let ux = dx / d, uy = dy / d; const nx = n.x + ux * sp * dt * 8, ny = n.y + uy * sp * dt * 8;
      const tr0 = npcs.find(q => q !== n && q !== n.pal && Math.abs(q.x - nx) < 34 && Math.abs(q.y - ny) < 34 && Math.hypot(q.x - nx, q.y - ny) < 34 && Math.hypot(q.x - n.x, q.y - n.y) > 4);
      const tr = tr0 || (Math.hypot(P.x - nx, P.y - ny) < 50 ? P : null);
      if (tr) { const sd = (tr.x - n.x) * uy - (tr.y - n.y) * ux > 0 ? -1 : 1; const vx = -uy * sd, vy = ux * sd; ux = (ux * .35 + vx) / 1.06; uy = (uy * .35 + vy) / 1.06; }   // desvia de quem está na frente
      const bx = n.x, by = n.y; n.x += ux * sp * dt; n.y += uy * sp * dt; collideCircle(n, 10);
      if (!roadAt(n.x, n.y) || Math.hypot(n.x - P.x, n.y - P.y) < 40) { n.x = bx; n.y = by; n.t -= dt * 4; }   // fica na rua e não entra no herói
      if (Math.hypot(n.x - bx, n.y - by) < sp * dt * .3) n.t -= dt * 3;   // stuck: give up sooner
      n.dir = dirTo(dx, dy); n.moving = true; n.an += dt;
    } else if (n.st === 'chat') {
      n.ct -= dt;
      if (n.seq) { if (n.ct <= 0) { const quem = n.si % 2 === 0 ? n : n.pal; if (quem) quem.say = { text: n.seq[n.si], t: 2.6 }; n.si++; n.ct = 2.8; if (n.si > n.seq.length) n.t = 0; } }
      else if (n.ct <= 0 && !R.vivo) { n.ct = 2.6; if (Math.random() < .8) npcSay(n, 'chat'); }
      if (n.t <= 0 || !n.pal || n.pal.st !== 'chat') {   // acabou a conversa: cada um vai para um lado
        n.st = 'idle'; n.t = R.vivo ? .3 : rnd(3, 8); n.pal = null; n.seq = null; if (R.vivo) { n.still = false; n.chatCd = gt + rnd(45, 100); } }
    }
  }
  {   // ninguém atravessa ninguém: quem anda é empurrado para fora de quem está perto (quem está parado de propósito não sai do lugar)
    const RS = 34, viz = npcs.filter(n => !n.horses && Math.abs(n.x - P.x) < 900 && Math.abs(n.y - P.y) < 600);
    for (const b of viz) if (b.gryph) for (const a of viz) if (a.cit && !a.fixo) for (const [ox, oy, ex, ey] of bichoCorpo(b)) {   // ninguém atravessa o grifo/mantícora
      const gx = (a.x - b.gryph[0] - ox) / (ex + 10), gy = (a.y - b.gryph[1] - oy) / (ey + 10), gd = Math.hypot(gx, gy);
      if (gd < 1 && gd > 0) { a.x = b.gryph[0] + ox + gx / gd * (ex + 10); a.y = b.gryph[1] + oy + gy / gd * (ey + 10); } }
    const solto = n => n.cit && !n.fixo && n.st !== 'chat' && n.st !== 'compra';
    for (let i = 0; i < viz.length; i++) for (let k = i + 1; k < viz.length; k++) {
      const a = viz[i], b = viz[k], dx = b.x - a.x, dy = b.y - a.y; if (Math.abs(dx) > RS || Math.abs(dy) > RS || a.par === b) continue;
      const d = Math.hypot(dx, dy) || .01; if (d >= RS) continue;
      const ma = solto(a), mb = solto(b); if (!ma && !mb) continue;
      const f = (RS - d) * Math.min(1, dt * 8), wa = ma && mb ? .5 : ma ? 1 : 0, wb = 1 - wa;
      const ax = a.x, ay = a.y, bx = b.x, by = b.y;
      a.x -= dx / d * f * wa; a.y -= dy / d * f * wa; b.x += dx / d * f * wb; b.y += dy / d * f * wb;
      if (wa) { collideCircle(a, 10); if (R.road && R.id !== 'rakkgor' && !roadAt(a.x, a.y)) { a.x = ax; a.y = ay; } }
      if (wb) { collideCircle(b, 10); if (R.road && R.id !== 'rakkgor' && !roadAt(b.x, b.y)) { b.x = bx; b.y = by; } }
    }
  }
}
function npcSpot(npcId) { for (const id in WORLD.regions) { const n = WORLD.regions[id].npcs.find(n => n.id === npcId); if (n) return { region: id, x: n.x, y: n.y, gryph: n.gryph }; } const e = (window.ESCONDIDOS || []).find(e => e.id === npcId); return e ? { region: e.region, x: e.x ?? e.fx * WORLD.regions[e.region].w, y: e.y ?? e.fy * WORLD.regions[e.region].h, gryph: e.gryph } : null; }
function prepRegion(r) {
  if (r._b) return; r._b = new Map(); const B = 256;
  for (const c of r.cols) { let x0, y0, x1, y1; if (c[0] === 'r') { x0 = c[1] - 16; y0 = c[2] - 28; x1 = c[1] + c[3] + 16; y1 = c[2] + c[4] + 4; } else { x0 = c[0] - c[2]; y0 = c[1] - c[2]; x1 = c[0] + c[2]; y1 = c[1] + c[2]; }
    for (let by = Math.floor(y0 / B); by <= Math.floor(y1 / B); by++) for (let bx = Math.floor(x0 / B); bx <= Math.floor(x1 / B); bx++) { const k = bx + ',' + by; if (!r._b.has(k)) r._b.set(k, []); r._b.get(k).push(c); } }
  if (r.mask && !r._m) { const bin = atob(r.mask.data), bytes = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i); r._m = bytes; }
}
function maskAt(r, x, y) { const M = r.mask; if (!M) return false; const cx = Math.floor(x / M.cell), cy = Math.floor(y / M.cell); if (cx < 0 || cy < 0 || cx >= M.w || cy >= M.h) return false; const i = cy * M.w + cx; return (r._m[i >> 3] >> (7 - (i & 7))) & 1; }
function blockedAt(x, y, rad = 10) { const o = { x, y }; collideCircle(o, rad); return Math.hypot(o.x - x, o.y - y) > .5; }
function collideCircle(o, r) {
  prepRegion(R);
  if (R.mask) {   // plan cities: push out of blocked 12-unit cells
    const C = R.mask.cell;
    for (let it = 0; it < 2; it++) for (let cy = Math.floor((o.y - r) / C); cy <= Math.floor((o.y + r) / C); cy++) for (let cx = Math.floor((o.x - r) / C); cx <= Math.floor((o.x + r) / C); cx++) {
      if (!maskAt(R, cx * C + 1, cy * C + 1)) continue;
      const x0 = cx * C, y0 = cy * C, x1 = x0 + C, y1 = y0 + C, nx = Math.max(x0, Math.min(o.x, x1)), ny = Math.max(y0, Math.min(o.y, y1)), dx = o.x - nx, dy = o.y - ny, d = Math.hypot(dx, dy);
      if (d < r) { if (d > 0) { o.x = nx + dx / d * r; o.y = ny + dy / d * r; } else { o.y = y1 + r; } }
    }
  }
  const B = 256, seen = new Set();
  for (let by = Math.floor((o.y - r) / B); by <= Math.floor((o.y + r) / B); by++) for (let bx = Math.floor((o.x - r) / B); bx <= Math.floor((o.x + r) / B); bx++) {
   const list = R._b.get(bx + ',' + by); if (!list) continue;
   for (const c of list) { if (seen.has(c)) continue; seen.add(c);
    if (c[0] === 'r') {
      const big = c[3] < 200 && c[4] < 200;   // buildings: keep the sprite off the roof
      const x0 = c[1] - (big ? 12 : 0), y0 = c[2] - (big ? 24 : 0), x1 = c[1] + c[3] + (big ? 12 : 0), y1 = c[2] + c[4];
      const nx = Math.max(x0, Math.min(o.x, x1)), ny = Math.max(y0, Math.min(o.y, y1));
      const dx = o.x - nx, dy = o.y - ny, d = Math.hypot(dx, dy);
      if (d < r) { if (d > 0) { o.x = nx + dx / d * r; o.y = ny + dy / d * r; } else { const m = [o.x - x0, x1 - o.x, o.y - y0, y1 - o.y], k = m.indexOf(Math.min(...m)); if (k === 0) o.x = x0 - r; else if (k === 1) o.x = x1 + r; else if (k === 2) o.y = y0 - r; else o.y = y1 + r; } }
    } else {
      const dx = o.x - c[0], dy = o.y - c[1], d = Math.hypot(dx, dy), m = c[2] + r;
      if (d < m && d > 0) { o.x = c[0] + dx / d * m; o.y = c[1] + dy / d * m; }
    }
   }
  }
}

// ---------------------------------------------------------------- player
const P = { x: 0, y: 0, dir: 'down', st: 'idle', t: 0, hp: 100, mp: 80, hitDone: false, invul: 0, lastHurt: 9, lastCast: 9, potCd: 0, dead: 0, target: null, eat: null, cast: null };
const TAL = window.HERO && window.TAL_HEROI && TAL_HEROI[window.HERO.cls] ? TAL_HEROI[window.HERO.cls] : ORC && window.TALENTS_ORC ? TALENTS_ORC : DRU && window.TALENTS_DRU ? TALENTS_DRU : SAC && window.TALENTS_SAC ? TALENTS_SAC : ARC && window.TALENTS_ARCANO ? TALENTS_ARCANO : MAGA ? TALENTS_MAGA : ARQ ? TALENTS_ARQ : TALENTS;
if (window.TAL_HEROI && window.HAB_TIRAS && window.HAB_TIRAS.tal) for (const c in TAL_HEROI) for (const k of ['a', 'b', 'c']) for (const t of TAL_HEROI[c][k].list) { const id = 'tal_' + c + '_' + t.id; if (window.HAB_TIRAS.tal.includes(id)) t.ic = id; }   // ícone próprio de cada passiva (img/tal.png, gpt/talentos_icones.py)
const shots = [];   // projéteis da maga
const SK = { shield: { cd: 12, left: 0, cost: () => Math.round((20 + 4 * SV.lvl) * costMul()) }, hammer: { cd: 10, left: 0, cost: () => Math.round((25 + 5 * SV.lvl) * costMul()) } };
const GRB = { rx: 82, ry: 70, dur: 6 };
const R_PL = 10;
const grSize = () => 1 + .15 * T('ampla');
// ---------------------------------------------------------------- talentos singulares (árvores próprias de cada herói, data19.js)
function dmgClasse(m) { let k = 1;
  if (T('arq_cacador') && m && m.hp > m.mhp * .8) k *= 1.2;
  if (T('pld_juramento') && P.hp < maxHp() * .3) k *= 1.25;
  if (T('orc_furia')) k *= 1 + .03 * Math.floor((1 - P.hp / maxHp()) * 10);
  if (T('pld_sentinela')) k *= 1 + .04 * T('pld_sentinela') * Math.min(3, alive().filter(o => Math.hypot(o.x - P.x, o.y - P.y) < 110).length);
  if (P.fervor > 0) k *= 1.2;
  return k; }
function sangra(m, v, dur, c) { if (!m.dead) m.dot = { v: v / dur, t: dur, tick: 0, c }; }
function aoAcertar(m, v) {   // golpe ou tiro básico acertou
  if (!m || m.dead) { if (T('orc_vampiro') && v) curar(v * .02 * T('orc_vampiro')); return; }
  const D = MOBS[m.k];
  if (T('pal_atordoar') && Math.random() < .08 * T('pal_atordoar')) m.stun = Math.max(m.stun || 0, D.world ? .2 : D.boss ? .3 : .6);
  if (T('orc_sangria')) sangra(m, atkDmg() * .2 * T('orc_sangria'), 4, '#ff5a4a');
  if (T('orc_vampiro')) curar(v * .02 * T('orc_vampiro'));
  if (T('mag_queimar')) sangra(m, atkDmg() * .15 * T('mag_queimar') * (1 + .1 * T('pesado')), 3, '#ff9a4a');
  if (T('dru_raiz') && Math.random() < .08 * T('dru_raiz') && !D.world) { m.root = Math.max(m.root || 0, 1); m.st = 'idle'; }
  if (T('arc_fluxo')) P.mp = Math.min(maxMp(), P.mp + maxMp() * .01 * T('arc_fluxo'));
  if (T('sac_raio')) { let o = null, bd = 170; for (const q of alive()) { const d = Math.hypot(q.x - m.x, q.y - m.y); if (q !== m && d < bd) { bd = d; o = q; } }
    if (o) { hurt(o, v * .35, false, '#ffe68a'); fxs.push({ kind: 'raioluz', t: 0, x0: m.x, y0: m.y - 12, x1: o.x, y1: o.y - 12 }); } }
}
function curar(h) { h = Math.round(h); if (h < 1 || P.dead) return; P.hp = Math.min(maxHp(), P.hp + h); if (h >= 3) num(P.x + rnd(-6, 6), P.y - 48, '+' + h + ' vida', '#7fe07f'); }
function aoMatar(m) {
  if (T('pal_fe')) P.mp = Math.min(maxMp(), P.mp + maxMp() * .03 * T('pal_fe'));
  if (T('mag_brasa')) SK.hammer.left = Math.max(0, SK.hammer.left - T('mag_brasa'));
}
function busy() { return P.dead || panelOpen() || flight || sail; }
function attack() { if (busy() || P.st === 'attack' || P.fantasma) return; stopEat(); dismount(true); P.atkQ = false;
  if (SAC || DRU) { const m = fireTarget(DRU ? 300 : ALCANCE_LUZ); if (m) { const ax = m.x - P.x, ay = m.y - P.y; P.dir = Math.abs(ax) > Math.abs(ay) ? (ax < 0 ? 'left' : 'right') : (ay < 0 ? 'up' : 'down'); } }
  else if (!MAGA && !ARQ) { let best = P.target && !P.target.dead && Math.hypot(P.target.x - P.x, P.target.y - P.y) < 150 ? P.target : null, bd = best ? -1 : 130; for (const m of alive()) { const d = Math.hypot(m.x - P.x, m.y - P.y); if (d < bd) { bd = d; best = m; } }   // vira para o inimigo mais perto antes do golpe
    if (best) { const ax = best.x - P.x, ay = best.y - P.y; P.dir = Math.abs(ax) > Math.abs(ay) ? (ax < 0 ? 'left' : 'right') : (ay < 0 ? 'up' : 'down'); } } P.st = 'attack'; P.anim = PLD && Math.random() < .5 ? 'escudo' : XAM && (P.garraN = !P.garraN) ? 'garra' : null; P.t = 0; P.hitDone = false; SND.play(XAM ? 'garras' : DRU ? 'folha' : SAC ? 'luz' : PLD || ORC ? 'espada' : ARC ? 'arcano' : MAGA ? 'fogo' : ARQ ? 'flecha' : 'swing'); }
function spend(sk) { const c = sk.cost(); if (P.mp < c) { msg('Mana insuficiente.', '#6cc6ff'); return false; } P.mp -= c; P.lastCast = 0; return true; }
function castShield() {
  if (busy() || P.fantasma || SK.shield.left > 0 || !spend(SK.shield)) return; stopEat();
  if (PLD) {   // Escudo de Luz frontal: ergue um escudo de energia na direção em que olha; bloqueia tudo que vem da frente; não anda enquanto ergue
    SK.shield.left = SK.shield.cd * .8 * cdMul(); P.escudo = { t: 0, dur: 2.5 + .5 * T('muralha'), dir: P.dir }; SND.play('escudoluz'); return;
  }
  if (XAM) {   // Totem Ancestral: finca um totem no chão que cura um pouco a cada segundo quem estiver perto
    SK.shield.left = SK.shield.cd * 1.15 * cdMul(); P.st = 'attack'; P.anim = 'raio'; P.t = 0; P.hitDone = true; const [fx, fy] = FWDV[P.dir];
    let x = P.x + fx * 34, y = P.y + fy * 32; if (blockedAt(x, y, 10) || waterAt(R, x, y)) { x = P.x + 34; y = P.y + 10; if (blockedAt(x, y, 10) || waterAt(R, x, y)) { x = P.x; y = P.y + 4; } }
    totens.length = 0; totens.push({ x, y, t: 0, tick: .6, dur: 8 + T('muralha') }); PFXJ.add('spawn/summon-rise', x, y + 6, { pal: 'leaf', max: 1.4, sc: .5 }); SND.play('totem'); return;
  }
  if (ORC) {   // Golpe Sedento: um golpe pesado à frente que devolve parte da vida (mais um pouco por inimigo atingido)
    SK.shield.left = SK.shield.cd * cdMul(); P.st = 'attack'; P.anim = null; P.t = 0; P.hitDone = true;
    let best = P.target && !P.target.dead && Math.hypot(P.target.x - P.x, P.target.y - P.y) < 160 ? P.target : null, bd = 140; if (!best) for (const m of alive()) { const d = Math.hypot(m.x - P.x, m.y - P.y); if (d < bd) { bd = d; best = m; } }
    if (best) P.dir = dirTo(best.x - P.x, best.y - P.y);
    const [fx, fy] = FWDV[P.dir]; let n = 0;
    for (const m of alive()) { const ddx = m.x - P.x, ddy = m.y - P.y, dd = Math.hypot(ddx, ddy) || 1, fr = (ddx * fx + ddy * fy) / dd;
      if (!(dd < 34 + MOBS[m.k].r || (dd < 96 + MOBS[m.k].r && fr > 0))) continue;
      const [v, c] = rollCrit(atkDmg() * 1.6 * spellPow() * (1 + .1 * T('pesado'))); hurt(m, v, c, '#ff5a4a'); PFXJ.add('impacts/hit-spark', m.x, m.y - 10, { pal: 'blood', max: .6 }); if (n < 4) fxs.push({ kind: 'sangue', t: 0, x0: m.x, y0: m.y - 14 }); n++; }
    const h = Math.round(maxHp() * Math.min(.3, .15 + .04 * n + .05 * T('muralha') + (T('egide') ? .2 : 0)));
    P.hp = Math.min(maxHp(), P.hp + h); num(P.x, P.y - 44, '+' + h + ' vida', '#7fe07f');
    fxs.push({ kind: 'orcsede', t: 0, x: P.x, y: P.y - 4, a: Math.atan2(fy, fx) }); setTimeout(() => PFXJ.add('holy/heal', P.x, P.y + 18, { pal: 'blood', seg: () => [P.x, P.y + 18], max: 1.2 }), 380);
    SND.play('espada'); SND.play('cura'); return;
  }
  if (DRU) {   // Clarão Verde: luz da natureza em volta dela que cura uma parte da vida
    SK.shield.left = SK.shield.cd * cdMul(); P.st = 'attack'; P.anim = null; P.t = 0; P.hitDone = true;
    const h = Math.round(maxHp() * (.32 + .08 * T('muralha') + (T('egide') ? .2 : 0)) * spellPow()); P.hp = Math.min(maxHp(), P.hp + h); num(P.x, P.y - 44, '+' + h + ' vida', '#7fe07f');
    fxs.push({ kind: 'clarao', t: 0, x: P.x, y: P.y, verde: 1 }); PFXJ.add('nature/healing-bloom', P.x, P.y + 16, { max: 2 }); SND.play('curaverde'); if (T('dru_casca')) P.casca = 6; return;
  }
  if (SAC) {   // Clarão Restaurador: um clarão de luz em volta dela que cura
    SK.shield.left = SK.shield.cd * cdMul(); P.st = 'attack'; P.anim = null; P.t = 0; P.hitDone = true;
    const h = Math.round(maxHp() * (.35 + .08 * T('muralha') + (T('egide') ? .2 : 0)) * spellPow()); P.hp = Math.min(maxHp(), P.hp + h); num(P.x, P.y - 44, '+' + h + ' vida', '#7fe07f');
    fxs.push({ kind: 'clarao', t: 0, x: P.x, y: P.y }); PFXJ.add('holy/heal', P.x, P.y + 18, carmesim() ? { pal: 'blood', seg: () => [P.x, P.y + 18] } : { seg: () => [P.x, P.y + 18] }); SND.play('cura'); if (T('sac_fervor')) P.fervor = 6; return;
  }
  if (ARQ) {   // Disparo Energético Dourado: atravessa tudo em linha
    SK.shield.left = SK.shield.cd * cdMul(); P.st = 'attack'; P.anim = null; P.t = 0; P.hitDone = true; shootFire('gold'); SND.play('dourado');
    if (T('egide')) { const h = Math.round(maxHp() * .25); P.hp = Math.min(maxHp(), P.hp + h); num(P.x, P.y - 44, '+' + h + ' vida', '#7fe07f'); }
    return;
  }
  if (ARC) {   // Teleporte Arcano: some e reaparece à frente, para onde está olhando (nunca dentro de parede ou água)
    const [fx, fy] = FWDV[P.dir]; let dd = 170 + 15 * T('muralha'), nx = P.x, ny = P.y;
    for (; dd > 20; dd -= 10) { const x = P.x + fx * dd, y = P.y + fy * dd; if (x > 20 && y > 20 && x < R.w - 20 && y < R.h - 20 && !blockedAt(x, y, 12) && !waterAt(R, x, y)) { nx = x; ny = y; break; } }
    if (nx === P.x && ny === P.y) { P.mp += SK.shield.cost(); return msg('Não há espaço para se teleportar.', '#d9a6ff'); }
    SK.shield.left = SK.shield.cd * .7 * cdMul(); fxs.push({ kind: 'blast', t: 0, x: P.x, y: P.y, r: T('arc_blink') ? 80 : 30, c: '#a64dff' }); PFXJ.add('arcane/blink-out', P.x, P.y + 18, { max: 1 }); PFXJ.add('arcane/blink-in', nx, ny + 18, { max: 1.2 });
    if (T('arc_blink')) for (const m of alive()) if (Math.hypot(m.x - P.x, m.y - P.y) < 95 + MOBS[m.k].r) { const [v, c] = rollCrit((30 + 6 * SV.lvl) * spellPow()); hurt(m, v, c, '#d9a6ff'); } P.x = nx; P.y = ny; fxs.push({ kind: 'blast', t: 0, x: P.x, y: P.y, r: 38, c: '#d9a6ff' }); SND.play('teleporte');
    if (T('egide')) { const h = Math.round(maxHp() * .25); P.hp = Math.min(maxHp(), P.hp + h); num(P.x, P.y - 44, '+' + h + ' vida', '#7fe07f'); }
    return;
  }
  if (MAGA) {   // Escudo de Fogo: absorve dano e queima quem chega perto
    SK.shield.left = SK.shield.cd * cdMul(); P.fsh = { t: 8 + T('muralha'), abs: Math.round(maxHp() * (.35 + .1 * T('muralha'))), tick: 0 }; PFXJ.add('fire/fire-ring', P.x, P.y + 16, { seg: () => [P.x, P.y + 16], max: 1.6 }); SND.play('escudofogo');
    if (T('egide')) { const h = Math.round(maxHp() * .25); P.hp = Math.min(maxHp(), P.hp + h); num(P.x, P.y - 44, '+' + h + ' vida', '#7fe07f'); }
    return;
  }
  SK.shield.left = SK.shield.cd * cdMul(); P.invul = 3 + T('muralha'); fxs.push({ kind: 'bub', t: 0 }); PFXJ.add('holy/divine-shield', P.x, P.y + 18, { seg: () => [P.x, P.y + 18], loop: () => P.invul > 0 }); SND.play('shield'); if (T('pal_vinganca')) P.vinganca = true;
  if (T('egide')) { const h = Math.round(maxHp() * .25); P.hp = Math.min(maxHp(), P.hp + h); num(P.x, P.y - 44, '+' + h + ' vida', '#7fe07f'); }
}
function fireTarget(range) {   // quem você já está atacando; senão o mais perto à frente (ou em volta, se nada à frente)
  if (P.target && !P.target.dead && !MOBS[P.target.k].amigo && Math.hypot(P.target.x - P.x, P.target.y - P.y) <= range + 30) return P.target;
  const [fx, fy] = FWDV[P.dir]; let best = null, bd = 1e9;
  for (const m of alive()) { const dx = m.x - P.x, dy = m.y - P.y, d = Math.hypot(dx, dy); if (d > range) continue; const front = (dx * fx + dy * fy) / (d || 1); const s = d - front * 60; if (s < bd) { bd = s; best = m; } }
  return best;
}
// alcance máximo (RNG): depois disso o tiro se desfaz
function maisPerto(x, y, R0) { let b = null, bd = R0; for (const m of alive()) { const d = Math.hypot(m.x - x, m.y - y); if (d < bd && !MOBS[m.k].amigo) { bd = d; b = m; } } return b; }   // setas arcanas: o inimigo mais perto
function shootFire(kind, abre = 0, lado = 0, espera = 0) {
  const RNG = { fball: 320, bolt: 300 * (ARC ? 1 + .1 * T('arc_alcance') : 1), arrow: ALCANCE_FLECHA * (1 + .12 * T('arq_alcance')), net: 270, gold: 360, amis: 320 }, SPD = { fball: 330, bolt: 430, arrow: 560, net: 380, gold: 760, amis: 400 };
  const alvoAtual = P.target && !P.target.dead && Math.hypot(P.target.x - P.x, P.target.y - P.y) < RNG[kind] + 40 ? P.target : null;   // primeiro quem você já está atacando
  const m = kind === 'amis' ? (alvoAtual || maisPerto(P.x, P.y, RNG.amis + 40) || fireTarget(RNG[kind])) : fireTarget(RNG[kind]), [fx, fy] = FWDV[P.dir];
  const tx = m ? m.x : P.x + fx * 240, ty = m ? m.y - 10 : P.y + fy * 240, d = Math.hypot(tx - P.x, ty - P.y) || 1;
  if (m) { const ax = m.x - P.x, ay = m.y - P.y; P.dir = Math.abs(ax) > Math.abs(ay) ? (ax < 0 ? 'left' : 'right') : (ay < 0 ? 'up' : 'down'); }
  const sp = SPD[kind];
  // arqueiro: a flecha nasce na ponta do arco (linha do arco fica no meio do corpo, não 12 px acima)
  const [bx, by] = ARQ ? { down: [0, 22], up: [0, -26], left: [-26, 1], right: [26, 2] }[P.dir] : [0, -12];
  const ox = P.x + bx, oy = P.y + by, ty2 = m ? ty : oy + fy * 240, d2 = Math.hypot(tx - ox, ty2 - oy) || 1;
  if (kind === 'amis') abre *= .5 * Math.max(0, Math.min(1, (d2 - 50) / 200));   // colado: vai reto na cara; longe: abre só uma barriguinha
  let vx = (tx - ox) / d2 * sp, vy = (ty2 - oy) / d2 * sp; if (abre) { const c = Math.cos(abre), s_ = Math.sin(abre); [vx, vy] = [vx * c - vy * s_, vx * s_ + vy * c]; }   // os 3 tiros arcanos saem abertos e depois buscam o alvo
  shots.push({ kind, x: ox, y: oy, vx, vy, t: 0, life: RNG[kind] / sp + .05 + (kind === 'amis' ? .4 + espera : 0), tgt: kind === 'gold' ? null : m, hit: new Set(), lado, espera, px: tx, py: ty2, ox: bx, oy: by });
}
function castHammer() { if (busy() || P.fantasma || SK.hammer.left > 0 || !spend(SK.hammer)) return; stopEat(); dismount(true);
  if (XAM) {   // Relâmpago Saltador: acerta o alvo e ricocheteia nos inimigos próximos, mais fraco a cada salto
    const m0 = fireTarget(300); if (!m0) { P.mp += SK.hammer.cost(); return msg('Nenhum inimigo perto para o relâmpago.', '#8ce8ff'); }
    SK.hammer.left = SK.hammer.cd * .8 * cdMul(); P.st = 'attack'; P.anim = 'raio'; P.t = 0; P.hitDone = true; P.dir = dirTo(m0.x - P.x, m0.y - P.y); const reg = R.id;
    setTimeout(() => { if (P.dead || P.fantasma || R.id !== reg) return; let de = { x: P.x + FWDV[P.dir][0] * 30, y: P.y + FWDV[P.dir][1] * 26 }, m = m0.dead ? fireTarget(300) : m0, k = 1; const foi = new Set(), total = 4 + T('xam_salto'), perde = .7 + .05 * T('xam_carga');
      for (let i = 0; i < total && m; i++) { foi.add(m); const alvo = m, forca = k, x0 = de.x, y0 = de.y;
        fxs.push({ kind: 'relampago', t: -i * .09, x0, y0, x1: alvo.x, y1: alvo.y - 10, k: forca, s: Math.random() * 99 });
        setTimeout(() => { if (alvo.dead || R.id !== reg) return; const [v, c] = rollCrit((36 + 7.5 * SV.lvl) * forca * spellPow() * (1 + .1 * T('pesado'))); hurt(alvo, v, c, '#8ce8ff'); PFXJ.add('lightning/zap-hit', alvo.x, alvo.y + 4, { max: .6 }); if (i) SND.play('salto'); }, i * 90);
        de = { x: m.x, y: m.y - 10 }; k *= perde; let o = null, bd = 190; for (const q of alive()) { if (foi.has(q) || MOBS[q.k].amigo) continue; const d = Math.hypot(q.x - m.x, q.y - m.y); if (d < bd) { bd = d; o = q; } } m = o; }
      SND.play('trovao'); tremor = Math.max(tremor, .15); }, 230); return;
  }
  if (ORC) {   // Pisão Gor: bate no chão; o chão racha em volta, causa dano e atordoa um pouco quem estiver perto
    SK.hammer.left = SK.hammer.cd * cdMul(); P.st = 'attack'; P.anim = 'pisao'; P.t = 0; P.hitDone = true; const Rp = 115 * grSize();
    setTimeout(() => { if (P.dead || P.fantasma) return;   // o pé desce no quadro 4: aí treme, racha e acerta
    for (const m of alive()) { const d = Math.hypot(m.x - P.x, (m.y - P.y) / .85); if (d > Rp + MOBS[m.k].r) continue;
      const [v, c] = rollCrit((32 + 7 * SV.lvl) * spellPow() * (1 + .1 * T('pesado'))); hurt(m, v, c, '#ffb050');
      if (!m.dead) { const D = MOBS[m.k]; m.stun = Math.max(m.stun || 0, (D.world ? .35 : D.boss ? .6 : 1.3) + (D.world ? .1 : .3) * T('orc_tremor')); } }
    fxs.push({ kind: 'orcpisao', t: 0, x: P.x, y: P.y + 16, R: Rp }); tremor = Math.max(tremor, .4);
    for (const m of alive()) if (m.stun > 0 && !m.estrelas) { m.estrelas = 1; PFXJ.add('status/stunned', m.x, m.y - 14, { seg: () => [m.x, m.y - MOBS[m.k].r * .6 - 10], loop: () => m.stun > 0 && !m.dead, fade: .2 }); setTimeout(() => { m.estrelas = 0; }, 400); }
    SND.play('boom'); }, 230); return;
  }
  if (DRU) {   // Brotar: duas plantas nascem do lado dela (esquerda e direita) e atacam o inimigo mais perto por alguns segundos
    SK.hammer.left = SK.hammer.cd * cdMul(); P.st = 'attack'; P.anim = null; P.t = 0; P.hitDone = true; const [fx, fy] = FWDV[P.dir];
    for (const lado of T('dru_planta') ? [-1, 1, 0] : [-1, 1]) { let x = P.x - fy * 46 * lado + (lado === 0 ? fx * 50 : 0), y = P.y + fx * 40 * lado + (lado === 0 ? fy * 46 : 0); if (blockedAt(x, y, 8) || waterAt(R, x, y)) { x = P.x + lado * 30; y = P.y + 18; }
      plantas.push({ x, y, t: 0, dur: 5 + T('muralha'), cd: .3 + (lado > 0 ? .2 : 0), dir: 'down', st: 'idle', at: 0 }); fxs.push({ kind: 'blast', t: 0, x, y, r: 26, c: '#6fe060' }); PFXJ.add('spawn/summon-rise', x, y + 12, { pal: 'leaf', max: 1.6 }); }
    SND.play('brotar'); return;
  }
  if (SAC) {   // Clarão Sagrado: um leque de luz lançado à frente (cone), acerta todos dentro
    SK.hammer.left = SK.hammer.cd * cdMul(); P.st = 'attack'; P.anim = null; P.t = 0; P.hitDone = true;
    const m0 = fireTarget(200); if (m0) { const ax = m0.x - P.x, ay = m0.y - P.y; P.dir = Math.abs(ax) > Math.abs(ay) ? (ax < 0 ? 'left' : 'right') : (ay < 0 ? 'up' : 'down'); }
    const [fx, fy] = FWDV[P.dir], ang = m0 ? Math.atan2((m0.y - P.y) / .8, m0.x - P.x) : Math.atan2(fy / .8, fx), Rc = 168 * grSize(), half = .54;   // cone um pouco menor (pedido do dono)
    fxs.push({ kind: 'conefx', t: 0, x: P.x, y: P.y - 6, R: Rc, ang, half, sac: 1 });
    for (const m of alive()) { const dx = m.x - P.x, dy = (m.y - P.y) / .8, d = Math.hypot(dx, dy); if (d > Rc + MOBS[m.k].r) continue; let da = Math.atan2(dy, dx) - ang; da = Math.atan2(Math.sin(da), Math.cos(da));
      if (d > 26 && Math.abs(da) > half + MOBS[m.k].r / Math.max(d, 1)) continue;
      const [v, c] = rollCrit((34 + 7 * SV.lvl) * spellPow() * (1 + .1 * T('pesado'))); hurt(m, v, c, '#ffe68a'); fxs.push({ kind: 'luzinha', t: 0, x: m.x, y: m.y, big: 1 });
      if (T('sac_sol') && !m.dead && !MOBS[m.k].world) m.stun = Math.max(m.stun || 0, MOBS[m.k].boss ? .25 : .5); }
    SND.play('clarao'); return;
  }
  if (PLD) {   // Corte de Luz: ergue a espada e desce na vertical; uma lâmina de luz sagrada corre um pouco à frente
    SK.hammer.left = SK.hammer.cd * cdMul(); P.st = 'attack'; P.anim = 'golpe'; P.t = 0; P.hitDone = true; const [fx, fy] = FWDV[P.dir];
    fxs.push({ kind: 'corteluz', t: 0, x: P.x, y: P.y - 8, fx, fy, hit: new Set() }); SND.play('corteluz'); return;
  }
  if (MAGA || ARQ) { SK.hammer.left = SK.hammer.cd * cdMul(); P.st = 'attack'; P.anim = null; P.t = 0; P.hitDone = true; if (ARC) { for (const [a, l, e] of [[-1.3, -1, 0], [.55, 0, .09], [1.3, 1, .18]].concat(T('arc_ressoar') ? [[-.55, 0, .27]] : [])) shootFire('amis', a, l, e); } else shootFire(MAGA ? 'fball' : 'net'); SND.play(ARC ? 'misseis' : MAGA ? 'bolafogo' : 'rede'); return; } SK.hammer.left = SK.hammer.cd * cdMul(); fxs.push({ kind: 'ham', x: P.x, y: P.y, t: 0, landed: false }); SND.play('martelo'); }
function bestPotion(kind) { const ids = kind === 'hp' ? ['pocao3', 'pocao2', 'pocao'] : ['mana3', 'mana2', 'mana1']; return ids.find(id => countItem(id) && SV.lvl >= ITEMS[id].req); }
function useItem(id) {
  const I = ITEMS[id]; if (!I || P.dead) return;
  if (I.type === 'cronica') { lerCronica(I.pg, true); removeItem(id, 1); return; }
  if (I.type === 'nota') { openPanel('📜 ' + I.n, 'Um texto achado na aventura', `<div class="qbook"><p style="font-style:italic;line-height:1.5">${esc(I.txt)}</p></div>`); return; }
  if (I.req && SV.lvl < I.req) return msg(`Requer nível ${I.req}.`, '#ff8a7a');
  if (I.type === 'cons') {
    if (P.potCd > 0) return msg('As poções ainda não estão prontas.');
    removeItem(id, 1); P.potCd = 2;
    if (I.heal) { const h = Math.round(maxHp() * I.heal); P.hp = Math.min(maxHp(), P.hp + h); num(P.x, P.y - 40, '+' + h + ' vida', '#7fe07f'); }
    if (I.mana) { const m = Math.round(maxMp() * I.mana); P.mp = Math.min(maxMp(), P.mp + m); num(P.x, P.y - 40, '+' + m + ' mana', '#6cc6ff'); }
  } else if (I.type === 'food' || I.type === 'drink') {
    if (mobs.some(m => m.agg && !m.dead)) return msg('Você não pode comer em combate!', '#ff8a7a');
    removeItem(id, 1); P.st = 'idle';
    if (!P.eat) P.eat = { t: 10, hp: 0, mp: 0, ic: I.ic };
    P.eat.t = 10; if (I.hp) P.eat.hp = I.hp / 10; if (I.mp) P.eat.mp = I.mp / 10; P.eat.ic = I.ic;
    msg(I.type === 'food' ? 'Comendo...' : 'Bebendo...', '#e8d27a'); SND.play('eat');
  } else if (I.type === 'scroll') {
    if ((SV.lang[I.lang] || 0) >= 100) return msg(`Você já é fluente em ${FACTIONS[I.lang].lang}.`, '#8cc8ff');
    removeItem(id, 1); addLang(I.lang, I.amt); save();
  } else if (I.type === 'mount') {
    if (P.mt != null && P.mtId === id) return dismount();
    if (mobs.some(m => m.agg && !m.dead)) return msg('Não dá para montar em combate!', '#ff8a7a');
    if (flight || sail) return;
    SV.mtSel = id;   // a última montada fica selecionada no botão
    P.cast = { t: 0, dur: 1.5, what: 'Montando: ' + I.n.replace('Rédeas do ', '').replace('Rédeas da ', ''), mount: id };
  } else if (I.type === 'hearth') {
    const left = SV.hearthAt - Date.now();
    if (left > 0) return msg(`A Pedra de Regresso recarrega em ${Math.ceil(left / 60000)} min.`, '#ff8a7a');
    if (mobs.some(m => m.agg && !m.dead)) return msg('Não dá para usar em combate.', '#ff8a7a');
    P.cast = { t: 0, dur: 6, what: 'Regressando a ' + INNS[SV.home].n };
  }
}
function dismount(quiet) { if (P.mt == null) return; P.mt = null; P.mtId = null; if (!quiet) SND.play('swing'); }
function bestMount() { const sel = SV.mtSel; if (sel && ITEMS[sel] && countItem(sel) > 0 && SV.lvl >= (ITEMS[sel].req || 0)) return sel;   // a escolhida em Coleção → Montarias
  let b = null; for (const s of SV.inv) if (s && ITEMS[s.id].type === 'mount' && SV.lvl >= (ITEMS[s.id].req || 0) && (!b || ITEMS[s.id].spd > ITEMS[b].spd)) b = s.id; return b; }
function toggleMount() { if (P.mt != null) return dismount(); const m = bestMount(); if (!m) return msg('Você não tem montaria. Cavalos em Ribeira, aves-do-sol em Folháurea, sabres em Lunária e lobos em Rakk\'Gor.', '#e8d27a'); useItem(m); }
function stopEat() { if (P.eat) P.eat = null; if (P.cast) { P.cast = null; msg('Interrompido.', '#ff8a7a'); } }
function gainXP(n, extra = 0) {
  if (SV.lvl >= LEVEL_CAP) return;
  SV.xp += n + extra; num(P.x, P.y - 52, '+' + n + ' XP' + (extra ? ' (+' + extra + ' de descanso)' : ''), extra ? '#8cc8ff' : '#c89cff');
  while (SV.lvl < LEVEL_CAP && SV.xp >= xpNext(SV.lvl)) {
    SV.xp -= xpNext(SV.lvl); SV.lvl++; P.hp = maxHp(); P.mp = maxMp(); { const nv = VEXT.find(v => v.nv > 1 && v.nv === SV.lvl); if (nv) setTimeout(() => msg('Novo visual liberado: ' + nv.n + '! Use em Coleção → Skins.', '#ffd84a'), 1500); } if (SV.lvl === 30 && VINI) { SV.visual = 'lv30'; aplicarVisual(); setTimeout(() => msg('Novo visual liberado! Troque quando quiser em Coleção → Skins.', '#ffd84a'), 1500); }
    msg(`Você alcançou o nível ${SV.lvl}!`, '#f4b840'); SND.play('level'); if (SV.lvl >= 10) msg('Você ganhou um ponto de talento (botão T).', '#f4b840');
    fxs.push({ kind: 'lvl', t: 0 }); PFXJ.add('holy/blessing', P.x, P.y + 18, { seg: () => [P.x, P.y + 18], max: 2.4 });
  }
}
const REST_CAP = () => Math.round(xpNext(SV.lvl) * 1.5);
function restTick(sec, town) { if (SV.lvl >= LEVEL_CAP) { SV.rest = 0; return 0; } const before = SV.rest; SV.rest = Math.min(REST_CAP(), SV.rest + xpNext(SV.lvl) * (town ? .10 : .025) / 3600 * sec); return SV.rest - before; }
// ---------------------------------------------------------------- languages & reputation
function hashS(s) { let h = 7; for (const c of s) h = (h * 31 + c.charCodeAt(0)) | 0; return Math.abs(h); }
function speak(text, race) {
  if (!race || !FACTIONS[race]) return esc(text);
  const F = FACTIONS[race], fl = SV.lang[race] || 0; if (fl >= 100 || !LINGUAS) return esc(text);
  let start = true;
  return String(text).split(/(\s+)/).map(tok => {
    if (!tok || /^\s+$/.test(tok)) return tok;
    const m = tok.match(/^([^\p{L}]*)([\p{L}’'\-]+)([^\p{L}]*)$/u); if (!m) return esc(tok);
    const [, pre, w, post] = m, wasStart = start; start = /[.!?:]/.test(post);
    if (!wasStart && /^\p{Lu}/u.test(w)) return esc(tok);           // names stay readable
    const lw = w.toLowerCase(), h = hashS(lw + race), th = lw.length <= 3 ? 1 + h % 40 : 1 + h % 99;
    if (fl >= th) return esc(tok);
    let f = ''; for (let i = 0, n = Math.max(1, Math.round(lw.length / 3)); i < n; i++) f += F.syl[(h + i * 7919) % F.syl.length];
    if (/^\p{Lu}/u.test(w)) f = f[0].toUpperCase() + f.slice(1);
    return esc(pre) + `<i class="alien ${race}">${f}</i>` + esc(post);
  }).join('');
}
const REPUTACAO = false;   // reputação desligada por enquanto (pedido do dono): ninguém recusa negócio nem esconde item por facção
function repTier(f) { if (!REPUTACAO) return 9; const v = SV.rep[f] || 0; let i = 0; REP_TIERS.forEach((t, k) => { if (v >= t.at) i = k; }); return i; }
function repLine(f) { const i = Math.min(repTier(f), REP_TIERS.length - 1), T2 = REP_TIERS[i], N2 = REP_TIERS[i + 1], v = SV.rep[f] || 0; return { i, n: T2.n, c: T2.c, cur: v - T2.at, need: N2 ? N2.at - T2.at : 0 }; }
function addRep(f, v, quiet) {
  const before = repTier(f); SV.rep[f] = Math.min(REP_TIERS[REP_TIERS.length - 1].at + 5000, (SV.rep[f] || 0) + v);
  if (!quiet) msg(`Reputação com ${FACTIONS[f].race} +${v}.`, '#7fe07f');
  const after = repTier(f); if (after > before) { msg(`Você agora é ${REP_TIERS[after].n} com ${FACTIONS[f].n}!`, REP_TIERS[after].c); banner = { t: 0, text: REP_TIERS[after].n + '!', sub: FACTIONS[f].n }; SND.play('level'); }
}
function addLang(l, v) {
  const was = SV.lang[l] || 0; if (was >= 100) return false; SV.lang[l] = Math.min(100, was + v);
  msg(SV.lang[l] >= 100 ? `Você agora é fluente em ${FACTIONS[l].lang}!` : `Você aprendeu palavras novas: ${FACTIONS[l].lang} ${Math.floor(SV.lang[l])}%`, '#8cc8ff'); SND.play('quest'); return true;
}
function earn(c, why) { SV.money += c; if (why !== false) msg('Você recebeu ' + plainMoney(c) + '.', '#e8d27a'); }

// ---------------------------------------------------------------- combat
const alive = () => mobs.filter(m => !m.dead);
function dirTo(dx, dy) { return Math.abs(dx) > Math.abs(dy) ? (dx < 0 ? 'left' : 'right') : (dy < 0 ? 'up' : 'down'); }
function diffColor(lv) { const d = lv - SV.lvl; return d >= 4 ? '#ff4a3a' : d >= 2 ? '#ff9a3a' : d >= -1 ? '#ffe14a' : d >= -3 ? '#6fdc5a' : '#9a93a8'; }
function hurt(m, v, crit, col) {
  if (m.dead || m.evade) return; v = Math.max(1, Math.round(v * (fraco() ? .75 : 1) * dmgClasse(m))); m.hp -= v; m.flash = .15; m.show = 4; m.agg = true; P.target = m; SND.play(crit ? 'crit' : 'hit');
  num(m.x + rnd(-5, 5), m.y - 34, (crit ? '-' + v + ' CRIT' : '-' + v), crit ? '#ff4040' : '#ffffff', crit)   // dano: branco; crítico: vermelho (pedido do dono, igual para todos); if (crit) PFXJ.add('impacts/crit-hit', m.x, m.y - 4, { max: .7 }); else if (Math.random() < .35) PFXJ.add('impacts/hit-spark', m.x + rnd(-6, 6), m.y - 6);
  if (m.hp <= 0) kill(m);
}
function rollCrit(v) { const c = Math.random() < critCh(); return [c ? v * critMul() : v, c]; }
function dropArtifact(m) {
  const D = MOBS[m.k], band = bandFor(m.lv), got = [];
  const roll = tbl => { let r = Math.random(); for (const [q, p] of tbl) { if ((r -= p) < 0) return q; } return tbl[tbl.length - 1][0]; };
  const any = a => a[Math.floor(Math.random() * a.length)];
  if (D.boss) { got.push(...D.epic, any(band.rare)); }
  else if (D.rare) { if (Math.random() < DROP.rareEpic) got.push(...D.epic); if (Math.random() < DROP.rare.chance) got.push(any(band.rare)); }
  else { const T2 = m.elite ? DROP.elite : DROP.normal; if (Math.random() < T2.chance) got.push(any(band[roll(T2.q)])); }
  for (const id of got) if (addItem(id)) { lootMsg(id); if ('rel'.includes(ITEMS[id].q)) { SND.play('epic'); fxs.push({ kind: 'loot', t: 0, x: m.x, y: m.y, c: QCOL[ITEMS[id].q] }); } }
}
function kill(m) {
  m.hp = 0; m.dead = .001; const D = MOBS[m.k]; const RS = RESPAWN; registrarAbate(m, D); aoMatar(m);
  if (D.boss || D.world) PFXJ.add('explosions/big-explosion', m.x, m.y + 10, { max: 3 }); else if (D.rare || m.elite) PFXJ.add('spawn/soul-rise', m.x, m.y + 12, { max: 2.4 }); else PFXJ.add('spawn/poof', m.x, m.y + 10, { max: 1.1 });
  m.resp = D.world ? RS.world : D.boss ? Math.max(D.resp || 0, RS.boss) : D.rare ? rnd(RS.rareMin, RS.rareMax) : m.elite ? RS.elite : RS.normal;
  if (m.sp.ev) m.resp = 1e9;
  if (R.dg) m.resp = 1e9;   // dentro da dungeon nada renasce até sair e entrar de novo
  if (m.avq && (m.onda || qst(m.avq) !== 'a' || MOBS[m.k].boss)) m.resp = 1e9;   // bando da aventura só volta enquanto a missão está ativa
  else if ((D.world || D.boss || D.rare || m.elite) && m.sp.key && !R.dg) SV.resp[m.sp.key] = Date.now() + m.resp * 1000;
  if (D.dgBoss) { const G = DUNGEONS[D.dgBoss]; SV.dgDone = SV.dgDone || {}; const nova = !SV.dgDone[D.dgBoss]; SV.dgDone[D.dgBoss] = true;
    if (nova) msg(`${G.n} concluída! Agora ela fica no menu Dungeons.`, '#7fe07f');
    if (G.raid) { banner = { t: 0, text: D.n.split(',')[0] + ' caiu!', sub: G.n + ' concluída' }; SND.play('done'); tremor = 1.2;
    }
    const bx = m.x, by = m.y + 20;
    bauDG = { x: bx, y: by, aberto: false, abrir: () => {   // baú dourado do chefe: o saque sai quando o herói chega nele
      if (G.raid) { const falta = G.reliquias.filter(a => !hasItem(a)), prim = !SV.raidRel; SV.raidRel = (SV.raidRel || 0) + 1;
        if (prim || Math.random() < .08) { const pool = falta.length ? falta : G.reliquias, a = pool[Math.floor(Math.random() * pool.length)]; if (addItem(a)) { lootMsg(a); SND.play('epic'); fxs.push({ kind: 'loot', t: 0, x: bx, y: by, c: QCOL.l }); } } }
      const lista = G.raid ? null : SV.dgDifAtual === 'dificil' && G.artefatosH ? G.artefatosH : G.artefatos;
      if (lista && Math.random() < (SV.dgDifAtual === 'dificil' ? .6 : .35)) { const a = lista[Math.floor(Math.random() * lista.length)]; if (addItem(a)) { lootMsg(a); SND.play('epic'); fxs.push({ kind: 'loot', t: 0, x: bx, y: by, c: QCOL.e }); } }
      const ouro = Math.round(rnd(20, 40) * m.lv * (G.raid ? 3 : 1)); earn(ouro, false); num(bx, by - 40, '+' + plainMoney(ouro), '#e8d27a'); SND.play('coin');
      PFXJ.add('pickups/loot-beam', bx, by, { pal: 'gold', max: 1.6 }); save(); } };
    PFXJ.add('spawn/summon-rise', bx, by, { pal: 'gold', max: 1 });
    portais.push({ id: '__sair', x: m.x, y: m.y + 110 }); save(); }
  if (D.world || D.boss || D.rare) setTimeout(() => { if (!(SND.oneShot && SND.oneShot('music/victory_bell.mp3'))) SND.play('vitoria'); }, 250);   // sino de vitória (sem música ligada: fanfarra sintetizada)   // fanfarra de vitória ao derrubar chefe ou raro
  if (D.world) { banner = { t: 0, text: D.n.split(',')[0] + ' caiu!', sub: 'Chefe de mundo derrotado — volta em ' + Math.round(RS.world / 60) + ' min' }; SND.play('done'); teles.length = 0; }
  const diff = m.lv - SV.lvl; let mult = Math.max(0, Math.min(1.5, 1 + .15 * diff)); if (diff <= -5) mult = 0;
  const xp = Math.round((25 + 12 * m.lv) * .72 * mult * (D.world ? 20 : D.boss ? 8 : D.rare ? 5 : m.elite ? 2.5 : 1) * (R.dg && SV.dgDifAtual === 'dificil' ? 1.5 : 1)); if (xp) { const rb = Math.min(Math.floor(SV.rest), xp); SV.rest -= rb; gainXP(xp, rb); }
  for (const q of QUESTS) if (qst(q.id) === 'a' && q.obj.type === 'kill' && q.obj.mob === m.k) {
    const s = SV.quests[q.id]; if ((s.c || 0) < q.obj.n) { s.c = (s.c || 0) + 1; msg(`${D.n} morto: ${s.c}/${q.obj.n}`); if (s.c >= q.obj.n) msg(`${q.t} — completa!`, '#f4b840'); }
  }
  const coins = Math.round(rnd(2, 6) * m.lv * (D.world ? 40 : D.boss ? 15 : D.rare ? 10 : m.elite ? 3 : 1)); earn(coins, false); SND.play('coin'); num(m.x, m.y - 40, '+' + plainMoney(coins), '#e8d27a');
  for (const [id, ch] of (D.loot || [])) if (Math.random() < ch * (m.elite ? 1.5 : 1)) { if (addItem(id)) lootMsg(id); }
  for (const q of QUESTS) if (qst(q.id) === 'a' && q.obj.type === 'loot' && q.obj.mob === m.k && countItem(q.obj.item) < q.obj.n && Math.random() < q.obj.chance) {
    if (addItem(q.obj.item)) { const c = countItem(q.obj.item); msg(`${ITEMS[q.obj.item].n}: ${Math.min(c, q.obj.n)}/${q.obj.n}`); if (c >= q.obj.n) msg(`${q.t} — completa!`, '#f4b840'); }
  }
  dropArtifact(m);
  for (const f in FACTIONS) { const F = FACTIONS[f];
    if (F.killRegions.includes(R.id) && qst(f === 'sanvari' ? 'f_s1' : 'f_g1') === 'd' && SV.rep[f] < F.killCap && m.lv >= SV.lvl - 5) { addRep(f, F.killRep, true); num(m.x, m.y - 54, '+' + F.killRep + ' ' + F.race, '#7fe07f'); }
    if (LINGUAS && F.cont === R.cont && (SV.lang[f] || 0) < 100 && m.lv >= (f === 'gor' ? 40 : f === 'humano' ? 1 : 8) && Math.random() < (D.lang === f ? (m.elite ? .55 : .3) : D.boss || D.rare ? .3 : m.elite ? .035 : .012)) { if (addItem(F.scroll)) lootMsg(F.scroll); }
  }
  if (P.target === m) P.target = null;
  save();
}
function playerHit(m, dmg) {
  if (P.dead || P.fantasma || emConversa()) return; stopEat();   // conversando com NPC ninguém bate (dono, dez/2026)
  if (P.invul > 0) { num(P.x, P.y - 40, 'IMUNE', '#fff8d8'); SND.play('block'); return; }
  if (P.escudo && m) { const [fx, fy] = FWDV[P.escudo.dir], dx = m.x - P.x, dy = m.y - P.y; if ((dx * fx + dy * fy) / (Math.hypot(dx, dy) || 1) > .15) { num(P.x, P.y - 40, 'BLOQUEIO', '#ffe6a0'); SND.play('block'); return; } }
  if (T('pld_bloqueio') && Math.random() < .05 * T('pld_bloqueio')) { num(P.x, P.y - 40, 'APAROU', '#ffe6a0'); SND.play('block'); return; }
  if (P.casca > 0) dmg *= .8;
  if (T('xam_pele') && totens.some(t => Math.hypot(t.x - P.x, t.y - P.y) < TOTEM_R)) dmg *= 1 - .08 * T('xam_pele');
  const el = MOB_ELEM[m.k]; let phys = dmg, elem = 0;
  if (el) { elem = dmg * .4 * (1 - resist()); phys = dmg * .6; }
  const total = Math.max(1, Math.round((phys + elem) * dmgTaken()));
  if (P.fsh && P.fsh.abs > 0) { const a = Math.min(P.fsh.abs, total); P.fsh.abs -= a; if (a >= total) { num(P.x, P.y - 40, 'ABSORVIDO', '#ffb070'); P.lastHurt = 0; dismount(true); return; } }
  P.hp -= total; P.lastHurt = 0; dismount(true); SND.play('hurt'); num(P.x, P.y - 40, '-' + total + ' vida', el ? ELEM[el].c : '#ff7a5c');
  if (P.hp <= 0) die();
}
function die() { if (T('mag_fenix') && !(SV.fenixAt > Date.now())) { SV.fenixAt = Date.now() + 180000; P.hp = Math.round(maxHp() * .3); fxs.push({ kind: 'blast', t: 0, x: P.x, y: P.y, r: 70, c: '#ff8a2a' }); fxs.push({ kind: 'clarao', t: 0, x: P.x, y: P.y }); msg('Renascer da Fênix! Você volta das cinzas.', '#ffb070'); SND.play('bolafogo'); return; }
  SV.st.mortes++; if (R.dg) SV.dgMorreu = 1; dismount(true); P.hp = 0; P.dead = .001; P.st = 'idle'; P.eat = null; P.cast = null; SND.play('death'); msg('Você morreu. Seu espírito vai até a estátua do anjo mais próxima...', '#ff9a7c'); for (const m of mobs) m.agg = false; }
function respawnAtStatue() {
  const towns = Object.values(WORLD.regions).filter(r => r.statue && r.cont === R.cont);
  const [gx, gy] = R.grid; towns.sort((a, b) => (Math.abs(a.grid[0] - gx) + Math.abs(a.grid[1] - gy)) - (Math.abs(b.grid[0] - gx) + Math.abs(b.grid[1] - gy)));
  const t = towns[0]; P.dead = 0; P.hp = Math.round(maxHp() * .6); P.mp = Math.round(maxMp() * .6); enterRegion(t.id, t.statue[0], t.statue[1] + 46);
}
// ---------------------------------------------------------------- espírito: ao morrer vira fantasma na estátua mais perto; volta ao corpo ou revive na estátua (enfraquecido 5 min)
let anjo = null;
const temAnjo = r => !!r.dg || (!r.statue && !r.safe && Array.isArray(r.grid));   // toda área selvagem tem a sua estátua (cidade usa a da praça)
function lugarAnjo() {   // estátua do mapa atual (cidade = estátua da praça; dungeon = logo depois da entrada; mapas selvagens alternados)
  if (R.statue) return { x: R.statue[0], y: R.statue[1] + 46, cidade: true };
  if (!temAnjo(R)) return null;
  if (R._anjo) return R._anjo;
  let [x, y] = R.dg ? portalSpot(R.saida[0] + 200, R.saida[1] + 40) : portalSpot(R.w / 2 + 260, R.h / 2 - 160);
  if (!R.dg) [x, y] = lugarLivre(x, y, (a, b) => chaoLimpo(a, b, 34) && chaoLimpo(a, b - 40, 24) && foraDaRua(a, b, 46) && foraDaRua(a, b - 40, 30), 1200);   // estátua na beira da estrada, nunca no meio (dono, dez/2026)
  return R._anjo = { x, y };
}
function virarFantasma() {
  SV.corpo = { region: R.id, x: Math.round(P.x), y: Math.round(P.y) }; P.dead = 0; P.fantasma = true; P.hp = maxHp(); P.target = null;
  let alvo = R.id;
  if (!R.dg && !temAnjo(R) && !R.statue) {
    const [gx, gy] = R.grid || [0, 0]; let best = 1e9;
    for (const id in WORLD.regions) { const r = WORLD.regions[id]; if (r.cont !== R.cont || !Array.isArray(r.grid) || !(r.statue || temAnjo(r))) continue;
      const lv = r.lvl ? (+r.lvl.split('-')[0] + +r.lvl.split('-')[1]) / 2 : SV.lvl;   // perto E de nível parecido (não manda o novato para um mapa perigoso)
      const d = Math.abs(r.grid[0] - gx) + Math.abs(r.grid[1] - gy) + (r.statue ? .5 : 0) + Math.max(0, lv - SV.lvl - 2) * .5; if (d < best) { best = d; alvo = id; } }
  }
  const go = () => { const a = lugarAnjo() || { x: P.x, y: P.y }; P.x = a.x; P.y = a.y + 60; msg('Você é um espírito. Ande até o seu corpo para reviver, ou fale com a estátua (revive aqui, mas fica enfraquecido por 5 min).', '#9fd0ff'); save(); };
  if (alvo !== R.id) { enterRegion(alvo, 0, 0); } go();
}
function reviver(naEstatua) {
  P.fantasma = false; SV.corpo = null; P.hp = Math.round(maxHp() * (naEstatua ? .75 : .5)); P.mp = Math.round(maxMp() * .5);
  if (naEstatua) { SV.fraco = Date.now() + 5 * 60000; P.hp = Math.round(maxHp() * .75); msg('Você reviveu na estátua. Enfraquecido: vida e dano -25% por 5 minutos.', '#ffb070'); }
  else msg('Você voltou ao seu corpo.', '#7fe07f');
  fxs.push({ kind: 'blast', t: 0, x: P.x, y: P.y, r: 40, c: '#bfe0ff' }); SND.play('shield'); save();
}
function drawAnjo(cx, cy) {
  if (!anjo || anjo.cidade || !IM.anjo || !IM.anjo.complete) return; const w = IM.anjo.naturalWidth, h = IM.anjo.naturalHeight, x = Math.round(anjo.x - cx - w / 2), y = Math.round(anjo.y - cy - h / 2);
  ctx.save(); ctx.globalAlpha = .3; ctx.fillStyle = '#000'; ctx.beginPath(); ctx.ellipse(x + w / 2 + 4, y + h / 2 + 8, w * .45, h * .42, 0, 0, 7); ctx.fill(); ctx.restore();
  ctx.drawImage(IM.anjo, x, y);
  if (P.fantasma) { ctx.save(); ctx.globalAlpha = .35 + .2 * Math.sin(gt * 3); ctx.fillStyle = '#bfe0ff'; ctx.beginPath(); ctx.ellipse(x + w / 2, y + h / 2, w * .5, h * .55, 0, 0, 7); ctx.fill(); ctx.restore(); }
}
function drawCorpo(cx, cy) {
  if (!SV.corpo || SV.corpo.region !== R.id) return; const x = Math.round(SV.corpo.x - cx), y = Math.round(SV.corpo.y - cy);
  ctx.save(); ctx.globalAlpha = .55; ctx.filter = 'grayscale(1)'; const f = IM.idle; if (f && f.complete) { const c = celOf(f); ctx.drawImage(f, 0, 0, c, c, x - c / 2, y - 70 - (c - 128) / 2, c, c); } ctx.restore();
  if (P.fantasma) txt('seu corpo', x, y - 44, '#bfe0ff', 'center', 10);
}
function hearthHome() { const s = npcSpot(INNS[SV.home].npc); SV.hearthAt = Date.now() + 10 * 60000; fadeTo(() => { enterRegion(s.region, s.x, s.y + 34); msg('Bem-vindo de volta à ' + INNS[SV.home].n + '.', '#f4b840'); }); }

// ---------------------------------------------------------------- input
const keys = {};
const joy = { id: null, ox: 0, oy: 0, x: 0, y: 0 };
addEventListener('keydown', e => {
  const k = e.key.toLowerCase(); keys[k] = true;
  if (panelOpen()) { if (k === 'escape') closePanel(); return; }
  if (k === ' ' || k === 'j') attack(); if (k === 'k') castShield(); if (k === 'l') castHammer();
  if (k === 'h') { const p = bestPotion('hp'); p ? useItem(p) : msg('Sem poções de cura.'); }
  if (k === 'n') { const p = bestPotion('mp'); p ? useItem(p) : msg('Sem poções de mana.'); }
  if (k === 'e') interact(); if (k === 'm') (document.getElementById('bigmap') ? closeBigMap() : openBigMap()); if (k === 'b' || k === 'i') openBags(); if (k === 'q') openLog(); if (k === 't') openTalents();
});
addEventListener('keyup', e => { keys[e.key.toLowerCase()] = false; });
let nearby = null;
const sayList = [];
function drawSays() {   // balões de fala nítidos, texto maior e quebrado em linhas
  hx.font = `700 9px ${FONT}`; hx.textBaseline = 'middle';
  for (const b of sayList) {
    const words = b.s.text.split(' '), lines = []; let cur = '';
    for (const w of words) { const t = cur ? cur + ' ' + w : w; if (hx.measureText(t).width > 130 && cur) { lines.push(cur); cur = w; } else cur = t; }
    if (cur) lines.push(cur);
    const tw = Math.max(...lines.map(l => hx.measureText(l).width)), w = tw + 12, lh = 11, h = lines.length * lh + 6, x = b.x - w / 2, y = b.y - h;
    hx.globalAlpha = Math.min(1, b.s.t * 3);
    hx.fillStyle = '#1a1426'; hx.beginPath(); hx.roundRect(x - 1, y - 1, w + 2, h + 2, 3); hx.fill();
    hx.fillStyle = '#fbf5e6'; hx.beginPath(); hx.roundRect(x, y, w, h, 2.5); hx.fill();
    hx.fillStyle = '#1a1426'; hx.beginPath(); hx.moveTo(b.x - 4, y + h); hx.lineTo(b.x + 4, y + h); hx.lineTo(b.x, y + h + 5); hx.fill();
    hx.fillStyle = '#fbf5e6'; hx.beginPath(); hx.moveTo(b.x - 3, y + h - .5); hx.lineTo(b.x + 3, y + h - .5); hx.lineTo(b.x, y + h + 3.5); hx.fill();
    hx.fillStyle = '#1a1426'; hx.textAlign = 'center'; lines.forEach((l, i) => hx.fillText(l, b.x, y + 3 + lh * i + lh / 2));
  }
  hx.globalAlpha = 1;
}
function applyAudio() { SND.setPrefs(!!SV.audio[0], !!SV.audio[1]); }
const unlockAudio = () => { if (!SND.ready) { SND.init(); applyAudio(); } else SND.init(); };
for (const ev of ['touchstart', 'mousedown', 'keydown']) addEventListener(ev, unlockAudio, { capture: true });
function cycleAudio() { const a = SV.audio; SV.audio = a[0] && a[1] ? [0, 1] : !a[0] && a[1] ? [0, 0] : [1, 1]; applyAudio(); msg(SV.audio[0] ? 'Música e sons ligados.' : SV.audio[1] ? 'Música desligada.' : 'Som desligado.', '#fbe4a0'); save(); }
function musicMode() {
  if (flight) return 'flight'; if (sail) return 'sea'; if (!R) return null; if (R.safe || R.id === 'folhaurea') return 'town:' + R.id;
  if (mobs.some(m => m.agg && !m.dead && (MOBS[m.k].world || MOBS[m.k].epico))) return 'world';
  if (mobs.some(m => m.agg && !m.dead && (MOBS[m.k].boss || m.rare) && Math.hypot(m.x - P.x, m.y - P.y) < 700)) return 'boss';   // luta contra chefe/raro
  if (SND.temTrack && SND.temTrack('reg:' + R.id)) return 'reg:' + R.id;   // mapa com música própria
  return (R.zona || R.cont) === 'aldren' ? 'wild:aldren' : 'wild:alem_' + R.id;   // continentes juntos: R.zona guarda de onde o mapa veio
}
function onDown(e) {
  if (e.target !== cv) return; e.preventDefault();
  for (const t of e.changedTouches || [e]) {
    const [x, y] = toGame(t.clientX, t.clientY); const b = btns(), hit = o => Math.hypot(x - o.x, y - o.y) < o.r + 6;
    if (flight || sail) continue;
    if (hit(b.menu)) { openMenu(); continue; } if (hit(b.bag)) { openBags(); continue; } if (hit(b.mmap)) { openBigMap(); continue; }
    if (P.dead) continue;
    if (hit(b.mnt) && (P.mtId || bestMount())) { toggleMount(); continue; } if (hit(b.atk)) { atkHold = t.identifier ?? 'm'; P.atkQ = true; attack(); continue; } if (hit(b.sh)) { castShield(); continue; } if (hit(b.hm)) { castHammer(); continue; }
    if (hit(b.pot)) { const p = bestPotion('hp'); p ? useItem(p) : msg('Sem poções de cura.'); continue; }
    if (hit(b.mpot)) { const p = bestPotion('mp'); p ? useItem(p) : msg('Sem poções de mana.'); continue; }
    if (nearby && hit(b.act)) { interact(); continue; }
    if (x < VW * .55 && joy.id === null) { joy.id = t.identifier ?? 'm'; joy.ox = joy.x = x; joy.oy = joy.y = y; }
  }
}
function onMove(e) { for (const t of e.changedTouches || [e]) if ((t.identifier ?? 'm') === joy.id) { const [x, y] = toGame(t.clientX, t.clientY); joy.x = x; joy.y = y; } }
let atkHold = null;   // segurar o botão A = continua atacando
function onUp(e) { for (const t of e.changedTouches || [e]) { const id = t.identifier ?? 'm'; if (id === joy.id) joy.id = null; if (id === atkHold) atkHold = null; } }
cv.addEventListener('touchstart', onDown, { passive: false }); cv.addEventListener('touchmove', e => { e.preventDefault(); onMove(e); }, { passive: false });
cv.addEventListener('touchend', onUp); cv.addEventListener('touchcancel', onUp);
cv.addEventListener('mousedown', e => { onDown(e); const mm = ev => onMove(ev), mu = ev => { onUp(ev); removeEventListener('mousemove', mm); removeEventListener('mouseup', mu); }; addEventListener('mousemove', mm); addEventListener('mouseup', mu); });
function tryFull() { const el = document.documentElement; Promise.resolve(el.requestFullscreen ? el.requestFullscreen() : null).then(() => screen.orientation && screen.orientation.lock && screen.orientation.lock('landscape')).catch(() => {}); }
function inputVec() {
  if (busy()) return [0, 0];   // paladina anda com o escudo erguido (pedido do dono)
  let dx = 0, dy = 0;
  if (keys['a'] || keys['arrowleft']) dx--; if (keys['d'] || keys['arrowright']) dx++; if (keys['w'] || keys['arrowup']) dy--; if (keys['s'] || keys['arrowdown']) dy++;
  if (joy.id !== null) { const jx = joy.x - joy.ox, jy = joy.y - joy.oy, m = Math.hypot(jx, jy); if (m > 4) { dx = jx / Math.max(m, 28 * UIC.jy); dy = jy / Math.max(m, 22 * UIC.jy); } }
  const m = Math.hypot(dx, dy); if (m > 1) { dx /= m; dy /= m; } return [dx, dy];
}

// ---------------------------------------------------------------- interaction
function findNearby() {
  let best = null, bd = 56;
  for (const n of npcs) { const d = Math.hypot(n.x - P.x, n.y - P.y) + (n.cit || n.soldier ? 12 : 0); if (d < bd) { bd = d; best = { kind: 'npc', ref: n }; } }
  for (const n of nodes) { if (n.gone > 0) continue; const d = Math.hypot(n.x - P.x, n.y - P.y); if (d < bd) { bd = d; best = { kind: 'node', ref: n }; } }
  if (P.fantasma) { best = null; bd = 70;
    if (anjo && Math.hypot(anjo.x - P.x, anjo.y - P.y) - 30 < bd) best = { kind: 'anjo' };
    if (SV.corpo && SV.corpo.region === R.id && Math.hypot(SV.corpo.x - P.x, SV.corpo.y - P.y) < 80) best = { kind: 'corpo' }; return best; }
  for (const p of portais) { const d = Math.hypot(p.x - P.x, p.y - P.y) - 40; if (d < bd) { bd = d; best = { kind: 'dg', ref: p }; } }
  for (const pi of avPistas()) { const d = Math.hypot(pi.x - P.x, pi.y - P.y) - 14; if (d < bd) { bd = d; best = { kind: 'pista', ref: pi }; } }
  if (comp && Math.hypot(comp.x - P.x, comp.y - P.y) < bd) best = { kind: 'npc', ref: comp };
  return best;
}
function interact() {
  if (!nearby || P.dead) return;
  if (nearby.kind === 'anjo') { reviver(true); return; }
  if (nearby.kind === 'corpo') { reviver(false); return; }
  if (nearby.kind === 'pista') { avAchar(nearby.ref); return; }
  if (nearby.kind === 'dg') { if (nearby.ref.id === '__sair') sairDG(); else openDungeon(nearby.ref.id); return; }
  if (nearby.kind === 'npc') { const n = nearby.ref; P.dir = dirTo(n.x - P.x, n.y - P.y); if (n.cit || n.soldier) { faceTo(n, P.x, P.y); npcSay(n, 'you'); return; } openNpc(n.id); return; }
  const n = nearby.ref;
  if (n.pg) { if (addItem('pg_' + n.pg)) { SV.pgAchou[n.pg] = 1; n.gone = 1e9; lootMsg('pg_' + n.pg); msg('Você encontrou um pergaminho! Leia na bolsa para guardá-lo em Lendas.', '#8cc8ff'); SND.play('epic'); save(); } return; }
  if (n.sid) { if (addItem(n.scroll)) { SV.scrolls.push(n.sid); n.gone = 1e9; msg('Você encontrou: ' + ITEMS[n.scroll].n + '! Estude na bolsa.', '#8cc8ff'); SND.play('epic'); save(); } return; }
  if (!needsItem(n.item)) { msg('Você não precisa disso agora.', '#9a93a8'); return; }
  if (addItem(n.item)) {
    n.gone = n.item === 'rede' ? 99999 : 30;
    const q = QUESTS.find(q => qst(q.id) === 'a' && q.obj.item === n.item);
    if (q) { const c = Math.min(countItem(n.item), q.obj.n); msg(`${ITEMS[n.item].n}: ${c}/${q.obj.n}`); if (c >= q.obj.n) msg(`${q.t} — completa!`, '#f4b840'); }
    save();
  }
}

// ---------------------------------------------------------------- conversa em balões: retrato, nome e fala; toque avança, 'Pular' encerra; o jogo fica parado
let conversando = null;
const heroArt = () => { const X = visExtra(), ini = VINI && IM.idle === IM.idle0; return X ? X.art : ini ? VINI.art : (window.HERO && window.HERO.cls) || 'paladino'; };
function conversa(falas, fim, botoes) {   // falas: [[quem, texto]...]; quem 'H' = herói, '' = narração; botoes: escolha no fim [[rótulo, fn]...]
  closePanel(); joy.id = null; if (conversando) conversando.remove(); let i = -1, dig = null, inteiro = true;
  const D = document.createElement('div'); D.className = 'conv'; UI.appendChild(D); conversando = D;
  D.innerHTML = '<img class="rt" alt=""><div class="cx"><b class="nm"></b><p></p><i class="av">▼</i><div class="bts"></div></div><button class="pular">Pular ››</button>';
  const rt = D.querySelector('.rt'), nm = D.querySelector('.nm'), p = D.querySelector('p'), bts = D.querySelector('.bts'); let trava = performance.now() + 250;
  const sai = () => { clearInterval(dig); D.remove(); if (conversando === D) conversando = null; last = performance.now(); if (fim) fim(); };
  const mostra = () => { const [q, t] = falas[i], F = q === 'H' ? [HERO_NAME, null] : (window.FALANTES || {})[q]; D.className = 'conv ' + (q === 'H' ? 'eu' : q ? 'ele' : 'nar');
    if (q) { const src = 'img/ui/' + (q === 'H' ? heroArt() + '_busto' : 'ret_' + F[1]) + '.png'; if (!rt.src.endsWith(src)) rt.src = src; nm.textContent = F[0]; }
    clearInterval(dig); let n = 0; inteiro = false; p.textContent = ''; p.dataset.t = t; dig = setInterval(() => { n += 2; p.textContent = t.slice(0, n); if (n >= t.length) { clearInterval(dig); inteiro = true; D.classList.add('ok'); } }, 22); };
  const escolher = () => { if (!botoes) return sai(); D.querySelector('.pular').style.display = 'none'; D.classList.add('esc'); bts.innerHTML = botoes.map((b, k) => `<button class="btn gold" data-k="${k}">${esc(b[0])}</button>`).join('');
    bts.querySelectorAll('[data-k]').forEach(b => b.onclick = e => { e.stopPropagation(); const f = botoes[+b.dataset.k][1]; fim = null; sai(); f(); }); };
  const prox = () => { if (D.classList.contains('esc')) return; if (!inteiro) { clearInterval(dig); p.textContent = falas[i][1]; inteiro = true; D.classList.add('ok'); return; } if (i + 1 >= falas.length) return escolher(); i++; SND.play('fala'); mostra(); };
  D.addEventListener('pointerdown', e => { e.stopPropagation(); if (e.target.closest('button') || performance.now() < trava) return; trava = performance.now() + 120; prox(); });
  D.querySelector('.pular').onclick = e => { e.stopPropagation(); if (!botoes) return sai(); i = falas.length - 1; mostra(); clearInterval(dig); p.textContent = falas[i][1]; inteiro = true; escolher(); };
  if (!falas.length) return escolher(); i = 0; mostra();
}
// ---- momentos das missões pessoais (data25.js): chegar perto do chefe, pegar o item, escolta, fim da vigília, chefe caído
function pdUma(q, k) { const s = SV.quests[q.id]; if (!s || !q.conv[k]) return false; s.v = s.v || {}; if (s.v[k]) return false; s.v[k] = 1; save(); return true; }
const pdEscolheu = q => !!(SV.escolhas && SV.escolhas[q.id] != null);
function pdEscolha(q, depois) { conversa(q.conv.cai, null, q.luta.escolha.map(([r, f], i) => [r, () => { SV.escolhas = SV.escolhas || {}; SV.escolhas[q.id] = i; save(); conversa(f, depois); }])); }
function pdAliSe(q) { if (!q.aliSe) return true; if (q.aliSe === 'vigilia') return !!(vig && vig.ativo && vig.q === q) || !!(q.conv && qReady(q) && !(SV.quests[q.id].v || {}).vigFim); if (q.aliSe === 'furia') return mobs.some(m => m.avq === q.id && MOBS[m.k].boss && !m.dead && m.furia); return true; }
let pdT = 0, pdAnselmo = null;
function pdMomentos(dt) {
  if (conversando || panelOpen() || P.dead || P.fantasma || !R) return; pdT -= dt; if (pdT > 0) return; pdT = .15;
  for (const q of QUESTS) { if (!q.conv || qst(q.id) !== 'a') continue; const C = q.conv;
    if (C.pega && qReady(q) && pdUma(q, 'pega')) return conversa(C.pega);
    if (q.av !== R.id) continue;
    if (C.perto) { const m = mobs.find(m => !m.dead && m.k === C.perto[0] && Math.hypot(m.x - P.x, m.y - P.y) < 190); if (m && pdUma(q, 'perto')) { P.dir = dirTo(m.x - P.x, m.y - P.y); m.dir = dirTo(P.x - m.x, P.y - m.y); return conversa(C.perto[1], () => { m.agg = true; SND.play('roar'); }); } }
    if (escN && escN.q === q) { if (!escN.fim && Math.hypot(P.x - escN.x, P.y - escN.y) < 220 && pdUma(q, 'escIni')) return conversa(C.escIni);
      if (escN.emb === 1 && escN.ms.every(m => m.dead) && pdUma(q, 'escMeio')) return conversa(C.escMeio);
      if (escN.fim && pdUma(q, 'escFim')) { escN.say = null; return conversa(C.escFim); } }
    if (q.obj.type === 'hold' && qReady(q) && (SV.quests[q.id].v || {}).vig && pdUma(q, 'vigFim')) { for (const m of mobs) if (m.avq === q.id && !m.dead) { m.dead = .001; m.resp = 1e9; PFXJ.add('spawn/poof', m.x, m.y + 10, { max: 1 }); }
      return conversa(C.vigFim, () => { if (q.daFim && !countItem(q.daFim) && addItem(q.daFim)) lootMsg(q.daFim); save(); }); }
    if (q.gritos) for (const m of mobs) if (m.avq === q.id && MOBS[m.k].boss && !m.dead) { m.gr = m.gr || 0; const g = q.gritos[m.gr]; if (g && m.hp / m.mhp <= g[0]) { m.gr++; m.fala = { text: g[1], t: 4 }; SND.play('roar');
        if (m.gr === q.gritos.length) { m.furia = 1; P.fala = { text: 'Ordem do Leão, comigo!', t: 3.5 }; curar(maxHp() * .35); fxs.push({ kind: 'clarao', t: 0, x: P.x, y: P.y }); SND.play('sino'); } } }
    if (q.luta && qReady(q) && !pdEscolheu(q)) { if (!q._cai) { q._cai = 1; pdT = 1.6; return; } return pdEscolha(q, () => msg('Volte a falar com ' + NPCS[qTurnIn(q)].n + '.', '#f4b840')); }
  }
}
const PD_CENA_L = window.PD_CENA ? PD_CENA() : [];
function drawPdProps(cx, cy) { for (const [rg, nome, x, y, , pe] of PD_CENA_L) { if (rg !== R.id) continue; const im = IM['pdp_' + nome]; if (!im || !im.width || Math.abs(x - cx - VW / 2) > VW || Math.abs(y - cy - VH / 2) > VH) continue;
  if (pe) { ctx.save(); ctx.translate(Math.round(x - cx), Math.round(y - cy)); ctx.rotate(Math.PI / 2); ctx.drawImage(im, -im.width >> 1, -im.height >> 1); ctx.restore(); } else ctx.drawImage(im, Math.round(x - cx) - (im.width >> 1), Math.round(y - cy) - (im.height >> 1)); } }
function pdCols() { if (R._pdc) return; R._pdc = 1; for (const [rg, , x, y, C] of PD_CENA_L) if (rg === R.id) for (const [dx, dy, r] of C) R.cols.push([x + dx, y + dy, r]); }

// ---------------------------------------------------------------- panels (DOM)
let panel = null;
const panelOpen = () => !!panel;
function closePanel() { if (panel) panel.remove(); panel = null; }
function openPanel(title, sub, html, cls) {
  closePanel(); joy.id = null;
  panel = document.createElement('div'); panel.className = 'pan' + (cls ? ' ' + cls : '');
  panel.innerHTML = `<h2>${title}${sub ? `<small>${sub}</small>` : ''}</h2><button class="x" aria-label="Fechar">✕</button><div class="body">${html}</div>`;
  panel.querySelector('.x').onclick = closePanel; UI.appendChild(panel); return panel.querySelector('.body');
}
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
// ícones novos (Pixelwright, 32px, estilo WoW): folha img/hab.png
const HAB = ['golpe','martelo_luz','terra_santa','escudo_luz','critico','vigor','sabedoria','velocidade','resistencia','poder','elemental','bencao','pocao_vida','pocao_mana','regresso','grifo'];
const HABMAP = { pocao_vida1: 'pocao_vida', pocao_vida2: 'pocao_vida', pocao_vida3: 'pocao_vida', pocao_mana1: 'pocao_mana', pocao_mana2: 'pocao_mana', pocao_mana3: 'pocao_mana', pedra_regresso: 'regresso' };
const ARTL = ['anel_safira', 'amuleto_safira', 'talisma_safira', 'tomo_safira', 'broche_safira', 'sinete_safira', 'orbe_safira', 'totem_safira', 'pena_safira', 'calice_safira', 'coroa_safira', 'runa_safira', 'idolo_safira', 'garra_safira', 'anel_rubi', 'amuleto_rubi', 'talisma_rubi', 'tomo_rubi', 'broche_rubi', 'sinete_rubi', 'orbe_rubi', 'totem_rubi', 'pena_rubi', 'calice_rubi', 'coroa_rubi', 'runa_rubi', 'idolo_rubi', 'garra_rubi', 'anel_esmeralda', 'amuleto_esmeralda', 'talisma_esmeralda', 'tomo_esmeralda', 'broche_esmeralda', 'sinete_esmeralda', 'orbe_esmeralda', 'totem_esmeralda', 'pena_esmeralda', 'calice_esmeralda', 'coroa_esmeralda', 'runa_esmeralda', 'idolo_esmeralda', 'garra_esmeralda', 'anel_ametista', 'amuleto_ametista', 'talisma_ametista', 'tomo_ametista', 'broche_ametista', 'sinete_ametista', 'orbe_ametista', 'totem_ametista', 'pena_ametista', 'calice_ametista', 'coroa_ametista', 'runa_ametista', 'idolo_ametista', 'garra_ametista', 'anel_topazio', 'amuleto_topazio', 'talisma_topazio', 'tomo_topazio', 'broche_topazio', 'sinete_topazio', 'orbe_topazio', 'totem_topazio', 'pena_topazio', 'calice_topazio', 'coroa_topazio', 'runa_topazio', 'idolo_topazio', 'garra_topazio', 'bolsa', 'moeda'];
const ARTMAP = { amuleto_old: 'amuleto_safira', anel_old: 'anel_rubi', talisma_old: 'talisma_esmeralda' };
const habIdx = ic => HAB.indexOf(HABMAP[ic] || ic);
// [folha, índice] do ícone novo de 32px, ou null para a folha antiga
const ICO2 = ['redea_castanho', 'redea_alazao', 'redea_negro', 'redea_branco', 'pao', 'queijo', 'peixe', 'carne', 'torta', 'agua', 'leite', 'suco', 'cha', 'bilhete', 'pele', 'presa', 'escama', 'teia', 'cristal', 'lodo', 'carapaca', 'ferrao', 'erva', 'fragmento', 'pedra', 'gelo', 'coracao', 'juba', 'cogumelo', 'rede', 'punho_brasa', 'glandula_duna', 'olho_vazio_wb', 'brasa', 'presa_duna', 'tinta', 'seta_fogo', 'bola_fogo', 'escudo_fogo', 'fenix', 'combustao', 'mente_arcana', 'flecha', 'rede_magica', 'disparo_dourado', 'aljava', 'olho_aguia', 'folha_elfica', 'mn_elmo', 'mn_picareta', 'mn_amuleto', 'mn_manoplas', 'mn_anel', 'coroa_serpe', 'redea_tigre_neve', 'redea_tigre_cinza', 'redea_tigre_negro', 'redea_tigre_dourado'];   // folha img/ico2.png (Pixelwright: icones_itens)
const HAB_TIRAS = window.HAB_TIRAS || {};   // tiras de ícones grandes (img/hab2..hab4.png, 96 px; dist/hab_listas.js, gerado por gpt/icones_hab.py)   // ícones grandes dos botões (img/hab2.png, 96 px; lista em hab2.json)
function newIc(ic) { let i; for (const t in HAB_TIRAS) { i = HAB_TIRAS[t].indexOf(ic); if (i >= 0) return [t, i, HAB_TIRAS[t].length]; } i = habIdx(ic); if (i >= 0) return ['hab', i, 16]; i = ARTL.indexOf(ARTMAP[ic] || ic); if (i >= 0) return ['art', i, ARTL.length]; i = ICO2.indexOf(ic); return i >= 0 ? ['ico2', i, ICO2.length] : null; }
function icCss(ic, s = 48) { const n = newIc(ic); if (n) return `background-image:url(img/${n[0]}.png);background-size:${n[2] * s}px ${s}px;background-position:-${n[1] * s}px 0`; return `background-position:-${Math.max(0, ICONS.indexOf(ic)) * 48}px 0`; }
function arcIc(ic, d) { return habDiv(ic, d).replace('class="hb" style="', 'class="hb" style="filter:hue-rotate(255deg) saturate(1.3);'); }   // ícones do mago arcano: os da maga em roxo
function habDiv(ic, d) { const n = newIc(ic) || ['hab', 0, 16], t = d * 32 / 28, o = t * 2 / 32; return `<div class="hb" style="width:${d}px;height:${d}px;background-image:url(img/${n[0]}.png);background-size:${n[2] * t}px ${t}px;background-position:-${n[1] * t + o}px -${o}px"></div>`; }
function iconHtml(id) { return `<div class="ic" style="${icCss(ITEMS[id].ic)}"></div>`; }
function qname(id) { const I = ITEMS[id]; return `<span style="color:${QCOL[I.q || (I.type === 'quest' ? 'q' : 'p')]}">${esc(I.n)}</span>`; }
function statsLine(I) { return [I.hp && `+${I.hp} vida`, I.dmg && `+${I.dmg} dano`, I.mp && `+${I.mp} mana`].filter(Boolean).join(' · '); }
function rewardHtml(q) {
  const parts = [`<span style="color:#c89cff">${qXP(q)} XP</span>`, fmtMoney(qMoney(q))];
  if (q.art) parts.push(qname(q.art)); if (q.leva) parts.push(qname(q.leva)); (q.give || []).forEach(([id, n]) => parts.push(`${n}× ${qname(id)}`));
  if (q.rep && REPUTACAO) parts.push(`<span style="color:#7fe07f">+${q.rep[1]} reputação (${esc(FACTIONS[q.rep[0]].race)})</span>`);
  if (q.lng) parts.push(`<span style="color:#8cc8ff">+${q.lng[1]}% ${esc(FACTIONS[q.lng[0]].lang)}</span>`);
  return 'Recompensa: ' + parts.join(' · ');
}
let conversaNpc = null;   // painel aberto a partir de um NPC (conversa, loja, quest): enquanto ele estiver aberto, monstro não bate, não puxa briga e não nasce perto
const emConversa = () => !!(conversaNpc && panel && document.body.contains(panel));
function openNpc(id) { conversaNpc = id;
  const N = NPCS[id];
  if (N.flight && !SV.flights.includes(N.flight)) { SV.flights.push(N.flight); msg('Nova rota de voo descoberta: ' + FLIGHTS[N.flight].n + '!', '#f4b840'); save(); }
  const rc = npcRace(N), body = openPanel(N.n, N.t, '');
  let h = `<p>${speak(GOR && N.hiGor ? N.hiGor : N.hi, rc)}</p>`;   // herói orc: os Gor falam com ele como um do clã
  if (rc && REPUTACAO) { const L = repLine(rc), fl = Math.floor(SV.lang[rc] || 0);
    h += `<p class="qg">${LINGUAS && fl < 100 ? `Você entende ${fl}% do ${esc(FACTIONS[rc].lang)}. ` : ''}Reputação: <span style="color:${L.c}">${L.n}</span>${L.need ? ` (${L.cur}/${L.need})` : ''}</p>`; }
  QUESTS.filter(q => qTurnIn(q) === id && qReady(q)).forEach(q => h += `<button class="btn gold" data-q="${q.id}" data-m="r"><span class="qm" style="color:${qCor(q)}">?</span>${speak(q.t, rc)}</button>`);
  QUESTS.filter(q => q.giver === id && qAvail(q)).forEach(q => h += `<button class="btn" data-q="${q.id}" data-m="a"><span class="qm" style="color:${qCor(q)}">!</span>${speak(q.t, rc)} <span class="qg">(nv ${q.lv})</span></button>`);
  // missão de quem fala outra língua: sem entender o bastante (q.fl %), ela nem aparece
  QUESTS.filter(q => qTurnIn(q) === id && qst(q.id) === 'a' && !qReady(q)).forEach(q => h += `<button class="btn" data-q="${q.id}" data-m="p"><span class="qm qg">?</span>${speak(q.t, rc)}</button>`);
  const shut = rc && repTier(rc) < 1;
  if (shut && (N.shop || N.inn)) h += `<p class="red">${speak('Não fazemos negócio com estrangeiros.', rc)}</p><p class="qg">(Precisa ser Neutro com ${esc(FACTIONS[rc].n)}.)</p>`;
  if (N.shop && !shut) h += `<button class="btn" data-shop="1">🪙 Ver mercadorias</button>`;
  if (N.inn && !shut) h += SV.home === N.inn ? `<p class="qg">Esta taverna já é o seu lar.</p>` : `<button class="btn gold" data-home="1">🏠 Tornar esta taverna o meu lar</button>`;
  if (N.flight) h += `<button class="btn gold" data-fly="1">🦅 Voar de ${bichoVoo(R.id)}</button>`;
  if (N.ship && !WORLD.regions[N.ship]) h += `<button class="btn dis" disabled>⛵ Ilha Perdida — em breve</button><p class="qg">O Estrela-do-Mar está sendo preparado para procurar uma ilha que não aparece em nenhum mapa.</p>`;
  else if (N.ship) { const dest = WORLD.regions[N.ship], need = N.ship === 'amanhecer' ? 30 : 1;
    h += SV.lvl >= need ? `<button class="btn gold" data-sail="1">⛵ Zarpar para ${esc(WORLD.continents[dest.cont].n)} (${esc(dest.name)})</button>`
      : `<button class="btn dis" disabled>⛵ Terras de Além-Mar — requer nível ${need}</button><p class="qg">Do outro lado do mar, só lendas sobrevivem.</p>`; }
  if (id === 'elena' && spentPoints()) h += `<button class="btn" data-reset="1">✨ Esquecer talentos (${plainMoney(100 * SV.lvl)})</button>`;
  body.innerHTML = h;
  body.querySelectorAll('[data-q]').forEach(b => b.onclick = () => questDialog(id, QBY[b.dataset.q], b.dataset.m));
  const sb = body.querySelector('[data-shop]'); if (sb) sb.onclick = () => openShop(id, 'buy');
  const fb = body.querySelector('[data-fly]'); if (fb) fb.onclick = () => openFlight(id);
  const sl = body.querySelector('[data-sail]'); if (sl) sl.onclick = () => { closePanel(); startSail(N.ship); };
  const hb = body.querySelector('[data-home]'); if (hb) hb.onclick = () => { SV.home = N.inn; msg('Agora seu lar é: ' + INNS[N.inn].n + '.', '#f4b840'); save(); openNpc(id); };
  const rb = body.querySelector('[data-reset]'); if (rb) rb.onclick = () => { const c = 100 * SV.lvl; if (SV.money < c) return msg('Dinheiro insuficiente.', '#ff8a7a'); SV.money -= c; SV.tal = {}; P.hp = Math.min(P.hp, maxHp()); P.mp = Math.min(P.mp, maxMp()); msg('Seus talentos foram esquecidos.'); save(); openNpc(id); };
}
function questDialog(npc, q, mode, visto) {
  if (q.conv && !visto && ((mode === 'a' && q.conv.ini) || (mode === 'r' && q.conv.fim))) { const fala = () => conversa(q.conv[mode === 'a' ? 'ini' : 'fim'], () => questDialog(npc, q, mode, true)); if (mode === 'r' && q.luta && !pdEscolheu(q)) return pdEscolha(q, fala); return fala(); }
  const rc = npcRace(NPCS[npc]), body = openPanel(speak(q.t, rc), esc(NPCS[npc].n), ''), ST = (window.STORY || {})[q.id] || [];
  if (mode === 'a') {
    // janela de missão como no WoW: título, a história contada pelo NPC, objetivos e recompensas num pergaminho
    body.innerHTML = `<div class="qbook"><h3>${speak(q.t, rc)}</h3>${ST.map(p => `<p>${speak(p, rc)}</p>`).join('')}<p>${speak(q.txt, rc)}</p>
      <h4>Objetivos</h4><p>${esc(objText(q, true))}</p><h4>Recompensas</h4><p class="rw">${rewardHtml(q).replace(/^Recompensa: /, '')}</p></div>
      <div class="qbtns"><button class="btn gold" id="acc">Aceitar</button><button class="btn" id="back">Recusar</button></div>`;
    body.querySelector('#acc').onclick = () => { SV.quests[q.id] = { st: 'a', c: 0, n: (SV.quests[q.id] || {}).n || 0, at: Date.now() }; msg('Missão aceita: ' + q.t, '#f4b840'); SND.play('quest'); save(); openNpc(npc); if (q.sombra) setTimeout(() => { if (!dragao) soltarDragao(); }, 3500); };
  } else if (mode === 'r') {
    const E = q.escolha;
    body.innerHTML = `<div class="qbook"><h3>${speak(q.t, rc)}</h3><h4>${E ? 'Sua escolha' : 'Conclusão'}</h4><p>${speak(q.end, rc)}</p><h4>Recompensas</h4><p class="rw">${rewardHtml(q).replace(/^Recompensa: /, '')}</p></div>${E ? E.map((e, i) => `<button class="btn gold" data-esc="${i}">${esc(e[0])}</button>`).join('') : '<button class="btn gold" id="fin">Concluir missão</button>'}<button class="btn" id="back">Voltar</button>`;
    const fin = (ei) => {
      const need = (q.art ? 1 : 0) + (q.give || []).length + (q.leva ? 1 : 0); if (freeSlots() < need) return msg('Libere espaço na bolsa para as recompensas.', '#ff8a7a');
      if ((q.obj.type === 'loot' || q.obj.type === 'collect') && ITEMS[q.obj.item].type !== 'nota') removeItem(q.obj.item, q.obj.n);
      SV.quests[q.id] = { st: 'd', at: Date.now(), n: ((SV.quests[q.id] || {}).n || 0) + 1 }; SND.play('done'); gainXP(q.rpt && (SV.quests[q.id].n > 1) ? Math.round(qXP(q) * .4) : qXP(q)); earn(q.rpt ? Math.round(qMoney(q) * .5) : qMoney(q));
      if (q.rep) addRep(q.rep[0], q.rep[1]); if (q.lng) addLang(q.lng[0], q.lng[1]);
      if (q.art) { addItem(q.art); lootMsg(q.art); } (q.give || []).forEach(([id, n]) => addItem(id, n));
      for (const it of q.tira || []) { const c = countItem(it); if (c) removeItem(it, c); } if (q.leva && !countItem(q.leva)) { addItem(q.leva); lootMsg(q.leva); }   // item que a história faz você carregar
      msg('Missão concluída: ' + q.t, '#f4b840'); checarConq();
      if (E) { SV.escolhas = SV.escolhas || {}; SV.escolhas[q.id] = ei; save(); const b2 = openPanel(speak(q.t, rc), esc(NPCS[npc].n), `<div class="qbook"><h4>${esc(E[ei][0])}</h4><p>${speak(E[ei][1], rc)}</p></div><button class="btn" id="ok">Continuar</button>`); b2.querySelector('#ok').onclick = () => openNpc(npc); return; }
      save(); openNpc(npc);
    };
    if (E) body.querySelectorAll('[data-esc]').forEach(b => b.onclick = () => fin(+b.dataset.esc)); else body.querySelector('#fin').onclick = () => fin();
  } else body.innerHTML = `<div class="qbook"><h3>${speak(q.t, rc)}</h3><p>${speak(q.txt, rc)}</p><h4>Progresso</h4><p>${esc(objText(q))}</p></div><button class="btn" id="back">Voltar</button>`;
  body.querySelector('#back').onclick = () => openNpc(npc);
}
function openShop(npc, tab) {
  const N = NPCS[npc], list = SHOPS[N.shop];
  const body = openPanel(N.n, 'Mercadorias · Você tem ' + fmtMoney(SV.money) + (window.SHOP_TROCA && SHOP_TROCA[N.shop] && tab === 'buy' ? ' · Peças novas em ' + shopTrocaMin() + ' min' : ''), '');
  let h = `<div class="tabs"><button class="btn ${tab === 'buy' ? 'gold' : ''}" data-tab="buy">Comprar</button><button class="btn ${tab === 'sell' ? 'gold' : ''}" data-tab="sell">Vender</button></div>`;
  const price = ([id, p]) => p || Math.round((ITEMS[id].sell || 1) * 4);
  if (tab === 'buy') list.forEach((it, i) => {
    const id = it[0], I = ITEMS[id], pr = price(it), can = SV.money >= pr, req = I.req && SV.lvl < I.req, rk = it[2] && N.race && repTier(N.race) < it[2];
    h += `<button class="btn ${can && !req && !rk ? '' : 'dis'}" data-buy="${i}">${rk ? `<div class="red">Requer ${REP_TIERS[it[2]].n} com ${esc(FACTIONS[N.race].race)}</div>` : ''}<div class="row">${iconHtml(id)}<div><div>${qname(id)}</div>
      <div class="qg">${I.type === 'art' ? `<span style="color:#ffd100">Nível do item ${I.ilvl}</span> · ${statsLine(I)}` : esc(I.desc || (I.hp ? `Recupera ${I.hp} de vida em 10s` : I.mp ? `Recupera ${I.mp} de mana em 10s` : I.slots ? I.slots + ' espaços' : ''))}</div>
      ${I.req > 1 ? `<div class="${req ? 'red' : 'qg'}">Requer nível ${I.req}</div>` : ''}${fmtMoney(pr)}</div></div></button>`;
  });
  else {
    const sel = SV.inv.map((s, i) => [s, i]).filter(([s]) => s && ITEMS[s.id].type !== 'quest' && ITEMS[s.id].sell && !ITEMS[s.id].soul);
    const grey = sel.filter(([s]) => ITEMS[s.id].type === 'junk' && ITEMS[s.id].q === 'p').reduce((a, [s]) => a + ITEMS[s.id].sell * s.q, 0);
    if (grey) h += `<button class="btn gold" id="selljunk">Vender todos os itens cinza (${fmtMoney(grey)})</button>`;
    if (!sel.length) h += `<p class="qg">Nada para vender.</p>`;
    sel.forEach(([s, i]) => h += `<button class="btn" data-sell="${i}"><div class="row">${iconHtml(s.id)}<div><div>${qname(s.id)}${s.q > 1 ? ' ×' + s.q : ''}</div>${fmtMoney(ITEMS[s.id].sell * s.q)}</div></div></button>`);
  }
  h += `<button class="btn" id="back">Voltar</button>`;
  body.innerHTML = h;
  body.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => openShop(npc, b.dataset.tab));
  body.querySelectorAll('[data-buy]').forEach(b => b.onclick = () => {
    const it = list[+b.dataset.buy], pr = price(it); if (it[2] && N.race && repTier(N.race) < it[2]) return msg(`Requer ${REP_TIERS[it[2]].n} com ${FACTIONS[N.race].race}.`, '#ff8a7a'); if (SV.money < pr) return msg('Dinheiro insuficiente.', '#ff8a7a');
    if (addItem(it[0])) { SV.money -= pr; msg('Comprou: ' + ITEMS[it[0]].n); save(); openShop(npc, 'buy'); }
  });
  body.querySelectorAll('[data-sell]').forEach(b => b.onclick = () => { const i = +b.dataset.sell, s = SV.inv[i]; if (!s) return; earn(ITEMS[s.id].sell * s.q, false); msg('Vendeu: ' + ITEMS[s.id].n); SV.inv[i] = null; save(); openShop(npc, 'sell'); });
  const sj = body.querySelector('#selljunk'); if (sj) sj.onclick = () => { let t = 0; SV.inv.forEach((s, i) => { if (s && ITEMS[s.id].type === 'junk' && ITEMS[s.id].q === 'p') { t += ITEMS[s.id].sell * s.q; SV.inv[i] = null; } }); earn(t); save(); openShop(npc, 'sell'); };
  body.querySelector('#back').onclick = () => openNpc(npc);
}
function tipHtml(id, actions) {
  const I = ITEMS[id]; let t = `<div class="tip"><div class="t" style="color:${QCOL[I.q || (I.type === 'quest' ? 'q' : 'p')]}">${esc(I.n)}</div>`;
  const qn = { p: 'Pobre', c: 'Comum', u: 'Incomum', r: 'Raro', e: 'Épico', l: 'Lendário' }[I.q];
  if (I.type === 'art') t += `<div style="color:#ffd100">Nível do item ${I.ilvl}</div><div class="qg">Artefato ${qn ? '· ' + qn : ''}</div>${I.hp ? `<div class="green">+${I.hp} vida</div>` : ''}${I.dmg ? `<div class="green">+${I.dmg} dano</div>` : ''}${I.mp ? `<div class="green">+${I.mp} mana</div>` : ''}${I.set ? textoConjunto(I.set) : ''}`;
  if (I.req > 1) t += `<div class="${SV.lvl < I.req ? 'red' : ''}">Requer nível ${I.req}</div>`;
  if (I.type === 'quest') t += `<div class="qg">Item de missão</div>`;
  if (I.type === 'junk' && I.sell) t += `<div class="qg">Venda para um mercador</div>`;
  if (I.type === 'bag') t += `<div>Bolsa com ${I.slots} espaços</div>`;
  if (I.type === 'food') t += `<div>Recupera ${I.hp} de vida em 10s sentado</div>`;
  if (I.type === 'drink') t += `<div>Recupera ${I.mp} de mana em 10s sentado</div>`;
  if (I.type === 'hearth') { const l = SV.hearthAt - Date.now(); t += `<div>Lar: ${esc(INNS[SV.home].n)}</div>${l > 0 ? `<div class="red">Recarga: ${Math.ceil(l / 60000)} min</div>` : ''}`; }
  if (I.desc) t += `<div>${esc(I.desc)}</div>`;
  if (I.sell) t += `<div>Preço de venda: ${fmtMoney(I.sell)}</div>`;
  return t + actions.map(([k, l]) => `<button class="btn ${['use', 'equip', 'bag'].includes(k) ? 'gold' : ''}" data-act="${k}">${l}</button>`).join('') + '</div>';
}
function openBags(sel) {   // inventário: detalhe do item à esquerda, artefatos + itens no meio (dinheiro embaixo), bolsas à direita
  fixInv();
  const eqI = SV.eq.filter(Boolean), avgIl = eqI.length ? Math.floor(eqI.reduce((a, id) => a + (ITEMS[id].ilvl || 0), 0) / 6) : 0;
  const body = openPanel('Bolsas e Artefatos', `Nível ${SV.lvl} · <span style="color:#ffd100">Nível médio dos itens ${avgIl}</span> · Vida ${maxHp()} · Mana ${maxMp()} · Dano ${Math.round(atkDmg())} · Crítico ${Math.round(critCh() * 100)}%`, '', 'invw');
  const slot = (cls, attr, id, extra = '') => { const I = id && ITEMS[id]; return `<div class="slot ${I ? 'q-' + (I.q || (I.type === 'quest' ? 'q' : 'p')) : ''} ${cls}" ${attr}>${I ? iconHtml(id) + extra : ''}</div>`; };
  let h = `<div class="inv3"><div class="invdet" id="det"></div><div class="invmeio"><div class="qg">Artefatos equipados</div><div class="invart">`;
  SV.eq.forEach((id, i) => h += id ? slot('', `data-eq="${i}"`, id, `<i class="il">${ITEMS[id].ilvl}</i>`) : `<div class="slot" data-eq="${i}"><span class="qg">+</span></div>`);
  h += `</div><div class="qg" style="margin-top:6px">Itens</div><div class="invgrid">`;
  SV.inv.forEach((s, i) => { const I = s && ITEMS[s.id]; h += s ? slot('', `data-i="${i}"`, s.id, (I.type === 'art' ? `<i class="il">${I.ilvl}</i>` : '') + (s.q > 1 ? `<b>${s.q}</b>` : '')) : `<div class="slot" data-i="${i}"></div>`; });
  h += `</div><div class="invrod"><span class="qg">${SV.inv.filter(Boolean).length}/${slotCount()} espaços</span><span class="purse">${fmtMoney(SV.money)}</span></div></div><div class="invbags"><div class="qg" style="text-align:center">Bolsas</div>
    <div class="slot bagfix" data-bagfix="1"><div class="ic" style="${icCss('bolsa')}"></div><b>16</b></div>`;
  for (let b = 0; b < 4; b++) { const id = SV.bags[b]; h += id ? slot('', `data-bag="${b}"`, id, `<b>${ITEMS[id].slots}</b>`) : `<div class="slot vazio" data-bag="${b}"><span class="qg">+</span></div>`; }
  h += `</div></div>`;
  body.innerHTML = h;
  const det = body.querySelector('#det');
  const detalhe = (id, acts, extra = '') => { const I = ITEMS[id];
    det.innerHTML = `<div style="display:flex;gap:8px;align-items:center"><div style="flex:none;width:56px;height:56px;${icCss(I.ic, 56)}"></div><b style="color:${QCOL[I.q] || '#fff'};line-height:1.15">${esc(I.n)}</b></div>${tipHtml(id, acts).replace('<div class="tip">', '<div class="tip" style="margin-top:6px">').replace(/<div class="t"[^>]*>[^<]*<\/div>/, '')}${extra}`;
    return det; };
  const inicio = () => { det.innerHTML = `<div class="qg">Toque num item para ver o que ele faz.</div><div class="qg" style="margin-top:8px">As bolsas ficam à direita: toque numa vaga para equipar uma bolsa da sua mochila, ou numa bolsa para tirar.</div>
    <button class="btn gold" id="swap" style="margin-top:12px">Trocar de herói</button><button class="btn" id="reset" style="margin-top:6px">Recomeçar do zero</button>`;
    det.querySelector('#swap').onclick = () => { save(); location.reload(); };
    det.querySelector('#reset').onclick = () => {
      det.querySelector('#reset').outerHTML = `<div class="tip">Apagar todo o progresso? <button class="btn gold" id="yes">Sim, recomeçar</button><button class="btn" id="no">Cancelar</button></div>`;
      det.querySelector('#yes').onclick = () => { SV = freshSave(); P.hp = maxHp(); P.mp = maxMp(); closePanel(); const s = inicioCasa(); enterRegion(s.region, s.x, s.y); };
      det.querySelector('#no').onclick = () => openBags(); }; };
  const marca = el => { body.querySelectorAll('.slot.sel').forEach(e => e.classList.remove('sel')); if (el) el.classList.add('sel'); };
  body.querySelectorAll('[data-i]').forEach(el => el.onclick = () => {
    const i = +el.dataset.i, s = SV.inv[i]; marca(s && el); if (!s) return inicio();
    const I = ITEMS[s.id], acts = [];
    if (['cons', 'food', 'drink', 'hearth', 'scroll', 'mount', 'nota', 'cronica'].includes(I.type)) acts.push(['use', I.type === 'nota' || I.type === 'cronica' ? 'Ler' : I.type === 'scroll' ? 'Estudar' : I.type === 'mount' ? (P.mtId === s.id ? 'Desmontar' : 'Montar') : 'Usar']); if (I.type === 'art') acts.push(['equip', 'Equipar']); if (I.type === 'bag') acts.push(['bag', 'Equipar bolsa']);
    if (I.type !== 'quest' && !I.soul) acts.push(['drop', 'Destruir']);
    detalhe(s.id, acts).querySelectorAll('[data-act]').forEach(b => b.onclick = () => {
      const a = b.dataset.act;
      if (a === 'use') { closePanel(); useItem(s.id); return; }
      if (a === 'equip') { if (SV.lvl < (I.req || 1)) return msg(`Requer nível ${I.req}.`, '#ff8a7a'); const sl = SV.eq.indexOf(null); if (sl < 0) return msg('Os 6 espaços de artefato estão ocupados. Remova um.', '#ff8a7a'); SV.eq[sl] = s.id; SV.inv[i] = null; P.hp = Math.min(P.hp, maxHp()); P.mp = Math.min(P.mp, maxMp()); }
      if (a === 'bag') { if (SV.bags.length >= 4) return msg('As 4 vagas de bolsa estão ocupadas. Tire uma à direita.', '#ff8a7a'); SV.bags.push(s.id); SV.inv[i] = null; fixInv(); msg('Bolsa equipada: +' + I.slots + ' espaços'); }
      if (a === 'drop') SV.inv[i] = null;
      save(); openBags();
    });
  });
  body.querySelectorAll('[data-eq]').forEach(el => el.onclick = () => {
    const i = +el.dataset.eq, id = SV.eq[i]; marca(id && el); if (!id) { det.innerHTML = '<div class="qg">Vaga de artefato livre. Toque num artefato dos itens e escolha Equipar.</div>'; return; }
    detalhe(id, [['un', 'Remover']]).querySelector('[data-act]').onclick = () => { if (freeSlots() < 1) return msg('Bolsa cheia.', '#ff8a7a'); addItem(id); SV.eq[i] = null; P.hp = Math.min(P.hp, maxHp()); P.mp = Math.min(P.mp, maxMp()); save(); openBags(); };
  });
  body.querySelector('[data-bagfix]').onclick = e => { marca(e.currentTarget); det.innerHTML = '<b style="color:#fbe4a0">Mochila</b><div class="qg" style="margin-top:4px">A mochila do herói: 16 espaços que nunca saem. As 4 vagas abaixo dela recebem bolsas para aumentar o inventário.</div>'; };
  body.querySelectorAll('[data-bag]').forEach(el => el.onclick = () => {
    const b = +el.dataset.bag, id = SV.bags[b]; marca(el);
    if (!id) { const tem = SV.inv.map((s, i) => s && ITEMS[s.id].type === 'bag' ? i : -1).filter(i => i >= 0);
      det.innerHTML = '<b style="color:#fbe4a0">Vaga de bolsa livre</b>' + (tem.length ? '<div class="qg" style="margin:4px 0">Escolha uma bolsa da mochila:</div>' + tem.map(i => `<button class="btn" data-eb="${i}" style="display:flex;align-items:center;gap:6px;width:100%;margin-top:4px"><span style="width:28px;height:28px;${icCss('bolsa', 28)}"></span>${esc(ITEMS[SV.inv[i].id].n)} (${ITEMS[SV.inv[i].id].slots})</button>`).join('')
        : '<div class="qg" style="margin-top:4px">Você não tem bolsas na mochila. Compre com mercadores: Linho (6) e Couro (8) são de nível baixo, Lã (10) e Seda Negra (12) de nível médio, Seda Élfica (14) e a do Mercador de Sahrim (16) de nível alto.</div>');
      det.querySelectorAll('[data-eb]').forEach(x => x.onclick = () => { const i = +x.dataset.eb; SV.bags.push(SV.inv[i].id); SV.inv[i] = null; fixInv(); save(); openBags(); });
      return; }
    detalhe(id, [['tira', 'Tirar bolsa']]).querySelector('[data-act]').onclick = () => {
      const itens = SV.inv.filter(Boolean), cap = slotCount() - ITEMS[id].slots;
      if (itens.length + 1 > cap) return msg(`Libere ${itens.length + 1 - cap} espaço(s) antes de tirar essa bolsa.`, '#ff8a7a');
      SV.bags.splice(b, 1); SV.inv = itens.concat([{ id, q: 1 }]); fixInv(); save(); openBags();
    };
  });
  inicio();
}
function openLog(tab = 'a', sel) {
  const act = QUESTS.filter(q => qst(q.id) === 'a'), done = QUESTS.filter(q => qst(q.id) === 'd').sort((a, b) => (SV.quests[b.id].at || 0) - (SV.quests[a.id].at || 0));
  const body = openPanel('Diário de Missões', `${act.length} ativas · ${done.length} concluídas de ${QUESTS.length}`, '');
  let h = `<div class="tabs"><button class="btn ${tab === 'a' ? 'gold' : ''}" data-tab="a">Ativas</button><button class="btn ${tab === 'd' ? 'gold' : ''}" data-tab="d">Concluídas</button><button class="btn ${tab === 'f' ? 'gold' : ''}" data-tab="f">Facções</button></div>`;
  if (tab === 'f') {
    const pbar = (v, c) => `<div style="height:8px;background:#1a1426;border:1px solid #000;margin:3px 0"><div style="height:100%;width:${Math.max(0, Math.min(100, v))}%;background:${c}"></div></div>`;
    for (const f in FACTIONS) { const F = FACTIONS[f], L = repLine(f), fl = Math.floor(SV.lang[f] || 0), sc = SV.scrolls.filter(id => LANG_NODES.find(n => n.id === id && n.lang === f)).length, tot = LANG_NODES.filter(n => n.lang === f).length;
      h += `<div class="tip"><div class="t">${esc(F.n)}</div><div class="qg">${esc(F.desc)}</div>
        <div style="margin-top:6px">Reputação: <b style="color:${L.c}">${L.n}</b> ${L.need ? `<span class="qg">${L.cur}/${L.need}</span>` : '<span class="qg">máximo</span>'}</div>${pbar(L.need ? L.cur / L.need * 100 : 100, L.c)}
        ${LINGUAS ? `<div>Língua ${esc(F.lang)}: <b style="color:#8cc8ff">${fl}%</b> <span class="qg">· pergaminhos achados no mapa: ${sc}/${tot}</span></div>${pbar(fl, '#3a7ff0')}` : ''}</div>`; }
    h += `<p class="qg">${LINGUAS ? 'Estude pergaminhos (bolsa → Estudar), f' : 'F'}aça missões das facções e cace nas terras próximas a elas para ganhar reputação. Artefatos únicos são vendidos pelos intendentes de cada facção.</p>`;
  } else if (tab === 'a') {
    if (!act.length) h += '<p class="qg">Nenhuma missão ativa. Procure NPCs com <span class="qm">!</span> sobre a cabeça.</p>';
    act.forEach(q => h += `<div class="tip"><div class="t">${qReady(q) ? '<span class="qm">✔</span>' : ''}${esc(q.t)} <span class="qg">(nv ${q.lv})</span></div>
      <div>${speak(q.txt, qRace(q))}</div><div class="${qReady(q) ? 'green' : 'qg'}" style="margin-top:4px">${esc(objText(q))}${qReady(q) ? ' — volte para ' + esc(NPCS[qTurnIn(q)].n) : ''}</div>
      <div class="qg" style="margin-top:4px">${rewardHtml(q)}</div><button class="btn" data-ab="${q.id}">Abandonar</button></div>`);
  } else {
    if (!done.length) h += '<p class="qg">Suas aventuras concluídas vão aparecer aqui.</p>';
    done.forEach(q => {
      h += `<button class="btn" data-sel="${q.id}"><span class="qm" style="color:#7fe07f">✔</span>${esc(q.t)} <span class="qg">· ${esc(NPCS[q.giver].n)} · nv ${q.lv}</span></button>`;
      if (sel === q.id) h += `<div class="tip"><div>${speak(q.txt, qRace(q))}</div><div style="margin-top:6px;color:#e8d27a">“${speak(q.end, qRace(q))}”</div><div class="qg" style="margin-top:6px">${rewardHtml(q)}</div></div>`;
    });
  }
  body.innerHTML = h;
  body.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => openLog(b.dataset.tab));
  body.querySelectorAll('[data-sel]').forEach(b => b.onclick = () => openLog('d', sel === b.dataset.sel ? null : b.dataset.sel));
  body.querySelectorAll('[data-ab]').forEach(b => b.onclick = () => { delete SV.quests[b.dataset.ab]; save(); openLog('a'); });
}
function openTalents(selId) {
  const pts = talentPoints() - spentPoints();
  const body = openPanel(XAM ? 'Talentos da Xamã Gor' : ORC ? 'Talentos do Guerreiro Gor' : DRU ? 'Talentos da Druida' : SAC ? 'Talentos da Sacerdotisa' : ARC ? 'Talentos do Mago Arcano' : MAGA ? 'Talentos da Maga de Fogo' : ARQ ? 'Talentos do Arqueiro Élfico' : 'Talentos do Paladino', SV.lvl < 10 ? 'Os talentos se abrem no nível 10 (1 ponto por nível)' : `Pontos disponíveis: ${pts} · gastos: ${spentPoints()}`, '', 'wide2');
  const branchPts = b => TAL[b].list.reduce((a, t) => a + T(t.id), 0);
  let h = `<div class="tlado"><div class="tesq"><div class="tcols">`;
  for (const b in TAL) {
    const B = TAL[b], bp = branchPts(b);
    h += `<div class="tcol"><div class="th" style="color:${B.c}">${B.n} <span class="qg">(${bp})</span></div>`;
    for (let tier = 0; tier < 4; tier++) {
      h += `<div class="trow">`;
      B.list.filter(t => t.t === tier).forEach(t => {
        const r = T(t.id), locked = bp < tier * 3, canAdd = !locked && pts > 0 && r < t.max && SV.lvl >= 10;
        h += `<div class="tal ${locked ? 'lock' : ''} ${r ? 'on' : ''} ${canAdd ? 'can' : ''}" data-t="${t.id}"><div class="ic" style="${icCss(t.ic)}"></div><b>${r}/${t.max}</b></div>`;
      });
      h += `</div>`;
    }
    h += `</div>`;
  }
  h += `</div>
    <div class="tip"><div class="t">Atributos</div><div>Vida ${maxHp()} · Mana ${maxMp()} · Dano ${Math.round(atkDmg())} · Poder de habilidade ${Math.round(spellPow() * 100)}%</div>
    <div>Crítico ${Math.round(critCh() * 100)}% (×${critMul().toFixed(2)}) · Velocidade ${Math.round(moveSpd() / BASE_SPD * 100)}% · Dano recebido ${Math.round(dmgTaken() * 100)}%</div>
    <div>Resistência elemental: ${Object.values(ELEM).map(e => `<span style="color:${e.c}">${e.n} ${Math.round(resist() * 100)}%</span>`).join(' · ')}</div></div>
    <p class="qg">Para esquecer os talentos, fale com a Irmã Elena na Cidade Real de Aldren.</p></div>
    <div id="ttip" class="tdir"><div class="tip"><div class="qg">Toque num talento para ver o que ele faz.</div><div class="qg" style="margin-top:6px">Pontos livres: <b style="color:#ffd84a">${pts}</b></div></div></div></div>`;
  body.innerHTML = h;
  const tt = body.querySelector('#ttip');
  const show = id => {
    let b0, t0; for (const b in TAL) for (const t of TAL[b].list) if (t.id === id) { b0 = b; t0 = t; }
    const r = T(id), bp = branchPts(b0), locked = bp < t0.t * 3, canAdd = !locked && pts > 0 && r < t0.max && SV.lvl >= 10;
    tt.innerHTML = `<div class="tip"><div class="t" style="color:${TAL[b0].c}">${esc(t0.n)} <span class="qg">${r}/${t0.max}</span></div>
      ${r ? `<div>Atual: ${esc(t0.d(r))}</div>` : ''}${r < t0.max ? `<div class="green">${r ? 'Próximo: ' : ''}${esc(t0.d(r + 1))}</div>` : ''}
      ${locked ? `<div class="red">Requer ${t0.t * 3} pontos em ${TAL[b0].n}</div>` : ''}${canAdd ? `<button class="btn gold" id="addpt">Aprender (+1)</button>` : ''}</div>`;
    const ab = tt.querySelector('#addpt'); if (ab) ab.onclick = () => { SV.tal[id] = r + 1; save(); openTalents(id); };
  };
  body.querySelectorAll('[data-t]').forEach(el => el.onclick = () => { body.querySelectorAll('.tal.sel').forEach(x => x.classList.remove('sel')); el.classList.add('sel'); show(el.dataset.t); });
  if (selId) { const el = body.querySelector(`[data-t="${selId}"]`); if (el) el.classList.add('sel'); show(selId); }
}
function questRegions() {
  const m = {}; for (const id in WORLD.regions) for (const sp of WORLD.regions[id].spawns) (m[sp.k] = m[sp.k] || new Set()).add(id);
  const it = {}; for (const id in WORLD.regions) for (const n of WORLD.regions[id].nodes) (it[n.item] = it[n.item] || new Set()).add(id);
  const out = new Set();
  for (const q of QUESTS) if (qst(q.id) === 'a') {
    if (qReady(q) || q.obj.type === 'talk') { const s = npcSpot(qTurnIn(q)); if (s) out.add(s.region); continue; }
    [...((q.obj.mob ? m[q.obj.mob] : it[q.obj.item]) || [])].forEach(r => out.add(r));
  }
  return out;
}
// ---------------------------------------------------------------- mapa grande da região (toque no minimapa)
function openBigMap() {
  closeBigMap(); const r = R; if (!r) return;
  const o = document.createElement('div'); o.id = 'bigmap';
  const marks = [];
  const pos = (x, y) => `left:${x / r.w * 100}%;top:${y / r.h * 100}%`;
  for (const L of r.labels || []) if (L.t) marks.push(`<span class="bm-lab" style="${pos(L.x, L.y)}">${esc(L.t)}</span>`);
  for (const n of npcs) {
    const N = NPCS[n.id]; if (!N || n.cit || n.soldier) continue; const mk = npcMark(n.id);
    const rq = npcEsp(n.id) ? ` style="color:${npcEsp(n.id)}"` : '', ic = mk === 'avail' ? `<b class="q"${rq}>!</b>` : mk === 'ready' ? `<b class="q"${rq}>?</b>` : N.icone ? N.icone : N.flight ? '🦅' : N.inn ? '🍺' : N.ship ? '⛵' : N.shop ? '🪙' : '•';
    marks.push(`<span class="bm-npc" style="${pos(n.x, n.y)}" title="${esc(N.n)}">${ic}<i>${esc(N.n)}</i></span>`);
  }
  for (const ex of r.exits) { const p = { W: [0, r.h / 2], E: [r.w, r.h / 2], N: [r.w / 2, 0], S: [r.w / 2, r.h] }[ex.side];
    marks.push(`<span class="bm-exit" style="${pos(p[0], p[1])}">➜ ${esc((WORLD.regions[ex.to] || {}).name || ex.to)}</span>`); }
  for (const p of portais) { const D = DUNGEONS[p.id]; if (!D) { marks.push(`<span class="bm-npc" style="${pos(p.x, p.y)};color:#7fd0ff">◉<i>Saída</i></span>`); continue; } marks.push(`<span class="bm-npc" style="${pos(p.x, p.y)};color:${dgCor(D)};text-shadow:0 0 4px ${dgCor(D)}">◉<i>${esc(D.n)} (nv ${D.lv[0]}–${D.lv[1]})</i></span>`); }
  { const A = alvoAgora(); if (A) marks.push(`<span class="bm-npc" style="${pos(A.x, A.y)};color:#ffd23a;font-size:20px;text-shadow:0 0 6px #000,0 0 3px #ffd23a;z-index:5">★<i style="color:#ffd23a">${esc(A.nome)}</i></span>`); }
  if (typeof EV !== 'undefined' && EV && !EV.done) marks.push(`<span class="bm-npc" style="${pos(EV.x, EV.y)}">⭐</span>`);
  marks.push(`<span class="bm-me" style="${pos(P.x, P.y)}"></span>`);
  o.innerHTML = `<div class="bm-top"><b>${esc(r.name || '')}</b><span>${r.lvl ? 'Níveis ' + esc(r.lvl) : ''}</span>
    <button class="btn" id="bmCont">Continente</button><button class="bm-x" id="bmX" aria-label="Fechar">✕</button></div>
    <div class="bm-wrap"><div class="bm-map" style="aspect-ratio:${r.w}/${r.h};background-image:url(${(IM['mini_' + r.id] || {}).src || 'img/world/mini/' + r.id + '.png'})">${marks.join('')}</div></div>`;
  box.appendChild(o);
  requestAnimationFrame(() => {   // nomes sem encavalar (dono, dez/2026): saídas primeiro, depois os lugares; quem bate em outro tenta subir/descer um pouco, senão some
    const keep = [], els = [...o.querySelectorAll('.bm-exit'), ...o.querySelectorAll('.bm-lab')];
    const bate = (r) => keep.some(k => r.left < k.right + 2 && r.right > k.left - 2 && r.top < k.bottom && r.bottom > k.top);
    for (const el of els) { let ok = false;
      for (const dy of [0, -9, 9, -16, 16]) { el.style.marginTop = dy + 'px'; const r = el.getBoundingClientRect(); if (!bate(r)) { keep.push(r); ok = true; break; } }
      if (!ok) { el.style.marginTop = '0'; el.style.display = 'none'; } }
  });
  // qualquer toque fecha (no X, no mapa ou fora); só o botão Continente abre o mapa do continente. touchend + click: funciona em qualquer celular
  const t0 = performance.now(); let feito = false;
  const fim = e => { if (feito || performance.now() - t0 < 300) return; feito = true; e.preventDefault(); e.stopPropagation();
    const cont = e.target.closest && e.target.closest('#bmCont'); closeBigMap(); if (cont) openMap(); };
  for (const ev of ['touchstart', 'mousedown']) o.addEventListener(ev, e => e.stopPropagation(), { passive: true });
  o.addEventListener('touchend', fim, { passive: false }); o.addEventListener('click', fim);
}
function closeBigMap() { const o = document.getElementById('bigmap'); if (o) o.remove(); }
let MUNDO = null;   // tamanho do mapa pintado (data/mundo.json, gpt/mapa_mundo.py)
function openMap() {   // mapa-múndi pintado: continente inteiro sem quadrados, nomes e níveis por cima, toque para aproximar
  if (!MUNDO) { fetch('data/mundo.json').then(r => r.json()).then(m => { MUNDO = m; openMap(); }).catch(() => { MUNDO = { W: 2320, H: 1080, CW: 200, CH: 120, M: 60 }; openMap(); }); return; }
  closeBigMap(); const C = CONT(), Mn = MUNDO, stars = questRegions(), o = document.createElement('div'); o.id = 'bigmap'; o.className = 'mundo';
  const pct = (x, y) => `left:${x / Mn.W * 100}%;top:${y / Mn.H * 100}%`, marks = [];
  for (const k in C.grid) { const id = C.grid[k], r = WORLD.regions[id]; if (!r) continue; const [gx, gy] = k.split(',').map(Number);
    const cx = Mn.M + (gx + .5) * Mn.CW, cy = Mn.M + (gy + .5) * Mn.CH;
    const fl = Object.values(FLIGHTS).some(f => f.region === id), inn = Object.values(INNS).some(f => f.region === id), dg = Object.values(window.DUNGEONS || {}).find(D => D.region === id);
    let cor = '#bfb6cc', nv = '';
    if (r.lvl) { const [a, b] = regionRange(r); cor = a > SV.lvl + 4 ? '#ff5a4a' : a > SV.lvl + 1 ? '#ffb040' : b < SV.lvl - 6 ? '#a8a0b4' : '#5ee070'; nv = `<em>nv ${a}–${b}</em>`; }
    const ic = (r.safe ? '<u>🏰</u>' : '') + (stars.has(id) ? '<u>★</u>' : '') + (fl ? '<u>🦅</u>' : '') + (dg ? '<u>◉</u>' : '');
    marks.push(`<div class="mr ${r.safe ? 'vila' : ''} ${id === R.id ? 'aqui' : ''}" style="${pct(cx, cy)}"><b>${esc(r.name)}</b>${nv}${ic ? `<span>${ic}</span>` : ''}</div>`);
    if (SV.corpo && SV.corpo.region === id) marks.push(`<div class="mcorpo" style="${pct(Mn.M + (gx + SV.corpo.x / r.w) * Mn.CW, Mn.M + (gy + SV.corpo.y / r.h) * Mn.CH)}">💀</div>`);
    if (id === R.id) marks.push(`<div class="mpin" style="${pct(Mn.M + (gx + P.x / r.w) * Mn.CW, Mn.M + (gy + P.y / r.h) * Mn.CH)}"></div>`); }
  o.innerHTML = `<div class="bm-top"><b>${esc(C.n)}</b><span>🏰 vila · ★ missão · 🦅 voo · ◉ dungeon</span>
    <button class="btn" id="mzoom">Aproximar</button><button class="btn" id="mlist">Chefes</button><button class="bm-x" id="bmX" aria-label="Fechar">✕</button></div>
    <div class="bm-wrap mw"><div class="mmap" style="aspect-ratio:${Mn.W}/${Mn.H};background-image:url(img/world/mundo.webp)">${marks.join('')}</div></div>`;
  box.appendChild(o);
  const wrap = o.querySelector('.mw'), mapa = o.querySelector('.mmap'); let z = 1;
  const zoom = (nz, fx = .5, fy = .5) => { z = nz; o.classList.toggle('z2', z > 1); o.querySelector('#mzoom').textContent = z > 1 ? 'Afastar' : 'Aproximar';
    requestAnimationFrame(() => { wrap.scrollLeft = mapa.offsetWidth * fx - wrap.clientWidth / 2; wrap.scrollTop = mapa.offsetHeight * fy - wrap.clientHeight / 2; }); };
  o.querySelector('#bmX').onclick = () => closeBigMap();
  o.querySelector('#mzoom').onclick = () => { const me = o.querySelector('.mpin'); zoom(z > 1 ? 1 : 2.2, me ? parseFloat(me.style.left) / 100 : .5, me ? parseFloat(me.style.top) / 100 : .5); };
  mapa.addEventListener('click', e => { if (z > 1) return; const b = mapa.getBoundingClientRect(); zoom(2.2, (e.clientX - b.left) / b.width, (e.clientY - b.top) / b.height); });
  o.querySelector('#mlist').onclick = () => { closeBigMap(); openMapListas(); };
  for (const ev of ['touchstart', 'mousedown']) o.addEventListener(ev, e => e.stopPropagation(), { passive: true });
}
function openMapListas() {
  const body = openPanel('Chefes de mundo e dungeons', CONT().n, '', 'wide');
  let wb = '';
  for (const id in WBOSS) { const W2 = WBOSS[id]; if (WORLD.regions[W2.region].cont !== R.cont) continue; const due = SV.resp['wb:' + id] || 0, left = due - Date.now();
    wb += `<div style="margin-top:4px"><span style="color:#ff8000">♛ ${esc(MOBS[id].n)}</span> <span class="qg">nv ${MOBS[id].lv} · ${esc(W2.area)}</span> — ${left > 0 ? `<span class="qg">volta em ${Math.ceil(left / 60000)} min</span>` : '<span style="color:#7fe07f">ativo agora</span>'}</div>`; }
  let dgs = ''; for (const id in (window.DUNGEONS || {})) { const D = DUNGEONS[id]; if (WORLD.regions[D.region].cont !== R.cont) continue;
    dgs += `<div style="margin-top:4px"><span style="color:${dgCor(D)}">◉ ${esc(D.n)}</span> <span class="qg">nv ${D.lv[0]}–${D.lv[1]} · ${esc(WORLD.regions[D.region].name)}</span></div>`; }
  body.innerHTML = (wb ? `<div><b>Chefes de mundo</b>${wb}</div>` : '') + (dgs ? `<div style="margin-top:8px"><b>Dungeons</b>${dgs}</div>` : '');
}

// ---------------------------------------------------------------- gryphon flights
let flight = null;
function flightCost(a, b) { if (SV.lvl < 10) return 0;   // voo grátis para iniciante (quem nasce longe vai até a capital)
  const A = WORLD.regions[FLIGHTS[a].region].grid, B = WORLD.regions[FLIGHTS[b].region].grid; return 30 + 60 * (Math.abs(A[0] - B[0]) + Math.abs(A[1] - B[1])); }
function openFlight(npc) {
  const here = NPCS[npc].flight;
  const body = openPanel(NPCS[npc].n, 'Rotas de ' + bichoVoo(R.id) + ' · Você tem ' + fmtMoney(SV.money), '');
  let h = '<p>Para onde você quer voar?</p>';
  for (const id in FLIGHTS) {
    if (id === here || WORLD.regions[FLIGHTS[id].region].cont !== R.cont) continue; const known = SV.flights.includes(id), c = flightCost(here, id);
    h += known ? `<button class="btn ${SV.money >= c ? 'gold' : 'dis'}" data-to="${id}">🦅 ${esc(FLIGHTS[id].n)} — ${fmtMoney(c)}</button>`
      : `<button class="btn dis" disabled>❔ ${esc(FLIGHTS[id].n)} — rota desconhecida (fale com o mestre de grifos de lá)</button>`;
  }
  body.innerHTML = h + `<button class="btn" id="back">Voltar</button>`;
  body.querySelectorAll('[data-to]').forEach(b => b.onclick = () => { const to = b.dataset.to, c = flightCost(here, to); if (SV.money < c) return msg('Dinheiro insuficiente.', '#ff8a7a'); SV.money -= c; closePanel(); startFlight(here, to); });
  body.querySelector('#back').onclick = () => openNpc(npc);
}
// mantícora no norte (Rakk'Gor, Lunária e os campos de cima: linhas 0–2 do mapa) e grifo no resto (humanos e o sul dos elfos) — pedido do dono
// bicho de voo por região (pedido do dono): Gor e arredores = mantícora; elfos noturnos (Lunária) e arredores = hipogrifo; humanos e o resto = grifo
const VOO_MANT = new Set(['rakkgor', 'trono', 'sahrim', 'ossos', 'vidro', 'caldeira', 'partidas', 'abismo', 'passo_brasas']), VOO_HIPO = new Set(['lunaria', 'clareira_lua', 'vagalumes', 'vigia_lunar', 'cristal', 'fungos', 'recife', 'amanhecer', 'outono', 'mangue', 'selva', 'orla_esmeralda', 'cemiterio']);
const voaTipo = rg => VOO_HIPO.has(rg) ? 'hipo' : VOO_MANT.has(rg) ? 'mant' : 'grifo';
const voaMant = rg => voaTipo(rg) === 'mant';
for (const k in FLIGHTS) { const N = NPCS[FLIGHTS[k].npc], tp = voaTipo(FLIGHTS[k].region); if (!N || tp === 'grifo') continue;   // mestre fala do bicho certo
  const [um, vs] = tp === 'hipo' ? ['hipogrifo', 'hipogrifos'] : ['mantícora', 'mantícoras'];
  if (N.t) N.t = N.t.replace(/Grifos|Wyverns?|Mantícoras/g, vs[0].toUpperCase() + vs.slice(1));
  if (N.hi && tp === 'hipo') N.hi = N.hi.replace(/\bgrifos?\b/g, w => w === 'grifos' ? vs : um); }
const voaImg = rg => { const t = voaTipo(rg), im = t === 'hipo' ? IM.hipo : t === 'mant' ? IM.mantic : null; return im && im.width ? im : IM.grifo2; };
const bichoVoo = rg => ({ mant: 'mantícora', hipo: 'hipogrifo', grifo: 'grifo' })[voaTipo(rg)];
// corpo do bicho parado (elipses [dx, dy, raio x, raio y]): ninguém sobe em cima dele
const bichoCorpo = n => ({ mant: [[0, -6, 40, 98]], hipo: [[0, 22, 30, 72]], grifo: [[0, 4, 34, 44]] })[voaTipo(R.id)];
const POUSO_Y = rg => ({ mant: 118, hipo: 110, grifo: 76 })[voaTipo(rg)];   // onde o herói desce (na frente da cabeça)
function worldPos(region, x, y) { const r = WORLD.regions[region]; return [r.grid[0] * WORLD.W + x, r.grid[1] * WORLD.H + y]; }
function startFlight(a, b) {
  const A = npcSpot(FLIGHTS[a].npc), B = npcSpot(FLIGHTS[b].npc);
  const from = worldPos(A.region, A.gryph[0], A.gryph[1]), to = worldPos(B.region, B.gryph[0], B.gryph[1]);
  const C = CONT();
  flight = { mant: voaMant(A.region), tipo: voaTipo(A.region), phase: 'up', t: 0, from, to, x: from[0], y: from[1], h: 0, ang: Math.atan2(to[1] - from[1], to[0] - from[0]), dest: b, cont: C, cell: null, load: null, flap: 0 };
  flight.cell = cellAt(flight.x, flight.y); P.eat = null; P.cast = null; dismount(true);
  msg(({ mant: 'Você monta na mantícora...', hipo: 'Você monta no hipogrifo...', grifo: 'Você monta no grifo...' })[voaTipo(A.region)], '#f4b840'); SND.play('wings'); save();
}
function cellAt(x, y) { return Math.floor(x / WORLD.W) + ',' + Math.floor(y / WORLD.H); }
const FLY_SPEED = 560, UP_T = 1.6, DOWN_T = 1.8;
function updFlight(dt) {
  const f = flight; f.t += dt; f.flap += dt;
  if (f.load) { f.load.t += dt; if (f.load.t > 1.1) f.load = null; }
  if (f.phase === 'up') {
    const k = Math.min(1, f.t / UP_T); f.h = k < .25 ? 0 : (k - .25) / .75;
    if (Math.floor(f.t * 2.4) !== Math.floor((f.t - dt) * 2.4) && f.t > .35) SND.play('wings');
    if (f.t >= UP_T) { f.phase = 'cruise'; f.t = 0; }
  } else if (f.phase === 'cruise') {
    const dx = f.to[0] - f.x, dy = f.to[1] - f.y, d = Math.hypot(dx, dy), st = FLY_SPEED * dt;
    if (d <= st + 1) { f.x = f.to[0]; f.y = f.to[1]; f.phase = 'down'; f.t = 0; }
    else { f.x += dx / d * st; f.y += dy / d * st; f.ang = Math.atan2(dy, dx); }
    const c = cellAt(f.x, f.y);
    if (c !== f.cell) { f.cell = c; const id = f.cont.grid[c]; f.load = { t: 0, name: id ? WORLD.regions[id].name : 'Mar Aberto' }; }
    if (Math.floor(f.flap * 1.3) !== Math.floor((f.flap - dt) * 1.3)) SND.play('wings');
  } else if (f.phase === 'down') {
    const k = Math.min(1, f.t / DOWN_T); f.h = 1 - k * k * (3 - 2 * k);
    if (f.t >= DOWN_T) endFlight();
  }
}
function endFlight() {
  const flight_dest = flight.dest, B = npcSpot(FLIGHTS[flight.dest].npc), n = FLIGHTS[flight.dest].n; flight = null;
  enterRegion(B.region, B.gryph[0] + 4, B.gryph[1] + POUSO_Y(B.region)); P.dir = 'down';
  const gN = npcs.find(o => o.id === FLIGHTS[flight_dest].npc); if (gN && gN.gryph) { P.x = gN.gryph[0] + 4; P.y = gN.gryph[1] + POUSO_Y(R.id); }
  msg('Bem-vindo a ' + n + '! ' + (flight && flight.tipo === 'hipo' ? 'O hipogrifo descansa.' : flight && flight.mant ? 'A mantícora descansa.' : 'O grifo descansa.'), '#f4b840');
}

// ---------------------------------------------------------------- ship crossing
let sail = null;
function startSail(dest) { sail = { t: 0, dur: 6, dest }; P.eat = null; P.cast = null; dismount(true); save(); }
function endSail() {
  const dest = sail.dest; sail = null;
  const cap = WORLD.regions[dest].npcs.find(n => NPCS[n.id] && NPCS[n.id].ship);
  enterRegion(dest, cap.x + 30, cap.y + 30);
  msg('Terra à vista! ' + WORLD.continents[WORLD.regions[dest].cont].n + '.', '#f4b840');
}
function renderSail() {
  ctx.fillStyle = '#1f5a86'; ctx.fillRect(0, 0, VW, VH);
  for (let i = 0; i < 120; i++) { const x = ((i * 97 + gt * 40) % (VW + 40)) - 20, y = (i * 53) % VH; ctx.fillStyle = i % 3 ? '#2f74a6' : '#5aa0cc'; ctx.fillRect(Math.round(x), Math.round(y), 8, 2); }
  const x = VW / 2, y = VH / 2 + Math.sin(gt * 2) * 3;
  ctx.save(); ctx.translate(x, y); ctx.rotate(Math.sin(gt * 1.3) * .03);
  ctx.fillStyle = 'rgba(10,30,50,.35)'; ctx.beginPath(); ctx.ellipse(10, 14, 130, 40, 0, 0, 7); ctx.fill();
  ctx.fillStyle = '#1a1426'; ctx.beginPath(); ctx.moveTo(-122, 0); ctx.lineTo(-100, -36); ctx.lineTo(82, -36); ctx.lineTo(124, 0); ctx.lineTo(82, 36); ctx.lineTo(-100, 36); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#8c6038'; ctx.beginPath(); ctx.moveTo(-116, 0); ctx.lineTo(-96, -32); ctx.lineTo(80, -32); ctx.lineTo(118, 0); ctx.lineTo(80, 32); ctx.lineTo(-96, 32); ctx.closePath(); ctx.fill();
  ctx.fillStyle = '#b08458'; ctx.fillRect(-88, -22, 160, 44);
  for (const mx of [-40, 30]) { ctx.fillStyle = '#1a1426'; ctx.fillRect(mx - 26, -58, 52, 116); ctx.fillStyle = '#ece8da'; ctx.fillRect(mx - 24, -56, 48, 112); ctx.fillStyle = '#2e428c'; ctx.fillRect(mx - 3, -18, 6, 36); ctx.fillRect(mx - 14, -3, 28, 6); }
  { const c = celOf(IM.idle); ctx.drawImage(IM.idle, 0, 2 * c, c, c, 50 - (c - 128) / 4, -30 - (c - 128) / 4, c / 2, c / 2); }
  ctx.restore();
  const k = sail.t / sail.dur;
  txt(k < .5 ? 'O Estrela-do-Mar ergue as velas…' : 'Dias e noites no mar aberto…', VW / 2, 24, '#ffd23a', 'center', 12);
  bar(VW / 2 - 80, VH - 24, 160, 5, k, '#f4b840', '#16203a');
}

// ---------------------------------------------------------------- update
let secT = 0;
// ---------------------------------------------------------------- dynamic world events (Diablo-style): rescue, horde, cursed chest
let EV = null, evCd = 60;
const EV_INFO = {
  resgate: { n: 'Viajante em apuros', sub: 'Alguém está sendo atacado! Siga a estrela dourada.' },
  horda:   { n: 'Horda à vista', sub: 'Inimigos se reúnem em ondas. Resista às 3 ondas!' },
  bau:     { n: 'Baú amaldiçoado', sub: 'Um baú antigo pulsa com energia sombria...' },
};
const EV_THANKS = ['Você salvou a minha vida! Tome, é tudo o que tenho.', 'Pela Luz! Achei que era o meu fim... Aceite isto.', 'Obrigado, herói! Leve isto como recompensa.', 'Eu nunca vou esquecer você. Fique com isso!'];
function evMobKinds() {
  const ks = [...new Set(R.spawns.map(s => s.k))].filter(k => !MOBS[k].boss && !MOBS[k].rare && !MOBS[k].world);
  return ks.length ? ks : null;
}
function evSpot() {
  for (let i = 0; i < 60; i++) {
    const a = Math.random() * 6.283, d = 520 + Math.random() * 600, x = P.x + Math.cos(a) * d, y = P.y + Math.sin(a) * d;
    if (x < 200 || y < 200 || x > R.w - 200 || y > R.h - 200) continue;
    let ok = !blockedAt(x, y, 40); for (let k = 0; k < 6 && ok; k++) ok = !blockedAt(x + Math.cos(k) * 90, y + Math.sin(k) * 70, 20);
    if (ok) return [x, y];
  }
  return null;
}
function evSpawn(k, x, y, elite) {
  const a = Math.random() * 6.283, d = 50 + Math.random() * 60;
  const m = mkMob({ k, x: x + Math.cos(a) * d, y: y + Math.sin(a) * d * .8, elite, ev: true }); mobs.push(m); PFXJ.add('spawn/poof', m.x, m.y - 6, { pal: EV && EV.kind === 'bau' ? 'shadow' : 'smoke', max: .55 }); return m;
}
function startEvent() {
  const ks = evMobKinds(), at = ks && evSpot(); if (!at) return;
  const kind = ['resgate', 'resgate', 'horda', 'bau'][Math.floor(Math.random() * 4)], [x, y] = at;
  EV = { kind, x, y, t: 0, life: 240, wave: 0, ks, lv: regionRange(R)[1], started: kind !== 'bau' };
  if (kind === 'resgate') {
    const ids = ['cid_h1', 'cid_h2', 'cid_h3', 'cid_h4', 'cid_h5', 'cid_h6'];
    EV.vic = { id: ids[Math.floor(Math.random() * ids.length)], x, y, dir: 'down', an: 0, moving: false, hp: 100, mhp: 100, say: null };
    const n = 3 + Math.floor(Math.random() * 3); for (let i = 0; i < n; i++) evSpawn(ks[Math.floor(Math.random() * ks.length)], x, y, i === 0 && Math.random() < .4);
  }
  PFXJ.add(kind === 'bau' ? 'spawn/summon-rise' : 'impacts/heavy-landing', x, y, { pal: kind === 'bau' ? 'arcane' : kind === 'horda' ? 'fire' : 'dust', max: .8 });
  if (kind === 'horda') evWave();
  banner = { t: 0, text: EV_INFO[kind].n, sub: EV_INFO[kind].sub }; msg('Evento: ' + EV_INFO[kind].n + '!', '#ffd23a'); SND.play('horn');
}
function evWave() {
  EV.wave++; const k = EV.ks[Math.floor(Math.random() * EV.ks.length)], n = 2 + EV.wave;   // 3, 4 e 5 (era 4, 5 e 6)
  for (let i = 0; i < n; i++) { const m = evSpawn(EV.ks[(i + EV.wave) % EV.ks.length], EV.x, EV.y, EV.wave === 3 && i < 1); m.agg = Math.hypot(m.x - P.x, m.y - P.y) < 400; }
  if (EV.wave > 1) { msg(`Onda ${EV.wave}/3!`, '#ffd23a'); PFXJ.add('impacts/ground-slam', EV.x, EV.y, { pal: 'fire', sc: 1.3, max: .9 }); tremor = Math.max(tremor, .25); }
}
const evAlive = () => mobs.filter(m => m.sp.ev && !m.dead);
function endEvent(ok, why) {
  for (const m of mobs) if (m.sp.ev && !m.dead) { m.evade = true; m.agg = false; m.sp.flee = true; }
  if (ok) {
    const lv = Math.max(SV.lvl, EV.lv), mult = { resgate: 1, horda: 1.6, bau: 2 }[EV.kind];
    const money = Math.round((6 + Math.random() * 8) * lv * mult * 4); earn(money);
    gainXP(Math.round(xpNext(SV.lvl) * .06 * mult));
    const band = bandFor(lv), chance = { resgate: .35, horda: .6, bau: 1 }[EV.kind];
    if (Math.random() < chance) { const pool = Math.random() < (EV.kind === 'bau' ? .55 : .3) ? band.r : band.u, id = pool[Math.floor(Math.random() * pool.length)];
      if (id && addItem(id)) { lootMsg(id); SND.play('epic'); fxs.push({ kind: 'loot', t: 0, x: EV.x, y: EV.y, c: QCOL[ITEMS[id].q] }); } }
    else if (EV.kind === 'resgate') { const pot = ['pocao', 'pao', 'agua'].find(i => ITEMS[i]); if (pot && addItem(pot, 3)) lootMsg(pot); }
    if (EV.kind === 'bau' && Math.random() < .6) { SV.pgAchou = SV.pgAchou || {}; const lv = (window.PERGAMINHOS || []).filter(G => G.onde === 'bau' && !SV.pgAchou[G.id]);   // baú amaldiçoado pode guardar um pergaminho
      if (lv.length) { const G = lv[Math.floor(Math.random() * lv.length)]; if (addItem('pg_' + G.id)) { SV.pgAchou[G.id] = 1; lootMsg('pg_' + G.id); msg('No fundo do baú: um pergaminho antigo!', '#8cc8ff'); } } }
    if (EV.vic) EV.vic.say = { text: EV_THANKS[Math.floor(Math.random() * EV_THANKS.length)], t: 4 };
    banner = { t: 0, text: 'Evento concluído!', sub: EV_INFO[EV.kind].n }; SND.play('done'); save();
    PFXJ.add('pickups/loot-beam', EV.x, EV.y, { pal: 'gold', max: 1 }); PFXJ.add('holy/blessing', P.x, P.y - 10, { pal: 'gold', max: .8 });
    if (EV.vic) PFXJ.add('holy/heal', EV.vic.x, EV.vic.y - 10, { max: .7 }); if (EV.kind === 'bau') PFXJ.add('shadow/dark-explosion', EV.x, EV.y - 8, { pal: 'arcane', max: .8 });
  } else { msg(why || 'O evento terminou.', '#ff8a7a'); if (EV.vic && EV.vic.hp <= 0) PFXJ.add('spawn/soul-rise', EV.vic.x, EV.vic.y - 10, { pal: 'holy', max: .7 }); }
  EV.done = ok ? 6 : .01;
}
function updEvent(dt) {
  if (P.fantasma && SV.corpo && SV.corpo.region === R.id && Math.hypot(SV.corpo.x - P.x, SV.corpo.y - P.y) < 48) { reviver(false); PFXJ.add('holy/heal', P.x, P.y - 10, { max: .8 }); }   // chegou no corpo: revive e a caveira some
  if (bauDG && !bauDG.aberto && !P.dead && Math.hypot(P.x - bauDG.x, P.y - bauDG.y) < 46) { bauDG.aberto = true; bauDG.abrir(); }
  if (R.safe || flight) { EV = null; return; }
  if (!EV) { evCd -= dt; if (evCd <= 0) { evCd = 200 + Math.random() * 180; startEvent(); } return; }
  EV.t += dt; if (EV.vic && EV.vic.say) { EV.vic.say.t -= dt; if (EV.vic.say.t <= 0) EV.vic.say = null; }
  if (EV.done) { EV.done -= dt; if (EV.done <= 0) { mobs = mobs.filter(m => !m.sp.ev || (!m.dead && !m.sp.flee)); mobs = mobs.filter(m => !m.sp.ev); EV = null; } return; }
  if (EV.t > EV.life) return endEvent(false, 'O evento terminou sem você.');
  const near = Math.hypot(P.x - EV.x, P.y - EV.y);
  EV.fxT = (EV.fxT || 0) - dt; if (EV.fxT <= 0 && near < 600) { EV.fxT = 1.1;   // efeitos vivos do evento
    if (EV.kind === 'bau') PFXJ.add(EV.started ? 'arcane/mana-burst' : 'shadow/life-steal', EV.x + rnd(-10, 10), EV.y - 6, { pal: 'arcane', max: .45 });
    else if (EV.kind === 'horda') { const a = Math.random() * 6.283; PFXJ.add('fire/fire-ring', EV.x + Math.cos(a) * 120, EV.y + Math.sin(a) * 90, { pal: 'ember', sc: .5, max: .4 }); }
    else if (EV.vic) PFXJ.add('impacts/hit-spark', EV.vic.x + rnd(-8, 8), EV.vic.y - 20, { max: .4 }); }
  if (EV.kind === 'resgate') {
    const V = EV.vic; let hits = 0;
    for (const m of evAlive()) { if (m.agg) continue; const d = Math.hypot(m.x - V.x, m.y - V.y); m.sx = V.x + (m.x - V.x) / (d || 1) * 34; m.sy = V.y + (m.y - V.y) / (d || 1) * 28; if (d < 70) { hits++; m.dir = dirTo(V.x - m.x, V.y - m.y); } }
    V.hp -= hits * dt * (near < 500 ? .9 : .35); V.dir = hits ? 'down' : V.dir;
    if (V.hp <= 0) { V.hp = 0; return endEvent(false, 'O viajante não resistiu...'); }
    if (!evAlive().length) endEvent(true);
  } else if (EV.kind === 'horda') {
    if (near < 380) for (const m of evAlive()) m.agg = true;
    if (!evAlive().length) { if (EV.wave >= 3) endEvent(true); else evWave(); }
  } else if (EV.kind === 'bau') {
    if (!EV.started && near < 60) { EV.started = true; EV.life = EV.t + 75; msg('O baú está amaldiçoado! Derrote os guardiões!', '#c070ff'); SND.play('horn'); PFXJ.add('shadow/dark-explosion', EV.x, EV.y - 8, { pal: 'arcane', sc: 1.3, max: .9 }); tremor = Math.max(tremor, .2);
      for (let i = 0; i < 4; i++) { const m = evSpawn(EV.ks[i % EV.ks.length], EV.x, EV.y, i < 1); m.agg = true; } }
    if (EV.started && !evAlive().length) endEvent(true);
  }
}
function evEnts(ents, cx, cy) {
  if (bauDG) { const B = bauDG; ents.push({ y: B.y, d: () => { const im = IM[B.aberto ? 'bauD1' : 'bauD0']; if (!im || !im.complete || !im.width) return;
    const x = Math.round(B.x - cx), y = Math.round(B.y - cy), w = 52, h = Math.round(im.height * w / im.width);
    if (!B.aberto) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = .35 + .2 * Math.sin(gt * 4); const g2 = ctx.createRadialGradient(x, y - 10, 2, x, y - 10, 40); g2.addColorStop(0, '#ffd84a'); g2.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g2; ctx.fillRect(x - 40, y - 50, 80, 80); ctx.restore(); }
    ctx.drawImage(im, x - w / 2, y + 8 - h, w, h); if (!B.aberto) txt('Tesouro do chefe', x, y - h, '#ffd84a', 'center', 9); } }); }
  if (!EV) return;
  if (EV.vic) { const V = EV.vic; ents.push({ y: V.y, d: () => {
    drawNpc(V, cx, cy, gt); const x = Math.round(V.x - cx), y = Math.round(V.y - cy);
    if (!EV.done) { bar(x - 16, y - 40, 32, 3, V.hp / V.mhp, '#5ad04a'); txt('Viajante', x, y - 44, '#ffd23a', 'center', 8); } } }); }
  if (EV.kind === 'bau') ents.push({ y: EV.y, d: () => {
    const x = Math.round(EV.x - cx), y = Math.round(EV.y - cy), p = .5 + .5 * Math.sin(gt * 5);
    if (!EV.done) { ctx.globalAlpha = .25 + .2 * p; ctx.fillStyle = '#a040ff'; ctx.beginPath(); ctx.ellipse(x, y + 4, 34, 22, 0, 0, 7); ctx.fill(); ctx.globalAlpha = 1; }
    const bi = IM[EV.done ? 'bauM1' : 'bauM0'];
    if (bi && bi.complete && bi.width) { const w = 46, h = Math.round(bi.height * w / bi.width); ctx.drawImage(bi, x - w / 2, y + 8 - h, w, h); }
    if (!EV.done) txt(EV.started ? 'Guardiões!' : 'Baú amaldiçoado', x, y - 28, '#c070ff', 'center', 8); } });
  if (EV.kind === 'horda' && !EV.done) ents.push({ y: EV.y - 999, d: () => { const x = Math.round(EV.x - cx), y = Math.round(EV.y - cy); ctx.strokeStyle = 'rgba(255,90,60,.5)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(x, y, 120, 90, 0, 0, 7); ctx.stroke(); txt(`Horda — onda ${EV.wave}/3`, x, y - 100, '#ff8a6a', 'center', 9); } });
}
function drawEventArrow(cx, cy) {
  if (!EV || EV.done) return;
  const x = EV.x - cx, y = EV.y - cy; if (x > 10 && y > 10 && x < VW - 10 && y < VH - 10) return;
  const a = Math.atan2(y - VH / 2, x - VW / 2), r = Math.min(VW, VH) / 2 - 26, X = VW / 2 + Math.cos(a) * r * (VW / VH) * .9, Y = VH / 2 + Math.sin(a) * r;
  ctx.save(); ctx.translate(X, Y); ctx.rotate(a); ctx.fillStyle = '#ffd23a'; ctx.strokeStyle = '#1a1208'; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(10, 0); ctx.lineTo(-6, -7); ctx.lineTo(-3, 0); ctx.lineTo(-6, 7); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
  txt(Math.round(Math.hypot(EV.x - P.x, EV.y - P.y) / 10) + 'm', X, Y + 16, '#ffd23a', 'center', 8);
}
function update(dt) {
  clock = (clock + dt / 600) % 1;    // 10-minute day
  for (const k in SK) SK[k].left = Math.max(0, SK[k].left - dt);
  P.invul = Math.max(0, P.invul - dt); P.lastHurt += dt; P.lastCast += dt; P.potCd = Math.max(0, P.potCd - dt);
  banner.t += dt; for (const m of msgs) m.t += dt; while (msgs.length && msgs[0].t > 5) msgs.shift();
  for (const n of nums) n.t += dt; for (let i = nums.length - 1; i >= 0; i--) if (nums[i].t > 1) nums.splice(i, 1);
  for (const n of nodes) if (n.gone > 0) n.gone -= dt;
  secT += dt; if (secT >= 1) { secT -= 1; if (R) { if (R.safe) restTick(1, true); wbCheck(); } }
  if (flight) { updFlight(dt); return; }
  if (sail) { sail.t += dt; if (sail.t >= sail.dur) endSail(); return; }
  if (P.dead) { P.dead += dt; if (P.dead > 2.2) virarFantasma(); return; }
  const inCombat = mobs.some(m => m.agg && !m.dead);
  if (P.lastHurt > 4 && !inCombat) P.hp = Math.min(maxHp(), P.hp + maxHp() * (.03 + .02 * T('folego')) * dt);
  P.mp = Math.min(maxMp(), P.mp + maxMp() * (P.lastCast > 5 ? .035 : .006) * (1 + .2 * T('meditacao')) * dt);
  if (P.fervor > 0) P.fervor -= dt; if (P.casca > 0) P.casca -= dt;
  if (T('sac_aura') && inCombat && !P.dead) P.hp = Math.min(maxHp(), P.hp + maxHp() * .01 / 3 * T('sac_aura') * dt);
  for (const m of mobs) if (m.dot && !m.dead) { m.dot.t -= dt; m.dot.tick += dt; if (m.dot.tick >= 1) { m.dot.tick -= 1; hurt(m, m.dot.v, false, m.dot.c); } if (m.dot && m.dot.t <= 0) m.dot = null; }
  if (P.eat) { P.eat.t -= dt; P.hp = Math.min(maxHp(), P.hp + P.eat.hp * dt); P.mp = Math.min(maxMp(), P.mp + P.eat.mp * dt); if (P.eat.t <= 0) P.eat = null; }
  if (P.cast) { P.cast.t += dt; if (P.cast.t >= P.cast.dur) { const c = P.cast; P.cast = null; if (c.mount) { P.mtId = c.mount; P.mt = ITEMS[c.mount].mt; SND.play('coin'); } else hearthHome(); } }
  if (P.escudo) { P.escudo.t += dt; P.escudo.dir = P.dir;   // o escudo vira junto com ela
    if (P.escudo.t >= P.escudo.dur || P.dead) P.escudo = null; }
  for (const f of fxs) if (f.kind === 'corteluz' && f.t >= .12 && f.t < .3) {   // a linha de luz acerta quem estiver nela
    const L = 230 * (1 + .2 * T('pld_lamina'));   // a linha inteira aparece de uma vez
    for (const m of alive()) { if (f.hit.has(m)) continue; const dx = m.x - f.x, dy = m.y - 10 - f.y, along = dx * f.fx + dy * f.fy, side = Math.abs(dx * f.fy - dy * f.fx);
      if (along > -10 && along < L + 10 && side < 30 + MOBS[m.k].r) { f.hit.add(m); const [v, c] = rollCrit((30 + 6 * SV.lvl) * spellPow() * (1 + .1 * T('pesado'))); hurt(m, v, c, '#fff2b0'); if (T('pld_investida')) curar(maxHp() * .04 * T('pld_investida')); } } }
  for (let i = shots.length - 1; i >= 0; i--) {   // projéteis de fogo
    const s = shots[i]; s.t += dt;
    if (s.kind === 'amis') {   // míssil arcano: espera a vez na mão, faz o arco para fora e vai para a frente / alvo, cada um um pouco de lado
      if (s.t < s.espera) { s.x = P.x + s.ox; s.y = P.y + s.oy; continue; }
      if (!s.tgt || s.tgt.dead) { const n = maisPerto(s.x, s.y, 360); if (n) { s.tgt = n; s.life = Math.max(s.life, s.t + 1.6); } }   // teleguiado: alvo morreu ou não havia — busca o mais perto
      const gx = s.tgt && !s.tgt.dead ? s.tgt.x : s.px, gy = s.tgt && !s.tgt.dead ? s.tgt.y - 10 : s.py, sp = Math.hypot(s.vx, s.vy);
      let dx = gx - s.x, dy = gy - s.y, d = Math.hypot(dx, dy) || 1; const off = s.lado * 8 * Math.max(0, Math.min(1, (d - 50) / 150)); dx += -dy / d * off; dy += dx / d * off; d = Math.hypot(dx, dy) || 1;
      const k = Math.min(1, dt * (s.t - s.espera < .12 ? 3 : 7)); s.vx += (dx / d * sp - s.vx) * k; s.vy += (dy / d * sp - s.vy) * k;
    } else if (s.tgt && !s.tgt.dead) { const dx = s.tgt.x - s.x, dy = s.tgt.y - 10 - s.y, d = Math.hypot(dx, dy) || 1, sp = Math.hypot(s.vx, s.vy); s.vx += (dx / d * sp - s.vx) * Math.min(1, dt * 8); s.vy += (dy / d * sp - s.vy) * Math.min(1, dt * 8); }
    s.x += s.vx * dt; s.y += s.vy * dt;
    let hit = null; for (const m of alive()) if (!s.hit.has(m) && Math.hypot(m.x - s.x, m.y - 10 - s.y) < MOBS[m.k].r + (s.kind === 'fball' ? 14 : s.kind === 'amis' ? 10 * grSize() : s.kind === 'gold' ? 16 * grSize() : 8)) { hit = m; break; }
    if (s.kind === 'gold' && hit) {   // atravessa: dano em cada um, segue voando
      s.hit.add(hit); const [v, c] = rollCrit((40 + 8 * SV.lvl) * spellPow() * (1 + .1 * T('pesado'))); hurt(hit, v, c, '#ffe68a');
      fxs.push({ kind: 'blast', t: .2, x: hit.x, y: hit.y, r: 22, c: '#ffd84a' }); hit = null;
    }
    if (hit || s.t > s.life) {
      if (s.kind === 'arrow') {
        if (hit) { const [v, c] = rollCrit(atkDmg() * rnd(.9, 1.1)); hurt(hit, v, c); aoAcertar(hit, v);
          if (T('julgamento') && Math.random() < .15 && !hit.dead) { hurt(hit, atkDmg() * .6, false, '#fff4a0'); fxs.push({ kind: 'zap', t: 0, x: hit.x, y: hit.y }); } }
      } else if (s.kind === 'net') {
        if (hit) { hurt(hit, atkDmg() * .5 * (1 + .1 * T('pesado')), false, '#9cf07a'); if (!hit.dead) { hit.root = (MOBS[hit.k].boss || MOBS[hit.k].world ? 1.2 : 3) + T('muralha'); hit.st = 'idle'; if (T('arq_espinhos')) sangra(hit, atkDmg() * .2 * T('arq_espinhos') * hit.root, hit.root, '#9cf07a'); } }
        fxs.push({ kind: 'blast', t: .2, x: s.x, y: s.y + 8, r: 26, c: '#7fe07a' });
      } else if (s.kind === 'gold') {
        fxs.push({ kind: 'blast', t: .15, x: s.x, y: s.y + 8, r: 18, c: '#ffd84a' });
      } else if (s.kind === 'amis') {
        if (hit) { const [v, c] = rollCrit((34 + 7 * SV.lvl) * spellPow() * (1 + .1 * T('pesado')) / 3); hurt(hit, v, c, '#d9a6ff'); }
        fxs.push({ kind: 'blast', t: .2, x: s.x, y: s.y + 6, r: 18, c: '#a64dff' });
      } else if (s.kind === 'bolt') {
        if (hit) { const [v, c] = rollCrit(atkDmg() * rnd(.9, 1.1)); hurt(hit, v, c, DRU ? '#a8ff90' : ARC ? '#d9a6ff' : '#ffb070'); aoAcertar(hit, v);
          if (T('julgamento') && Math.random() < .15 && !hit.dead) { hurt(hit, atkDmg() * .6, false, '#ffd070'); fxs.push({ kind: 'blast', t: 0, x: hit.x, y: hit.y, r: 34, c: DRU ? '#5fd04a' : ARC ? '#a64dff' : '#ff8a2a' }); } }
        fxs.push({ kind: 'blast', t: .25, x: s.x, y: s.y + 6, r: 14, c: DRU ? '#5fd04a' : ARC ? '#a64dff' : '#ff8a2a' });
      } else {
        const R = 70 * grSize(); SND.play('boom'); fxs.push({ kind: 'blast', t: 0, x: s.x, y: s.y + 10, r: R, c: '#ff6a1a' });
        for (const m of alive()) if (Math.hypot(m.x - s.x, m.y - s.y - 10) < R + MOBS[m.k].r * .5) { const [v, c] = rollCrit((34 + 7 * SV.lvl) * spellPow() * (1 + .1 * T('pesado'))); hurt(m, v, c, '#ff9a4a'); m.burn = { t: 3, tick: 0 }; }
      }
      shots.splice(i, 1);
    }
  }
  for (const m of mobs) if (m.burn && !m.dead) { m.burn.t -= dt; m.burn.tick += dt; if (m.burn.tick >= 1) { m.burn.tick -= 1; hurt(m, (6 + 2 * SV.lvl) * spellPow() * (1 + .1 * T('pesado')), false, '#ff9a4a'); } if (m.burn.t <= 0) m.burn = null; }
  if (P.fsh) { P.fsh.t -= dt; P.fsh.tick += dt;
    if (P.fsh.tick >= .5) { P.fsh.tick -= .5; for (const m of alive()) if (Math.hypot(m.x - P.x, m.y - P.y) < 46 + MOBS[m.k].r) hurt(m, (4 + 1.5 * SV.lvl) * spellPow(), false, '#ff9a4a'); }
    if (P.fsh.t <= 0 || P.fsh.abs <= 0) P.fsh = null; }
  PFXJ.update(dt);
  for (const f of fxs) {
    f.t += dt;
    if (f.kind === 'ham' && !f.landed && f.t >= 5 / 14) { f.landed = true; SND.play('boom'); grounds.push({ x: f.x, y: f.y, t: 0, tick: 0, dur: GRB.dur + T('pal_eco') }); for (const m of alive()) if (inG(f, m)) { const [v, c] = rollCrit((30 + 6 * SV.lvl) * spellPow() * (1 + .1 * T('pesado'))); hurt(m, v, c); } }
  }
  for (let i = fxs.length - 1; i >= 0; i--) { const f = fxs[i]; if ((f.kind === 'orcpisao' && f.t > 2.4) || (f.kind === 'orcsede' && f.t > .5) || (f.kind === 'relampago' && f.t > .34) || (f.kind === 'sangue' && f.t > .75) || (f.kind === 'pisao' && f.t > .9) || (f.kind === 'corteluz' && f.t > .9) || (f.kind === 'lvl' && f.t > 1.4) || (f.kind === 'loot' && f.t > 1.2) || (f.kind === 'zap' && f.t > .3) || (f.kind === 'blast' && f.t > .5) || (f.kind === 'risco' && f.t > .35) || (f.kind === 'conefx' && f.t > .45) || (f.kind === 'luzinha' && f.t > .5) || (f.kind === 'raioluz' && f.t > .3) || (f.kind === 'clarao' && f.t > .7) || (f.kind === 'bub' && P.invul <= 0 && (f.end = (f.end || 0) + dt) > 4 / 12)) fxs.splice(i, 1); }
  for (const g of grounds) { g.t += dt; g.tick += dt; if (g.tick >= 1) { g.tick -= 1; for (const m of alive()) if (inG(g, m)) hurt(m, (12 + 3 * SV.lvl) * spellPow() * (1 + .1 * T('pesado')), false, '#ffe68a'); } }
  for (let i = grounds.length - 1; i >= 0; i--) if (grounds[i].t > (grounds[i].dur || GRB.dur)) grounds.splice(i, 1);
  P.t += dt;
  if ((atkHold !== null || P.atkQ) && P.st !== 'attack' && !P.dead) attack();
  const [dx, dy] = inputVec();
  if ((dx || dy) && (P.eat || P.cast)) stopEat();
  if (P.st === 'attack') {
    if (!P.hitDone && P.t * PA.attack.fps >= 4) {
      P.hitDone = true; const [fx, fy] = FWDV[P.dir], hx = P.x + fx * 36, hy = P.y + fy * 36;
      if (SAC) { const m = fireTarget(ALCANCE_LUZ);   // luz dourada que surge em cima do inimigo (sem projétil)
        const x1 = m ? m.x : P.x + fx * ALCANCE_LUZ * .6, y1 = m ? m.y - 12 : P.y + fy * ALCANCE_LUZ * .6 - 12, [ox, oy] = { down: [6, 4], up: [-6, -26], left: [-18, -10], right: [18, -10] }[P.dir];
        fxs.push({ kind: 'raioluz', t: 0, x0: P.x + ox, y0: P.y + oy, x1, y1 });   // raio de luz sai do cajado na direção em que ela olha
        if (m) { const [v, c] = rollCrit(atkDmg() * rnd(.9, 1.1)); hurt(m, v, c, '#ffe68a'); aoAcertar(m, v); fxs.push({ kind: 'luzinha', t: 0, x: m.x, y: m.y });
          if (T('julgamento') && Math.random() < .15 && !m.dead) { hurt(m, atkDmg() * .6, false, '#fff4a0'); fxs.push({ kind: 'blast', t: 0, x: m.x, y: m.y, r: 34, c: '#ffd84a' }); } }
        else fxs.push({ kind: 'luzinha', t: .1, x: x1, y: y1 + 12 }); }
      else if (MAGA || DRU) shootFire('bolt'); else if (ARQ) { shootFire('arrow'); if (T('arq_multi') && Math.random() < .1 * T('arq_multi')) setTimeout(() => shootFire('arrow', .12), 110); }
      else for (const m of alive()) { const ddx = m.x - P.x, ddy = m.y - P.y, dd = Math.hypot(ddx, ddy) || 1, fr = (ddx * fx + ddy * fy) / dd;   // golpe pega tudo à frente num leque largo (e quem está colado)
        if (!(dd < 26 + MOBS[m.k].r || (dd < (ORC ? 92 : XAM ? 66 : 64) + MOBS[m.k].r && fr > (ORC ? .05 : XAM ? 0 : .2)))) continue;   // o espadão do orc alcança mais longe
        if (XAM) { if (T('xam_garra') && Math.random() < .12 * T('xam_garra')) setTimeout(() => { if (!m.dead) hurt(m, atkDmg() * .5, false); }, 120); if (T('xam_sede')) SK.hammer.left = Math.max(0, SK.hammer.left - .3 * T('xam_sede')); }
        if (ORC) PFXJ.add('impacts/hit-spark', m.x, m.y - 10, { pal: 'ember', max: .5 });
        const vg = P.vinganca ? 2 : 1, [v, c] = rollCrit(atkDmg() * vg * rnd(.9, 1.1)); hurt(m, v, c); aoAcertar(m, v);
        if (T('julgamento') && Math.random() < .15 && !m.dead) { hurt(m, atkDmg() * .6, false, '#fff4a0'); fxs.push({ kind: 'zap', t: 0, x: m.x, y: m.y }); }
        if (!MOBS[m.k].boss && !m.dead) { const kx = m.x - P.x, ky = m.y - P.y, kk = Math.hypot(kx, ky) || 1; m.x += kx / kk * 6; m.y += ky / kk * 6; }
      }
    }
    if (P.hitDone && P.vinganca && !SAC && !MAGA && !ARQ && !DRU) P.vinganca = false;
    if (P.t * PA.attack.fps >= PA.attack.n) { P.st = 'idle'; P.t = 0; }
  } else if (dx || dy) {
    P.dir = Math.abs(dx) > Math.abs(dy) ? (dx < 0 ? 'left' : 'right') : (dy < 0 ? 'up' : 'down');
    if (P.st !== 'walk') { P.st = 'walk'; P.t = 0; }
    P.x += dx * moveSpd() * dt; P.y += dy * moveSpd() * dt;
  } else if (P.st !== 'idle') { P.st = 'idle'; P.t = 0; }
  collideCircle(P, R_PL);
  for (const m of alive()) { const ex = P.x - m.x, ey = P.y - m.y, d = Math.hypot(ex, ey), mn = MOBS[m.k].r * .8 + R_PL; if (d < mn && d > 0) { P.x = m.x + ex / d * mn; P.y = m.y + ey / d * mn; } }
  for (const n of npcs) {
    const mt = n.id.startsWith('mt_'), rx = mt ? 42 : n.hs ? 32 : 28, ry = mt ? 42 : P.y < n.y ? 40 : 26, ex = P.x - n.x, ey = P.y - n.y, dd = Math.hypot(ex / rx, ey / ry);
    if (dd < 1 && dd > 0) { P.x = n.x + ex / dd; P.y = n.y + ey / dd; }
    if (n.horses) for (const h of n.horses) {   // cavalos amarrados do estábulo: elipse deitada
      const hx = (P.x - h[0] + 10) / 46, hy = (P.y - h[1]) / 18, hd = Math.hypot(hx, hy);
      if (hd < 1 && hd > 0) { P.x = h[0] - 10 + hx / hd * 46; P.y = h[1] + hy / hd * 18; }
    }
    if (n.gryph) { // the resting gryphon: an ellipse body (about 44 x 64 units)
      for (const [ox, oy, ex, ey] of bichoCorpo(n)) { const gx = (P.x - n.gryph[0] - ox) / ex, gy = (P.y - n.gryph[1] - oy) / ey, gd = Math.hypot(gx, gy);
        if (gd < 1 && gd > 0) { P.x = n.gryph[0] + ox + gx / gd * ex; P.y = n.gryph[1] + oy + gy / gd * ey; } }
    }
  }
  const g = WORLD.gap, W = R.w, H = R.h;
  for (const ex of R.exits) {
    const T = WORLD.regions[ex.to], tw = T ? T.w : W, th = T ? T.h : H, ry = P.y - H / 2 + th / 2, rx = P.x - W / 2 + tw / 2;
    if (ex.side === 'W' && P.x < 14 && Math.abs(P.y - H / 2) < g) return go(ex.to, tw - 26, ry);
    if (ex.side === 'E' && P.x > W - 14 && Math.abs(P.y - H / 2) < g) return go(ex.to, 26, ry);
    if (ex.side === 'N' && P.y < 14 && Math.abs(P.x - W / 2) < g) return go(ex.to, rx, th - 26);
    if (ex.side === 'S' && P.y > H - 14 && Math.abs(P.x - W / 2) < g) return go(ex.to, rx, 26);
  }
  P.x = Math.max(10, Math.min(W - 10, P.x)); P.y = Math.max(10, Math.min(H - 10, P.y));
  updNpcs(dt); updBirds(dt); updFish(dt); updBichos(dt); updVoa(dt); updPets(dt); updDragao(dt);
  for (let i = mshots.length - 1; i >= 0; i--) { const s = mshots[i]; s.t += dt; s.x += s.vx * dt; s.y += s.vy * dt;   // flechas dos inimigos
    if (!P.dead && Math.hypot(P.x - s.x, P.y - 8 - s.y) < 14) { if (P.escudo) { const [fx, fy] = FWDV[P.escudo.dir]; if (-(s.vx * fx + s.vy * fy) > 0) { num(P.x, P.y - 40, 'BLOQUEIO', '#ffe6a0'); SND.play('block'); mshots.splice(i, 1); continue; } } playerHit(s.m, s.dmg); mshots.splice(i, 1); continue; }
    if (s.t > s.life) mshots.splice(i, 1); }   // voa por cima dos obstáculos e some no alcance máximo
  nearby = findNearby();
  for (const m of mobs) {
    const D = MOBS[m.k]; m.flash = Math.max(0, m.flash - dt); m.cd -= dt; m.t += dt; m.show = Math.max(0, m.show - dt);
    if (m.dead) { m.dead += dt; m.resp -= dt; if (m.resp <= 0 && emConversa() && Math.hypot(m.sp.x - P.x, m.sp.y - P.y) < 700) m.resp = 2;   // não nasce monstro perto de quem está conversando
      if (m.resp <= 0) { Object.assign(m, mkMob(m.sp)); if (D.world) { msg(D.n + ' despertou!', '#ff9a3a'); SND.play('horn'); } } continue; }
    const ddx = P.x - m.x, ddy = P.y - m.y, dist = Math.hypot(ddx, ddy), home = Math.hypot(m.x - m.sx, m.y - m.sy);
    if (m.evade) {
      const hx = m.sx - m.x, hy = m.sy - m.y, hd = Math.hypot(hx, hy);
      if (hd < 8) { m.evade = false; m.agg = false; m.hp = m.mhp; } else { m.x += hx / hd * D.spd * 1.4 * dt; m.y += hy / hd * D.spd * 1.4 * dt; m.dir = dirTo(hx, hy); if (m.st !== 'walk') { m.st = 'walk'; m.t = 0; } }
      continue;
    }
    const T = m.alvo && !m.alvo.morto && ALI.includes(m.alvo) ? m.alvo : P; if (T === P) m.alvo = null;
    const tdx = T.x - m.x, tdy = T.y - m.y, tdist = Math.hypot(tdx, tdy);
    if (m.cast) { if (m.evade || P.dead || P.fantasma) m.cast = null; else { updCast(m, D, dt); continue; } }   // chefe carregando habilidade: parado
    if (m.root > 0) { m.root -= dt; m.agg = true; if (m.st !== 'idle') { m.st = 'idle'; m.t = 0; } continue; }
    if (m.stun > 0) { m.stun -= dt; m.agg = true; m.cast = null; if (m.st !== 'idle') { m.st = 'idle'; m.t = 0; } continue; }   // atordoado (Pisão Gor)   // preso na Rede Mágica
    if (m.st === 'attack') {
      if (!m.hitDone && m.t * MA.attack.fps >= 3) { m.hitDone = true;
        if (T !== P) { if (D.shoot || tdist < D.range + 14) { aliHit(T, m.dmg, m); if (D.shoot) fxs.push({ kind: 'blast', t: .25, x: T.x, y: T.y - 14, r: 12, c: D.cor || corEl(m) }); } }
        else if (D.shoot) { const sp = D.shoot === 'virote' ? 470 : 400, d0 = dist || 1; fxs.push({ kind: 'blast', t: .25, x: m.x + ddx / (dist || 1) * 14, y: m.y - 10 + ddy / (dist || 1) * 14, r: 12, c: D.cor || corEl(m) });
          mshots.push({ k: D.shoot, cor: D.cor || (ELEM[MOB_ELEM[m.k]] || {}).c || '#c070ff', x: m.x, y: m.y - 10, vx: ddx / d0 * sp, vy: (ddy + 6) / d0 * sp, t: 0, life: ALCANCE_FLECHA / sp, m, dmg: m.dmg }); }   // flecha/virote de verdade, que pode errar
        else if (dist < D.range + 14) playerHit(m, m.dmg); }
      if (m.t * MA.attack.fps >= MA.attack.n) { m.st = 'idle'; m.t = 0; m.cd = D.boss || D.rare ? 1.4 : 1.2; }
      continue;
    }
    const grey = m.lv - SV.lvl <= -4;
    if (!m.agg && !P.dead && !P.fantasma && !grey && dist < D.aggro && !emConversa()) m.agg = true;
    if (m.agg && (home > (D.world || D.epico ? 900 : D.boss && R.dg ? 600 : 380) || P.dead || P.fantasma)) { m.evade = true; m.agg = false; if (P.target === m) P.target = null; continue; }
    if (D.choca && m.agg) { m.ct = (m.ct ?? 3) - dt; if (m.ct <= 0) { m.ct = 7; const n = mobs.filter(o => o.mae === m && !o.dead).length; if (n < D.choca[1] / 2) { const [px, py] = portalSpot(m.x + rnd(-50, 50), m.y + rnd(30, 60)); const f = mkMob({ k: D.choca[0], x: px, y: py }); f.agg = true; f.onda = 1; f.mae = m; mobs.push(f); fxs.push({ kind: 'blast', t: 0, x: m.x, y: m.y, r: 20, c: '#c060ff' }); SND.play('roar'); } } }
    let vx = 0, vy = 0;
    if (m.agg) {
      m.dir = dirTo(tdx, tdy);
      if (D.world) wbAbilities(m, D, dt);
      if (BOSS_SK[m.k] && !D.world && dgBossAbilities(m, D, dt)) continue;
      if (tdist < D.range && m.cd <= 0) { m.st = 'attack'; m.t = 0; m.hitDone = false; continue; }
      if (tdist > D.range - 8) { vx = tdx / tdist; vy = tdy / tdist; }
      if (!P.target) P.target = m;
    } else {
      m.wt -= dt; if (m.wt <= 0) { m.wt = 2 + Math.random() * 4; const a = Math.random() * 6.28; m.wx = m.sx + Math.cos(a) * 60; m.wy = m.sy + Math.sin(a) * 45; }
      const wx = m.wx - m.x, wy = m.wy - m.y, wd = Math.hypot(wx, wy); if (wd > 6) { vx = wx / wd * .45; vy = wy / wd * .45; m.dir = dirTo(wx, wy); }
    }
    if (vx || vy) { m.x += vx * D.spd * dt; m.y += vy * D.spd * dt; if (m.st !== 'walk') { m.st = 'walk'; m.t = 0; } } else if (m.st !== 'idle') { m.st = 'idle'; m.t = 0; }
    collideCircle(m, D.r * .7);
    for (const o of mobs) { if (o === m || o.dead) continue; const ex = m.x - o.x, ey = m.y - o.y, e = Math.hypot(ex, ey), mn = (D.r + MOBS[o.k].r) * .8; if (e < mn && e > 0) { m.x += ex / e * (mn - e) * .5; m.y += ey / e * (mn - e) * .5; } }
    m.x = Math.max(20, Math.min(R.w - 20, m.x)); m.y = Math.max(20, Math.min(R.h - 20, m.y));
  }
  updateTeles(dt); updEvent(dt); avUpd(dt); aliUpd(dt); plantUpd(dt); totemUpd(dt); tremor = Math.max(0, tremor - dt);
  if (P.target && (P.target.dead || Math.hypot(P.target.x - P.x, P.target.y - P.y) > 320)) P.target = null;
}
let tremor = 0;
// Chefe de dungeon: alterna Salto Esmagador (círculo vermelho crescendo em volta dele) e Golpe Devastador (cone vermelho grande à frente).
// Barra de carga em cima dele; durante a carga ele fica parado. No fim pula/bate e acerta quem estiver na área.
// Habilidades de chefes e raros: cada um tem 2 (ou mais) do catálogo, com nome próprio, alternando.
// pulo: círculo em volta e salto | cone: leque grande à frente | investida: faixa reta e avanço | chuva: círculos no jogador | leque: linhas e projéteis
const BOSS_SK = {
  dgb_minas: [['pulo', 'Salto Esmagador'], ['cone', 'Golpe Devastador']],
  lobo_rei: [['investida', 'Investida Selvagem'], ['cone', 'Garras Ferozes']],
  golem_anciao: [['pulo', 'Terremoto'], ['chuva', 'Chuva de Pedras']],
  rei_vorath: [['cone', 'Lâmina do Rei'], ['investida', 'Carga Real'], ['pulo', 'Julgamento']],
  tyrvax: [['cone', 'Sopro da Tempestade'], ['chuva', 'Raios do Céu'], ['pulo', 'Rasante']],
  serpe_ancia: [['leque', 'Cuspe Arcano'], ['investida', 'Bote da Serpe']],
  bd_capitao: [['investida', 'Carga do Capitão'], ['cone', 'Corte Giratório']],
  cervo_trovao: [['investida', 'Chifrada'], ['chuva', 'Trovões']],
  mae_musgo: [['pulo', 'Raízes Esmagadoras'], ['chuva', 'Espinhos do Chão']],
  rasga_areia: [['investida', 'Mergulho na Areia'], ['leque', 'Rajada de Areia']],
  hidra_lodo: [['leque', 'Cuspe de Lodo'], ['cone', 'Mordida Tripla']],
  olho_vazio: [['leque', 'Olhar do Vazio'], ['chuva', 'Fendas do Vazio']],
  yeti: [['pulo', 'Avalanche'], ['leque', 'Bolas de Neve']],
  rainha_carnivora: [['cone', 'Mordida Voraz'], ['chuva', 'Esporos Ácidos']],
  escaravelho_rei: [['investida', 'Rolar'], ['pulo', 'Casco Esmagador']],
  rei_pantera: [['investida', 'Bote da Pantera'], ['cone', 'Garras Cruzadas']],
  colosso_cristal: [['pulo', 'Queda de Cristal'], ['leque', 'Estilhaços']],
  lorde_espectral: [['chuva', 'Almas Perdidas'], ['cone', 'Lâmina Espectral']],
  senhor_tempestade: [['chuva', 'Tempestade'], ['leque', 'Relâmpagos']],
};
Object.assign(BOSS_SK, window.BOSS_SK_EXTRA || {});
const SK_COR = { leque: '#ff7a3a' };
function dgBossAbilities(m, D, dt) {
  m.sk = (m.sk ?? (D.rare ? 4 : 3)) - dt; if (m.sk > 0 || m.st === 'attack') return false;
  if (D.invoca) { const fr = m.hp / m.mhp; m.fase = m.fase || 0; if ((m.fase === 0 && fr < .66) || (m.fase === 1 && fr < .33)) { m.fase++; const [k, n] = D.invoca;
      msg(`${D.n.split(',')[0]} chama reforços!`, '#ff8a6a'); SND.play('roar'); tremor = Math.max(tremor, .5);
      for (let i = 0; i < n; i++) { const a = i / n * 6.28, [px, py] = portalSpot(m.x + Math.cos(a) * (D.r + 110), m.y + Math.sin(a) * (D.r + 90)); const s = mkMob({ k, x: px, y: py }); s.agg = true; s.onda = 1; mobs.push(s); } } }
  const L = BOSS_SK[m.k], low = m.hp < m.mhp * .4; m.sk = (D.rare ? 7 : 5.5) * (low ? .75 : 1); m.ski = ((m.ski ?? -1) + 1) % L.length;
  const [k, n] = L[m.ski], nome = D.n.split(',')[0], a = Math.atan2((P.y - m.y) / .8, P.x - m.x), r = D.r, base = { k, n, t: 0, ang: a };
  if (k === 'pulo') m.cast = { ...base, dur: 1.9, r: 110 + r * 1.5, dmg: m.dmg * 2.1 };
  else if (k === 'cone') m.cast = { ...base, dur: 1.5, R: 160 + r * 2.4, half: .62, dmg: m.dmg * 1.9 };
  else if (k === 'investida') m.cast = { ...base, dur: 1.2, L: 300, w: r * 1.4 + 18, dmg: m.dmg * 1.8 };
  else if (k === 'chuva') { const q = low ? 5 : 4, zs = [[P.x, P.y]]; for (let i = 1; i < q; i++) zs.push([P.x + rnd(-110, 110), P.y + rnd(-90, 90)]); m.cast = { ...base, dur: 1.7, zs, zr: 48, dmg: m.dmg * 1.7 }; }
  else if (k === 'leque') { const q = low ? 7 : 5; m.cast = { ...base, dur: 1.1, q, abre: .26, dmg: m.dmg * 1.2 }; }
  m.dir = dirTo(P.x - m.x, P.y - m.y);
  msg(nome + ': ' + n + '! ' + { pulo: 'Saia da área vermelha!', cone: 'Saia da frente dele!', investida: 'Saia do caminho!', chuva: 'Saia dos círculos!', leque: 'Desvie dos tiros!' }[k], '#ff8a6a');
  m.st = 'idle'; m.t = 0; SND.play('carga'); return true;
}
const corEl = m => (ELEM[MOB_ELEM[m.k]] || {}).c || '#ff5a3a';
function dentroCast(m, c) {
  const dx = P.x - m.x, dy = (P.y - m.y) / .8, d = Math.hypot(dx, dy);
  if (c.k === 'pulo') return d <= c.r;
  if (c.k === 'chuva') return c.zs.some(([x, y]) => Math.hypot(P.x - x, (P.y - y) / .8) <= c.zr);
  if (c.k === 'investida') { const ux = Math.cos(c.ang), uy = Math.sin(c.ang), ax = c.x0 ?? m.x, ay = c.y0 ?? m.y, px = P.x - ax, py = (P.y - ay) / .8, along = px * ux + py * uy; return along > -20 && along < c.L + 20 && Math.abs(-px * uy + py * ux) <= c.w / 2; }
  if (d > c.R) return false; if (d < 24) return true;
  let da = Math.atan2(dy, dx) - c.ang; da = Math.atan2(Math.sin(da), Math.cos(da)); return Math.abs(da) <= c.half;
}
function updCast(m, D, dt) {
  const c = m.cast; c.t += dt; m.cd = Math.max(m.cd, .6);
  if (c.k === 'cone') { if (c.t > c.dur * .7 && m.st !== 'attack') { m.st = 'attack'; m.t = 0; m.hitDone = true; } }   // levanta a arma no fim da carga
  else if (c.k === 'investida' && c.dash) { if (m.st !== 'walk') { m.st = 'walk'; m.t = 0; } }
  else if (m.st !== 'idle') { m.st = 'idle'; m.t = 0; }
  if (c.k === 'pulo' && c.t >= c.dur && !c.pulou) { c.pulou = 1; c.jt = 0; SND.play('roar'); }
  if (c.pulou) { c.jt += dt; if (c.jt < .42) return; }   // no ar
  else if (c.k === 'investida' && c.t >= c.dur) {   // avança pela faixa
    if (!c.dash) { c.dash = 1; c.x0 = m.x; c.y0 = m.y; c.feito = 0; SND.play('investida'); }
    const sp = 900 * dt, ux = Math.cos(c.ang), uy = Math.sin(c.ang) * .8; c.feito += sp;
    const nx = m.x + ux * sp, ny = m.y + uy * sp; if (!blockedAt(nx, ny, D.r * .6)) { m.x = Math.max(20, Math.min(R.w - 20, nx)); m.y = Math.max(20, Math.min(R.h - 20, ny)); } else c.feito = c.L;
    if (!c.acertou && !P.dead && Math.hypot(P.x - m.x, P.y - m.y) < D.r + 18) { c.acertou = 1; playerHit(m, c.dmg); }
    if (Math.random() < .5) fxs.push({ kind: 'blast', t: .3, x: m.x + rnd(-8, 8), y: m.y + 8, r: 10, c: '#b89a70' });
    fxs.push({ kind: 'risco', t: 0, x: m.x, y: m.y - 6, ang: c.ang, L: 50, c: corEl(m) });   // rastro da investida
    if (c.feito < c.L) return;
    m.cast = null; m.st = 'idle'; tremor = .15; PFXJ.add('impacts/heavy-landing', m.x, m.y + 14, { max: 1.2 }); return;
  }
  else if (c.t < c.dur) return;
  m.cast = null; if (c.k !== 'cone') m.st = 'idle';
  if (c.k === 'leque') {   // solta os tiros pelas linhas mostradas
    const cor = (ELEM[MOB_ELEM[m.k]] || {}).c || '#ff7a3a';
    for (let i = 0; i < c.q; i++) { const a = c.ang + (i - (c.q - 1) / 2) * c.abre, sp = 380; mshots.push({ k: 'orbe', cor, x: m.x, y: m.y - 10, vx: Math.cos(a) * sp, vy: Math.sin(a) * .8 * sp, t: 0, life: 460 / sp, m, dmg: c.dmg }); }
    m.st = 'attack'; m.t = 0; m.hitDone = true; SND.play('leque'); return;
  }
  SND.play(c.k === 'chuva' ? 'chuva' : 'boom'); tremor = c.k === 'pulo' ? .45 : c.k === 'chuva' ? .15 : .3;
  const PEL = { fogo: 'fire', agua: 'ice', veneno: 'poison', raio: 'volt' }[MOB_ELEM[m.k]];
  if (c.k === 'pulo') { fxs.push({ kind: 'blast', t: 0, x: m.x, y: m.y, r: c.r, c: '#c9a06a' }); PFXJ.add('impacts/ground-slam', m.x, m.y + 14, { max: 1.8, sc: Math.max(1, c.r / 140) }); }
  else if (c.k === 'cone') { fxs.push({ kind: 'conefx', t: 0, x: m.x, y: m.y, R: c.R, ang: c.ang, half: c.half, cor: corEl(m) }); PFXJ.add(PEL === 'ice' ? 'ice/frost-breath' : 'fire/fire-breath', m.x, m.y, { ang: c.ang, pal: PEL && PEL !== 'ice' ? PEL : undefined, max: .9, sc: Math.max(1, c.R / 170) }); }
  else if (c.k === 'chuva') { const cor = (ELEM[MOB_ELEM[m.k]] || {}).c || '#ff7a3a'; for (const [x, y] of c.zs) { fxs.push({ kind: 'blast', t: 0, x, y, r: c.zr, c: cor }); PFXJ.add('explosions/small-explosion', x, y + 8, { pal: PEL, max: 1.4, sc: .6 }); } }
  if (!P.dead && dentroCast(m, c)) playerHit(m, c.dmg);
}
function drawCasts(cx, cy) {   // áreas vermelhas no chão, crescendo até o limite
  for (const m of mobs) { const c = m.cast; if (!c || m.dead || c.dash) continue;
    const k = Math.min(1, c.t / c.dur), pulse = .5 + .5 * Math.sin(gt * 16);
    const cor = corEl(m), D_ = MOBS[m.k];
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = .25 + .25 * pulse * k; ctx.fillStyle = cor;   // aura do chefe carregando a habilidade
    ctx.beginPath(); ctx.ellipse(Math.round(m.x - cx), Math.round(m.y - cy), D_.r * (1.5 + .5 * k), D_.r * (1.2 + .4 * k), 0, 0, 7); ctx.fill();
    for (let i = 0; i < 6; i++) { const a = gt * 3 + i * 1.047, rr = D_.r * (2.2 - 1.2 * ((gt * 1.5 + i / 6) % 1)); ctx.fillRect(Math.round(m.x - cx + Math.cos(a) * rr) - 1, Math.round(m.y - cy + Math.sin(a) * rr * .8) - 1, 3, 3); }
    if (c.k === 'leque') { const fx_ = Math.cos(c.ang), fy_ = Math.sin(c.ang) * .8, R_ = 4 + 8 * k; ctx.globalAlpha = .9; ctx.beginPath(); ctx.arc(Math.round(m.x - cx + fx_ * D_.r), Math.round(m.y - cy - 10 + fy_ * D_.r), R_, 0, 7); ctx.fill(); }
    ctx.restore();
    if (c.k === 'chuva' && k > .62) { const q = (k - .62) / .38;   // as coisas caindo do céu em cada círculo
      for (const [x, y] of c.zs) { const X = Math.round(x - cx), Y = Math.round(y - cy - (1 - q) * 260); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = .9;
        ctx.strokeStyle = cor; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(X, Y - 26); ctx.lineTo(X, Y); ctx.stroke(); ctx.fillStyle = '#fff6e0'; ctx.beginPath(); ctx.arc(X, Y, 5, 0, 7); ctx.fill(); ctx.restore(); } }
    const camada = (x, y, forma, L) => { ctx.save(); ctx.translate(Math.round(x - cx), Math.round(y - cy)); ctx.scale(1, .8);
      ctx.globalAlpha = .16 + .08 * pulse; ctx.fillStyle = '#ff2a1a'; forma(L); ctx.fill();
      ctx.globalAlpha = .42; ctx.fillStyle = '#ff3a22'; forma(L * k); ctx.fill();
      ctx.globalAlpha = .9; ctx.strokeStyle = '#ff5a40'; ctx.lineWidth = 2; forma(L); ctx.stroke(); ctx.restore(); ctx.globalAlpha = 1; };
    const circ = rr => { ctx.beginPath(); ctx.arc(0, 0, rr, 0, 7); };
    if (c.k === 'pulo') camada(m.x, m.y, circ, c.r);
    else if (c.k === 'cone') camada(m.x, m.y, rr => { ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, rr, c.ang - c.half, c.ang + c.half); ctx.closePath(); }, c.R);
    else if (c.k === 'chuva') for (const [x, y] of c.zs) camada(x, y, circ, c.zr);
    else if (c.k === 'investida') camada(m.x, m.y, rr => { ctx.save(); ctx.rotate(c.ang); ctx.beginPath(); ctx.rect(0, -c.w / 2, rr, c.w); ctx.restore(); }, c.L);
    else if (c.k === 'leque') { ctx.save(); ctx.translate(Math.round(m.x - cx), Math.round(m.y - cy - 10)); ctx.scale(1, .8); ctx.strokeStyle = '#ff4a30';
      for (let i = 0; i < c.q; i++) { const a = c.ang + (i - (c.q - 1) / 2) * c.abre; ctx.globalAlpha = .35 + .4 * k; ctx.lineWidth = 2 + 3 * k; ctx.beginPath(); ctx.moveTo(Math.cos(a) * 20, Math.sin(a) * 20); ctx.lineTo(Math.cos(a) * 460, Math.sin(a) * 460); ctx.stroke(); }
      ctx.restore(); ctx.globalAlpha = 1; }
  }
}
function wbAbilities(m, D, dt) {
  if (!m.yell) { m.yell = 1; msg(D.n + ': "Quem ousa me despertar?!"', '#ff9a3a'); SND.play('roar'); }
  if (!m.enr && m.hp < m.mhp * .25) { m.enr = 1; m.dmg = Math.round(m.dmg * 1.3); msg(D.n + ' fica ENFURECIDO!', '#ff5a3a'); SND.play('roar'); }
  m.sk = (m.sk ?? 3.5) - dt; if (m.sk > 0) return;
  m.sk = m.enr ? 4.2 : 6; m.alt = !m.alt;
  if (m.alt && m.hp < m.mhp * .6) { teles.push({ m, x: m.x, y: m.y, r: 130, t: 0, dur: 1.8, dmg: m.dmg * 1.3, n: D.stomp, ring: 1 }); msg(D.n.split(',')[0] + ' prepara ' + D.stomp + '! Afaste-se!', '#ffb07a'); }
  else { const k = m.enr ? 3 : m.hp < m.mhp * .6 ? 2 : 1; for (let i = 0; i < k; i++) teles.push({ m, x: P.x + (i ? rnd(-60, 60) : 0), y: P.y + (i ? rnd(-50, 50) : 0), r: 46, t: -i * .25, dur: 1.5, dmg: m.dmg * 1.6, n: D.tele }); msg(D.tele + '! Saia do círculo!', '#ffb07a'); }
  SND.play('tele');
}
function updateTeles(dt) {
  for (let i = teles.length - 1; i >= 0; i--) {
    const z = teles[i]; z.t += dt;
    if (z.m.dead || z.m.evade) { teles.splice(i, 1); continue; }
    if (z.t >= z.dur) {
      teles.splice(i, 1); SND.play('boom');
      fxs.push({ kind: 'blast', t: 0, x: z.x, y: z.y, r: z.r, c: ELEM[MOB_ELEM[z.m.k]].c });
      if (!P.dead && ((P.x - z.x) / z.r) ** 2 + ((P.y - z.y) / (z.r * .8)) ** 2 <= 1) playerHit(z.m, z.dmg);
    }
  }
}
function wbCheck() {
  const now = Date.now();
  for (const id in WBOSS) {
    const due = SV.resp['wb:' + id]; if (!due || now < due || SV.wbAnn[id] === due) continue;
    SV.wbAnn[id] = due;
    if (WORLD.regions[WBOSS[id].region].cont === R.cont) { banner = { t: 0, text: 'Chefe de mundo!', sub: MOBS[id].n + ' despertou em ' + WBOSS[id].area }; msg(MOBS[id].n + ' despertou em ' + WBOSS[id].area + '!', '#ff9a3a'); SND.play('horn'); }
  }
}
function inG(g, d) { const s = grSize(); return ((d.x - g.x) / (GRB.rx * s)) ** 2 + ((d.y - g.y) / (GRB.ry * s)) ** 2 <= 1; }
function go(id, x, y) { fadeTo(() => enterRegion(id, x, y)); }
function fadeTo(cb) { if (fadeDir) return; fadeDir = 1; fadeCb = cb; }

// ---------------------------------------------------------------- render helpers
function txt(s, x, y, c = '#fbe4a0', al = 'left', size = 9, bold = true) { TXQ.push({ s: String(s), x, y, c, al, size, bold, a: ctx.globalAlpha }); }
function flushText() {   // desenha todo o texto do quadro na tela nítida
  const K = hc.K || 1; hx.setTransform(1, 0, 0, 1, 0, 0); hx.clearRect(0, 0, hc.width, hc.height); hx.setTransform(K, 0, 0, K, 0, 0);
  hx.lineJoin = 'round'; hx.textBaseline = 'alphabetic';
  for (const t of TXQ) {
    hx.globalAlpha = t.a; hx.font = `${t.bold ? 800 : 700} ${t.size < 10 ? t.size + 1.5 : t.size + 1}px ${FONT}`; hx.textAlign = t.al;   // Nunito grossa, um pouco maior (pedido do dono: ler melhor)
    hx.lineWidth = 3; hx.strokeStyle = '#1a1426'; hx.strokeText(t.s, t.x, t.y); hx.fillStyle = t.c; hx.fillText(t.s, t.x, t.y);
  }
  TXQ.length = 0; hx.globalAlpha = 1; drawSays();
}
function circle(x, y, r, fill, stroke) { ctx.beginPath(); ctx.arc(Math.round(x), Math.round(y), r, 0, Math.PI * 2); ctx.fillStyle = fill; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = stroke; ctx.stroke(); }
function bar(x, y, w, h, v, c, bg = '#3a1a22') { ctx.fillStyle = '#1a1426'; ctx.fillRect(x - 1, y - 1, w + 2, h + 2); ctx.fillStyle = bg; ctx.fillRect(x, y, w, h); ctx.fillStyle = c; ctx.fillRect(x, y, Math.round(w * Math.max(0, Math.min(1, v))), h); }
function frameOf(a, t) { const f = Math.floor(t * a.fps); return a.loop ? f % a.n : Math.min(f, a.n - 1); }
function icon(id, x, y, s = 24) { const n = newIc(id); if (n) { const im = IM[n[0]], T = im && im.height || 32, o = T / 16; if (!im || !im.complete) return; return ctx.drawImage(im, n[1] * T + o, o, T - 2 * o, T - 2 * o, Math.round(x), Math.round(y), s, s); } const i = Math.max(0, ICONS.indexOf(id)); ctx.drawImage(IM.icons, i * 24, 0, 24, 24, Math.round(x), Math.round(y), s, s); }
// ---------------------------------------------------------------- top layer of plan cities: roofs and tree crowns drawn over people
function underTop(x, y) {
  const M = R.top; if (!M) return false;
  if (!M.G) { const raw = atob(M.data); M.G = new Uint8Array(M.w * M.h); for (let i = 0; i < M.G.length; i++) M.G[i] = (raw.charCodeAt(i >> 3) >> (7 - (i & 7))) & 1; }
  const cx = Math.floor(x / M.cell), cy = Math.floor(y / M.cell); return cx >= 0 && cy >= 0 && cx < M.w && cy < M.h && M.G[cy * M.w + cx] === 1;
}
// ---------------------------------------------------------------- pássaros: de vez em quando um bando cruza a tela (sombra no chão)
let birds = null, birdCd = 8;
const DG_ABERTA = new Set(['dg_cidadela']);   // dungeons a céu aberto (o resto é caverna/salão fechado: sem pássaros nem bichinhos — dono, dez/2026)
const ceuAberto = () => !!R && !((R.dg || /^dg_/.test(R.id)) && !DG_ABERTA.has(R.id));
function updBirds(dt) {
  if (!ceuAberto()) { birds = null; return; }
  if (birds) { birds.t += dt; if (birds.t > birds.life) birds = null; return; }
  birdCd -= dt; if (birdCd > 0 || flight || !R) return; birdCd = 18 + Math.random() * 25;
  const ang = Math.random() * 6.283, sp = 120 + Math.random() * 50, vx = Math.cos(ang) * sp, vy = Math.sin(ang) * sp * .7, n = 3 + Math.floor(Math.random() * 5);
  const x0 = P.x - vx * 3.2, y0 = P.y - vy * 3.2, list = [];
  for (let i = 0; i < n; i++) list.push({ ox: (i ? (Math.random() - .5) * 70 : 0) - Math.cos(ang) * i * 14, oy: (Math.random() - .5) * 50 - Math.sin(ang) * i * 10, ph: Math.random() * 6 });
  birds = { x0, y0, vx, vy, t: 0, life: 6.5, list, dark: Math.random() < .5 };
}
function drawBirds(cx, cy) {
  if (!birds) return; const b = birds;
  for (const k of b.list) {
    const x = Math.round(b.x0 + b.vx * b.t + k.ox - cx), y = Math.round(b.y0 + b.vy * b.t + k.oy - cy), up = Math.sin(gt * 12 + k.ph) > 0;
    ctx.globalAlpha = .18; ctx.fillStyle = '#000'; ctx.fillRect(x + 26, y + 60, 6, 2);   // sombra lá embaixo
    ctx.globalAlpha = 1; ctx.fillStyle = b.dark ? '#2a2230' : '#f2efe6';
    ctx.fillRect(x - 1, y, 3, 2);
    if (up) { ctx.fillRect(x - 4, y - 2, 3, 1); ctx.fillRect(x - 6, y - 3, 2, 1); ctx.fillRect(x + 2, y - 2, 3, 1); ctx.fillRect(x + 5, y - 3, 2, 1); }
    else { ctx.fillRect(x - 5, y + 1, 4, 1); ctx.fillRect(x + 2, y + 1, 4, 1); }
    if (!b.dark) { ctx.fillStyle = '#3a3444'; ctx.fillRect(x, y, 1, 1); }
  }
}

// ---------------------------------------------------------------- água viva: brilhos, ondinhas e sombras de peixe (R.water em células de 16)
function waterAt(r, x, y) { const M = r.water; if (!M) return false; if (!r._w) { const bin = atob(M.data), b = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) b[i] = bin.charCodeAt(i); r._w = b; }
  const cx = Math.floor(x / M.cell), cy = Math.floor(y / M.cell); if (cx < 0 || cy < 0 || cx >= M.w || cy >= M.h) return false; const i = cy * M.w + cx; return (r._w[i >> 3] >> (7 - (i & 7))) & 1; }
let fishes = [], fishReg = null;
function drawWater(cx, cy) {
  const M = R.water; if (!M) return; const C = M.cell, kind = M.kind || 'agua';
  const x0 = Math.floor(cx / C), y0 = Math.floor(cy / C), x1 = Math.ceil((cx + VW) / C), y1 = Math.ceil((cy + VH) / C), tk = Math.floor(gt * 3);
  for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
    if (!waterAt(R, x * C + 1, y * C + 1)) continue;
    const h = ((x * 73856093) ^ (y * 19349663)) >>> 0, ph = (h % 97) / 97;
    const sx = x * C - cx, sy = y * C - cy;
    if (kind === 'lava') {   // bolhas de lava
      const k = (gt * .7 + ph) % 1; if (h % 5 === 0) { ctx.globalAlpha = Math.sin(k * Math.PI) * .9; ctx.fillStyle = k < .5 ? '#ffd040' : '#ff7a1a'; const r = 1 + Math.round(k * 3); ctx.fillRect(sx + (h % 11), sy + (h >> 4) % 11, r, r); }
      if ((h + tk) % 41 === 0) { ctx.globalAlpha = .8; ctx.fillStyle = '#fff4c0'; ctx.fillRect(sx + 6, sy + 7, 2, 2); }
      continue;
    }
    // ondinhas que deslizam devagar
    const k = (gt * .35 + ph) % 1;
    if (h % 7 === 0) { ctx.globalAlpha = Math.sin(k * Math.PI) * (kind === 'gelo' ? .25 : .45); ctx.fillStyle = '#dff6ff'; ctx.fillRect(Math.round(sx + 2 + k * 8), sy + (h >> 3) % 12 + 2, 5, 1); ctx.fillRect(Math.round(sx + 4 + k * 8), sy + (h >> 3) % 12 + 3, 3, 1); }
    if ((h + tk) % 53 === 0) { ctx.globalAlpha = .9; ctx.fillStyle = '#ffffff'; ctx.fillRect(sx + (h % 12), sy + (h >> 5) % 12, 2, 1); ctx.fillRect(sx + (h % 12) + 1, sy + (h >> 5) % 12 - 1, 1, 3); }
  }
  ctx.globalAlpha = 1;
  // peixes (sombras escuras que nadam) — só em água de verdade
  if (kind !== 'agua') return;
  if (fishReg !== R.id) { fishReg = R.id; fishes = []; }
  for (const f of fishes) {
    const x = Math.round(f.x - cx), y = Math.round(f.y - cy); if (x < -20 || y < -20 || x > VW + 20 || y > VH + 20) continue;
    const a = Math.atan2(f.vy, f.vx), w = Math.sin(gt * 9 + f.ph) * .35;
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.globalAlpha = f.dive ? .12 : .32; ctx.fillStyle = '#0c2430';
    ctx.beginPath(); ctx.ellipse(0, 0, f.s, f.s * .38, 0, 0, 7); ctx.fill();
    ctx.rotate(w); ctx.beginPath(); ctx.moveTo(-f.s * .8, 0); ctx.lineTo(-f.s * 1.5, -f.s * .4); ctx.lineTo(-f.s * 1.5, f.s * .4); ctx.closePath(); ctx.fill();
    ctx.restore();
  }
  ctx.globalAlpha = 1;
}
function updFish(dt) {
  if (!R || !R.water || (R.water.kind || 'agua') !== 'agua') return;
  if (fishReg !== R.id) { fishReg = R.id; fishes = []; }
  // mantém uns 10 peixes perto da câmera
  fishes = fishes.filter(f => Math.abs(f.x - P.x) < 900 && Math.abs(f.y - P.y) < 600);
  for (let k = 0; k < 6 && fishes.length < 10; k++) {
    const x = P.x + rnd(-800, 800), y = P.y + rnd(-520, 520);
    if (waterAt(R, x, y) && waterAt(R, x + 20, y) && waterAt(R, x - 20, y)) { const a = Math.random() * 6.283; fishes.push({ x, y, vx: Math.cos(a) * 18, vy: Math.sin(a) * 18, s: 5 + Math.random() * 6, ph: Math.random() * 6, t: 0, dive: false }); }
  }
  for (const f of fishes) {
    f.t += dt; if (Math.random() < dt * .4) { const a = Math.atan2(f.vy, f.vx) + rnd(-1, 1), sp = 10 + Math.random() * 26; f.vx = Math.cos(a) * sp; f.vy = Math.sin(a) * sp; }
    if (Math.random() < dt * .05) f.dive = !f.dive;
    const near = Math.hypot(P.x - f.x, P.y - f.y) < 70; if (near) { const a = Math.atan2(f.y - P.y, f.x - P.x); f.vx = Math.cos(a) * 70; f.vy = Math.sin(a) * 70; }
    const nx = f.x + f.vx * dt, ny = f.y + f.vy * dt;
    if (waterAt(R, nx + Math.sign(f.vx) * 10, ny + Math.sign(f.vy) * 10)) { f.x = nx; f.y = ny; } else { f.vx = -f.vx; f.vy = -f.vy; }
  }
}
// ---------------------------------------------------------------- bichinhos: coelhos, esquilos, sapos, patos, cervos, galinhas (andam, pulam e fogem)
const BICHOS = {
  coelho:  { c: ['#8a6a50', '#b89878', '#f2ece0'], s: 1, run: 150, hop: true },
  coelho_b:{ c: ['#c8ccd6', '#eef0f6', '#ffffff'], s: 1, run: 150, hop: true },
  esquilo: { c: ['#8a3c18', '#c86a30', '#f0c890'], s: .85, run: 170, hop: true },
  sapo:    { c: ['#2e5a24', '#5a9a3a', '#c8e070'], s: .8, run: 110, hop: true, agua: true },
  pato:    { c: ['#6a5030', '#3a7a3a', '#f2d040'], s: 1, run: 70, nada: true },
  cervo:   { c: ['#6a4426', '#a8703e', '#e8d0a8'], s: 1.7, run: 190 },
  galinha: { c: ['#f0ece0', '#ffffff', '#e04030'], s: .9, run: 90 },
  raposa:  { c: ['#a04018', '#e07a30', '#fff0e0'], s: 1.2, run: 180 },
  lagartixa:{ c: ['#4a3a30', '#7a6048', '#ff9040'], s: .8, run: 160 },
  cervo_lua:  { c: ['#4a5288', '#9aa8e8', '#eef4ff'], s: 1.7, run: 190, base: 'cervo' },   // cervo prateado das florestas da lua
  coelho_lua: { c: ['#6a5a9a', '#b8a8e8', '#f4f0ff'], s: 1, run: 150, hop: true, base: 'coelho' },
};
function bichosDaRegiao() {
  if (!R || !ceuAberto()) return []; const id = R.id, n = R.name || '';
  if (id === 'aldeia') return ['galinha', 'galinha', 'galinha', 'pato', 'coelho'];
  if (R.safe) return [];
  const B = { clareira_lua: ['cervo_lua', 'coelho_lua', 'coelho_lua', 'raposa'], vagalumes: ['cervo_lua', 'coelho_lua', 'sapo'], vigia_lunar: ['cervo_lua', 'coelho_lua', 'esquilo'], picos: ['coelho_b', 'raposa'], geleira: ['coelho_b', 'raposa'], cume: ['coelho', 'esquilo'], cinzas: ['lagartixa'], caldeira: ['lagartixa'],
    desfiladeiro: ['lagartixa', 'coelho'], savana: ['lagartixa', 'coelho'], costa: ['pato', 'sapo'], praia: ['pato', 'lagartixa'], pantano: ['sapo', 'sapo', 'pato'], charco: ['sapo', 'sapo', 'pato'],
    bosque: ['esquilo', 'raposa'], mata: ['esquilo', 'raposa'], floresta: ['coelho', 'esquilo', 'cervo'], cervos: ['cervo', 'cervo', 'esquilo', 'coelho'],
    pradaria: ['coelho', 'coelho', 'raposa'], campos: ['coelho', 'coelho', 'galinha'], trigais: ['coelho', 'coelho', 'raposa'], riacho: ['coelho', 'esquilo', 'sapo', 'cervo'], lago: ['pato', 'pato', 'sapo', 'coelho'], ruinas: ['lagartixa', 'coelho'] };
  return B[id] || (R.cont === 'aldren' ? ['coelho', 'esquilo'] : ['lagartixa', 'coelho']);
}
// ---------------------------------------------------------------- cachorros e gatos da capital (folhas pet_cao*/pet_gato* = lobo e pantera repintados)
let pets = [];
function spawnPets() {
  pets = []; const C = R.vida && R.vida.casas; if (!C || !window.PETS) return;
  C.forEach(([x, y], i) => {
    if (i % 6 !== 0) return;   // 1 em cada 6 casas tem um bicho (dono pediu metade de novo)
    const gato = i % 2 === 0, p = nearestRoad(x + rnd(-40, 40), y + 10, 16, 0); if (!p) return;
    const pal = gato ? ['gato1', 'gato2', 'gato3', 'gato4'] : ['cao1', 'cao2', 'cao3', 'cao4'];
    pets.push({ k: pal[(i * 7 + 3) % 4], gato, x: p[0], y: p[1], hx: p[0], hy: p[1], dir: ['down', 'left', 'right', 'up'][i % 4], st: 'idle', t: rnd(0, 3), tm: rnd(1, 6), say: null });
  });
}
function petVai(b, x, y) { b.tx = x; b.ty = y; b.st = 'walk'; }
function updPets(dt) {
  for (const b of pets) {
    if (Math.abs(b.x - P.x) > 1300 || Math.abs(b.y - P.y) > 900) continue;
    b.t += dt; b.tm -= dt; if (b.say) { b.say.t -= dt; if (b.say.t <= 0) b.say = null; }
    const dp = Math.hypot(P.x - b.x, P.y - b.y);
    if (b.gato && dp < 90 && b.st !== 'foge') {   // gato desconfiado: foge do herói
      const p = nearestRoad(b.x - (P.x - b.x) * 3, b.y - (P.y - b.y) * 3, 12, 0); if (p) { petVai(b, p[0], p[1]); b.st = 'foge'; b.tm = 4; if (Math.random() < .4) b.say = { text: 'Miau', t: 1.4 }; }
    }
    if (!b.gato && b.segue && b.tm > 0) { if (dp > 70) petVai(b, P.x + (b.x < P.x ? -40 : 40), P.y + 20); else b.st = 'idle'; }
    if ((b.st === 'idle' || b.st === 'senta') && b.tm <= 0) {
      const r = Math.random();
      if (!b.gato && dp < 300 && r < .25) { b.segue = true; b.tm = rnd(6, 14); b.say = { text: 'Auau', t: 1.6 }; continue; }   // cachorro vem atrás do herói um tempo
      b.segue = false;
      if (r < (b.gato ? .45 : .3)) { b.st = 'senta'; b.tm = b.gato ? rnd(8, 20) : rnd(3, 8); if (Math.random() < .25) b.say = { text: b.gato ? 'Miau' : 'Auau', t: 1.5 }; continue; }
      const p = nearestRoad(b.hx + rnd(-260, 260), b.hy + rnd(-200, 200), 10, 0);
      if (p && roadLine(b.x, b.y, p[0], p[1])) petVai(b, p[0], p[1]); else b.tm = rnd(1, 3);
    }
    if (b.st === 'walk' || b.st === 'foge') {
      const dx = b.tx - b.x, dy = b.ty - b.y, d = Math.hypot(dx, dy), sp = (b.st === 'foge' ? 150 : b.segue ? 110 : b.gato ? 34 : 46) * dt;
      if (d <= sp || b.tm < -6) { b.st = 'idle'; b.tm = rnd(1, 5); continue; }
      const nx = b.x + dx / d * sp, ny = b.y + dy / d * sp;
      if (!roadAt(nx, ny) && !b.segue) { b.st = 'idle'; b.tm = rnd(1, 4); continue; }
      b.x = nx; b.y = ny; b.dir = dirTo(dx, dy);
      if (b.st === 'foge' && b.tm <= 0) { b.st = 'idle'; b.tm = rnd(3, 8); }
    }
  }
}
function drawPet(b, cx, cy) {
  const img = IM['pet_' + b.k]; if (!img) return; const C = 112, ri = ROWS.indexOf(b.dir), anda = b.st === 'walk' || b.st === 'foge';
  const A = anda ? MA.walk : MA.idle, f = Math.floor(b.t * (anda ? (b.st === 'foge' || b.segue ? 16 : A.fps) : (b.st === 'senta' ? 1.5 : A.fps))) % A.n;
  const ES = b.gato ? .5 : .62, CS = Math.round(C * ES), sx = Math.round(b.x - cx), sy = Math.round(b.y - cy);
  ctx.fillStyle = 'rgba(30,18,10,.22)'; ctx.beginPath(); ctx.ellipse(sx + 2, sy + 3, b.gato ? 9 : 12, b.gato ? 6 : 8, 0, 0, 7); ctx.fill();
  ctx.drawImage(img, f * C, (A.row + ri) * C, C, C, sx - CS / 2, sy - CS / 2, CS, CS);
  if (b.say) sayList.push({ x: sx, y: sy - 24, s: b.say });
}
let bichos = [], bichoReg = null;
function updBichos(dt) {
  if (!R || flight || sail) return;
  if (bichoReg !== R.id) { bichoReg = R.id; bichos = []; }
  const tipos = bichosDaRegiao(); if (!tipos.length) { bichos = []; return; }
  bichos = bichos.filter(b => Math.abs(b.x - P.x) < 1100 && Math.abs(b.y - P.y) < 750 && !(b.foge && Math.hypot(b.x - P.x, b.y - P.y) > 700));
  for (let k = 0; k < 4 && bichos.length < 9; k++) {
    const t = tipos[Math.floor(Math.random() * tipos.length)], D = BICHOS[t];
    const a = Math.random() * 6.283, r = 520 + Math.random() * 380, x = P.x + Math.cos(a) * r, y = P.y + Math.sin(a) * r * .7;
    if (x < 60 || y < 60 || x > R.w - 60 || y > R.h - 60) continue;
    const naAgua = waterAt(R, x, y); if (D.nada ? !naAgua : naAgua) continue;
    if (!D.nada && blockedAt(x, y, 8)) continue;
    bichos.push({ t, x, y, vx: 0, vy: 0, st: 'idle', tm: Math.random() * 2, ph: Math.random() * 6, dir: Math.random() < .5 ? -1 : 1, foge: false, hop: 0 });
  }
  for (const b of bichos) {
    const D = BICHOS[b.t], dp = Math.hypot(P.x - b.x, P.y - b.y); b.tm -= dt; b.hop = Math.max(0, b.hop - dt);
    if (dp < (P.mt != null ? 160 : 110) || (b.foge && dp < 420)) {   // foge do herói
      b.foge = true; const a = Math.atan2(b.y - P.y, b.x - P.x) + Math.sin(gt * 3 + b.ph) * .4; b.vx = Math.cos(a) * D.run; b.vy = Math.sin(a) * D.run; b.st = 'run';
    } else if (b.tm <= 0) {
      b.foge = false;
      if (Math.random() < .55) { b.st = 'idle'; b.vx = b.vy = 0; b.tm = 1 + Math.random() * 3; }
      else { const a = Math.random() * 6.283, sp = D.run * (.18 + Math.random() * .15); b.vx = Math.cos(a) * sp; b.vy = Math.sin(a) * sp; b.st = 'walk'; b.tm = .6 + Math.random() * 1.8; }
    }
    if (b.vx) b.dir = b.vx < 0 ? -1 : 1;
    const nx = b.x + b.vx * dt, ny = b.y + b.vy * dt, agua = waterAt(R, nx, ny);
    const ok = D.nada ? agua : (!agua && !blockedAt(nx, ny, 6));
    if (ok && nx > 30 && ny > 30 && nx < R.w - 30 && ny < R.h - 30) { b.x = nx; b.y = ny; if (D.hop && b.st !== 'idle' && b.hop <= 0) b.hop = .28; }
    else { b.vx = -b.vx * .6; b.vy = -b.vy * .6; b.tm = Math.min(b.tm, .3); }
  }
}
function drawBicho(b, cx, cy) {
  const D = BICHOS[b.t], T = D.base || b.t, s = D.s * 2, [c0, c1, c2] = D.c;
  const hz = D.hop && b.hop > 0 ? Math.round(Math.sin((1 - b.hop / .28) * Math.PI) * 5) : 0;
  const x = Math.round(b.x - cx), y = Math.round(b.y - cy), d = b.dir, R_ = (dx, dy, w, h, c) => { ctx.fillStyle = c; ctx.fillRect(x + (d > 0 ? dx : -dx - w) * s / 2, y + dy * s / 2 - hz, w * s / 2, h * s / 2); };
  ctx.globalAlpha = .25; ctx.fillStyle = '#000'; ctx.beginPath(); ctx.ellipse(x, y + 2, 5 * s / 2 + 2, 2 * s / 2 + 1, 0, 0, 7); ctx.fill(); ctx.globalAlpha = 1;
  const pisca = Math.sin(gt * 6 + b.ph) > 0;
  if (T === 'coelho' || T === 'coelho_b') { R_(-4, -6, 8, 6, c0); R_(-3, -6, 6, 4, c1); R_(2, -10, 4, 5, c0); R_(2, -15, 1, 6, c0); R_(4, -15, 1, 6, c0); R_(-6, -5, 2, 2, c2); R_(4, -9, 1, 1, '#1a1010'); }
  else if (T === 'esquilo') { R_(-2, -6, 5, 5, c0); R_(-1, -6, 3, 3, c1); R_(2, -9, 3, 3, c0); R_(-6, -12, 4, 9, c1); R_(-5, -11, 2, 6, c2); R_(4, -8, 1, 1, '#1a1010'); }
  else if (T === 'sapo') { R_(-4, -4, 8, 4, c0); R_(-3, -5, 6, 3, c1); R_(-3, -7, 2, 2, c1); R_(1, -7, 2, 2, c1); R_(-3, -7, 1, 1, '#101010'); R_(2, -7, 1, 1, '#101010'); R_(-5, -1, 2, 1, c0); R_(3, -1, 2, 1, c0); }
  else if (T === 'pato') { const bob = Math.round(Math.sin(gt * 2 + b.ph)); ctx.globalAlpha = .5; ctx.fillStyle = '#dff6ff'; ctx.fillRect(x - 7, y + 1, 14, 1); ctx.globalAlpha = 1; R_(-5, -4 + bob, 9, 4, c0); R_(-4, -5 + bob, 7, 2, '#8a7050'); R_(2, -8 + bob, 4, 4, c1); R_(6, -6 + bob, 2, 1, c2); R_(4, -7 + bob, 1, 1, '#101010'); }
  else if (T === 'cervo') { const p = b.st !== 'idle' ? Math.round(Math.sin(gt * 14 + b.ph)) : 0; R_(-6, -10, 12, 6, c1); R_(-5, -10, 10, 2, c0); R_(-5, -4, 2, 4 + p, c0); R_(3, -4, 2, 4 - p, c0); R_(5, -15, 3, 6, c1); R_(6, -17, 4, 3, c1); R_(5, -21, 1, 4, c2); R_(8, -21, 1, 4, c2); R_(4, -22, 2, 1, c2); R_(8, -22, 2, 1, c2); R_(-7, -10, 2, 2, c2); R_(8, -16, 1, 1, '#1a1010'); }
  else if (T === 'galinha') { const bica = b.st === 'idle' && pisca ? 2 : 0; R_(-4, -7, 7, 6, c0); R_(-3, -7, 5, 3, c1); R_(2, -10 + bica, 3, 4, c1); R_(4, -12 + bica, 2, 2, c2); R_(5, -8 + bica, 2, 1, '#f0b030'); R_(-6, -8, 2, 3, c0); R_(-1, -1, 1, 2, '#f0b030'); R_(1, -1, 1, 2, '#f0b030'); }
  else if (T === 'raposa') { const p = b.st !== 'idle' ? Math.round(Math.sin(gt * 14 + b.ph)) : 0; R_(-5, -7, 10, 5, c1); R_(4, -9, 4, 4, c1); R_(7, -7, 2, 2, c2); R_(4, -11, 1, 2, c0); R_(6, -11, 1, 2, c0); R_(-10, -8, 5, 3, c1); R_(-11, -8, 2, 2, c2); R_(-4, -2, 2, 2 + p, c0); R_(2, -2, 2, 2 - p, c0); }
  else if (T === 'lagartixa') { R_(-4, -3, 8, 3, c1); R_(3, -4, 3, 3, c1); R_(-9, -2, 5, 1, c0); R_(-3, -1, 1, 2, c0); R_(2, -1, 1, 2, c0); R_(5, -4, 1, 1, c2); }
}

// ---------------------------------------------------------------- voadores de ambiente (dono, dez/2026): vagalumes e fadas nas florestas da lua, borboletas nos campos abertos,
// libélulas na água, fogo-fátuo nos pântanos à noite, brasas subindo nas terras de fogo. Só enfeite: não atrapalham nada.
const VOA_LUA = new Set(['lunaria', 'clareira_lua', 'vagalumes', 'vigia_lunar', 'cristal']);
const VOA_CAMPO = new Set(['aldeia', 'campos', 'trigais', 'pradaria', 'floresta', 'riacho', 'cervos', 'lago', 'savana', 'folhaurea', 'bosque_dourado', 'valsanthar', 'orla_esmeralda', 'selva', 'fungos', 'outono', 'vila']);
const VOA_AGUA = new Set(['lago', 'riacho', 'pantano', 'charco', 'mangue', 'costa', 'orla_esmeralda', 'selva']);
const VOA_MATA = new Set(['bosque', 'mata', 'floresta', 'cervos', 'riacho', 'selva', 'folhaurea', 'bosque_dourado', 'outono', 'fungos', 'orla_esmeralda']);
const VOA_FATUO = new Set(['pantano', 'charco', 'mangue', 'cemiterio', 'ossos']);
const VOA_BRASA = new Set(['caldeira', 'cinzas', 'passo_brasas', 'rakkgor', 'trono']);
const BORB_COR = [['#ff8a20', '#2a1408'], ['#4aa8ff', '#10204a'], ['#ffe040', '#4a3008'], ['#ffffff', '#6a6a7a'], ['#ff7ac8', '#4a1030'], ['#a070ff', '#20104a']];
let voa = [], voaReg = null;
function voaQuer() {   // quantos de cada tipo este lugar e esta hora pedem
  if (!R || R.dg || /^dg_/.test(R.id)) return {}; const id = R.id, noite = dayLight().a > .35, q = {};
  if (VOA_LUA.has(id)) { q.vagalume = id === 'vagalumes' ? 50 : 34; q.fada = 4; }
  else if (VOA_MATA.has(id) && noite) q.vagalume = 14;
  if (VOA_CAMPO.has(id) && !noite) q.borboleta = 9;
  if (VOA_AGUA.has(id) && !noite) q.libelula = 4;
  if (VOA_FATUO.has(id) && noite) q.fatuo = 5;
  if (VOA_BRASA.has(id)) q.brasa = 16;
  return q;
}
function novoVoa(t, perto) {
  let x, y; if (perto || t === 'vagalume' || t === 'fatuo' || t === 'brasa') { x = P.x + (Math.random() - .5) * 1200; y = P.y + (Math.random() - .5) * 800; }   // luzes acendem em qualquer canto (piscam)
  else { const a = Math.random() * 6.283, r = 380 + Math.random() * 200; x = P.x + Math.cos(a) * r; y = P.y + Math.sin(a) * r * .7; } if (x < 20 || y < 20 || x > R.w - 20 || y > R.h - 20) return null;
  return { t, x, y, a: Math.random() * 6.283, ph: Math.random() * 6.283, h: 6 + Math.random() * 14, vida: 0, c: BORB_COR[Math.floor(Math.random() * BORB_COR.length)], cor: Math.random() };
}
function updVoa(dt) {
  if (!R || flight || sail) return;
  const q = voaQuer(), novo = voaReg !== R.id; if (novo) { voaReg = R.id; voa = []; }
  voa = voa.filter(v => q[v.t] && Math.abs(v.x - P.x) < 650 && Math.abs(v.y - P.y) < 430 && !(v.t === 'brasa' && v.vida > 6));
  for (const t in q) { let n = voa.filter(v => v.t === t).length; for (let k = 0; k < 6 && n < q[t]; k++) { const v = novoVoa(t, novo); if (v) { voa.push(v); n++; } } }
  for (const v of voa) {
    v.vida += dt; v.ph += dt;
    if (v.t === 'brasa') { v.y -= (18 + v.cor * 20) * dt; v.x += Math.sin(v.ph * 1.7) * 14 * dt; continue; }
    const sp = { vagalume: 14, fada: 34, borboleta: 38, libelula: 30, fatuo: 12 }[v.t];
    v.a += (Math.sin(v.ph * 1.3 + v.cor * 9) * 1.6 + (Math.random() - .5) * 2) * dt;
    let s = sp; if (v.t === 'libelula') s = (Math.sin(v.ph * 2.2) > .55 ? 140 : 6);   // libélula: parada no ar e dispara
    if (Math.hypot(P.x - v.x, P.y - v.y) < 60 && v.t !== 'fatuo') v.a = Math.atan2(v.y - P.y, v.x - P.x) + (Math.random() - .5);   // espanta com o herói
    v.x += Math.cos(v.a) * s * dt; v.y += Math.sin(v.a) * s * .8 * dt;
  }
}
const VOA_GLOW = {};
function voaGlow(cor, r) { const k = cor + r; if (VOA_GLOW[k]) return VOA_GLOW[k]; const c = document.createElement('canvas'); c.width = c.height = r * 2; const g = c.getContext('2d');
  const gr = g.createRadialGradient(r, r, 0, r, r, r); gr.addColorStop(0, cor); gr.addColorStop(.35, cor.replace(/[\d.]+\)$/, '.35)')); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, r * 2, r * 2); return VOA_GLOW[k] = c; }
function drawVoaDia(cx, cy) {   // borboletas e libélulas (por cima das copas, antes da noite)
  for (const v of voa) { if (v.t !== 'borboleta' && v.t !== 'libelula') continue;
    const x = Math.round(v.x - cx), y = Math.round(v.y - cy - v.h - Math.sin(v.ph * 3) * 3); if (x < -10 || y < -10 || x > VW + 10 || y > VH + 10) continue;
    ctx.globalAlpha = .18; ctx.fillStyle = '#000'; ctx.fillRect(x - 2, Math.round(v.y - cy), 4, 1); ctx.globalAlpha = 1;
    if (v.t === 'borboleta') { const ab = Math.sin(v.ph * 22) > 0, [c1, c2] = v.c, p = (dx, dy, w, h, c) => { ctx.fillStyle = c; ctx.fillRect(x + dx * 2, y + dy * 2, w * 2, h * 2); };   // pixel 2x2
      p(0, -2, 1, 4, '#1a1014');
      if (ab) { p(-3, -3, 3, 3, c1); p(1, -3, 3, 3, c1); p(-2, 0, 2, 2, c1); p(1, 0, 2, 2, c1); p(-3, -3, 1, 1, c2); p(3, -3, 1, 1, c2); p(-2, -2, 1, 1, '#ffffff'); p(2, -2, 1, 1, '#ffffff'); }
      else { p(-1, -3, 1, 3, c1); p(1, -3, 1, 3, c1); } }
    else { const ang = v.a, dx = Math.cos(ang), dy = Math.sin(ang); ctx.fillStyle = '#2ab0a0'; for (let i = -3; i <= 3; i++) ctx.fillRect(Math.round(x + dx * i), Math.round(y + dy * i), 1, 1);
      ctx.globalAlpha = .55 + .3 * Math.sin(v.ph * 40); ctx.fillStyle = '#e8fbff'; ctx.fillRect(Math.round(x - dy * 3 + dx), Math.round(y + dx * 3 + dy), 2, 1); ctx.fillRect(Math.round(x + dy * 3 + dx), Math.round(y - dx * 3 + dy), 2, 1); ctx.globalAlpha = 1; }
  }
}
function drawVoaLuz(cx, cy) {   // vagalumes, fadas, fogo-fátuo e brasas: brilham por cima de tudo (até da noite)
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (const v of voa) { if (v.t === 'borboleta' || v.t === 'libelula') continue;
    const x = Math.round(v.x - cx), y = Math.round(v.y - cy - v.h - Math.sin(v.ph * 1.5) * 4); if (x < -20 || y < -20 || x > VW + 20 || y > VH + 20) continue;
    let pul = .5 + .5 * Math.sin(v.ph * (v.t === 'fada' ? 5 : 2.4) + v.cor * 6), cor, r, nucleo;
    if (v.t === 'vagalume') { cor = VOA_LUA.has(R.id) ? (v.cor < .5 ? 'rgba(150,230,255,1)' : 'rgba(200,170,255,1)') : 'rgba(200,255,120,1)'; r = 12; nucleo = '#f8ffe8'; pul = Math.max(.2, pul); }
    else if (v.t === 'fada') { cor = v.cor < .5 ? 'rgba(255,150,230,1)' : 'rgba(140,220,255,1)'; r = 20; nucleo = '#ffffff'; pul = .75 + .25 * pul; }
    else if (v.t === 'fatuo') { cor = 'rgba(110,255,200,1)'; r = 14; nucleo = '#e8fff6'; pul = .45 + .4 * pul; }
    else { cor = 'rgba(255,140,40,1)'; r = 6; nucleo = '#ffe0a0'; pul = Math.max(0, 1 - v.vida / 6) * (.6 + .4 * pul); }
    ctx.globalAlpha = pul; ctx.drawImage(voaGlow(cor, r), x - r, y - r); ctx.fillStyle = nucleo; ctx.fillRect(x, y, 2, 2);
    if (v.t === 'fada') { ctx.globalAlpha = .6 * pul; const ab = Math.sin(v.ph * 30) > 0 ? 2 : 1; ctx.fillRect(x - ab - 1, y - 1, ab, 2); ctx.fillRect(x + 2, y - 1, ab, 2);
      for (let k = 1; k <= 3; k++) { ctx.globalAlpha = .35 * pul / k; ctx.fillRect(Math.round(x - Math.cos(v.a) * k * 5), Math.round(y - Math.sin(v.a) * k * 4), 1, 1); } }
  }
  ctx.restore();
}

// ---------------------------------------------------------------- evento raro: sombra de um dragão enorme cruzando o céu (prenúncio da Terra dos Dragões)
const ALCANCE_LUZ = 280;   // luz dourada da sacerdotisa
const ALCANCE_FLECHA = 260;   // flecha (herói e inimigo) voa no máximo isto e some
const mshots = [];
let portais = [];
const dgCor = D => diffColor(Math.round((D.lv[0] + D.lv[1]) / 2));   // verde = fácil para o seu nível ... vermelho = difícil
function drawPortal(p, cx, cy) {   // entrada desenhada pelo dono (masmorra / raide / saída) com brilho da dificuldade pulsando na porta
  const D = p.id === '__sair' ? { n: 'Saída', lv: [0, 0] } : DUNGEONS[p.id], x = Math.round(p.x - cx), y = Math.round(p.y - cy), col = p.id === '__sair' ? '#7fd0ff' : dgCor(D), t = gt;
  const tipo = p.id === '__sair' ? 'saida' : D.raid ? 'raide' : 'entrada', im = IM[{ saida: 'dgS', raide: 'dgR', entrada: 'dgE' }[tipo]], inf = window.DG_PORTA && DG_PORTA[tipo];
  if (p.id === 'covil' && IM.hsp_portao && IM.hsp_portao.width) { const P2 = IM.hsp_portao, pul = .5 + .5 * Math.sin(t * 2.4);   // Portão do Covil: boca de dragão (arte do dono)
    ctx.drawImage(P2, x - P2.width / 2, y - P2.height / 2); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = .35 + .25 * pul;
    const gr = ctx.createRadialGradient(x, y + 10, 2, x, y + 10, 70); gr.addColorStop(0, '#ff7a20'); gr.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(x, y + 10, 70, 0, 7); ctx.fill(); ctx.restore(); return; }
  if (!im || !im.complete || !im.width || !inf) return;
  const x0 = x - inf.w / 2, y0 = y + 34 - inf.h, [px, py, pw, ph] = inf.porta;
  ctx.save(); ctx.globalAlpha = .3; ctx.fillStyle = '#000'; ctx.beginPath(); ctx.ellipse(x + 4, y + 30, inf.w * .45, 14, 0, 0, 7); ctx.fill(); ctx.restore();
  ctx.drawImage(im, Math.round(x0), Math.round(y0));
  const gx = x0 + px, gy = y0 + py - (tipo === 'saida' ? 0 : ph * .18), pul = .55 + .45 * Math.sin(t * 2.4), R0 = Math.max(pw, ph) * .55;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = (tipo === 'saida' ? .35 : .55) * (.6 + .4 * pul);
  const gr = ctx.createRadialGradient(gx, gy, 1, gx, gy, R0); gr.addColorStop(0, col); gr.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = gr; ctx.beginPath(); ctx.ellipse(gx, gy, R0 * .8, R0, 0, 0, 7); ctx.fill();
  for (let k = 0; k < 5; k++) { const f = (t * .35 + k / 5) % 1; ctx.globalAlpha = .7 * (1 - f); ctx.fillStyle = col; ctx.fillRect(Math.round(gx + Math.sin(k * 7.3 + t) * pw * .3), Math.round(gy + ph * .25 - f * ph * .6), 2, 2); }   // fagulhas subindo da porta
  if (tipo === 'entrada') for (const fx_ of [31, 116]) { const fy_ = 75, fl = .7 + .3 * Math.sin(t * 13 + fx_);   // tochas acesas
    const g2 = ctx.createRadialGradient(x0 + fx_, y0 + fy_, 0, x0 + fx_, y0 + fy_, 12); g2.addColorStop(0, 'rgba(255,220,120,' + .9 * fl + ')'); g2.addColorStop(1, 'rgba(255,90,20,0)');
    ctx.globalAlpha = 1; ctx.fillStyle = g2; ctx.beginPath(); ctx.arc(x0 + fx_, y0 + fy_, 12, 0, 7); ctx.fill();
    ctx.fillStyle = '#ffe28a'; ctx.fillRect(Math.round(x0 + fx_ - 1), Math.round(y0 + fy_ - 4 - fl * 2), 3, 5); }
  ctx.restore();
  if (Math.hypot(P.x - p.x, P.y - p.y) < 260) txt(p.id === '__sair' ? 'Saída da dungeon' : D.n + '  (nv ' + D.lv[0] + '–' + D.lv[1] + ')', x, Math.round(y0) - 6, col, 'center', 11);
}
const hasItem = id => countItem(id) > 0 || SV.eq.includes(id);
const dgFeita = id => !!(SV.dgDone && SV.dgDone[id]);
const dgPode = id => { const D = DUNGEONS[id]; return D.pronta && (dgFeita(id) || !!SV.quests[D.quest]); };
function dgConjunto(D, lista = D.artefatos) { return (lista || []).map(a => `<span style="color:${hasItem(a) ? QCOL[ITEMS[a].q] : '#5a5466'}">${hasItem(a) ? '◆' : '◇'} ${esc(ITEMS[a].n)}</span>`).join('<br>'); }
function openDungeon(id) {
  const D = DUNGEONS[id], col = dgCor(D);
  const body = openPanel(D.n, `${D.raid ? 'RAID' : 'Dungeon'} · níveis ${D.lv[0]}–${D.lv[1]}`, '', '');
  let h = `<div style="display:flex;gap:10px;align-items:flex-start">${D.pronta ? `<div style="width:42%;min-width:120px;aspect-ratio:5/3;background:#0d0b12 url(img/world/mini/dg_${id}.png) center/cover;border:2px solid ${col};border-radius:6px"></div>` : ''}
    <div><div style="color:${col};font-weight:bold">${esc(D.tema)} — chefe: ${esc(D.chefe)}</div>`;
  if (!D.pronta) h += `<div class="qg" style="margin-top:6px">O redemoinho está instável… esta dungeon ainda está sendo preparada.</div>`;
  else if (D.raid && !dgPode(id)) h += `<div style="margin-top:6px;color:#ffd23a">O caminho para o covil ainda está escondido. Siga a história principal (! dourada).</div>`;
  else if (D.raid) h += `<div style="margin-top:6px">Mini-chefes: ${D.minis.map(k => esc(MOBS[k].n)).join(' · ')}</div><div style="margin-top:8px"><button class="btn gold" id="dgIn">Entrar na Raid</button></div><div style="margin-top:8px"><b style="color:${QCOL.l}">Relíquias do Eclipse: ${D.reliquias.filter(hasItem).length}/6</b><br>${dgConjunto(D, D.reliquias)}</div>${textoConjunto('nyxaros')}<div class="qg">A primeira vitória sempre dá uma relíquia; depois, 8% por vitória.</div>`;
  else if (!dgPode(id)) h += `<div style="margin-top:6px;color:#3d7bff">Para abrir: fale com ${esc(NPCS[D.npc].n)} (${esc(NPCS[D.npc].t)}), que está em algum lugar deste mapa (! azul).</div>`;
  else h += `<div style="margin-top:8px;display:flex;gap:6px;flex-wrap:wrap"><button class="btn gold" id="dgIn">Entrar · Normal</button>${dgFeita(id) ? '<button class="btn" id="dgHard" style="border-color:#ff6a4a;color:#ff9a7a">Difícil</button>' : '<span class="qg">Difícil: complete o Normal uma vez</span>'}</div><div class="qg" style="margin-top:3px">Difícil: inimigos com +60% de vida e +35% de dano · +50% de XP · 60% de chance de artefato${SV.dgHard[id] ? ' · ✔ já completada' : ''}</div>`;
  if (D.artefatos && !D.raid) h += `<div style="margin-top:8px"><b>Conjunto (só do chefe): ${D.artefatos.filter(hasItem).length}/5</b><br>${dgConjunto(D)}</div>${textoConjunto(ITEMS[D.artefatos[0]].set)}${D.artefatosH ? `<div style="margin-top:8px"><b style="color:${QCOL.l}">Lendários (Difícil): ${D.artefatosH.filter(hasItem).length}/5</b><br>${dgConjunto(D, D.artefatosH)}</div>${textoConjunto(ITEMS[D.artefatosH[0]].set)}` : ''}`;
  if (D.pronta && dgPode(id)) { const n = dgEntradas().length, ms = dgEspera(); h += `<div style="margin-top:8px;color:${ms > 0 ? '#ff8a7a' : '#bfb6cc'}">Entradas seguidas: <b>${n}/${DG_LIM}</b>${ms > 0 ? ` — descanse ${Math.ceil(ms / 60000)} min para entrar de novo` : ' (depois de 4, espere 12 min)'}</div>`; }
  body.innerHTML = h + '</div></div>';
  const b = body.querySelector('#dgIn'); if (b) b.onclick = () => { closePanel(); entrarDG(id); };
  const bh = body.querySelector('#dgHard'); if (bh) bh.onclick = () => { closePanel(); entrarDG(id, 'dificil'); };
}
const DG_LIM = 4, DG_JANELA = 12 * 60 * 1000;   // como no WoW: até 4 entradas seguidas, depois espera (pedido do dono: 10–15 min)
function dgEntradas() { const now = Date.now(); SV.dgEnt = (SV.dgEnt || []).filter(t => now - t < DG_JANELA); return SV.dgEnt; }
function dgEspera() { const e = dgEntradas(); return e.length < DG_LIM ? 0 : e[0] + DG_JANELA - Date.now(); }
function entrarDG(id, dif = 'normal') {
  const D = DUNGEONS[id], rg = WORLD.regions['dg_' + id]; if (!rg) return msg('Esta dungeon ainda não está pronta.', '#ff8080');
  if (!R.dg) { const ms = dgEspera(); if (ms > 0) { SND.play('block'); return msg(`Você já fez ${DG_LIM} dungeons seguidas. Descanse ${Math.ceil(ms / 60000)} min para entrar de novo.`, '#ff8a7a'); } SV.dgEnt.push(Date.now()); } SV.dgDifAtual = dif; SV.dgMorreu = 0;
  if (!R.dg) SV.dgVolta = { region: R.id, x: P.x, y: P.y + 80 };
  enterRegion('dg_' + id, rg.saida[0], rg.saida[1]); msg(`Você entrou em ${D.n}${dif === 'dificil' ? ' (DIFÍCIL)' : ''}. ${D.chefe} espera no fundo.`, dif === 'dificil' ? '#ff6a4a' : dgCor(D)); save();
}
function sairDG() {
  const v = SV.dgVolta || { region: DUNGEONS[R.dg].region, x: DUNGEONS[R.dg].x, y: DUNGEONS[R.dg].y + 120 };
  enterRegion(v.region, v.x, v.y); save();
}
function openDungeons() {
  const body = openPanel('Dungeons e Raids', 'Depois de descobrir uma dungeon (missão do NPC dela), entre por aqui', '', 'wide');
  let h = '<div style="display:flex;flex-direction:column;gap:6px">';
  for (const id in DUNGEONS) { const D = DUNGEONS[id], ok = dgPode(id);   // descobriu (pegou a missão ou já fez) = pode entrar pelo menu
    h += `<button class="btn ${ok ? '' : 'dis'}" data-dg="${id}" style="text-align:left"><span style="color:${D.raid ? '#ff8000' : dgCor(D)}">${ok ? '◉' : '🔒'} ${D.raid ? '⚔ RAID · ' : ''}${esc(D.n)}</span> <span class="qg">nv ${D.lv[0]}–${D.lv[1]} · ${esc(WORLD.regions[D.region].name)}${D.artefatos ? ' · conjunto ' + D.artefatos.filter(hasItem).length + '/5' : ''}</span></button>`; }
  body.innerHTML = h + '</div><div id="dgFicha" style="margin-top:8px"></div>';
  body.querySelectorAll('[data-dg]').forEach(b => b.onclick = () => { const id = b.dataset.dg, D = DUNGEONS[id];
    if (D.raid && dgPode(id)) { closePanel(); openDungeon(id); return; }
    if (!dgPode(id)) { body.querySelector('#dgFicha').innerHTML = `<div class="qg">Trancada. ${D.raid ? 'Siga a história principal (! dourada) até o fim.' : `Descubra pela missão de ${esc(NPCS[D.npc].n)} em ${esc(WORLD.regions[D.region].name)}.`}</div>`; return; }
    body.querySelector('#dgFicha').innerHTML = `<div style="display:flex;gap:10px;align-items:center"><div style="width:45%;aspect-ratio:5/3;background:#0d0b12 url(img/world/mini/dg_${id}.png) center/cover;border:2px solid ${dgCor(D)};border-radius:6px"></div>
      <div><b style="color:${dgCor(D)}">${esc(D.n)}</b><div class="qg">chefe: ${esc(D.chefe)}</div><button class="btn gold" id="dgGo" style="margin-top:6px">Normal</button> ${dgFeita(id) ? `<button class="btn" id="dgGoH" style="margin-top:6px;border-color:#ff6a4a;color:#ff9a7a">Difícil${SV.dgHard[id] ? ' ✔' : ''}</button>` : '<div class="qg" style="margin-top:4px">Difícil: complete o Normal uma vez</div>'}</div></div>`;
    body.querySelector('#dgGo').onclick = () => { closePanel(); entrarDG(id); }; const gh = body.querySelector('#dgGoH'); if (gh) gh.onclick = () => { closePanel(); entrarDG(id, 'dificil'); }; });
}
function drawMshots(cx, cy) {
  for (const s of mshots) { const x = s.x - cx, y = s.y - cy, v = Math.hypot(s.vx, s.vy) || 1, ux = s.vx / v, uy = s.vy / v, L = s.k === 'virote' ? 10 : 14;
    if (s.k === 'orbe') { ctx.fillStyle = s.cor; ctx.globalAlpha = .45; ctx.beginPath(); ctx.arc(x - ux * 6, y - uy * 6, 6, 0, 7); ctx.fill(); ctx.globalAlpha = 1; ctx.beginPath(); ctx.arc(x, y, 5, 0, 7); ctx.fill(); ctx.fillStyle = '#fff6e0'; ctx.fillRect(Math.round(x - 1), Math.round(y - 2), 3, 3); continue; }
    ctx.strokeStyle = '#5a3a1e'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x - ux * L, y - uy * L); ctx.lineTo(x, y); ctx.stroke();
    ctx.fillStyle = '#d6dde6'; ctx.fillRect(Math.round(x - 1), Math.round(y - 1), 3, 3);
    ctx.fillStyle = s.k === 'virote' ? '#2a2a30' : '#e8e0c8'; ctx.fillRect(Math.round(x - ux * L - 1), Math.round(y - uy * L - 1), 3, 3); }
}
let dragao = null, dragaoCd = 360 + Math.random() * 480;
function updDragao(dt) {
  if (dragao) { dragao.t += dt; if (dragao.t > dragao.dur) dragao = null; return; }
  if (!R || R.safe || flight || sail || !ceuAberto()) return;
  dragaoCd -= dt; if (dragaoCd > 0) return;
  dragaoCd = 420 + Math.random() * 600;   // raro: de 7 a 17 minutos fora da cidade (e nem sempre)
  if (Math.random() < .55) soltarDragao();
}
function soltarDragao() {
  if (SND.oneShot) SND.oneShot('music/the_sky_beholds.mp3');   // toque do dragão passando
  const a = Math.random() * 6.283, L = Math.max(VW, VH) * 1.6;
  dragao = { t: 0, dur: 9.5, ax: Math.cos(a), ay: Math.sin(a), L, off: (Math.random() - .5) * VH * .6, esc: 1.6 + Math.random() * .6 };
  msg('Uma sombra enorme cobre o chão por um instante...', '#c9b8ff');
}
const DRG_IMG = new Image(); let DRG_FR = null;   // folha da sombra (3 poses: planando, asas em cima, asas embaixo; cabeça para cima)
DRG_IMG.onload = () => {
  DRG_FR = [0, 1, 2].map(i => { const c = document.createElement('canvas'); c.width = c.height = 280; const g = c.getContext('2d');
    try { g.filter = 'blur(1px)'; } catch (e) {} g.drawImage(DRG_IMG, i * 256, 0, 256, 256, 12, 12, 256, 256); return c; });
};
DRG_IMG.src = 'img/dragao_sombra.png';
const DRG_SEQ = [0, 0, 1, 1, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0];   // bate as asas e plana
function drawDragao() {
  if (!dragao) return; const D = dragao, k = D.t / D.dur;
  const cx = VW / 2 + D.ax * (k - .5) * D.L - D.ay * D.off, cy = VH / 2 + D.ay * (k - .5) * D.L + D.ax * D.off;
  const ang = Math.atan2(D.ay, D.ax), bat = Math.sin(D.t * 2.2), s = D.esc * 60, fade = Math.min(1, D.t / .8, (D.dur - D.t) / .8);
  if (DRG_FR) {
    const f = DRG_FR[DRG_SEQ[Math.floor(D.t / .16) % DRG_SEQ.length]], sz = D.esc * 360;
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang + Math.PI / 2); ctx.globalAlpha = .42 * fade;
    ctx.imageSmoothingEnabled = true; ctx.drawImage(f, -sz / 2, -sz * .45, sz, sz); ctx.imageSmoothingEnabled = false;
    ctx.restore(); ctx.globalAlpha = 1; return;
  }
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang); ctx.globalAlpha = .34 * fade; ctx.fillStyle = '#06040c';
  ctx.beginPath();   // corpo, pescoço e cabeça (para a frente = +x), cauda para trás
  ctx.ellipse(0, 0, s * 1.1, s * .34, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.moveTo(s * .9, -s * .12); ctx.quadraticCurveTo(s * 1.6, -s * .1, s * 2.0, 0); ctx.quadraticCurveTo(s * 1.6, s * .1, s * .9, s * .12); ctx.fill();
  ctx.beginPath(); ctx.ellipse(s * 2.1, 0, s * .32, s * .17, 0, 0, 7); ctx.fill();
  ctx.beginPath(); ctx.moveTo(s * 2.25, -s * .12); ctx.lineTo(s * 2.0, -s * .38); ctx.lineTo(s * 2.05, -s * .1); ctx.fill();   // chifres
  ctx.beginPath(); ctx.moveTo(s * 2.25, s * .12); ctx.lineTo(s * 2.0, s * .38); ctx.lineTo(s * 2.05, s * .1); ctx.fill();
  ctx.beginPath(); ctx.moveTo(-s * .9, -s * .14);   // cauda ondulando
  for (let i = 1; i <= 10; i++) { const u = i / 10; ctx.lineTo(-s * (.9 + u * 2.2), Math.sin(D.t * 2 + u * 4) * s * .25 * u - s * .14 * (1 - u)); }
  for (let i = 10; i >= 1; i--) { const u = i / 10; ctx.lineTo(-s * (.9 + u * 2.2), Math.sin(D.t * 2 + u * 4) * s * .25 * u + s * .14 * (1 - u)); }
  ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.moveTo(-s * 3.1, 0); ctx.lineTo(-s * 3.5, -s * .22); ctx.lineTo(-s * 3.4, 0); ctx.lineTo(-s * 3.5, s * .22); ctx.fill();   // ponta da cauda
  for (const sg of [-1, 1]) {   // asas de morcego batendo devagar
    const ab = s * (2.6 + bat * .5) * sg;
    ctx.beginPath(); ctx.moveTo(s * .5, sg * s * .25); ctx.lineTo(s * .2, ab * .55); ctx.lineTo(s * .55, ab);
    ctx.lineTo(-s * .1, ab * .82); ctx.lineTo(-s * .45, ab * .95); ctx.lineTo(-s * .7, ab * .7); ctx.lineTo(-s * 1.1, ab * .78); ctx.lineTo(-s * 1.2, ab * .45); ctx.lineTo(-s * .6, sg * s * .25); ctx.closePath(); ctx.fill();
  }
  ctx.restore(); ctx.globalAlpha = 1;
}
function drawTopLayer(cx, cy) {
  if (!R.top) return; const id = R.id + '_top';
  const tx0 = Math.max(0, Math.floor(cx / TILE)), ty0 = Math.max(0, Math.floor(cy / TILE)), tx1 = Math.min(Math.ceil(R.w / TILE) - 1, Math.floor((cx + VW) / TILE)), ty1 = Math.min(Math.ceil(R.h / TILE) - 1, Math.floor((cy + VH) / TILE));
  for (let ty = ty0; ty <= ty1; ty++) for (let tx = tx0; tx <= tx1; tx++) { const im = tileImg(id, tx, ty); if (im) ctx.drawImage(im, tx * TILE - cx, ty * TILE - cy); }
  // whoever is under a roof or a crown shows through as a see-through silhouette
  ctx.globalAlpha = .5;
  for (const n of npcs) if (underTop(n.x, n.y - 8) && Math.abs(n.x - cx - VW / 2) < VW && Math.abs(n.y - cy - VH / 2) < VH) drawNpc(n, cx, cy, gt, true);
  if (underTop(P.x, P.y - 8)) drawPlayer(P.x - cx, P.y - cy);
  ctx.globalAlpha = 1;
}
function pixFlame(x, y, s, ph) {   // chaminha em blocos (pixel art): vermelho, laranja, amarelo e miolo claro
  const k = Math.max(2, Math.round(s)), w = 1 + Math.round(Math.sin(ph) * .5);
  const L = [['#c4283a', 3, 4 + w], ['#ff7a1a', 2, 3 + w], ['#ffd040', 1, 2], ['#fff4c0', 0.5, 1]];
  for (const [c, hw, h] of L) { ctx.fillStyle = c; const ww = Math.max(1, Math.round(hw)) * k; ctx.fillRect(Math.round(x - ww / 2), Math.round(y - h * k), ww, h * k); }
}
function drawFireShield(x, y) {   // um círculo só, feito de fogo, em volta da Ignara
  const R = 30, a = Math.min(1, P.fsh.t * 2), n = 44;
  ctx.globalAlpha = .22 * a; ctx.fillStyle = '#ff7a1a'; ctx.beginPath(); ctx.ellipse(x, y + 2, R + 6, (R + 6) * .75, 0, 0, 7); ctx.fill();
  ctx.globalAlpha = a;
  for (let i = 0; i < n; i++) {   // anel contínuo: base vermelha/laranja e línguas de chama que sobem e tremem
    const an = i * Math.PI * 2 / n + gt * .8, px_ = Math.round(x + Math.cos(an) * R), py_ = Math.round(y + 2 + Math.sin(an) * R * .75);
    const h = 3 + Math.round((Math.sin(gt * 11 + i * 2.3) + 1) * 2.2 + (i % 3 === 0 ? 2 : 0));
    ctx.fillStyle = '#9a1c26'; ctx.fillRect(px_ - 2, py_ - 1, 4, 3);
    ctx.fillStyle = '#e8402a'; ctx.fillRect(px_ - 2, py_ - h, 4, h);
    ctx.fillStyle = '#ff8a1a'; ctx.fillRect(px_ - 1, py_ - h + 1, 2, h - 1);
    if (h > 5) { ctx.fillStyle = '#ffd040'; ctx.fillRect(px_ - 1, py_ - 3, 2, 2); }
    if ((i + Math.floor(gt * 8)) % 9 === 0) { ctx.fillStyle = '#ffe9a0'; ctx.fillRect(px_, py_ - h - 3 - Math.round((gt * 20 + i) % 4), 1, 1); }
  }
  ctx.globalAlpha = 1;
}
function drawNetOn(m, cx, cy) {   // rede verde brilhante em volta do monstro preso
  const x = Math.round(m.x - cx), y = Math.round(m.y - cy - 6), r = MOBS[m.k].r + 6, a = Math.min(1, m.root * 2);
  ctx.globalAlpha = .9 * a; ctx.strokeStyle = '#9cf07a'; ctx.lineWidth = 1;
  ctx.beginPath(); ctx.ellipse(x, y, r, r * .8, 0, 0, 7); ctx.stroke();
  for (let k = -2; k <= 2; k++) { ctx.beginPath(); ctx.moveTo(x + k * r / 3 - r * .5, y - r * .7); ctx.lineTo(x + k * r / 3 + r * .5, y + r * .7); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x + k * r / 3 + r * .5, y - r * .7); ctx.lineTo(x + k * r / 3 - r * .5, y + r * .7); ctx.stroke(); }
  ctx.fillStyle = '#e8ffd0'; for (let k = 0; k < 4; k++) { const an = gt * 3 + k * 1.57; ctx.fillRect(Math.round(x + Math.cos(an) * r) - 1, Math.round(y + Math.sin(an) * r * .8) - 1, 2, 2); }
  ctx.globalAlpha = 1;
}
function drawShot(s, cx, cy) {
  if (s.kind === 'arrow' || s.kind === 'gold' || s.kind === 'net') {
    const x = s.x - cx, y = s.y - cy, vl = Math.hypot(s.vx, s.vy) || 1, ux = s.vx / vl, uy = s.vy / vl;
    if (s.kind === 'arrow') {
      ctx.strokeStyle = '#6b4532'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(x - ux * 14, y - uy * 14); ctx.lineTo(x, y); ctx.stroke();
      ctx.fillStyle = '#d6dde6'; ctx.fillRect(Math.round(x - 2), Math.round(y - 2), 4, 4);
      ctx.fillStyle = '#e8505c'; ctx.fillRect(Math.round(x - ux * 14 - 2), Math.round(y - uy * 14 - 2), 4, 4);
    } else if (s.kind === 'gold') {
      // flecha dourada de luz: haste, ponta, penas, com brilho e um rastro curto
      const k = Math.min(1.25, grSize()), L = 30 * k, px = -uy, py = ux;
      ctx.save(); ctx.lineCap = 'round';
      for (let i = 5; i >= 1; i--) { ctx.globalAlpha = .16 * (1 - i / 6); ctx.strokeStyle = '#ffd84a'; ctx.lineWidth = 6 * k; ctx.beginPath(); ctx.moveTo(x - ux * (L + i * 9), y - uy * (L + i * 9)); ctx.lineTo(x - ux * (L + i * 9 - 9), y - uy * (L + i * 9 - 9)); ctx.stroke(); }
      ctx.globalAlpha = .35; ctx.strokeStyle = '#ffe680'; ctx.lineWidth = 7 * k; ctx.beginPath(); ctx.moveTo(x - ux * L, y - uy * L); ctx.lineTo(x, y); ctx.stroke();   // brilho
      ctx.globalAlpha = 1; ctx.strokeStyle = '#a8701c'; ctx.lineWidth = 3.2 * k; ctx.beginPath(); ctx.moveTo(x - ux * L, y - uy * L); ctx.lineTo(x - ux * 6, y - uy * 6); ctx.stroke();
      ctx.strokeStyle = '#ffe07a'; ctx.lineWidth = 1.6 * k; ctx.stroke();   // haste
      ctx.fillStyle = '#7a4a10'; ctx.beginPath(); ctx.moveTo(x + ux * 5 * k, y + uy * 5 * k); ctx.lineTo(x - ux * 8 * k + px * 5 * k, y - uy * 8 * k + py * 5 * k); ctx.lineTo(x - ux * 8 * k - px * 5 * k, y - uy * 8 * k - py * 5 * k); ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#fff3b0'; ctx.beginPath(); ctx.moveTo(x + ux * 3.5 * k, y + uy * 3.5 * k); ctx.lineTo(x - ux * 6.5 * k + px * 3.4 * k, y - uy * 6.5 * k + py * 3.4 * k); ctx.lineTo(x - ux * 6.5 * k - px * 3.4 * k, y - uy * 6.5 * k - py * 3.4 * k); ctx.closePath(); ctx.fill();   // ponta
      for (const sd of [1, -1]) { ctx.fillStyle = '#ffd04a'; ctx.beginPath(); ctx.moveTo(x - ux * (L - 9 * k), y - uy * (L - 9 * k)); ctx.lineTo(x - ux * (L + 1) + px * sd * 5 * k, y - uy * (L + 1) + py * sd * 5 * k); ctx.lineTo(x - ux * (L - 2 * k), y - uy * (L - 2 * k)); ctx.closePath(); ctx.fill(); }   // penas
      ctx.restore();
    } else {
      const r = 6 + Math.min(8, s.t * 30); ctx.strokeStyle = '#9cf07a'; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x - r, y); ctx.lineTo(x + r, y); ctx.moveTo(x, y - r); ctx.lineTo(x, y + r); ctx.moveTo(x - r * .7, y - r * .7); ctx.lineTo(x + r * .7, y + r * .7); ctx.moveTo(x + r * .7, y - r * .7); ctx.lineTo(x - r * .7, y + r * .7); ctx.stroke();
    }
    return;
  }
  const x = s.x - cx, y = s.y - cy, big = s.kind === 'fball', n = big ? 6 : 4, vl = Math.hypot(s.vx, s.vy) || 1;
  const PAL = DRU ? ['#1a6a22', '#4fd040', '#b8ff90', '#f0ffe8'] : ARC ? ['#4a1a8a', '#9a4dff', '#d0a0ff', '#f6ecff'] : ['#c4283a', '#ff7a1a', '#ffd040', '#fff4c0'];
  for (let i = n; i >= 1; i--) { const k = i / n; ctx.globalAlpha = .5 * (1 - k * .7); ctx.fillStyle = i > n / 2 ? PAL[0] : PAL[1];
    const q = Math.round((big ? 7 : 4) * (1 - k * .6)); ctx.fillRect(Math.round(x - s.vx / vl * i * (big ? 7 : 6) - q), Math.round(y - s.vy / vl * i * (big ? 7 : 6) - q), q * 2, q * 2); }
  ctx.globalAlpha = 1; const r = big ? 10 : ARC ? 7 : 5, fl = Math.sin(gt * 30) > 0 ? 1 : 0;
  for (const [c, k] of [[PAL[0], 1], [PAL[1], .75], [PAL[2], .45], [PAL[3], .2]]) { ctx.fillStyle = c; ctx.beginPath(); ctx.arc(Math.round(x), Math.round(y), Math.max(1, r * k + (k < 1 ? 0 : fl)), 0, 7); ctx.fill(); }
}
function drawHsProps(cx, cy) {   // marcos da história principal no chão (celeiro queimado, altar do culto, esqueleto de dragão, túmulo, ninho)
  for (const [rg, nome, f] of window.HS_PROPS || []) { if (rg !== R.id) continue; const im = IM['hsp_' + nome]; if (!im || !im.width) continue;
    const [x, y] = avPt(f) || []; if (!isFinite(x - cx) || !isFinite(y - cy)) continue; ctx.drawImage(im, Math.round(x - cx - im.width / 2), Math.round(y - cy - im.height / 2));
    if (nome === 'altar' || nome === 'celeiro' || nome === 'ninho') { const fl = .5 + .5 * Math.sin(gt * 3 + x); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = .18 + .1 * fl;
      const gr = ctx.createRadialGradient(x - cx, y - cy, 2, x - cx, y - cy, im.width * .5); gr.addColorStop(0, '#ff8a30'); gr.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = gr; ctx.fillRect(x - cx - im.width / 2, y - cy - im.height / 2, im.width, im.height); ctx.restore(); } } }
function drawChaoFx(cx, cy) {   // marcas no chão (por baixo de todo mundo): cratera e rachaduras do Pisão Gor
  for (const f of fxs) { if (f.kind !== 'orcpisao') continue;
    const X = f.x - cx, Y = f.y - cy, fo = Math.min(1, Math.max(0, (2.4 - f.t) / .8)), cresce = Math.min(1, f.t / .16), quente = Math.max(0, 1 - f.t / 1.3);
    if (!f.rach) { f.rach = [];
      const galho = (x, y, a, L, w, prof) => { const pts = [[x, y]]; let r = 0, aa = a; while (r < L) { const st = rnd(5, 9); r += st; aa += (Math.random() < .5 ? -1 : 1) * rnd(.15, .5); aa += (a - aa) * .45; x += Math.cos(aa) * st; y += Math.sin(aa) * st * .8; pts.push([x, y]);
          if (prof < 1 && r > L * .35 && Math.random() < .12) galho(x, y, aa + rnd(.6, 1) * (Math.random() < .5 ? -1 : 1), L * rnd(.2, .35), w * .55, prof + 1); }
        f.rach.push({ pts, w }); };
      for (let j = 0; j < 8; j++) { const a = j / 8 * 6.283 + rnd(-.25, .25); galho(Math.cos(a) * 22, Math.sin(a) * 17, a, f.R * rnd(.38, .62), 3.6 - (j % 2) * 1.2, 0); } }
    ctx.save(); ctx.globalAlpha = fo;
    const g2 = ctx.createRadialGradient(X, Y, 2, X, Y, 34); g2.addColorStop(0, 'rgba(20,10,4,.75)'); g2.addColorStop(.7, 'rgba(60,34,16,.45)'); g2.addColorStop(1, 'rgba(60,34,16,0)');
    ctx.fillStyle = g2; ctx.beginPath(); ctx.ellipse(X, Y, 34, 27, 0, 0, 7); ctx.fill();   // cratera do pé
    ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    for (const c of f.rach) { const n = Math.max(2, Math.ceil(c.pts.length * cresce)), pts = c.pts.slice(0, n);
      const linha = () => { ctx.beginPath(); pts.forEach(([a, b], j) => j ? ctx.lineTo(X + a, Y + b) : ctx.moveTo(X + a, Y + b)); ctx.stroke(); };
      ctx.strokeStyle = 'rgba(255,236,200,.35)'; ctx.lineWidth = c.w + 2.5; linha();   // borda clara de terra levantada
      ctx.strokeStyle = 'rgba(16,8,4,.9)'; ctx.lineWidth = c.w; linha();
      if (quente > 0) { ctx.strokeStyle = `rgba(255,${150 + 80 * quente | 0},70,${quente})`; ctx.lineWidth = Math.max(1, c.w * .45); linha(); } }   // brilho quente dentro da rachadura
    ctx.restore(); }
}
const MT_HD = {};   // montarias em alta: img/mt/mt<N>.png (célula 192, desenhada 1:1; gpt/montarias_hd.py); sem ela usa a folha antiga 1,5x
function mtHd(mt) { if (!MT_HD[mt]) { const i = new Image(); i.src = 'img/mt/mt' + mt + '.png'; MT_HD[mt] = i; } const i = MT_HD[mt]; return i.complete && i.width ? i : null; }
function drawMt(mt, fr, r, x, y) { const H = mtHd(mt); if (H) ctx.drawImage(H, fr * 192, r * 192, 192, 192, Math.round(x - 96), Math.round(y - 96), 192, 192);
  else ctx.drawImage(IM.montarias, fr * 128, (mt * 4 + r) * 128, 128, 128, Math.round(x - 96), Math.round(y - 96), 192, 192); }
function drawPlayer(x, y) {
  ctx.fillStyle = 'rgba(30,18,10,.28)'; ctx.beginPath(); ctx.ellipse(Math.round(x + 2), Math.round(y + 4), 12, 9, 0, 0, Math.PI * 2); ctx.fill();
  const mt = P.mt != null && !P.dead, st = P.dead || mt ? 'idle' : P.st, f = frameOf(st === 'walk' ? PA_WALK2 : PA[st], P.eat || mt ? 0 : P.t), r = ROWS.indexOf(P.dir);
  if (P.dead) ctx.globalAlpha = Math.max(.2, 1 - P.dead); else if (P.fantasma) { ctx.globalAlpha = .5 + .1 * Math.sin(gt * 4); ctx.filter = 'grayscale(.6) brightness(1.4)'; }
  let hy = 0;
  if (mt) {   // cavalo por baixo; o herói vai sentado na sela
    const gf = Math.floor(P.t * 10) % 8, mf = P.st === 'walk' ? 1 + gf : 0; hy = P.st === 'walk' ? [0, 1, 1, 0, 0, 1, 1, 0][gf] : 0;   // passada em 8 quadros com as poses inteiras do dono (sem recorte)
    drawMt(P.mt, mf, r, x, y + 4);   // 1,5x: cavalo maior que quem anda a pé
  }
  if (!P.dead && !P.fantasma && SV.skin !== 'padrao') ctx.filter = skinFiltro() || 'none';
  { const SH = st === 'attack' && P.anim && (P.anim === 'pisao' || XAM || IM.attack === IM.attack0 || visExtra()) && IM[P.anim + '0'] && IM[P.anim + '0'].width ? IM[P.anim + '0'] : IM[st], c = celOf(SH); ctx.drawImage(SH, f * c, r * c, c, c, Math.round(x - c / 2), Math.round(y - c / 2 - (mt ? 2 : 0) - hy), c, c); }
  ctx.globalAlpha = 1; ctx.filter = 'none';
  if (SV.titulo && !P.dead) txt('<' + SV.titulo + '>', Math.round(x), Math.round(y - 50 - (mt ? 14 : 0)), '#ffd84a', 'center', 8);
  if (P.escudo) {   // escudo de energia na frente da paladina
    const [fx, fy] = FWDV[P.escudo.dir], ex = x + fx * 30, ey = y - 8 + fy * 26, a0 = Math.atan2(fy, fx), pul = .55 + .2 * Math.sin(gt * 10);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = pul;
    ctx.strokeStyle = '#ffe08a'; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(x, y - 8, 32, a0 - 1, a0 + 1); ctx.stroke();
    ctx.strokeStyle = '#fffbe8'; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(x, y - 8, 32, a0 - .9, a0 + .9); ctx.stroke();
    ctx.globalAlpha = pul * .35; ctx.fillStyle = '#ffd35a'; ctx.beginPath(); ctx.moveTo(x, y - 8); ctx.arc(x, y - 8, 32, a0 - 1, a0 + 1); ctx.fill(); ctx.restore();
  }
  if (P.eat) icon(P.eat.ic, x - 8, y - 52 + Math.sin(gt * 4) * 2, 16);
}
// purple aura that hugs the monster's silhouette (elites and rares): built once per sprite sheet
const GLOW = {};
function glowSheet(key, img) {
  if (GLOW[key] !== undefined) return GLOW[key];
  if (!img || !img.complete || !img.width) return null;
  const w = img.width, h = img.height, c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d'); g.drawImage(img, 0, 0);
  const src = g.getImageData(0, 0, w, h), d = src.data, A = new Uint8Array(w * h);
  for (let i = 0; i < w * h; i++) A[i] = d[i * 4 + 3] > 40 ? 1 : 0;
  const dil = (M) => { const o = new Uint8Array(M); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = y * w + x; if (M[i]) continue;
    if ((x > 0 && M[i - 1]) || (x < w - 1 && M[i + 1]) || (y > 0 && M[i - w]) || (y < h - 1 && M[i + w])) o[i] = 1; } return o; };
  const d1 = dil(A), d2 = dil(d1), d3 = dil(d2);
  for (let i = 0; i < w * h; i++) {
    const k = i * 4;
    if (A[i]) { d[k + 3] = 0; continue; }
    if (d2[i]) { d[k] = 214; d[k + 1] = 140; d[k + 2] = 255; d[k + 3] = d1[i] ? 255 : 200; }
    else if (d3[i]) { d[k] = 140; d[k + 1] = 60; d[k + 2] = 220; d[k + 3] = 110; }
    else d[k + 3] = 0;
  }
  g.putImageData(src, 0, 0); GLOW[key] = c; return c;
}
function drawAura(m, x, y, D, sx0, sy0, C) {
  if (!m.elite && !m.rare) return;
  const gl = glowSheet(D.img, IM[D.img]); if (!gl) return;
  const pulse = (Math.sin(gt * 4 + (m.sx || 0)) + 1) / 2;
  ctx.globalAlpha = .55 + .45 * pulse; ctx.drawImage(gl, sx0, sy0, C, C, x, y, C, C); ctx.globalAlpha = 1;
}
// passada de perna (dono, dez/2026): NPCs e inimigos bípedes ganham os dois pés alternando por baixo do corpo, como os heróis
const PES_DIR = { down: [0, 1], up: [0, -1], left: [-1, 0], right: [1, 0] };
function drawPes(x, y, dir, ph, s, cor, R) {   // x,y = centro do corpo; s = escala do pé; R = quanto o pé sai do corpo; cor = [bota, cano]
  const [fx, fy] = PES_DIR[dir] || [0, 1], px = -fy, py = fx, lat = 4 * s, ang = Math.atan2(fy, fx);
  for (const k of [-1, 1]) {
    const st = Math.sin(ph) * k, a = st * R + 1.5 * s, X = x + px * lat * k + fx * a, Y = y + py * lat * k + fy * a + (st > 0 ? -1 : 0);
    ctx.save(); ctx.translate(Math.round(X), Math.round(Y)); ctx.rotate(ang - Math.PI / 2);
    const w = Math.max(3, Math.round(4 * s)), h = Math.max(4, Math.round(6 * s));
    ctx.fillStyle = '#1a1014'; ctx.fillRect(-w / 2 - 1, -h / 2 - 1, w + 2, h + 2);
    ctx.fillStyle = cor[0]; ctx.fillRect(-w / 2, -h / 2 + 1, w, h - 1); ctx.fillStyle = cor[1]; ctx.fillRect(-w / 2, -h / 2 - 0, w, Math.max(1, Math.round(h * .3)));
    ctx.restore();
  }
}
const BIPEDE = /^(bd_|salteador|brutamontes|esqueleto|golem|yeti|hs_(cultista|iniciado|oraculo|draconato|cavaleiro|arauto|guardiao)|rd_(cultista|oraculo|draconato|guardiao)|dg_kobold|av_cacador|kobold|cultista|bandido|boss_rei_vorath|rare_yeti|dg_esqueleto|av_salteador|av_bandido|av_cultista|av_guarda)/;
function pesMob(D, k) { if (D._bip === undefined) D._bip = BIPEDE.test(k) || BIPEDE.test(D.img ? D.img.replace(/^mob_/, '') : '') || !!D.bipede; return D._bip; }
function corPes(k) { return /esqueleto/.test(k) ? ['#d8d0bc', '#f0ead8'] : /golem/.test(k) ? ['#6a6a74', '#8a8a94'] : /kobold/.test(k) ? ['#6a4a2a', '#8a6a3a'] : /draconato|dragon/.test(k) ? ['#3a5a3a', '#5a7a4a'] : ['#4a3020', '#6a4428']; }
function drawMob(m, cx, cy) {
  const D = MOBS[m.k], A = MA[m.st], ri = ROWS.indexOf(m.dir), C = D.cell, img = IM[D.img];
  let f = Math.floor(m.t * A.fps); f = m.st === 'attack' ? Math.min(f, A.n - 1) : f % A.n;
  const c = m.cast, jk = c && c.pulou ? Math.min(1, c.jt / .42) : 0, jy = jk ? Math.sin(jk * Math.PI) * 70 : c && c.k === 'pulo' ? Math.min(1, c.t / c.dur) * 6 : 0;   // agacha na carga e salta no fim
  const tre = c && !c.pulou && !c.dash && c.t > c.dur * .6 ? rnd(-1.5, 1.5) : 0;
  const ES = D.esc || 1, CS = Math.round(C * ES), sx = Math.round(m.x - cx), sy = Math.round(m.y - cy), x = sx - CS / 2 + tre, y = sy - CS / 2 - (jk ? jy : -jy);
  ctx.fillStyle = 'rgba(30,18,10,.25)'; ctx.beginPath(); ctx.ellipse(sx + 3, sy + 5, D.r * 1.4 * (1 - jk * .35), D.r * (1 - jk * .35), 0, 0, Math.PI * 2); ctx.fill();
  if (m.dead) ctx.globalAlpha = Math.max(0, 1 - m.dead / .6);
  if (m.st === 'walk' && !m.dead && !jk && pesMob(D, m.k)) drawPes(sx, sy - 2, m.dir, m.t * 8, Math.max(1.1, D.r / 10) * ES, corPes(m.k), D.r * 1.6 * ES);
  ctx.drawImage(img, f * C, (A.row + ri) * C, C, C, x, y, CS, CS);
  if (m.stun > 0 && !m.dead) { ctx.fillStyle = '#ffe070'; for (let k = 0; k < 3; k++) { const a = gt * 5 + k * 2.094, px = sx + Math.cos(a) * 14, py = sy - D.r - 14 + Math.sin(a) * 4; ctx.beginPath(); for (let j = 0; j < 10; j++) { const rr = j % 2 ? 1.6 : 4, aa = j * .628; ctx.lineTo(px + Math.cos(aa) * rr, py + Math.sin(aa) * rr); } ctx.fill(); } }
  if (!m.dead && ES === 1) drawAura(m, x, y, D, f * C, (A.row + ri) * C, C);
  if (m.flash > 0) { ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = .7; ctx.drawImage(img, f * C, (A.row + ri) * C, C, C, x, y, CS, CS); }
  ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1;
  if (!m.dead && (m.show > 0 || m.agg || D.boss || m.rare || m.elite)) {
    const w = D.world ? 80 : D.boss || m.rare ? 48 : 30, bx = sx - w / 2, by = sy - D.r - (D.world ? 40 : 16);
    bar(bx, by, w, 3, m.hp / m.mhp, m.evade ? '#9a93a8' : '#d8463c');
    const tag = D.world ? ' · Chefe de Mundo' : D.boss ? ' · Chefe' : m.rare ? ' · Raro' : m.elite ? ' · Elite' : '';
    txt(`${D.n} · Nv ${m.lv}${tag}`, sx, by - 3, D.world ? '#ff9a3a' : m.rare ? '#dfe6ff' : m.elite ? '#d49cff' : diffColor(m.lv), 'center', 8);
    if (c && !c.pulou && !c.dash) { const cw = 70, cyb = by - 22; ctx.fillStyle = 'rgba(10,6,4,.75)'; ctx.fillRect(sx - cw / 2 - 1, cyb - 1, cw + 2, 7); ctx.fillStyle = '#ffb02a'; ctx.fillRect(sx - cw / 2, cyb, cw * Math.min(1, c.t / c.dur), 5); txt(c.n, sx, cyb - 3, '#ffd27a', 'center', 8); }
  }
}
function drawNpc(n, cx, cy, t, ghost) {   // ghost: see-through redraw under roofs (sprite only)
  const N = NPCS[n.id], x = Math.round(n.x - cx), y = Math.round(n.y - cy);
  if (n.say && !ghost) sayList.push({ x, y: y - (N ? 44 : 30), s: n.say });
  if (n.gryph && !ghost) { const gx = Math.round(n.gryph[0] - cx), gy = Math.round(n.gryph[1] - cy); ctx.fillStyle = 'rgba(30,18,10,.25)'; ctx.beginPath(); ctx.ellipse(gx + 4, gy + 9, 33, 50, 0, 0, 7); ctx.fill(); ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high'; ctx.drawImage(voaImg(R.id), 0, 0, 320, 320, gx - 120, gy - 120, 240, 240); ctx.imageSmoothingEnabled = false; }
  if (n.horses && !ghost) for (const h of n.horses) { const hx = Math.round(h[0] - cx), hy = Math.round(h[1] - cy), fr = 0;   // cavalo amarrado parado
    ctx.fillStyle = 'rgba(30,18,10,.25)'; ctx.beginPath(); ctx.ellipse(hx - 8, hy + 4, 46, 15, 0, 0, 7); ctx.fill();
    drawMt(h[2], fr, h[3] || 1, hx, hy); }
  if (!ghost) { ctx.fillStyle = 'rgba(30,18,10,.25)'; ctx.beginPath(); ctx.ellipse(x + 2, y + 4, 13, 10, 0, 0, Math.PI * 2); ctx.fill(); }
  const MT = n.id.startsWith('mt_'), S = MT ? MOUNT_SHEET : NPC_SHEET, C2 = S.cell, k = S.ids[n.id] ?? 0, row = { down: 0, left: 1, right: 2, up: 3 }[n.dir || 'down'];
  const fr = n.moving ? 2 + Math.floor(n.an * 7) % 4 : (Math.floor(t * 1.5 + (n.x % 7)) % 2);
  const DS = MT ? Math.round(C2 * 1.25) : Math.round(C2 * ((S.sc && S.sc[k]) || S.scBase || 1));   // todos do tamanho do herói; só os Gor um pouco maiores (S.sc, dono dez/2026)   // montado um pouco maior; soldado a pé no tamanho dos outros NPCs (dono, dez/2026)
  const HK = /^(aldric|seraphine|lyssa|thorgar|teodora|livia)_/.exec(n.id), HI = (HK && aliImg(HK[1])) || (n.hs && folhaHeroi(n.hs));   // heróis da história usam a folha própria deles também como NPC
  if (HI && HI.idle.complete && HI.idle.width) { const c = celOf(HI.idle), I = n.moving && HI.walk.width ? HI.walk : HI.idle, f = n.moving ? Math.floor(n.an * 12) % 12 : Math.floor(t * 6) % 6;
    ctx.drawImage(I, f * c, row * c, c, c, x - c / 2, y - c / 2, c, c); }
  else { if (n.moving && !MT && !ghost) drawPes(x, y - 4, n.dir || 'down', n.an * 9, DS / 110, ['#5a3a24', '#7a5232'], 15 * DS / 110);
    ctx.drawImage(MT ? IM.mounts : IM.npcs, (k % S.per) * C2 * 6 + fr * C2, Math.floor(k / S.per) * C2 * 4 + row * C2, C2, C2, x - DS / 2, y - DS / 2 - 4, DS, DS); }
  if (!N || ghost) return;
  txt(N.n, x, y - 34, '#7fe07f', 'center', 8);
  const mk = npcMark(n.id);
  if (mk && !n.cit) { const bob = Math.round(Math.sin(t * 4) * 2); txt(mk === 'avail' ? '!' : '?', x, y - 44 + bob, mk === 'prog' ? '#9a93a8' : npcEsp(n.id) || '#ffd23a', 'center', 16); }
  else if (N.flight || N.inn || N.shop || N.ship) txt(N.flight ? '🦅' : N.inn ? '🏠' : N.ship ? '⛵' : '🪙', x, y - 44, '#fff', 'center', 9, false);
}

// ---------------------------------------------------------------- day / night
function dayLight() {
  if (R && R.dg) return { a: .6, tint: null };   // dungeon: sempre escuro, só tochas, lanternas e magia iluminam
  const c = clock;
  if (c < .45) return { a: 0, tint: null };
  if (c < .55) { const k = (c - .45) / .1; return { a: .5 * k, tint: `rgba(255,120,40,${.12 * (1 - Math.abs(k - .5) * 2)})` }; }
  if (c < .9) return { a: .5, tint: null };
  const k = (c - .9) / .1; return { a: .5 * (1 - k), tint: `rgba(255,170,90,${.1 * (1 - Math.abs(k - .5) * 2)})` };
}
// ---------------------------------------------------------------- night lighting (pixelcore-style: stepped light bands, coloured glow, flicker)
const LBANDS = [[0, 1], [.34, 1], [.34, .7], [.6, .7], [.6, .38], [.84, .38], [.84, .12], [.97, .12], [.97, 0], [1, 0]];
function bandGrad(g, x, y, r, rgb, a) {
  const gr = g.createRadialGradient(x, y, 0, x, y, r);
  for (const [o, k] of LBANDS) gr.addColorStop(o, `rgba(${rgb[0]},${rgb[1]},${rgb[2]},${(k * a).toFixed(3)})`);
  return gr;
}
const ELEM_RGB = { fogo: [255, 120, 40], agua: [80, 170, 255], veneno: [130, 240, 80], raio: [170, 200, 255] };
function nightLights(cx, cy) {
  const out = [], push = (x, y, r, c, s, fl) => { if (x + r < cx || y + r < cy || x - r > cx + VW || y - r > cy + VH) return; out.push([x, y, r, c, s, fl]); };
  for (const l of (window.LIGHTS && LIGHTS[R.id]) || []) push(l[0], l[1], l[2], l[3], 1, l[4]);
  for (const l of R.luzes || []) push(l[0], l[1], l[2], l[3], 1, l[4]);
  if (R.id === 'rakkgor') push(2640, 1395, 260, [255, 140, 50], 1.2, 1); else if (R.statue) push(R.statue[0], R.statue[1] + 14, 140, [90, 150, 255], 1, 1);   // Rakk'Gor: luz da fogueira do clã
  push(P.x, P.y, 84, null, .6, 0);
  if (fxs.some(f => f.kind === 'bub')) push(P.x, P.y, 140, [255, 226, 130], 1, 0);
  if (P.fsh) push(P.x, P.y, 130, [255, 140, 60], 1, 1);
  for (const s of shots) if (s.kind !== 'arrow') push(s.x, s.y, s.kind === 'fball' ? 120 : 70, s.kind === 'gold' ? [255, 220, 90] : s.kind === 'net' || DRU ? [140, 240, 120] : ARC ? [190, 110, 255] : [255, 150, 70], 1, 1);
  for (const g of grounds) push(g.x, g.y, 130, [255, 214, 110], 1, 1);
  for (const f of fxs) {
    if (f.kind === 'ham' && f.landed) push(f.x, f.y, 170, [255, 236, 160], Math.max(0, 1 - f.t * 1.5), 0);
    if (f.kind === 'blast') push(f.x, f.y, f.r * 1.8, ELEM_RGB.fogo && hexRgb(f.c), Math.max(0, 1 - f.t * 2), 0);
    if (f.kind === 'zap') push(f.x, f.y, 70, [255, 244, 170], Math.max(0, 1 - f.t * 3), 0);
  }
  for (const z of teles) if (z.t > 0) push(z.x, z.y, z.r * 1.3, ELEM_RGB[MOB_ELEM[z.m.k]] || [255, 120, 60], .5 + .3 * Math.sin(gt * 18), 0);
  for (const m of mobs) { if (m.dead) continue; const D = MOBS[m.k], el = MOB_ELEM[m.k];
    if (D.world) push(m.x, m.y, D.r * 3.2, ELEM_RGB[el] || [255, 140, 60], 1, 1);
    else if (el === 'fogo' || el === 'raio') push(m.x, m.y, D.r * 2.4, ELEM_RGB[el], .8, el === 'fogo' ? 1 : 0);
    else if (m.elite || m.rare) push(m.x, m.y, D.r * 2, [190, 110, 255], .55, 0); }
  for (const n of nodes) if (n.gone <= 0 && (n.sid || n.pg || n.item === 'cristal')) push(n.x, n.y, 46, n.pg ? [255, 220, 140] : n.sid ? (n.item === 'tabua' ? [255, 110, 80] : [130, 255, 120]) : [110, 200, 255], .8, 0);
  for (const n of npcs) if (Math.abs(n.x - P.x) < VW && Math.abs(n.y - P.y) < VH) push(n.x, n.y, 44, null, .35, 0);
  return out;
}
function hexRgb(h) { if (!h || h[0] !== '#') return [255, 200, 120]; const v = parseInt(h.slice(1), 16); return [v >> 16 & 255, v >> 8 & 255, v & 255]; }
function drawCollisionDebug(cx, cy) {
  prepRegion(R); ctx.fillStyle = 'rgba(255,40,60,.35)'; ctx.strokeStyle = 'rgba(255,60,80,.9)'; ctx.lineWidth = 1;
  if (R.mask) { const C = R.mask.cell; for (let y = Math.floor(cy / C); y <= Math.floor((cy + VH) / C); y++) for (let x = Math.floor(cx / C); x <= Math.floor((cx + VW) / C); x++) if (maskAt(R, x * C + 1, y * C + 1)) ctx.fillRect(x * C - cx, y * C - cy, C, C); }
  for (const c of R.cols) { if (c[0] === 'r') { ctx.fillRect(c[1] - cx, c[2] - cy, c[3], c[4]); } else { if (c[0] + c[2] < cx || c[0] - c[2] > cx + VW || c[1] + c[2] < cy || c[1] - c[2] > cy + VH) continue; ctx.beginPath(); ctx.arc(c[0] - cx, c[1] - cy, c[2], 0, 7); ctx.fill(); ctx.stroke(); } }
  ctx.strokeStyle = '#7fe07f'; ctx.beginPath(); ctx.arc(P.x - cx, P.y - cy, 12, 0, 7); ctx.stroke();
}
function renderNight(cx, cy) {
  const L = dayLight(); if (L.tint) { ctx.fillStyle = L.tint; ctx.fillRect(0, 0, VW, VH); }
  if (L.a <= 0) return;
  const D = L.a, lights = nightLights(cx, cy);
  sctx.globalCompositeOperation = 'source-over'; sctx.clearRect(0, 0, VW, VH);
  sctx.fillStyle = `rgba(6,10,34,${D})`; sctx.fillRect(0, 0, VW, VH);
  sctx.globalCompositeOperation = 'destination-out';
  const fl = (l) => l[5] ? 1 + .05 * Math.sin(gt * 13 + l[0]) + .035 * Math.sin(gt * 7.3 + l[1]) : 1;
  for (const l of lights) { const x = Math.round(l[0] - cx), y = Math.round(l[1] - cy), r = l[2] * .75 * fl(l);
    sctx.fillStyle = bandGrad(sctx, x, y, r, [0, 0, 0], Math.min(1, l[4]) * .8); sctx.beginPath(); sctx.arc(x, y, r, 0, 7); sctx.fill(); }
  ctx.drawImage(shade, 0, 0);
  // coloured glow on top (additive) — the warm/cold colour of every light spills over the ground
  ctx.globalCompositeOperation = 'lighter';
  for (const l of lights) { if (!l[3]) continue; const x = Math.round(l[0] - cx), y = Math.round(l[1] - cy), r = l[2] * .6 * fl(l);
    ctx.fillStyle = bandGrad(ctx, x, y, r, l[3], .07 * l[4]); ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); }
  ctx.globalCompositeOperation = 'source-over';
}

// ---------------------------------------------------------------- render
let gt = 0;
function render() {
  ctx.fillStyle = '#1a1426'; ctx.fillRect(0, 0, VW, VH);
  if (!WORLD || loadedN < toLoad || !R) { hudFrame(); txt('Carregando Aldren… ' + loadedN + '/' + toLoad, VW / 2, VH / 2, '#fbe4a0', 'center', 12); return; }
  if (flight || sail) { hudFrame(); return flight ? renderFlight() : renderSail(); }
  const tr = tremor > 0 ? tremor * 9 : 0, cx = Math.round(Math.max(0, Math.min(R.w - VW, P.x - VW / 2)) + (tr ? rnd(-tr, tr) : 0)), cy = Math.round(Math.max(0, Math.min(R.h - VH, P.y - VH / 2)) + (tr ? rnd(-tr, tr) : 0));
  drawRegionView(R.id, cx, cy, VW, VH, 0, 0); drawWater(cx, cy); if (Math.floor(gt * 2) !== Math.floor((gt - .016) * 2)) prefetchAround(R.id, P.x, P.y);
  if (R.id === 'rakkgor') { ctx.save(); ctx.filter = 'hue-rotate(170deg) saturate(1.6) brightness(1.15)'; for (let k = 0; k < 3; k++) ctx.drawImage(IM.flame, ((Math.floor(gt * 8) + k) % 4) * 24, 0, 24, 32, 2640 - cx - 15 + (k - 1) * 14, 1395 - cy - 30 + (k === 1 ? -6 : 0), 30, 40); ctx.restore(); }   // chamas vivas na fogueira do clã
  if (R.statue && !R.plan) ctx.drawImage(IM.flame, (Math.floor(gt * 8) % 4) * 24, 0, 24, 32, R.statue[0] - cx - 12, R.statue[1] - cy + 6, 24, 32);
  for (const l of R.labels || []) txt(l.t, l.x - cx, l.y - cy, '#fbe4a0', 'center', 8);
  const gs = grSize();
  for (const g of grounds) {
    const f = Math.floor(g.t * 8) % 8; const gd = g.dur || GRB.dur; ctx.globalAlpha = g.t > gd - .6 ? Math.max(0, (gd - g.t) / .6) : Math.min(1, g.t * 4);
    const sz = Math.round(192 * gs); ctx.drawImage(IM.gnd, f * 192, 0, 192, 192, Math.round(g.x - cx - sz / 2), Math.round(g.y - cy - sz / 2), sz, sz); ctx.globalAlpha = 1;
  }
  for (const n of nodes) {
    if (n.gone > 0) continue; const img = IM[n.item];
    if (n.item === 'rede') ctx.drawImage(img, Math.round(n.x - cx - 14), Math.round(n.y - cy - 12));
    else ctx.drawImage(img, (Math.floor(gt * 2) % 2) * 24, 0, 24, 24, Math.round(n.x - cx - 12), Math.round(n.y - cy - 12), 24, 24);
    if ((n.sid || needsItem(n.item)) && Math.floor(gt * 3) % 2) { ctx.fillStyle = '#fff'; ctx.fillRect(Math.round(n.x - cx + 8), Math.round(n.y - cy - 12), 2, 2); }
  }
  drawCasts(cx, cy);
  for (const z of teles) {
    if (z.t < 0) continue; const k = Math.min(1, z.t / z.dur), c = ELEM[MOB_ELEM[z.m.k]].c, x = Math.round(z.x - cx), y = Math.round(z.y - cy), pulse = .5 + .5 * Math.sin(gt * 18);
    ctx.globalAlpha = .22 + .12 * pulse; ctx.fillStyle = c; ctx.beginPath(); ctx.ellipse(x, y, z.r, z.r * .8, 0, 0, 7); ctx.fill();
    ctx.globalAlpha = .55; ctx.beginPath(); ctx.ellipse(x, y, z.r * k, z.r * .8 * k, 0, 0, 7); ctx.fill();
    ctx.globalAlpha = 1; ctx.strokeStyle = c; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(x, y, z.r, z.r * .8, 0, 0, 7); ctx.stroke();
  }
  drawHsProps(cx, cy); drawPdProps(cx, cy); drawTotemChao(cx, cy); drawChaoFx(cx, cy);
  const ents = [];
  for (const m of mobs) if ((!m.dead || m.dead < .6) && Math.abs(m.x - P.x) < VW && Math.abs(m.y - P.y) < VH) ents.push({ y: m.y - (MOBS[m.k].world ? 70 : 0), d: () => drawMob(m, cx, cy) });
  sayList.length = 0;
  for (const o of [P, ...mobs]) if (o.fala && typeof o.fala === 'object') { if (!conversando) o.fala.t -= 1 / 60; if (o.fala.t <= 0 || o.dead) { o.fala = null; continue; } sayList.push({ x: Math.round(o.x - cx), y: Math.round(o.y - cy) - (o === P ? 46 : MOBS[o.k].r + 52), s: o.fala }); }
  for (const n of npcs) if (Math.abs(n.x - P.x) < VW && Math.abs(n.y - P.y) < VH) ents.push({ y: n.y, d: () => drawNpc(n, cx, cy, gt) });
  for (const p of portais) ents.push({ y: p.y - 40, d: () => drawPortal(p, cx, cy) });
  if (anjo && !anjo.cidade) ents.push({ y: anjo.y, d: () => drawAnjo(cx, cy) });
  if (SV.corpo && SV.corpo.region === R.id) ents.push({ y: SV.corpo.y - 30, d: () => drawCorpo(cx, cy) });
  for (const b of bichos) if (Math.abs(b.x - P.x) < VW && Math.abs(b.y - P.y) < VH) ents.push({ y: b.y, d: () => drawBicho(b, cx, cy) });
  for (const b of pets) if (Math.abs(b.x - P.x) < VW && Math.abs(b.y - P.y) < VH) ents.push({ y: b.y, d: () => drawPet(b, cx, cy) });
  evEnts(ents, cx, cy);
  if (comp && comp.region === R.id) ents.push({ y: comp.y, d: () => drawNpc(comp, cx, cy, gt) });
  for (const p of plantas) ents.push({ y: p.y, d: () => drawPlanta(p, cx, cy) });
  for (const t of totens) ents.push({ y: t.y, d: () => drawTotem(t, cx, cy) });
  for (const A of ALI) ents.push({ y: A.y, d: () => { if (A.morto) ctx.globalAlpha = .45; if (!aliDraw(A, cx, cy)) drawNpc(A, cx, cy, gt); ctx.globalAlpha = 1; const x = Math.round(A.x - cx), y = Math.round(A.y - cy) - 58;
    ctx.fillStyle = 'rgba(0,0,0,.6)'; ctx.fillRect(x - 21, y - 1, 42, 6); ctx.fillStyle = A.papel === 'tanque' ? '#5fa0ff' : '#5fd05f'; ctx.fillRect(x - 20, y, Math.round(40 * Math.max(0, A.hp) / A.mhp), 4);
    if (A.morto) txt('caído', x, y - 4, '#ff8a7a', 'center', 8); } });
  if (escN && escN.region === R.id) ents.push({ y: escN.y, d: () => { drawNpc(escN, cx, cy, gt); const x = Math.round(escN.x - cx), y = Math.round(escN.y - cy) - 58;
    ctx.fillStyle = 'rgba(0,0,0,.6)'; ctx.fillRect(x - 21, y - 1, 42, 6); ctx.fillStyle = escN.hp / escN.mhp > .35 ? '#5fd05f' : '#ff5a4a'; ctx.fillRect(x - 20, y, Math.round(40 * Math.max(0, escN.hp) / escN.mhp), 4); } });
  if (vig && vig.region === R.id) ents.push({ y: vig.y - 999, d: () => { const x = Math.round(vig.x - cx), y = Math.round(vig.y - cy), o = vig.q.obj, t = (SV.quests[vig.q.id] || {}).t || 0;
    ctx.strokeStyle = 'rgba(255,216,74,.55)'; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(x, y, VIG_R, VIG_R * .75, 0, 0, 7); ctx.stroke();
    ctx.strokeStyle = '#ffd84a'; ctx.lineWidth = 4; ctx.beginPath(); ctx.ellipse(x, y, VIG_R, VIG_R * .75, 0, -1.57, -1.57 + 6.283 * Math.min(1, t / o.seg)); ctx.stroke();
    txt(`Vigília ${Math.floor(t)}/${o.seg}s`, x, y - VIG_R * .75 - 10, '#ffe58a', 'center', 10); } });
  for (const pi of avPistas()) ents.push({ y: pi.y, d: () => avDesenhaPista(pi, cx, cy) });
  ents.push({ y: P.y, d: () => drawPlayer(P.x - cx, P.y - cy) });
  PFXJ.draw(ctx, cx, cy, 'back');
  ents.sort((a, b) => a.y - b.y).forEach(e => e.d());
  if (P.fsh) drawFireShield(P.x - cx, P.y - cy);
  for (const s of shots) drawShot(s, cx, cy);
  PFXJ.draw(ctx, cx, cy, 'front');
  for (const m of mobs) if (m.root > 0 && !m.dead) drawNetOn(m, cx, cy);
  const CARM = SAC && carmesim();   // skin Sacerdotisa Carmesim: a luz dela fica carmesim (cor da pedra do cajado)
  for (const f of fxs) { const CR = CARM && !f.verde && (f.kind === 'raioluz' || f.kind === 'luzinha' || f.kind === 'clarao' || (f.kind === 'conefx' && f.sac)), cc = (o, r) => CR ? r : o;
    if (f.kind === 'corteluz') {   // corte no chão: uma linha reta e longa de luz sagrada à frente, com brilho em volta, que vai sumindo
      const x0 = f.x - cx, y0 = f.y - cy + 8, L = 230, a = f.t < .12 ? 0 : Math.max(0, 1 - Math.max(0, f.t - .35) / .55);
      ctx.save();
      if (f.t < .14) { ctx.globalCompositeOperation = 'lighter'; ctx.fillStyle = '#fff6c8'; ctx.fillRect(Math.round(x0 - 3), Math.round(y0 - 8 - 60 * f.t / .12), 6, Math.round(60 * f.t / .12)); }   // espada erguendo
      if (a > 0) {
        const x1 = x0 + f.fx * L, y1 = y0 + f.fy * L;
        ctx.globalAlpha = a * .55; ctx.strokeStyle = '#2a1a08'; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(x0 + f.fx * 14, y0 + f.fy * 14); ctx.lineTo(x1, y1); ctx.stroke();   // risco no chão
        ctx.globalCompositeOperation = 'lighter';
        for (const [w, c, al] of [[34, '#ffb84a', .18], [20, '#ffd76a', .3], [10, '#fff0b0', .6], [3, '#ffffff', 1]]) {
          ctx.globalAlpha = a * al; ctx.strokeStyle = c; ctx.lineWidth = w * (1 + .15 * Math.sin(gt * 30)); ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(x0 + f.fx * 14, y0 + f.fy * 14); ctx.lineTo(x1, y1); ctx.stroke(); }
        ctx.globalAlpha = a; ctx.fillStyle = '#fffbe0';   // faíscas subindo ao longo da linha
        for (let i = 0; i < 14; i++) { const k = (i * 37 % 100) / 100, px_ = x0 + f.fx * (20 + k * (L - 20)) + (f.fy ? (i % 2 ? 1 : -1) * (6 + i % 5) : 0), py_ = y0 + f.fy * (20 + k * (L - 20)) + (f.fx ? (i % 2 ? 1 : -1) * (6 + i % 5) : 0) - (f.t * 60 * (1 + i % 3)) % 30; ctx.fillRect(Math.round(px_), Math.round(py_), 2, 2); }
      }
      ctx.restore();
    }
    if (f.kind === 'ham') { const fr = Math.min(7, Math.floor(f.t * 14)); ctx.drawImage(IM.ham, fr * 192, 0, 192, 192, Math.round(f.x - cx - 96), Math.round(f.y - cy - 96), 192, 192); }
    if (f.kind === 'bub') { let fr; if (f.end) fr = 12 + Math.min(3, Math.floor(f.end * 12)); else if (f.t < 4 / 14) fr = Math.floor(f.t * 14); else fr = 4 + Math.floor(f.t * 10) % 8; ctx.drawImage(IM.bub, fr * 128, 0, 128, 128, Math.round(P.x - cx - 64), Math.round(P.y - cy - 64), 128, 128); }
    if (f.kind === 'lvl') { ctx.globalAlpha = 1 - f.t / 1.4; ctx.fillStyle = '#fff4c0'; ctx.fillRect(Math.round(P.x - cx - 14), 0, 28, Math.round(P.y - cy)); ctx.globalAlpha = 1; txt('NÍVEL ' + SV.lvl + '!', Math.round(P.x - cx), Math.round(P.y - cy - 56 - f.t * 10), '#ffd23a', 'center', 12); }
    if (f.kind === 'loot') { ctx.globalAlpha = Math.max(0, 1 - f.t / 1.2); ctx.fillStyle = f.c; ctx.fillRect(Math.round(f.x - cx - 6), Math.round(f.y - cy - 60), 12, 60); ctx.globalAlpha = 1; }
    if (f.kind === 'relampago') drawRelampago(f, cx, cy);
    if (f.kind === 'raioluz') {   // feixe dourado do cajado até o alvo: cresce rápido e some
      const k = Math.min(1, f.t / .08), a = Math.max(0, 1 - Math.max(0, f.t - .08) / .22), x0 = f.x0 - cx, y0 = f.y0 - cy, x1 = x0 + (f.x1 - f.x0) * k, y1 = y0 + (f.y1 - f.y0) * k;
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
      ctx.globalAlpha = .5 * a; ctx.strokeStyle = f.verde ? '#3fd030' : cc('#ffb820', '#d01030'); ctx.lineWidth = 7; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
      ctx.globalAlpha = a; ctx.strokeStyle = f.verde ? '#d8ffc8' : cc('#fff4c0', '#ff8a96'); ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
      ctx.fillStyle = cc('#fffbe0', '#ffd0d6'); ctx.beginPath(); ctx.arc(x0, y0, 4 * a, 0, 7); ctx.fill(); ctx.restore(); }
    if (f.kind === 'luzinha') {   // luz dourada sobre o alvo: coluna fina que desce + estrela que abre e some
      const k = f.t / .5, x = Math.round(f.x - cx), y = Math.round(f.y - cy - 12), s = f.big ? 1.4 : 1; ctx.save(); ctx.globalCompositeOperation = 'lighter';
      ctx.globalAlpha = Math.max(0, 1 - k); ctx.fillStyle = cc('#ffd84a', '#e8203c'); ctx.beginPath(); ctx.arc(x, y, (6 + 10 * k) * s, 0, 7); ctx.fill();
      ctx.fillStyle = cc('#fffbe0', '#ffd0d6'); ctx.beginPath(); ctx.arc(x, y, (4 - 3 * k) * s, 0, 7); ctx.fill();
      ctx.strokeStyle = cc('#fff4c0', '#ff8a96'); ctx.lineWidth = 2; const L = (10 + 18 * k) * s; for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2 + k; ctx.beginPath(); ctx.moveTo(x + Math.cos(a) * L * .3, y + Math.sin(a) * L * .3); ctx.lineTo(x + Math.cos(a) * L, y + Math.sin(a) * L); ctx.stroke(); }
      ctx.restore(); }
    if (f.kind === 'clarao' && f.verde) {   // Clarão Verde da druida: só um círculo de luz verde que se abre em volta dela
      const k = f.t / .7, x = Math.round(f.x - cx), y = Math.round(f.y - cy) - 6, rr = 18 + 46 * k; ctx.save(); ctx.globalCompositeOperation = 'lighter';
      ctx.globalAlpha = .45 * (1 - k); ctx.fillStyle = '#8cff7a'; ctx.beginPath(); ctx.arc(x, y, rr, 0, 7); ctx.fill();
      ctx.globalAlpha = 1 - k; ctx.strokeStyle = '#4fe040'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(x, y, rr + 6, 0, 7); ctx.stroke(); ctx.restore(); }
    else if (f.kind === 'clarao') {   // clarão de cura: anel de luz que se abre em volta dela + raios subindo
      const k = f.t / .7, x = Math.round(f.x - cx), y = Math.round(f.y - cy); ctx.save(); ctx.globalCompositeOperation = 'lighter'; if (f.verde) ctx.filter = 'hue-rotate(70deg) saturate(1.4)';
      ctx.globalAlpha = .55 * (1 - k); ctx.fillStyle = cc('#fff0b0', '#ff5068'); ctx.beginPath(); ctx.ellipse(x, y, 20 + 70 * k, (20 + 70 * k) * .8, 0, 0, 7); ctx.fill();
      ctx.globalAlpha = 1 - k; ctx.strokeStyle = cc('#ffd84a', '#e8203c'); ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(x, y, 30 + 80 * k, (30 + 80 * k) * .8, 0, 0, 7); ctx.stroke();
      ctx.fillStyle = cc('#fff8d8', '#ffb0bc'); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, rr = 14 + 20 * k; ctx.fillRect(Math.round(x + Math.cos(a) * rr) - 1, Math.round(y + Math.sin(a) * rr * .8 - 40 * k) - 4, 2, 8); }
      ctx.restore(); }
    if (f.kind === 'conefx') { const k = f.t / .45; ctx.save(); if (f.sac) ctx.globalCompositeOperation = 'lighter'; ctx.translate(f.x - cx, f.y - cy); ctx.scale(1, .8); ctx.globalAlpha = .8 * (1 - k); ctx.fillStyle = f.cor || cc('#ffd9a0', '#e02844'); ctx.beginPath(); ctx.moveTo(0, 0); ctx.arc(0, 0, f.R * (.75 + .25 * k), f.ang - f.half, f.ang + f.half); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = cc('#fff4d8', '#ffa0ae'); ctx.lineWidth = 3; for (let i = 0; i < 5; i++) { const a = f.ang - f.half + f.half * 2 * (i + .5) / 5, r0 = f.R * (.3 + .6 * k); ctx.beginPath(); ctx.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); ctx.lineTo(Math.cos(a) * (r0 + 26), Math.sin(a) * (r0 + 26)); ctx.stroke(); } ctx.restore(); ctx.globalAlpha = 1; }
    if (f.kind === 'risco') { const k = f.t / .35, ux = Math.cos(f.ang), uy = Math.sin(f.ang) * .8; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = .7 * (1 - k); ctx.strokeStyle = f.c; ctx.lineWidth = 6 * (1 - k) + 1; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(f.x - cx, f.y - cy); ctx.lineTo(f.x - cx - ux * f.L, f.y - cy - uy * f.L); ctx.stroke(); ctx.restore(); }
    if (f.kind === 'orcpisao') {   // Pisão Gor visto de cima: onda de choque, rachaduras saindo do pé, poeira e pedrinhas
      const X = f.x - cx, Y = f.y - cy, k = Math.min(1, f.t / .3), fo = Math.max(0, 1 - f.t / 1.1);   // (rachaduras: drawChaoFx, no chão)
      if (!f.ped) f.ped = Array.from({ length: 16 }, () => ({ a: rnd(0, 6.283), v: rnd(.5, 1.1), s: rnd(2, 4) }));
      ctx.save(); ctx.globalAlpha = fo; ctx.lineCap = 'round';
      if (f.t < .45) { const r = f.R * (.15 + .9 * k), a1 = 1 - f.t / .45; ctx.globalAlpha = a1; ctx.strokeStyle = '#ffd08a'; ctx.lineWidth = 6 * a1 + 1; ctx.beginPath(); ctx.ellipse(X, Y, r, r * .8, 0, 0, 7); ctx.stroke();
        ctx.strokeStyle = '#7a4a20'; ctx.lineWidth = 3 * a1; ctx.beginPath(); ctx.ellipse(X, Y, r * .9, r * .72, 0, 0, 7); ctx.stroke();
        if (f.t < .12) { ctx.globalAlpha = 1 - f.t / .12; ctx.fillStyle = '#fff0c0'; ctx.beginPath(); ctx.ellipse(X, Y, 30, 24, 0, 0, 7); ctx.fill(); } }
      for (let j = 0; j < 12; j++) { const a = j / 12 * 6.283, r = f.R * (.5 + .55 * k), q = Math.max(0, 1 - f.t / .9); ctx.globalAlpha = q * .55; ctx.fillStyle = '#c9a77a';
        ctx.beginPath(); ctx.arc(X + Math.cos(a) * r, Y + Math.sin(a) * r * .8 - f.t * 14, 8 + 16 * f.t, 0, 7); ctx.fill(); }
      ctx.globalAlpha = fo; ctx.fillStyle = '#5a3a1e';
      for (const p of f.ped) { const r = f.R * p.v * Math.min(1, f.t / .5), h = Math.sin(Math.min(1, f.t / .6) * Math.PI) * 26 * p.v; ctx.fillRect(Math.round(X + Math.cos(p.a) * r), Math.round(Y + Math.sin(p.a) * r * .8 - h), p.s, p.s); }
      ctx.restore(); }
    if (f.kind === 'orcsede') {   // Golpe Sedento: meia-lua vermelha grande na frente do orc
      const X = f.x - cx, Y = f.y - cy, u = Math.min(1, f.t / .16), fo = Math.max(0, 1 - Math.max(0, f.t - .12) / .38), a0 = f.a - 1.45, a1 = a0 + 2.9 * u;
      ctx.save(); ctx.lineCap = 'round';
      for (const [w, cor, al] of [[22, '#3a0608', .55], [15, '#b3161c', .85], [7, '#ff5a4a', .95], [2.5, '#ffe0d0', 1]]) {
        ctx.globalAlpha = fo * al; ctx.strokeStyle = cor; ctx.lineWidth = w; ctx.beginPath(); ctx.ellipse(X, Y, 60, 48, 0, a0, a1); ctx.stroke(); }
      ctx.restore(); }
    if (f.kind === 'sangue') {   // gotas de vida voando do inimigo para o orc
      ctx.save();
      for (let j = 0; j < 6; j++) { const u = Math.max(0, Math.min(1, (f.t - j * .05) / .45)); if (u <= 0 || u >= 1) continue; const e = u * u * (3 - 2 * u), ox = Math.sin(j * 2.1) * 26 * Math.sin(u * Math.PI);
        const x = f.x0 + (P.x - f.x0) * e + ox, y = f.y0 + (P.y - 20 - f.y0) * e - Math.sin(u * Math.PI) * 30;
        ctx.globalAlpha = 1 - u * .3; ctx.fillStyle = '#5a0a0c'; ctx.beginPath(); ctx.arc(x - cx, y - cy, 5, 0, 7); ctx.fill(); ctx.fillStyle = '#ff4a3a'; ctx.beginPath(); ctx.arc(x - cx, y - cy, 3.4, 0, 7); ctx.fill(); ctx.fillStyle = '#ffd0c0'; ctx.fillRect(Math.round(x - cx - 1), Math.round(y - cy - 2), 2, 2); }
      ctx.restore(); }
    if (f.kind === 'pisao') { const k = Math.min(1, f.t / .25); ctx.globalAlpha = Math.max(0, 1 - f.t / .9); ctx.strokeStyle = '#4a2a10'; ctx.lineWidth = 3; for (let j = 0; j < 9; j++) { const a = j / 9 * 6.283 + .4; ctx.beginPath(); ctx.moveTo(f.x - cx, f.y - cy); let px = f.x - cx, py = f.y - cy; for (let q = 1; q <= 3; q++) { px += Math.cos(a + (q % 2 ? .25 : -.25)) * f.R * .3 * k; py += Math.sin(a + (q % 2 ? .25 : -.25)) * f.R * .26 * k; ctx.lineTo(px, py); } ctx.stroke(); } ctx.globalAlpha = 1; }
    if (f.kind === 'blast') { const k = f.t / .5; ctx.globalAlpha = 1 - k; ctx.fillStyle = f.c; ctx.beginPath(); ctx.ellipse(f.x - cx, f.y - cy, f.r * (.6 + .5 * k), f.r * .8 * (.6 + .5 * k), 0, 0, 7); ctx.fill(); ctx.fillStyle = '#fff8d0'; ctx.beginPath(); ctx.ellipse(f.x - cx, f.y - cy, f.r * .5 * (1 - k), f.r * .4 * (1 - k), 0, 0, 7); ctx.fill(); ctx.globalAlpha = 1; }
    if (f.kind === 'zap') { ctx.strokeStyle = '#fff4a0'; ctx.lineWidth = 2; ctx.beginPath(); let x = f.x - cx, y = 0; ctx.moveTo(x, y); while (y < f.y - cy) { y += 12; x += rnd(-6, 6); ctx.lineTo(x, y); } ctx.stroke(); }
  }
  for (const n of nums) txt(n.s, Math.round(n.x - cx), Math.round(n.y - cy - n.t * 22), n.c, 'center', n.big ? Math.round(17 + 5 * Math.max(0, 1 - n.t * 6)) : 10);   // crítico maior (e dá um pulinho ao aparecer)
  drawTopLayer(cx, cy); drawAlvo(cx, cy);
  drawMshots(cx, cy); drawBirds(cx, cy); drawVoaDia(cx, cy); drawDragao();
  renderNight(cx, cy); drawVoaLuz(cx, cy);
  if (P.fantasma || P.dead) {   // mundo dos espíritos: tela azulada (vai azulando já na hora da morte)
    const k = P.fantasma ? 1 : Math.min(1, P.dead / 2); ctx.fillStyle = `rgba(70,140,255,${.42 * k})`; ctx.fillRect(0, 0, VW, VH);
    const g = ctx.createRadialGradient(VW / 2, VH / 2, VH * .3, VW / 2, VH / 2, VW * .7); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(20,40,110,${.5 * k})`); ctx.fillStyle = g; ctx.fillRect(0, 0, VW, VH); }
  if (P.fantasma) { txt('ESPÍRITO — volte ao corpo ou reviva na estátua', VW / 2, 66, '#dff0ff', 'center', 11); }
  else if (fraco()) txt('Enfraquecido ' + Math.ceil((SV.fraco - Date.now()) / 60000) + ' min', 92, 60, '#ffb070', 'left', 9);
  drawEventArrow(cx, cy);
  if (window.SHOW_COLS || /[?&]col=1/.test(location.search)) drawCollisionDebug(cx, cy);   // só para teste: ?col=1
  renderHUD();
}
// ---------------------------------------------------------------- HUD — crisp DOM overlay authored in game units, scaled by S
// tamanho dos botões de ação e do joystick (Menu → Configurações; vale para todos os heróis deste celular)
let UIC = { bt: 1, jy: 1 }; try { Object.assign(UIC, JSON.parse(localStorage.getItem('pa_ui') || '{}')); } catch (e) {}
const salvarUI = () => { try { localStorage.setItem('pa_ui', JSON.stringify(UIC)); } catch (e) {} hudBuilt = ''; };
function btns() {
  const k = UIC.bt, A = o => ({ x: VW - (VW - o.x) * k, y: VH - (VH - o.y) * k, r: o.r * k });   // cresce a partir do canto de baixo à direita
  const B = btnsBase(); for (const n of ['atk', 'hm', 'sh', 'pot', 'mpot', 'mnt', 'act']) B[n] = A(B[n]); return B;
}
function btnsBase() {
  return {
    atk: { x: VW - 36, y: VH - 42, r: 23 }, hm: { x: VW - 84, y: VH - 24, r: 15 }, sh: { x: VW - 78, y: VH - 72, r: 15 },
    pot: { x: VW - 30, y: VH - 96, r: 11 }, mpot: { x: VW - 58, y: VH - 112, r: 11 }, mnt: { x: VW - 118, y: VH - 68, r: 11 }, act: { x: VW - 128, y: VH - 28, r: 16 },
    menu: { x: VW - 82, y: 14, r: 10 }, bag: { x: VW - 82, y: 43, r: 10 }, mmap: { x: VW - 35, y: 35, r: 29 },
  };
}
const SVG = {
  map: '<path d="M4 6l5-2 6 2 5-2v14l-5 2-6-2-5 2z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M9 4v14M15 6v14" stroke="currentColor" stroke-width="1.4"/>',
  bag: '<path d="M8 7c0-2 1.6-3.5 4-3.5S16 5 16 7" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M5 9h14l-1.4 10.5a2 2 0 0 1-2 1.5H8.4a2 2 0 0 1-2-1.5z" fill="currentColor"/>',
  log: '<path d="M6 3h10l3 3v15H6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M12.5 7v6" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><circle cx="12.5" cy="17" r="1.4" fill="currentColor"/>',
  tal: '<path d="M12 2.8l2.7 5.6 6.1.8-4.5 4.2 1.1 6.1L12 16.6l-5.4 2.9 1.1-6.1-4.5-4.2 6.1-.8z" fill="currentColor"/>',
  snd: '<path d="M4 9h4l5-4v14l-5-4H4z" fill="currentColor"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>',
  mute: '<path d="M4 9h4l5-4v14l-5-4H4z" fill="currentColor"/><path d="M16 9l5 6M21 9l-5 6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
  full: '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
  atk: '<defs><linearGradient id="hg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3c4"/><stop offset=".5" stop-color="#e8b44a"/><stop offset="1" stop-color="#8a5a16"/></linearGradient></defs><rect x="4" y="3.5" width="14" height="8" rx="1.6" fill="url(#hg)" stroke="#2a1d10" stroke-width="1.2" transform="rotate(-38 11 7.5)"/><path d="M12.5 10.5l-7.5 9.5" stroke="#2a1d10" stroke-width="4" stroke-linecap="round"/><path d="M12.5 10.5l-7.5 9.5" stroke="#5b6bd0" stroke-width="2" stroke-linecap="round"/>',
  sh: '<defs><radialGradient id="sg" cx=".4" cy=".35"><stop offset="0" stop-color="#fffbe2"/><stop offset=".55" stop-color="#ffd76a" stop-opacity=".9"/><stop offset="1" stop-color="#c88a1e" stop-opacity=".6"/></radialGradient></defs><circle cx="12" cy="12" r="9" fill="url(#sg)" stroke="#fff4c0" stroke-width="1"/><path d="M12 6.5v11M7.5 10.5h9" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>',
  hm: '<g stroke="#fff3b0" stroke-width="1.2" stroke-linecap="round" opacity=".9"><path d="M12 1.8v3M4.5 4.5l2 2M19.5 4.5l-2 2M2 12h3M19 12h3"/></g><rect x="6.5" y="6" width="11" height="6.5" rx="1.3" fill="#ffe486" stroke="#7a4e10" stroke-width="1.1"/><path d="M12 12.5v9" stroke="#7a4e10" stroke-width="3.4" stroke-linecap="round"/><path d="M12 12.5v9" stroke="#ffd25a" stroke-width="1.6" stroke-linecap="round"/>',
};
const svg = (k, s = 18) => `<svg viewBox="0 0 24 24" width="${s}" height="${s}" aria-hidden="true">${SVG[k]}</svg>`;
const HUD = document.createElement('div'); HUD.id = 'hud'; box.insertBefore(HUD, UI);
HUD.innerHTML = `
<div id="pf"><div class="por"><img id="pfimg" alt=""></div><div class="lv" id="pflv">1</div><div class="bars"><div class="hb"><i id="pfhp"></i><span id="pfhpt"></span></div><div class="mb"><i id="pfmp"></i></div></div><canvas id="pfc" width="40" height="40" hidden></canvas></div>
<div id="buffs"></div>
<div id="tf"><div class="tn"><b id="tflv">1</b><span id="tfn"></span></div><div class="hb"><i id="tfhp"></i></div><div class="cls" id="tfcls"></div><canvas id="tfc" width="40" height="40" hidden></canvas></div>
<div id="mm"><canvas id="mmc"></canvas><div class="ring"></div><div id="mmclk"></div></div><div id="mmz"></div>
<div id="micro"></div>
<div id="trk"></div>
<div id="acts"></div>
<div id="xp"><i id="xpf"></i><i id="xpr"></i></div><div id="xpt"></div>
<div id="msgs"></div><div id="ban"><div class="t"></div><div class="s"></div></div>
<div id="cast"><div class="cb"><i></i></div><span></span></div><div id="dead">Você morreu</div>
<div id="joy"><i></i></div><div id="hint">Arraste aqui para andar · fale com quem tem <b>!</b> na cabeça</div>`;
const $h = id => document.getElementById(id);
const hset = (el, k, v) => { if (el['_' + k] !== v) { el['_' + k] = v; if (k === 'text') el.textContent = v; else if (k === 'html') el.innerHTML = v; else el.style[k] = v; } };
let hudBuilt = '';
function buildHudButtons() {
  const B = btns(), key = VW + 'x' + VH + 'x' + UIC.bt; if (hudBuilt === key) return; hudBuilt = key;
  const place = (o) => `left:${o.x - o.r}px;top:${o.y - o.r}px;width:${o.r * 2}px;height:${o.r * 2}px`;
  $h('micro').innerHTML = `<div class="mic" style="${place(B.menu)}"><i class="hamb"></i></div><div class="mic" id="mi-bag" style="${place(B.bag)}">${svg('bag', 12)}<b id="bagc"></b></div><b id="talc"></b>`;
  $h('acts').innerHTML = `
    <div class="sk big" id="sk-atk" style="${place(B.atk)}">${XAM ? habDiv('xam_garras', B.atk.r * 2) : ORC ? habDiv('orc_golpe', B.atk.r * 2) : DRU ? habDiv('dru_magia', B.atk.r * 2) : SAC ? habDiv('sac_luz', B.atk.r * 2) : PLD ? habDiv('pld_golpe', B.atk.r * 2) : ARC ? habDiv('arc_tiro', B.atk.r * 2) : habDiv(MAGA ? 'mag_seta' : ARQ ? 'arq_flecha' : 'pal_golpe', B.atk.r * 2)}<u>A</u></div>
    <div class="sk" id="sk-hm" style="${place(B.hm)}">${XAM ? habDiv('xam_raio', B.hm.r * 2) : ORC ? habDiv('orc_pisao', B.hm.r * 2) : DRU ? habDiv('dru_brotar', B.hm.r * 2) : SAC ? habDiv('sac_clarao', B.hm.r * 2) : PLD ? habDiv('pld_corte', B.hm.r * 2) : ARC ? habDiv('arc_misseis', B.hm.r * 2) : habDiv(MAGA ? 'mag_bola' : ARQ ? 'arq_rede' : 'pal_martelo', B.hm.r * 2)}<div class="cd"></div><span class="cdt"></span><u>B</u></div>
    <div class="sk" id="sk-sh" style="${place(B.sh)}">${XAM ? habDiv('xam_totem', B.sh.r * 2) : ORC ? habDiv('orc_sede', B.sh.r * 2) : DRU ? habDiv('dru_cura', B.sh.r * 2) : SAC ? habDiv('sac_cura', B.sh.r * 2) : PLD ? habDiv('pld_escudo', B.sh.r * 2) : ARC ? habDiv('arc_teleporte', B.sh.r * 2) : habDiv(MAGA ? 'mag_escudo' : ARQ ? 'arq_dourado' : 'pal_escudo', B.sh.r * 2)}<div class="cd"></div><span class="cdt"></span><u>X</u></div>
    <div class="sk sm" id="sk-pot" style="${place(B.pot)}"><div class="ic" id="ipot"></div><div class="cd"></div><b id="cpot"></b></div>
    <div class="sk sm" id="sk-mpot" style="${place(B.mpot)}"><div class="ic" id="impot"></div><div class="cd"></div><b id="cmpot"></b></div>
    <div class="sk sm" id="sk-mnt" style="${place(B.mnt)}"><div class="ic" id="imnt"></div></div>
    <div class="sk act" id="sk-act" style="${place(B.act)}"><span id="actl">Falar</span></div>`;
}
function openConfig() {
  const lin = (k, t, d) => `<div style="margin:8px 0"><div style="display:flex;justify-content:space-between"><b>${t}</b><span class="qg" id="cv_${k}">${Math.round(UIC[k] * 100)}%</span></div>
    <div class="qg" style="font-size:11.5px">${d}</div><input type="range" id="cr_${k}" min="70" max="150" step="5" value="${Math.round(UIC[k] * 100)}" style="width:100%;accent-color:#e2b24c;height:28px"></div>`;
  const b = openPanel('⚙️ Configurações', 'Ajuste do seu jeito — vale para todos os heróis', lin('bt', 'Tamanho dos botões', 'Ataque, habilidades, poções de vida e mana, montaria e o botão de falar/pegar.')
    + lin('jy', 'Tamanho do joystick', 'O controle de andar do canto esquerdo.') + `<div style="display:flex;gap:6px"><button class="btn" id="cf_rs">Voltar ao padrão</button><button class="btn gold" id="cf_ok">Pronto</button></div>`);
  for (const k of ['bt', 'jy']) b.querySelector('#cr_' + k).oninput = e => { UIC[k] = +e.target.value / 100; b.querySelector('#cv_' + k).textContent = e.target.value + '%'; salvarUI(); buildHudButtons(); };
  b.querySelector('#cf_rs').onclick = () => { UIC = { bt: 1, jy: 1 }; salvarUI(); buildHudButtons(); openConfig(); };
  b.querySelector('#cf_ok').onclick = () => { SND.play('click'); openMenu(); };
}
function openMenu() {
  const body = openPanel('Menu', '', '');
  body.innerHTML = `<div class="menu">
    <button class="btn" data-k="map">🗺️ Mapa</button><button class="btn" data-k="bag">🎒 Bolsa</button>
    <button class="btn" data-k="log">📜 Missões</button><button class="btn" data-k="dgs">◉ Dungeons</button><button class="btn" data-k="col">🏆 Coleção</button><button class="btn" data-k="dia">📖 Diário</button><button class="btn" data-k="tal">⭐ Talentos${talentPoints() - spentPoints() > 0 ? ' <b class="red">(' + (talentPoints() - spentPoints()) + ')</b>' : ''}</button>
    <button class="btn" data-k="snd">${SV.audio[0] ? '🔊 Som: ligado' : SV.audio[1] ? '🔉 Só efeitos' : '🔇 Som: desligado'}</button><button class="btn" data-k="full">⛶ Tela cheia</button><button class="btn" data-k="cfg">⚙️ Configurações</button>
    <button class="btn gold" data-k="hero">Trocar de herói</button></div>`;
  body.querySelectorAll('[data-k]').forEach(b => b.onclick = () => {
    const k = b.dataset.k; SND.play('click');
    if (k === 'map') openMap(); else if (k === 'bag') openBags(); else if (k === 'log') openLog(); else if (k === 'tal') openTalents(); else if (k === 'dgs') openDungeons(); else if (k === 'col') openColecao(); else if (k === 'dia') openDiario();
    else if (k === 'snd') { cycleAudio(); openMenu(); } else if (k === 'cols') { window.SHOW_COLS = !window.SHOW_COLS; closePanel(); } else if (k === 'full') { tryFull(); closePanel(); } else if (k === 'cfg') openConfig(); else if (k === 'hero') { save(); location.reload(); }
  });
}
function drawPortraitHero() {
  const c = $h('pfc'), g = c.getContext('2d'); g.imageSmoothingEnabled = false; g.clearRect(0, 0, 80, 80);
  if (IM.idle.complete) { const k = celOf(IM.idle) / 128; g.drawImage(IM.idle, 47 * k, 35 * k, 34 * k, 34 * k, 0, 6, 80, 80); }
}
let tfKey = '';
function drawPortraitMob(m) {
  const D = MOBS[m.k], key = m.k; if (tfKey === key) return; tfKey = key;
  const c = $h('tfc'), g = c.getContext('2d'); g.imageSmoothingEnabled = false; g.clearRect(0, 0, 80, 80);
  const im = IM[D.img], cs = D.cell, k = .58, s = cs * k; if (im && im.complete) g.drawImage(im, (cs - s) / 2, (cs - s) / 2, s, s, 0, 0, 80, 80);
}
const MM = 58;
function drawMinimap() {
  const c = $h('mmc'), px = Math.round(MM * S * (devicePixelRatio || 1));
  if (c.width !== px) { c.width = c.height = px; }
  const g = c.getContext('2d'), V = 380, k = px / (V * 2), ox = P.x - V, oy = P.y - V;
  g.fillStyle = '#0d0b12'; g.fillRect(0, 0, px, px);
  const im = IM['mini_' + R.id], ms = im && im.naturalWidth ? im.naturalWidth / R.w : 0;
  const sx = Math.max(0, ox), sy = Math.max(0, oy), ex = Math.min(R.w, ox + V * 2), ey = Math.min(R.h, oy + V * 2);
  if (ms && ex > sx && ey > sy) { g.imageSmoothingEnabled = true; g.drawImage(im, sx * ms, sy * ms, (ex - sx) * ms, (ey - sy) * ms, (sx - ox) * k, (sy - oy) * k, (ex - sx) * k, (ey - sy) * k); }
  const dot = (x, y, col, r) => { const X = (x - ox) * k, Y = (y - oy) * k; if (X < -4 || Y < -4 || X > px + 4 || Y > px + 4) return; g.fillStyle = '#0d0b12'; g.beginPath(); g.arc(X, Y, r * k * 5 + 1.2, 0, 7); g.fill(); g.fillStyle = col; g.beginPath(); g.arc(X, Y, r * k * 5, 0, 7); g.fill(); };
  for (const m of mobs) if (!m.dead) dot(m.x, m.y, MOBS[m.k].world ? '#ff8000' : m.rare ? '#e8ecff' : m.elite ? '#c070ff' : MOBS[m.k].boss ? '#ff3030' : m.agg ? '#ff6050' : '#d0503a', MOBS[m.k].world ? 3 : m.rare || MOBS[m.k].boss ? 2 : 1.4);
  for (const n of nodes) if (n.gone <= 0 && (n.sid || needsItem(n.item))) dot(n.x, n.y, n.sid ? '#8cc8ff' : '#ffffff', 1.6);
  for (const n of npcs) { if (n.cit || n.soldier) continue; const mk = npcMark(n.id);
    if (mk === 'avail' || mk === 'ready') { const X = (n.x - ox) * k, Y = (n.y - oy) * k; g.font = `bold ${Math.round(px * .14)}px Cinzel,serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineWidth = 3; g.strokeStyle = '#0d0b12'; g.strokeText(mk === 'avail' ? '!' : '?', X, Y); g.fillStyle = npcEsp(n.id) || '#ffd23a'; g.fillText(mk === 'avail' ? '!' : '?', X, Y); }
    else dot(n.x, n.y, '#7fe07f', 1.3); }
  if (EV && !EV.done) dot(EV.x, EV.y, '#ffd23a', 3.2);
  if (anjo && !anjo.cidade) dot(anjo.x, anjo.y, '#e8e0c8', 2.6);
  if (SV.corpo && SV.corpo.region === R.id) {   // caveira onde você morreu (fica na borda do minimapa se estiver longe)
    let X = (SV.corpo.x - ox) * k, Y = (SV.corpo.y - oy) * k; const s = Math.max(5, px * .075), pul = 1 + .12 * Math.sin(gt * 5);
    X = Math.max(s + 1, Math.min(px - s - 1, X)); Y = Math.max(s + 1, Math.min(px - s - 1, Y));
    g.save(); g.translate(X, Y); g.scale(pul, pul); g.fillStyle = '#0d0b12'; g.beginPath(); g.arc(0, -s * .15, s + 1.4, 0, 7); g.fill(); g.fillRect(-s * .62 - 1.4, s * .2, s * 1.24 + 2.8, s * .75 + 1.4);
    g.fillStyle = '#f2ecdc'; g.beginPath(); g.arc(0, -s * .15, s, 0, 7); g.fill(); g.fillRect(-s * .62, s * .2, s * 1.24, s * .75);
    g.fillStyle = '#0d0b12'; g.beginPath(); g.arc(-s * .4, -s * .1, s * .28, 0, 7); g.arc(s * .4, -s * .1, s * .28, 0, 7); g.fill(); g.fillRect(-s * .08, s * .35, s * .16, s * .4); g.restore(); }
  for (const p of portais) dot(p.x, p.y, p.id === '__sair' ? '#7fd0ff' : dgCor(DUNGEONS[p.id]), 3.4);
  for (const ex2 of R.exits) { const p = { W: [20, R.h / 2], E: [R.w - 20, R.h / 2], N: [R.w / 2, 20], S: [R.w / 2, R.h - 20] }[ex2.side]; dot(p[0], p[1], '#f4b840', 2); }
  { const A = alvoAgora(); if (A) { let X = (A.x - ox) * k, Y = (A.y - oy) * k; const fora = X < 6 || Y < 6 || X > px - 6 || Y > px - 6;
    if (fora) { const an = Math.atan2(Y - px / 2, X - px / 2), rr = px / 2 - px * .07; X = px / 2 + Math.cos(an) * rr; Y = px / 2 + Math.sin(an) * rr;
      g.save(); g.translate(X, Y); g.rotate(an); g.fillStyle = A.saida ? '#8cc8ff' : '#ffd23a'; g.strokeStyle = '#0d0b12'; g.lineWidth = px * .012; g.beginPath(); g.moveTo(px * .06, 0); g.lineTo(-px * .03, -px * .04); g.lineTo(-px * .03, px * .04); g.closePath(); g.fill(); g.stroke(); g.restore(); }
    else { if (A.r) { g.fillStyle = 'rgba(255,210,58,.25)'; g.beginPath(); g.arc(X, Y, A.r * k, 0, 7); g.fill(); } g.font = `bold ${Math.round(px * .16)}px serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineWidth = 3; g.strokeStyle = '#0d0b12'; g.strokeText('★', X, Y); g.fillStyle = '#ffd23a'; g.fillText('★', X, Y); } } }
  const a = { down: Math.PI, up: 0, left: -Math.PI / 2, right: Math.PI / 2 }[P.dir] || 0;
  g.save(); g.translate(px / 2, px / 2); g.rotate(a); g.fillStyle = '#ffd23a'; g.strokeStyle = '#0d0b12'; g.lineWidth = px * .015;
  g.beginPath(); g.moveTo(0, -px * .06); g.lineTo(px * .042, px * .045); g.lineTo(0, px * .022); g.lineTo(-px * .042, px * .045); g.closePath(); g.fill(); g.stroke(); g.restore();
}
let pfRk = '';
let bauDG = null;   // baú dourado que aparece quando o chefe da DG morre
function hudFrame() {
  buildHudButtons();
  const show = !!R && !flight && !sail && loadedN >= toLoad;
  hset(HUD, 'display', show ? 'block' : 'none'); if (!show) return;
  hset(HUD, 'width', VW + 'px'); hset(HUD, 'height', VH + 'px'); hset(HUD, 'transform', `scale(${S})`);
  // player
  hset($h('pflv'), 'text', String(SV.lvl));
  { const ini = VINI && IM.idle === IM.idle0, X = visExtra(), rk = (X ? X.art : ini ? VINI.art : window.HERO.cls) + '|' + SV.skin;   // retrato do herói no canto (troca com o visual e a skin)
    if (rk !== pfRk) { pfRk = rk; const pi = $h('pfimg'); pi.src = 'img/ui/' + rk.split('|')[0] + '_busto.png'; pi.style.filter = SV.skin !== 'padrao' ? (skinFiltro() || 'none') : 'none'; } }
  hset($h('pfhp'), 'width', (100 * Math.max(0, P.hp) / maxHp()).toFixed(1) + '%'); hset($h('pfhpt'), 'text', `${Math.ceil(Math.max(0, P.hp))} / ${maxHp()}`);
  hset($h('pfmp'), 'width', (100 * P.mp / maxMp()).toFixed(1) + '%');
  hset($h('pf'), 'className', (P.invul > 0 ? 'invul' : '') + (P.hp < maxHp() * .3 ? ' low' : ''));
  const bf = [];
  if (P.invul > 0) bf.push(`<div class="bf gold" title="Invulnerável">${svg('sh', 14)}<b>${P.invul.toFixed(0)}</b></div>`);
  if (SV.rest >= 1 && SV.lvl < LEVEL_CAP) bf.push(`<div class="bf blue" title="Descansado"><span>Zz</span></div>`);
  if (P.cast) bf.push(`<div class="bf blue"><span>⌛</span></div>`);
  hset($h('buffs'), 'html', bf.join(''));
  // target
  const m = P.target && !P.target.dead ? P.target : null;
  hset($h('tf'), 'display', m ? 'block' : 'none');
  if (m) {
    const D = MOBS[m.k]; drawPortraitMob(m);
    hset($h('tf'), 'className', D.world ? 'world' : D.boss ? 'boss' : m.rare ? 'rare' : m.elite ? 'elite' : '');
    hset($h('tfn'), 'text', D.n); hset($h('tfn'), 'color', m.rare ? '#e8ecff' : diffColor(m.lv));
    hset($h('tflv'), 'text', D.boss || D.world ? '☠' : String(m.lv)); hset($h('tflv'), 'background', diffColor(m.lv));
    hset($h('tfhp'), 'width', (100 * m.hp / m.mhp).toFixed(1) + '%');
    hset($h('tfcls'), 'text', [D.world ? 'Chefe de Mundo' + (m.enr ? ' · Enfurecido' : '') : D.boss ? 'Chefe' : m.rare ? 'Raro' : m.elite ? 'Elite' : '', MOB_ELEM[m.k] ? ELEM[MOB_ELEM[m.k]].n : ''].filter(Boolean).join(' · '));
  }
  // minimap
  drawMinimap(); hset($h('mmz'), 'text', R.name);
  const night = clock >= .5 && clock < .95; hset($h('mmclk'), 'html', night ? '☾' : '☀'); hset($h('mmclk'), 'color', night ? '#cfd8ff' : '#ffd23a');
  // micro buttons
  const free = slotCount() - SV.inv.filter(Boolean).length; hset($h('bagc'), 'text', String(free)); hset($h('bagc'), 'color', free ? '#fbe4a0' : '#ff7a5c');
  const tp = talentPoints() - spentPoints(); hset($h('talc'), 'text', tp > 0 ? String(tp) : ''); hset($h('talc'), 'display', tp > 0 ? 'block' : 'none');
  // quest tracker
  const pm = proxMain(), fq = (SV.foco === '__prox' && pm) || focoQ() || pm, qs = QUESTS.filter(q => qst(q.id) === 'a').sort((a, b) => (b === fq) - (a === fq) || qReady(b) - qReady(a)).slice(0, pm ? 2 : 3);
  const pmH = pm ? (() => { const sp = npcSpot(pm.giver), rg = sp && WORLD.regions[sp.region]; return `<div class="tq${pm === fq ? ' foco' : ''}" data-q="__prox"><div class="tt" style="color:#ffd23a">${pm === fq ? '➤ ' : ''}História: ${esc(pm.t)}</div><div class="to">${pm.lvOk ? '- Fale com ' + esc(NPCS[pm.giver].n) + (rg && sp.region !== R.id ? ' em ' + esc(rg.name) : '') : '- Chegue ao nível ' + (pm.real.lv - 2)}</div></div>`; })() : '';
  hset($h('trk'), 'html', (pm === fq ? pmH : '') + qs.map(q => `<div class="tq${qReady(q) ? ' ok' : ''}${q === fq ? ' foco' : ''}" data-q="${q.id}"><div class="tt">${q === fq ? '➤ ' : ''}${qReady(q) ? '✔ ' : ''}${speak(q.t, qRace(q))}</div><div class="to">${qReady(q) ? 'Volte para ' + esc(NPCS[qTurnIn(q)].n) : '- ' + esc(objText(q))}</div></div>`).join('') + (pm && pm !== fq ? pmH : ''));
  // actions
  const cdv = (s) => s.left > 0 ? `conic-gradient(rgba(8,6,14,.72) ${(100 * s.left / (s.cd * cdMul())).toFixed(1)}%, transparent 0)` : 'none';
  for (const [id, s] of [['hm', SK.hammer], ['sh', SK.shield]]) {
    const el = $h('sk-' + id); hset(el.querySelector('.cd'), 'background', cdv(s)); hset(el.querySelector('.cdt'), 'text', s.left > 0 ? String(Math.ceil(s.left)) : '');
    hset(el, 'className', 'sk' + (P.mp < s.cost() ? ' oom' : '') + (s.left > 0 ? ' cool' : ''));
  }
  hset($h('sk-atk'), 'className', 'sk big' + (P.st === 'attack' ? ' on' : ''));
  const hp = bestPotion('hp'), mpp = bestPotion('mp'), pi = id => icCss(ITEMS[id].ic);
  hset($h('ipot'), 'cssText', pi(hp || 'pocao')); hset($h('impot'), 'cssText', pi(mpp || 'mana1'));
  hset($h('cpot'), 'text', String(hp ? countItem(hp) : 0)); hset($h('cmpot'), 'text', String(mpp ? countItem(mpp) : 0));
  const pcd = P.potCd > 0 ? `conic-gradient(rgba(8,6,14,.72) ${(100 * P.potCd / 2).toFixed(1)}%, transparent 0)` : 'none';
  hset($h('sk-pot').querySelector('.cd'), 'background', pcd); hset($h('sk-mpot').querySelector('.cd'), 'background', pcd);
  { const bm = P.mtId || bestMount(); hset($h('sk-mnt'), 'display', bm ? 'flex' : 'none'); if (bm) hset($h('imnt'), 'cssText', icCss(ITEMS[bm].ic)); hset($h('sk-mnt'), 'filter', P.mt != null ? 'brightness(1.35)' : 'none'); }
  hset($h('sk-pot'), 'opacity', hp ? '1' : '.5'); hset($h('sk-mpot'), 'opacity', mpp ? '1' : '.5');
  hset($h('sk-act'), 'display', nearby ? 'flex' : 'none'); if (nearby) hset($h('actl'), 'text', nearby.kind === 'anjo' ? 'Reviver aqui' : nearby.kind === 'corpo' ? 'Reviver' : nearby.kind === 'npc' ? 'Falar' : nearby.kind === 'pista' ? (nearby.ref.q.obj.verbo || 'Investigar') : nearby.kind === 'dg' ? (nearby.ref.id === '__sair' ? 'Sair' : 'Entrar') : 'Pegar');
  // xp
  if (SV.lvl < LEVEL_CAP) {
    const nx = xpNext(SV.lvl), a = SV.xp / nx, b = Math.min(1, (SV.xp + SV.rest) / nx);
    hset($h('xpf'), 'width', (a * 100).toFixed(2) + '%'); hset($h('xpr'), 'left', (a * 100).toFixed(2) + '%'); hset($h('xpr'), 'width', ((b - a) * 100).toFixed(2) + '%');
    hset($h('xpt'), 'html', `<b>Nv ${SV.lvl}</b> ${(a * 100).toFixed(1)}% <span>${Math.floor(SV.xp)} / ${nx}</span>` + (SV.rest >= 1 ? ' <i>Zz descansado</i>' : ''));
  } else { hset($h('xpf'), 'width', '100%'); hset($h('xpt'), 'html', `<b>Nv ${SV.lvl}</b> nível máximo`); }
  // messages, banner, cast, death, joystick, hint
  hset($h('msgs'), 'html', msgs.slice(-3).map(mm => `<div style="color:${mm.c};opacity:${Math.max(0, Math.min(1, (5 - mm.t) * 2)).toFixed(2)}">${esc(mm.s)}</div>`).join(''));
  const bo = banner.t < 3.2 ? Math.max(0, Math.min(1, banner.t * 3, (3.2 - banner.t) * 2)) : 0;
  hset($h('ban'), 'opacity', bo.toFixed(2));
  if (bo > 0) { hset($h('ban').firstChild, 'text', banner.text); hset($h('ban').lastChild, 'text', banner.sub || ''); }
  hset($h('cast'), 'display', P.cast ? 'block' : 'none');
  if (P.cast) { hset($h('cast').querySelector('i'), 'width', (100 * P.cast.t / P.cast.dur).toFixed(1) + '%'); hset($h('cast').querySelector('span'), 'text', P.cast.what); }
  hset($h('dead'), 'display', P.dead ? 'block' : 'none');
  const J = $h('joy'), JR = 44 * UIC.jy, JK = 28 * UIC.jy, jIdle = joy.id === null;   // joystick maior com moldura; parado fica fantasma no canto
  hset(J, 'display', jIdle && (P.dead || panelOpen()) ? 'none' : 'block'); hset(J, 'className', jIdle ? 'idle' : ''); hset(J, 'zoom', String(UIC.jy));
  { const ox = jIdle ? 26 + JR : joy.ox, oy = jIdle ? VH - 30 - JR : joy.oy; hset(J, 'left', (ox - JR) / UIC.jy + 'px'); hset(J, 'top', (oy - JR) / UIC.jy + 'px');
    const jx = jIdle ? 0 : joy.x - joy.ox, jy = jIdle ? 0 : joy.y - joy.oy, mm = Math.hypot(jx, jy), kk = mm > JK ? JK / mm : 1; hset(J.firstChild, 'transform', `translate(${(jx * kk / UIC.jy).toFixed(1)}px,${(jy * kk / UIC.jy).toFixed(1)}px)`); }
  hset($h('hint'), 'display', joy.id === null && !P.dead && SV.lvl === 1 && !Object.keys(SV.quests).length ? 'block' : 'none');
}
function renderHUD() {
  hudFrame();
  if (fade > 0) { ctx.fillStyle = `rgba(10,6,16,${fade})`; ctx.fillRect(0, 0, VW, VH); }
}

function renderFlight() {
  const f = flight, C = f.cont, camX = Math.round(f.x - VW / 2), camY = Math.round(f.y - VH / 2);
  ctx.fillStyle = '#1d3a5a'; ctx.fillRect(0, 0, VW, VH);
  const c0 = Math.floor(camX / WORLD.W), c1 = Math.floor((camX + VW) / WORLD.W), r0 = Math.floor(camY / WORLD.H), r1 = Math.floor((camY + VH) / WORLD.H);
  for (let gy = r0; gy <= r1; gy++) for (let gx = c0; gx <= c1; gx++) {
    const id = C.grid[gx + ',' + gy]; if (!id) continue;
    drawRegionView(id, camX - gx * WORLD.W, camY - gy * WORLD.H, VW, VH, 0, 0, true);
  }
  const night = dayLight(); if (night.a > 0) { ctx.fillStyle = `rgba(10,14,40,${night.a * .7})`; ctx.fillRect(0, 0, VW, VH); }
  const cx = VW / 2, cy = VH / 2, h = f.h, rot = f.ang - Math.PI / 2;
  // ground shadow drifts away as the gryphon climbs
  ctx.save(); ctx.translate(cx + 34 * h, cy + 52 * h); ctx.rotate(rot); ctx.fillStyle = `rgba(10,8,20,${.32 - .12 * h})`;
  ctx.beginPath(); ctx.ellipse(0, 0, (f.phase === 'cruise' ? 69 : 33) * (1 - .25 * h), 45 * (1 - .25 * h), 0, 0, 7); ctx.fill(); ctx.restore();
  // gryphon pose: standing on take-off, flapping in the air, standing again on landing
  let fr;
  if ((f.phase === 'up' && f.t < .35) || (f.phase === 'down' && f.t > DOWN_T - .3)) fr = 0;   // asas fechadas (arte do dono, gpt/grifo_voo.py)
  else { const cyc = [1, 2, 3, 4], sp = f.phase === 'cruise' ? 7 : 11; fr = cyc[Math.floor(f.flap * sp) % 4];
    if (f.phase === 'cruise' && (f.flap % 3.2) > 2.2) fr = 5; }   // planando
  const sc = 1 + .3 * h, bob = f.phase === 'cruise' ? Math.sin(f.flap * 3) * 2 : 0, G = 240;   // grifo maior (folha 2x com Scale2x, gpt/grifo_hd.py)
  ctx.save(); ctx.translate(cx, cy - 10 * h + bob); ctx.rotate(rot); ctx.scale(sc, sc); ctx.imageSmoothingEnabled = true; ctx.imageSmoothingQuality = 'high';   // girando: suave para não escadinhar
  ctx.drawImage(voaImg(f.tipo === 'hipo' ? 'lunaria' : f.mant ? 'rakkgor' : 'vila'), fr * 320, 0, 320, 320, -G / 2, -G / 2, G, G); ctx.imageSmoothingEnabled = false;
  { const c = celOf(IM.idle); ctx.drawImage(IM.idle, 0, 0, c, c, -c / 2 + 1, -c / 2 - 4, c, c); }  // o herói atual vai montado, sentado no meio das costas (cobre o remendo) (a folha do grifo não tem mais o paladino desenhado)
  ctx.restore();
  for (let i = 0; i < 6; i++) { const x2 = ((i * 331 - f.x * .5) % (VW + 300) + VW + 300) % (VW + 300) - 150, y2 = ((i * 151 - f.y * .5) % (VH + 200) + VH + 200) % (VH + 200) - 100;
    ctx.fillStyle = `rgba(255,255,255,${.35 * h})`; ctx.beginPath(); ctx.ellipse(x2, y2, 46, 15, 0, 0, 7); ctx.ellipse(x2 + 26, y2 - 7, 28, 12, 0, 0, 7); ctx.fill(); }
  txt('Voando para ' + FLIGHTS[f.dest].n + '…', VW / 2, 18, '#ffd23a', 'center', 11);
  if (f.load) {   // loading screen between regions — the flight keeps going underneath
    const t = f.load.t, a = t < .25 ? t / .25 : t > .85 ? Math.max(0, (1.1 - t) / .25) : 1;
    ctx.globalAlpha = a; ctx.fillStyle = '#0c0a12'; ctx.fillRect(0, 0, VW, VH);
    const gr = ctx.createLinearGradient(0, VH * .4, 0, VH * .6); gr.addColorStop(0, 'rgba(226,178,76,0)'); gr.addColorStop(.5, 'rgba(226,178,76,.18)'); gr.addColorStop(1, 'rgba(226,178,76,0)');
    ctx.fillStyle = gr; ctx.fillRect(0, VH * .4, VW, VH * .2);
    txt(f.load.name, VW / 2, VH / 2 - 2, '#ffe9a8', 'center', 16); txt('Carregando…', VW / 2, VH / 2 + 16, '#cbb88c', 'center', 9);
    const bw = 120, p = Math.min(1, t / .85); ctx.fillStyle = '#2a2230'; ctx.fillRect(VW / 2 - bw / 2, VH / 2 + 26, bw, 3); ctx.fillStyle = '#e2b24c'; ctx.fillRect(VW / 2 - bw / 2, VH / 2 + 26, bw * p, 3);
    ctx.globalAlpha = 1;
  }
}

// ---------------------------------------------------------------- loop
function boot() {
  fixInv();
  if (!countItem('pedra_regresso')) addItem('pedra_regresso');
  const start = SV.region && WORLD.regions[SV.region] ? { region: SV.region, x: SV.x, y: SV.y } : inicioCasa();
  if (!(start.x > 0)) { const r = WORLD.regions[start.region]; start.x = r.statue ? r.statue[0] : r.w / 2; start.y = (r.statue ? r.statue[1] : r.h / 2) + 440; }
  P.hp = SV.hp || maxHp(); P.mp = SV.mp ?? maxMp();
  const away = Math.max(0, (Date.now() - (SV.restAt || Date.now())) / 1000), got = Math.round(restTick(away, SV.restTown));
  enterRegion(start.region, start.x, start.y);
  if (got > 0 && away > 120) msg(`Você descansou: +${got} XP descansado (XP em dobro ao caçar).`, '#8cc8ff');
  if (!Object.keys(SV.quests).length && SV.lvl === 1) msg('Bem-vindo a Aldren, ' + (XAM ? 'xamã Gor' : ORC ? 'guerreiro Gor' : DRU ? 'druida' : SAC ? 'sacerdotisa' : PLD ? 'paladina' : ARC ? 'mago arcano' : MAGA ? 'maga' : ARQ ? 'arqueiro' : 'paladino') + '. ' + (NPCS[(QUESTS.find(q => q.id === 'hs_1') || {}).giver] ? NPCS[QUESTS.find(q => q.id === 'hs_1').giver].n + ' tem uma missão para você (! dourada).' : 'Fale com quem tem ! na cabeça.'), '#f4b840');
}
// ===================================================================== COLEÇÃO, CONQUISTAS, TÍTULOS, SKINS, DIÁRIO, CONJUNTOS (11/12)
SV.conq = SV.conq || {}; SV.st = Object.assign({ kills: 0, mortes: 0 }, SV.st || {}); SV.diario = SV.diario || {}; SV.colM = SV.colM || {}; SV.dgHard = SV.dgHard || {};
// visual do herói: 'inicial' (roupa simples) ou 'lv30' (liberado no nível 30)
const VIS_B = { idle: IM.idle, walk: IM.walk, attack: IM.attack, pisao: IM.pisao0, escudo: IM.escudo0, golpe: IM.golpe0 };
const visExtra = () => VEXT.find(v => v.id === SV.visual && SV.lvl >= v.nv);
const carmesim = () => { const X = visExtra(); return !!(X && X.cor === 'carmesim'); };
const visual30 = () => SV.lvl >= 30;
function aplicarVisual() { const X = visExtra(), ini = !X && VINI && IM.idle0 && !(SV.visual === 'lv30' && visual30()); for (const k of ['idle', 'walk', 'attack']) IM[k] = X ? IM[k + '_' + X.id] : ini ? IM[k + '0'] : VIS_B[k]; if (VIS_B.pisao) IM.pisao0 = X && IM['pisao_' + X.id] ? IM['pisao_' + X.id] : VIS_B.pisao;
  if (VIS_B.golpe) { IM.golpe0 = X && IM['golpe_' + X.id] ? IM['golpe_' + X.id] : VIS_B.golpe; IM.escudo0 = X ? IM['attack_' + X.id] : VIS_B.escudo; } }   // skin sem batida de escudo: usa o golpe de espada
SV.visual = SV.visual || 'inicial'; aplicarVisual();
SV.skin = SV.skin || 'padrao'; SV.titulo = SV.titulo || ''; SV.dgDifAtual = SV.dgDifAtual || 'normal';
const SKINS = [
  { id: 'padrao', n: 'Padrão', f: '' },
  { id: 'dourada', n: 'Dourada', f: 'sepia(.55) saturate(1.7) brightness(1.12)', conq: 'chefe5' },
  { id: 'sombria', n: 'Sombria', f: 'brightness(.72) contrast(1.25) saturate(.55)', conq: 'minas_dif' },
  { id: 'gelida', n: 'Gélida', f: 'hue-rotate(185deg) saturate(.85) brightness(1.12)', conq: 'yeti' },
  { id: 'espectral', n: 'Espectral', f: 'hue-rotate(230deg) saturate(1.4) brightness(1.15)', conq: 'raros_todos' },
  { id: 'carmesim', n: 'Carmesim', f: 'hue-rotate(-25deg) saturate(1.6) contrast(1.1)', conq: 'cacador1000' },
];
const ehChefe = (k, D = MOBS[k]) => D && (D.boss || D.rare || D.world) && !(D.dgBoss && !DUNGEONS[D.dgBoss]);
const RAROS = () => Object.keys(MOBS).filter(k => MOBS[k].rare);
const CONQ = [
  { id: 'primeiro', n: 'Primeiro Sangue', d: 'Derrote seu primeiro monstro.', tit: 'Aventureiro', ok: () => SV.st.kills >= 1 },
  { id: 'cacador100', n: 'Caçador', d: 'Derrote 100 monstros.', tit: 'Caçador', ok: () => SV.st.kills >= 100, prog: () => [SV.st.kills, 100] },
  { id: 'cacador1000', n: 'Flagelo dos Monstros', d: 'Derrote 1000 monstros.', tit: 'Flagelo dos Monstros', skin: 'carmesim', ok: () => SV.st.kills >= 1000, prog: () => [SV.st.kills, 1000] },
  { id: 'raro1', n: 'Olho Atento', d: 'Derrote um monstro raro.', tit: 'Caçador de Raros', ok: () => RAROS().some(k => SV.diario[k]) },
  { id: 'chefe5', n: 'Matador de Chefes', d: 'Derrote 5 chefes ou raros diferentes.', tit: 'Matador de Chefes', skin: 'dourada', ok: () => Object.keys(SV.diario).filter(k => ehChefe(k)).length >= 5, prog: () => [Object.keys(SV.diario).filter(k => ehChefe(k)).length, 5] },
  { id: 'raros_todos', n: 'Lenda de Aldren', d: 'Derrote todos os monstros raros do mundo.', tit: 'Lenda de Aldren', skin: 'espectral', ok: () => RAROS().every(k => SV.diario[k]), prog: () => [RAROS().filter(k => SV.diario[k]).length, RAROS().length] },
  { id: 'yeti', n: 'Domador do Gelo', d: 'Derrote o Yeti Ancestral.', tit: 'Domador do Gelo', skin: 'gelida', ok: () => !!SV.diario.yeti },
  { id: 'minas', n: 'Fundo da Mina', d: 'Complete as Minas Esquecidas.', tit: 'Explorador das Minas', ok: () => !!(SV.dgDone || {}).minas },
  { id: 'minas_dif', n: 'Terror dos Kobolds', d: 'Complete as Minas Esquecidas no Difícil.', tit: 'Terror dos Kobolds', skin: 'sombria', ok: () => !!SV.dgHard.minas },
  { id: 'intocavel', n: 'Intocável', d: 'Derrote o chefe de uma dungeon sem morrer lá dentro.', tit: 'Intocável', ok: () => !!SV.conqIntocavel },
  { id: 'conjunto', n: 'Colecionador', d: 'Equipe as 5 peças de um conjunto de artefatos.', tit: 'Colecionador', ok: () => Object.values(contaConjuntos()).some(n => n >= 5) },
  { id: 'nivel20', n: 'Veterano', d: 'Alcance o nível 20.', tit: 'Veterano', ok: () => SV.lvl >= 20, prog: () => [SV.lvl, 20] },
  { id: 'nivel40', n: 'Campeão', d: 'Alcance o nível 40.', tit: 'Campeão de Dallarian', ok: () => SV.lvl >= 40, prog: () => [SV.lvl, 40] },
  { id: 'montaria', n: 'Cavaleiro', d: 'Consiga uma montaria.', tit: 'Cavaleiro', ok: () => Object.keys(SV.colM).length > 0 },
  { id: 'teimoso', n: 'Teimoso', d: 'Morra 10 vezes (e continue tentando).', tit: 'Teimoso', ok: () => SV.st.mortes >= 10, prog: () => [SV.st.mortes, 10] },
];
// Conjuntos de artefatos: bônus por quantidade de peças equipadas do mesmo conjunto
CONQ.push({ id: 'cronicas', n: 'Guardião do Saber', d: 'Leia todas as Lendas de Dallarian.', tit: 'Guardião do Saber', mount: 'redea_lobo_saber',
  ok: () => (window.PERGAMINHOS || []).length > 0 && PERGAMINHOS.every(G => (SV.pgLido || {})[G.id]), prog: () => [Object.keys(SV.pgLido || {}).length, (window.PERGAMINHOS || []).length] });
for (const c of (window.CONQ_EXTRA || [])) if (!c.cls || c.cls === MINHA_CLASSE) CONQ.push({ id: c.id, n: c.n, d: c.d, tit: c.tit, ok: c.reliq ? () => DUNGEONS.covil.reliquias.every(hasItem) : () => qst(c.q) === 'd' });
const SETS = Object.assign({ minas: { n: 'Conjunto do Capataz', b: { 2: { hp: 50 }, 3: { dmg: 6 }, 5: { hp: 140, dmg: 14, mp: 40 } } } }, window.DG_SETS || {});
function contaConjuntos() { const c = {}; for (const id of SV.eq) if (id && ITEMS[id] && ITEMS[id].set) c[ITEMS[id].set] = (c[ITEMS[id].set] || 0) + 1; return c; }
function bonusConjuntos() { const o = { hp: 0, dmg: 0, mp: 0 }, c = contaConjuntos(); for (const s in c) { const S = SETS[s]; if (!S) continue; for (const k in S.b) if (c[s] >= +k) for (const st in S.b[k]) o[st] += S.b[k][st]; } return o; }
function textoConjunto(set) { const S = SETS[set]; if (!S) return ''; const n = contaConjuntos()[set] || 0;
  return `<div style="margin-top:4px"><b style="color:#ffd100">${esc(S.n)} (${n}/5)</b>${Object.keys(S.b).map(k => `<div style="color:${n >= +k ? '#7fe07f' : '#8a8a8a'}">(${k}) ${statsLine(S.b[k])}</div>`).join('')}</div>`; }
function checarConq(silencio) {
  for (const C of CONQ) if (!SV.conq[C.id] && C.ok()) { SV.conq[C.id] = Date.now(); if (C.mount && !countItem(C.mount) && addItem(C.mount)) { SV.colM[C.mount] = 1; lootMsg(C.mount); } if (silencio) continue;
    banner = { t: 0, text: 'Conquista: ' + C.n, sub: 'Título: ' + C.tit + (C.mount ? ' · Montaria: ' + ITEMS[C.mount].n.replace(/^Rédeas d[oa]s? /, '') : '') + (C.skin ? ' · Skin ' + SKINS.find(s => s.id === C.skin).n : '') }; msg(`Conquista: ${C.n}! Novo título: ${C.tit}.`, '#ffd84a'); SND.play('epic'); }
}
function registrarAbate(m, D) {
  SV.st.kills++; if (ehChefe(m.k)) { const novo = !SV.diario[m.k]; SV.diario[m.k] = (SV.diario[m.k] || 0) + 1; if (novo) msg(`Diário de caçador: ${D.n} registrado.`, '#c9a0ff'); }
  if (D.dgBoss) { if (SV.dgDifAtual === 'dificil') SV.dgHard[D.dgBoss] = true; if (!SV.dgMorreu) SV.conqIntocavel = 1; }
  checarConq();
}
const skinFiltro = () => (SKINS.find(s => s.id === SV.skin) || SKINS[0]).f;
const skinLivre = s => !s.conq || !!SV.conq[s.conq];
function lugarDe(k) { if (MOBS[k].lugar) return MOBS[k].lugar; for (const id in WORLD.regions) { const r = WORLD.regions[id]; if ((r.spawns || []).some(s => s.k === k)) return r.name; } const D = MOBS[k]; return D.dgBoss && DUNGEONS[D.dgBoss] ? DUNGEONS[D.dgBoss].n : '???'; }
function retratoMob(cv, k, sombra) { const D = MOBS[k], im = IM[D.img], g = cv.getContext('2d'); g.imageSmoothingEnabled = false; g.clearRect(0, 0, cv.width, cv.height); if (!im || !im.complete) return;
  const cs = D.cell || 112; if (sombra) g.filter = 'brightness(0) opacity(.55)'; g.drawImage(im, 0, 0, cs, cs, 0, 0, cv.width, cv.height); g.filter = 'none'; }
function openDiario() {
  const ks = Object.keys(MOBS).filter(k => ehChefe(k)).sort((a, b) => (MOBS[a].world ? 2 : MOBS[a].boss ? 1 : 0) - (MOBS[b].world ? 2 : MOBS[b].boss ? 1 : 0) || (MOBS[a].lv || 0) - (MOBS[b].lv || 0));
  const feitos = ks.filter(k => SV.diario[k]).length;
  const body = openPanel('📖 Diário de Caçador', `${feitos}/${ks.length} registrados · derrote para revelar`, '', 'wide');
  let h = '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:6px">';
  for (const k of ks) { const D = MOBS[k], v = SV.diario[k], tipo = D.world ? 'Chefe de mundo' : D.boss ? 'Chefe' : 'Raro';
    h += `<div style="background:#16121e;border:1px solid ${v ? (D.world ? '#ff9a3a' : D.boss ? '#ffd84a' : '#9fb6ff') : '#3a3344'};border-radius:6px;padding:4px;text-align:center">
      <canvas data-dk="${k}" data-s="${v ? 0 : 1}" width="72" height="72" style="width:72px;height:72px;image-rendering:pixelated"></canvas>
      <div style="font-size:12.5px;color:${v ? '#fbe4a0' : '#7a7088'};line-height:1.15">${v ? esc(D.n.split(',')[0]) : '???'}</div>
      <div class="qg" style="font-size:12px">${tipo}${v ? ' · nv ' + (D.lv || '') : ''}</div><div class="qg" style="font-size:12px">${v ? esc(lugarDe(k)) + ' · ' + v + '×' : esc(lugarDe(k))}</div></div>`; }
  body.innerHTML = h + '</div>';
  body.querySelectorAll('canvas[data-dk]').forEach(c => retratoMob(c, c.dataset.dk, c.dataset.s === '1'));
}
function lerCronica(id, novo) {   // abre o pergaminho; ao ler pela primeira vez ele vai para Coleção → Crônicas
  const G = (window.PERGAMINHOS || []).find(x => x.id === id); if (!G) return;
  SV.pgLido = SV.pgLido || {}; const pri = !SV.pgLido[id]; SV.pgLido[id] = SV.pgLido[id] || Date.now();
  const b = openPanel(G.t, G.serie ? `${G.serie} · parte ${G.parte} de ${G.total}` : 'Lendas de Dallarian', `<div class="qbook" style="display:flex;gap:10px;align-items:flex-start"><i style="flex:none;width:64px;height:64px;image-rendering:pixelated;${icCss('pg_aberto', 64)}"></i><p style="font-style:italic;line-height:1.55;margin:0">${esc(G.txt)}</p></div>
    <div class="qg" style="text-align:center;margin-top:6px">${pri ? 'Guardado em Coleção → Lendas.' : ''} ${Object.keys(SV.pgLido).length}/${PERGAMINHOS.length} pergaminhos lidos</div><button class="btn" id="cr_ok">Fechar</button>`);
  b.querySelector('#cr_ok').onclick = () => novo ? closePanel() : openColecao('cron');
  if (pri) { SND.play('quest'); checarConq(); } save();
}
const LOCK_SVG = '<svg class="lk" viewBox="0 0 24 24"><path d="M7 10V7a5 5 0 0 1 10 0v3" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/><rect x="4.5" y="10" width="15" height="11" rx="2.5" fill="#fff"/><circle cx="12" cy="15" r="1.7" fill="#3a3348"/></svg>';
function openColecao(aba = 'conq') {
  const nC = CONQ.filter(C => SV.conq[C.id]).length;
  const body = openPanel('🏆 Coleção', `${nC}/${CONQ.length} conquistas`, '', 'wide');
  const abas = [['conq', 'Conquistas'], ['tit', 'Títulos'], ['skin', 'Skins'], ['mont', 'Montarias'], ['cron', 'Lendas']];
  let h = `<div style="display:flex;gap:4px;margin-bottom:6px">${abas.map(([k, n]) => `<button class="btn ${k === aba ? 'gold' : ''}" data-ab="${k}" style="flex:1">${n}</button>`).join('')}</div>`;
  if (aba === 'cron') { const L = window.PERGAMINHOS || [], lid = SV.pgLido || {}, ach = SV.pgAchou || {}, nL = L.filter(G => lid[G.id]).length;
    h += `<div class="qg" style="margin-bottom:6px">Pergaminhos achados no chão do mundo e nos baús dos eventos. ${nL}/${L.length} lidos — leia todos para ganhar o título Guardião do Saber e o Lobo Espectral do Saber.</div>`;
    const grupos = []; for (const G of L) { const k = G.serie || '__solto'; let gr = grupos.find(x => x.k === k); if (!gr) grupos.push(gr = { k, n: G.serie || 'Curiosidades de Dallarian', l: [] }); gr.l.push(G); }
    for (const gr of grupos) { h += `<div style="margin:6px 0 3px;color:#ffd84a;font:700 13px Cinzel,serif">${esc(gr.n)} <span class="qg">(${gr.l.filter(G => lid[G.id]).length}/${gr.l.length})</span></div><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:4px">`;
      for (const G of gr.l) h += lid[G.id] ? `<button class="btn" data-cr="${G.id}" style="margin:0;font-size:12.5px;display:flex;align-items:center;gap:5px;text-align:left"><i style="flex:none;width:24px;height:24px;${icCss('pg_aberto', 24)}"></i>${gr.k !== '__solto' ? G.parte + '. ' : ''}${esc(G.t)}</button>`
        : `<div class="btn dis" style="margin:0;font-size:12.5px">${ach[G.id] ? '🎒 Na bolsa — leia!' : '❔ ' + (G.onde === 'bau' ? 'Em algum baú amaldiçoado' : 'Em ' + esc((WORLD.regions[G.onde] || {}).name || '???'))}</div>`;
      h += '</div>'; } }
  if (aba === 'conq') for (const C of CONQ) { const ok = SV.conq[C.id], p = C.prog && !ok ? C.prog() : null;
    h += `<div style="display:flex;justify-content:space-between;gap:8px;padding:5px 6px;margin-bottom:3px;background:${ok ? '#1f2a1a' : '#16121e'};border-radius:5px;border:1px solid ${ok ? '#5a8a3a' : '#2e2838'}">
      <div><b style="color:${ok ? '#ffd84a' : '#bdb3c8'}">${ok ? '★' : '☆'} ${esc(C.n)}</b><div class="qg">${esc(C.d)}</div></div>
      <div class="qg" style="text-align:right;white-space:nowrap">título: ${esc(C.tit)}${C.skin ? '<br>skin ' + esc(SKINS.find(s => s.id === C.skin).n) : ''}${p ? '<br>' + Math.min(p[0], p[1]) + '/' + p[1] : ''}</div></div>`; }
  if (aba === 'tit') { h += `<button class="btn ${!SV.titulo ? 'gold' : ''}" data-tit="" style="margin:2px">Sem título</button>`;
    for (const C of CONQ) h += SV.conq[C.id] ? `<button class="btn ${SV.titulo === C.tit ? 'gold' : ''}" data-tit="${esc(C.tit)}" style="margin:2px">&lt;${esc(C.tit)}&gt;</button>` : `<button class="btn dis" style="margin:2px" title="${esc(C.d)}">🔒 ${esc(C.tit)}</button>`;
    h += '<div class="qg" style="margin-top:6px">O título aparece em cima do seu herói. Ganhe mais completando conquistas.</div>'; }
  if (aba === 'skin' && (VINI || VEXT.length)) { h += '<div class="qg" style="margin-bottom:4px">Visual do herói</div><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(100px,1fr));gap:6px;margin-bottom:8px">';
    const X0 = visExtra(), opts = (VINI ? [['inicial', 'Inicial', true, 0], ['lv30', 'Lendário (nível 30)', visual30(), 30]] : [['inicial', 'Original', true, 0]]).concat(VEXT.map(v => [v.id, v.n + (v.nv > 1 ? ' (nível ' + v.nv + ')' : ''), SV.lvl >= v.nv, v.nv]));
    for (const [id, n, ok, nv] of opts) { const usa = X0 ? X0.id === id : VINI ? (id === 'inicial' || id === 'lv30') && (SV.visual === 'lv30' && visual30()) === (id === 'lv30') : id === 'inicial';
      h += `<div style="background:#16121e;border:1px solid ${usa ? '#ffd84a' : '#2e2838'};border-radius:6px;padding:4px;text-align:center"><div class="lkw">${ok ? '' : LOCK_SVG}<canvas data-vis="${id}" width="80" height="80" style="width:80px;height:80px;image-rendering:pixelated;${ok ? '' : 'filter:saturate(.55) brightness(.8)'}"></canvas></div>
        <div style="color:${ok ? '#fbe4a0' : '#7a7088'}">${n}</div>${ok ? `<button class="btn ${usa ? 'gold' : ''}" data-uvis="${id}" style="margin-top:3px">${usa ? 'Usando' : 'Usar'}</button>` : `<div class="qg" style="font-size:12px">🔒 chegue ao nível ${nv}</div>`}</div>`; }
    h += '</div><div class="qg" style="margin-bottom:4px">Cores</div>'; }
  if (aba === 'skin') { h += '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(100px,1fr));gap:6px">';
    for (const s of SKINS) { const ok = skinLivre(s), C = s.conq && CONQ.find(c => c.id === s.conq);
      h += `<div style="background:#16121e;border:1px solid ${SV.skin === s.id ? '#ffd84a' : '#2e2838'};border-radius:6px;padding:4px;text-align:center">
        <div class="lkw">${ok ? '' : LOCK_SVG}<canvas data-sk="${s.id}" width="80" height="80" style="width:80px;height:80px;image-rendering:pixelated;${ok ? '' : 'filter:saturate(.55) brightness(.8)'}"></canvas></div>
        <div style="color:${ok ? '#fbe4a0' : '#7a7088'}">${esc(s.n)}</div>${ok ? `<button class="btn ${SV.skin === s.id ? 'gold' : ''}" data-usk="${s.id}" style="margin-top:3px">${SV.skin === s.id ? 'Usando' : 'Usar'}</button>` : `<div class="qg" style="font-size:12px">🔒 ${esc(C ? C.n : '')}</div>`}</div>`; }
    h += '</div>'; }
  if (aba === 'mont') { const ms = Object.keys(ITEMS).filter(id => ITEMS[id].type === 'mount');
    for (const id of ms) { const I = ITEMS[id], tem = countItem(id) > 0, viu = SV.colM[id] || tem; let onde = '';
      for (const npc in SHOPS) if (SHOPS[npc].some(([x]) => x === id)) { const N = (window.NPC_MUDA || {})[npc]; onde = 'Vendido por ' + (NPCS[npc] ? NPCS[npc].n : npc) + (N && WORLD.regions[N[0]] ? ' em ' + WORLD.regions[N[0]].name : ''); }
      { const Cq = CONQ.find(c => c.mount === id); if (Cq) onde = 'Conquista: ' + Cq.n; }
      h += `<div style="display:flex;gap:8px;align-items:center;padding:5px;margin-bottom:3px;background:#16121e;border-radius:5px;border:1px solid ${tem ? '#5a8a3a' : '#2e2838'}">
        <div class="lkw" style="flex:none;width:76px;height:50px;border-radius:5px;overflow:hidden">${tem ? '' : LOCK_SVG}<div style="width:76px;height:50px;background:#0e0b14 url(img/montarias.png) no-repeat;background-size:972px auto;background-position:-16px -${(I.mt * 4 + 2) * 108 + 29}px;image-rendering:pixelated;${tem ? '' : 'filter:saturate(.55) brightness(.8)'}"></div></div>
        <div style="flex:1;min-width:0"><b style="color:${QCOL[I.q]};font-size:13px">${esc(I.n.replace(/^Rédeas d[oa]s? /, ''))}</b><div class="qg" style="font-size:12.5px">+${Math.round(I.spd * 100)}% de velocidade · nível ${I.req || 1}${!tem && onde ? '<br>' + esc(onde) : ''}</div></div>
        ${tem ? (bestMount() === id ? `<button class="btn gold" style="flex:none;width:auto;padding:6px 12px" disabled>✓ Selecionada</button>` : `<button class="btn" data-mt="${id}" style="flex:none;width:auto;padding:6px 12px"${SV.lvl >= (I.req || 0) ? '' : ' disabled'}>Selecionar</button>`) : '<span class="qg" style="flex:none">🔒</span>'}</div>`; }
    h += '<div class="qg" style="margin-bottom:4px">A selecionada é a que o botão de montaria chama.</div>';
    h += '<div class="qg">Mais montarias virão de chefes, conquistas e eventos.</div>'; }
  body.innerHTML = h;
  body.querySelectorAll('[data-ab]').forEach(b => b.onclick = () => { SND.play('click'); openColecao(b.dataset.ab); });
  body.querySelectorAll('[data-cr]').forEach(b => b.onclick = () => lerCronica(b.dataset.cr, false));
  body.querySelectorAll('[data-tit]').forEach(b => b.onclick = () => { SV.titulo = b.dataset.tit; save(); openColecao('tit'); });
  body.querySelectorAll('[data-usk]').forEach(b => b.onclick = () => { SV.skin = b.dataset.usk; save(); openColecao('skin'); });
  body.querySelectorAll('[data-uvis]').forEach(b => b.onclick = () => { SV.visual = b.dataset.uvis; aplicarVisual(); save(); openColecao('skin'); });
  body.querySelectorAll('canvas[data-vis]').forEach(c => { const g = c.getContext('2d'), im = IM['idle_' + c.dataset.vis] || (c.dataset.vis === 'lv30' || !VINI ? VIS_B.idle : IM.idle0); g.imageSmoothingEnabled = false; if (im && im.complete) { const c = celOf(im); g.drawImage(im, 0, 0, c, c, -24 - (c - 128) / 2, -24 - (c - 128) / 2, c, c); } });
  body.querySelectorAll('[data-mt]').forEach(b => b.onclick = () => { SV.mtSel = b.dataset.mt; save(); msg('Montaria selecionada: ' + ITEMS[SV.mtSel].n.replace(/^Rédeas d[oa]s? /, '') + '.', '#ffd84a'); openColecao('mont'); });
  body.querySelectorAll('canvas[data-sk]').forEach(c => { const g = c.getContext('2d'), s = SKINS.find(x => x.id === c.dataset.sk); g.imageSmoothingEnabled = false; if (!IM.idle.complete) return; g.filter = s.f || 'none'; const k = celOf(IM.idle) / 128; g.drawImage(IM.idle, 24 * k + (k - 1) * 40, 24 * k + (k - 1) * 40, 80, 80, 0, 0, 80, 80); });
}
for (const s of SV.inv) if (s && ITEMS[s.id] && ITEMS[s.id].type === 'mount') SV.colM[s.id] = 1;
checarConq(true); window.__conjOk = 1;

// ===================================================================== AVENTURAS (motor): pistas, ondas, bandos, chefe e acompanhante
const AVQ = QUESTS.filter(q => q.av);
let comp = null, onda = null, escN = null, vig = null; const VIG_R = 150;
function avPt(f) { if (f[0] > 1) return [f[0], f[1]]; R._avp = R._avp || {}; const k = f[0] + ',' + f[1]; if (!R._avp[k]) R._avp[k] = portalSpot(f[0] * R.w, f[1] * R.h); return R._avp[k]; }
function avPistas() { const L = []; for (const q of AVQ) { if (q.av !== R.id || q.obj.type !== 'inspect' || qst(q.id) !== 'a') continue; const s = SV.quests[q.id]; s.f = s.f || [];
  for (let i = 0; i < q.obj.pts.length; i++) { if (s.f.includes(i)) continue; const p = q.obj.pts[i], [x, y] = avPt(p); L.push({ q, i, x, y, t: p[2] }); if (q.obj.ordem) break; } } return L; }
function avAchar(pi) { const s = SV.quests[pi.q.id]; s.f = s.f || []; if (s.f.includes(pi.i)) return; s.f.push(pi.i); s.c = s.f.length; SND.play('epic');
  if (Array.isArray(pi.t)) { save(); conversa(pi.t, () => { if (s.c >= pi.q.obj.n) msg(`${pi.q.t} — completa! Volte a falar com ${NPCS[qTurnIn(pi.q)].n}.`, '#f4b840'); else msg(`${pi.q.obj.rot}: ${s.c}/${pi.q.obj.n}`, '#f4b840'); }); return; }
  openPanel(`${pi.q.obj.ic || '🔍'} ${pi.q.obj.tit || 'Pista'}`, `${s.c}/${pi.q.obj.n} · ${pi.q.t}`, `<div class="qbook"><p style="line-height:1.5">${esc(pi.t)}</p></div>`);
  if (s.c >= pi.q.obj.n) msg(`${pi.q.t} — completa! Volte a falar com ${NPCS[qTurnIn(pi.q)].n}.`, '#f4b840'); save(); }
function avDesenhaPista(pi, cx, cy) { const x = Math.round(pi.x - cx), y = Math.round(pi.y - cy), p = .5 + .5 * Math.sin(gt * 5 + pi.i);
  const o = pi.q.obj; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = .35 + .3 * p; ctx.fillStyle = o.cor || '#ffd84a'; ctx.beginPath(); ctx.ellipse(x, y, 18 + 4 * p, 12 + 3 * p, 0, 0, 7); ctx.fill(); ctx.restore();
  txt(o.ic || '✦', x, y - 14 - 3 * p, '#ffe58a', 'center', 14); }
function avOculto(id) { if (comp && comp.id === id) return true; for (const A of (window.AVENTURAS || [])) if (A.sai && A.sai[0] === id && SV.quests[`av_${A.reg}_${A.sai[1]}`]) return true; return false; }   // o NPC que está acompanhando some do lugar dele
function avAtual() {   // aventura com acompanhante: a que tem missão ativa (ou a próxima liberada) mais recente
  let best = null, bt = -1;
  for (const A of (window.AVENTURAS || [])) { if (!A.comp) continue; const ult = `av_${A.reg}_${A.passos.length}`; if (qst(ult) === 'd' || !SV.quests[`av_${A.reg}_1`] || (A.compAte && SV.quests[`av_${A.reg}_${A.compAte + 1}`])) continue;
    const t = Math.max(...A.passos.map((_, i) => (SV.quests[`av_${A.reg}_${i + 1}`] || {}).at || 0)); if (t >= bt) { bt = t; best = A; } }
  return best;
}
let avT = 0;
function avUpd(dt) {
  pdMomentos(dt); if (conversando) return;
  avT -= dt;
  if (avT <= 0) { avT = 1;
    const A = avAtual(); if (!A) comp = null;
    else if (!comp || comp.id !== A.comp) { comp = { id: A.comp, x: P.x - 30, y: P.y + 20, hx: 0, hy: 0, dir: 'down', st: 'idle', t: 0, an: 0, region: R.id, fala: 12, A };
      npcs = npcs.filter(n => n.id !== A.comp); }
    // bandos e chefes das missões ativas nesta região
    for (const q of AVQ) { if (q.av !== R.id || !q.spawns || qst(q.id) !== 'a' || qReady(q)) continue; R._avs = R._avs || {};
      for (const [k, n, f] of q.spawns) { const key = q.id + k; if (R._avs[key]) continue; R._avs[key] = 1; const [x, y] = avPt(f);
        for (let i = 0; i < n; i++) { const a = i / n * 6.28, d = n > 1 ? rnd(40, 150) : 0, [px, py] = portalSpot(x + Math.cos(a) * d, y + Math.sin(a) * d * .8); const m = mkMob({ k, x: px, y: py }); m.avq = q.id; mobs.push(m); } } }
    // escolta: o NPC espera no ponto de partida
    if (!escN) for (const q of AVQ) { if (q.av !== R.id || q.obj.type !== 'escort' || qst(q.id) !== 'a') continue; const de = avPt(q.obj.de), para = avPt(q.obj.para);
      const s = SV.quests[q.id], o = s.c ? para : de, wp = []; for (let k = 1; k <= 6; k++) wp.push(portalSpot(de[0] + (para[0] - de[0]) * k / 6, de[1] + (para[1] - de[1]) * k / 6));
      escN = { q, id: q.obj.npc, x: o[0], y: o[1], hx: 0, hy: 0, dir: 'down', st: 'idle', t: 0, an: 0, region: R.id, hp: 100, mhp: 100, wp, w: 0, prog: 0, emb: 0, ms: [], preso: 0, fala: 0, fim: !!s.c }; npcs = npcs.filter(n => n.id !== q.obj.npc); break; }
    if (escN && (escN.region !== R.id || (qst(escN.q.id) !== 'a'))) { for (const m of escN.ms) if (!m.dead) m.resp = 1e9, m.dead = true; escN = null; }
    // vigília: começa quando o herói entra no círculo
    if (!vig) for (const q of AVQ) { if (q.av !== R.id || q.obj.type !== 'hold' || qst(q.id) !== 'a' || qReady(q)) continue; const [x, y] = avPt(q.obj.pt); vig = { q, x, y, region: R.id, sp: 3, k: 0, ativo: false, fora: 0 }; break; }
    if (vig && (vig.region !== R.id || qst(vig.q.id) !== 'a' || qReady(vig.q))) vig = null;
    // ondas: começa quando o herói chega perto do ponto
    for (const q of AVQ) { if (q.av !== R.id || q.obj.type !== 'wave' || qst(q.id) !== 'a' || qReady(q) || onda) continue; const [x, y] = avPt(q.obj.pt);
      if (Math.hypot(P.x - x, P.y - y) < 260) { onda = { q, i: -1, ms: [], x, y }; msg('Eles estão vindo! Defenda o local!', '#ff8a6a'); SND.play('carga'); } }
  }
  if (comp) {   // o acompanhante segue o herói, fala de vez em quando
    if (comp.region !== R.id) { comp.region = R.id; comp.x = P.x - 30; comp.y = P.y + 30; }
    const dx = P.x - comp.x, dy = P.y - comp.y, d = Math.hypot(dx, dy);
    if (d > 300) { comp.x = P.x - 30; comp.y = P.y + 30; }
    if (d > 70) { const sp = Math.min(d - 60, 160 * dt * (d > 160 ? 1.6 : 1)); comp.x += dx / d * sp; comp.y += dy / d * sp; comp.st = 'walk'; comp.dir = dirTo(dx, dy); } else comp.st = 'idle';
    comp.t += dt; comp.an += dt; if (comp.say) { comp.say.t -= dt; if (comp.say.t <= 0) comp.say = null; }
    comp.fala -= dt; if (comp.fala <= 0) { comp.fala = rnd(22, 38); const q = comp.A.passos.map((_, i) => QBY[`av_${comp.A.reg}_${i + 1}`]).find(q => qst(q.id) === 'a' || qAvail(q));
      const L = (q && q.diz && q.diz.length ? q.diz : comp.A.falas) || []; if (L.length) comp.say = { text: L[Math.floor(Math.random() * L.length)], t: 5 }; }
  }
  if (escN && !escN.fim) { const E = escN, o = E.q.obj, s = SV.quests[E.q.id], vivos = E.ms.filter(m => !m.dead), dP = Math.hypot(P.x - E.x, P.y - E.y);
    E.t += dt; E.an += dt; if (E.say) { E.say.t -= dt; if (E.say.t <= 0) E.say = null; } E.fala -= dt;
    const fala = (t) => { if (E.fala <= 0) { E.say = { text: t, t: 3 }; E.fala = 5; } };
    let hits = 0; for (const m of vivos) if (Math.hypot(m.x - E.x, m.y - E.y) < 75) { hits++; if (!m.agg || Math.random() < dt * .5) { m.agg = true; } }
    E.hp -= hits * dt * 2.2;
    if (E.hp <= 0) { msg(`${NPCS[E.id].n} caiu! Volte e tente de novo.`, '#ff8a7a'); SND.play('death'); for (const m of vivos) { m.resp = 1e9; m.dead = true; } escN = null; return; }
    if (vivos.length) { E.st = 'idle'; fala('Me proteja!'); }
    else if (dP > 220) { E.st = 'idle'; fala('Espere! Não me deixe sozinho!'); }
    else { const [tx, ty] = E.wp[E.w], dx = tx - E.x, dy = ty - E.y, d = Math.hypot(dx, dy);
      if (d < 12) { E.w++; E.preso = 0;
        const nE = o.emb.length; if (E.emb < nE && E.w >= Math.ceil((E.emb + 1) * 6 / (nE + 1))) { const [k, n] = o.emb[E.emb++]; msg('Emboscada!', '#ff8a6a'); SND.play('carga');
          for (let i = 0; i < n; i++) { const a = rnd(0, 6.28), [px, py] = portalSpot(E.x + Math.cos(a) * 200, E.y + Math.sin(a) * 160); const m = mkMob({ k, x: px, y: py }); m.agg = true; m.onda = 1; m.avq = E.q.id; mobs.push(m); E.ms.push(m); } }
        if (E.w >= E.wp.length) { E.fim = true; E.st = 'idle'; s.c = 1; E.say = { text: 'Conseguimos! Obrigado!', t: 4 }; msg(`${E.q.t} — completa! Volte a falar com ${NPCS[qTurnIn(E.q)].n}.`, '#f4b840'); SND.play('done'); save(); } }
      else { const bx = E.x, by = E.y, sp = 75 * dt; E.x += dx / d * sp; E.y += dy / d * sp; collideCircle(E, 10); E.st = 'walk'; E.dir = dirTo(dx, dy);
        if (Math.hypot(E.x - bx, E.y - by) < sp * .3) { E.preso += dt; if (E.preso > 1.2) { E.x = tx; E.y = ty; E.preso = 0; } } } }
  } else if (escN) { escN.t += dt; escN.an += dt; escN.st = 'idle'; if (escN.say) { escN.say.t -= dt; if (escN.say.t <= 0) escN.say = null; } }
  if (vig) { const V = vig, o = V.q.obj, s = SV.quests[V.q.id], dP = Math.hypot(P.x - V.x, (P.y - V.y) / .75);
    if (!V.ativo && dP < VIG_R && V.q.conv && pdUma(V.q, 'vig')) { SND.play('sino'); conversa(V.q.conv.vig); return; }
    if (!V.ativo && dP < VIG_R) { V.ativo = true; msg('A vigília começou! Fique dentro do círculo.', '#ffd84a'); SND.play('carga'); }
    if (V.ativo && !P.dead) {
      if (dP < VIG_R + 20) { s.t = (s.t || 0) + dt; V.fora = 0; V.sp -= dt;
        if (V.sp <= 0) { V.sp = 7; const k = o.ks[V.k++ % o.ks.length]; for (let i = 0; i < 2; i++) { const a = rnd(0, 6.28), [px, py] = portalSpot(V.x + Math.cos(a) * 260, V.y + Math.sin(a) * 200); const m = mkMob({ k, x: px, y: py }); m.agg = true; m.onda = 1; m.avq = V.q.id; mobs.push(m); } }
        if (s.t >= o.seg) { s.c = 1; s.t = o.seg; msg(o.fim || 'Vigília cumprida!', '#f4b840'); msg(`${V.q.t} — completa!`, '#f4b840'); SND.play('done'); vig = null; save(); }
      } else if ((V.fora += dt) > .1 && V.fora < .2) msg('Volte para o círculo! A vigília está parada.', '#ff8a6a'); }
  }
  if (onda) { const { q } = onda;
    if (qst(q.id) !== 'a' || P.dead) { onda = null; return; }
    if (onda.ms.every(m => m.dead)) { onda.i++;
      if (onda.i >= q.obj.ondas.length) { SV.quests[q.id].c = 1; msg(q.obj.fim || 'Local defendido!', '#f4b840'); msg(`${q.t} — completa!`, '#f4b840'); SND.play('done'); onda = null; save(); return; }
      const [k, n] = q.obj.ondas[onda.i]; onda.ms = []; msg(`Onda ${onda.i + 1}/${q.obj.ondas.length}!`, '#ff8a6a');
      for (let i = 0; i < n; i++) { const a = rnd(0, 6.28), [px, py] = portalSpot(onda.x + Math.cos(a) * 230, onda.y + Math.sin(a) * 180); const m = mkMob({ k, x: px, y: py }); m.agg = true; m.onda = 1; m.avq = q.id; mobs.push(m); onda.ms.push(m); } }
  }
}
// ---------------------------------------------------------------- heróis aliados da história (tanque e curandeira)
// Aldric (cruzado, segura os inimigos) e Seraphine (druida, cura você e ele) lutam do seu lado em algumas missões da
// história e entram com você na raid. Os inimigos perto do tanque passam a bater nele (m.alvo); habilidades dos chefes continuam em você.
const ALI = [];
const ALI_DEF = { aldric: { id: 'ali_aldric', papel: 'tanque', oi: 'Aldric, a seu lado. Como nos velhos tempos!', falas: ['Atrás do meu escudo!', 'Minha filha tem a sua idade. Ela quer ser guarda... eu rezo para que não precise.', 'Vinte anos de guarda e nunca vi nada assim.', 'Eu seguro, você bate!', 'Se eu cair, não pare.'] },
  seraphine: { id: 'ali_seraphine', papel: 'cura', oi: 'Cheguei. Deixe as feridas comigo.', falas: ['Eu cuido das feridas. Você cuida do resto.', 'Trezentos anos de vida e nunca tive tanto medo.', 'A floresta empresta a força dela pra gente.', 'Respire. Eu estou aqui.', 'Não morra. Eu não aprendi a trazer ninguém de volta.'] },
  lyssa: { id: 'ali_lyssa', papel: 'arco', oi: 'Achou que ia caçar sem mim?', falas: ['Flecha no olho, sempre no olho.', 'Três semanas sem dormir. Vale a pena por uma luta dessas.', 'Eu cubro de longe. Não fique na minha linha!', 'Ainda vou contar essa na taverna.', 'Mais um. E mais um.'] },
  thorgar: { id: 'ali_thorgar', papel: 'dps', oi: 'Barbaferro não perde luta boa!', falas: ['Meu avô lutou contra coisa pior. Acho.', 'HAH! Esse aí sentiu!', 'Machado afiado, barba trançada, coração quente!', 'Dragões, cultistas... tudo cai igual.', 'Não fico velho pra ficar parado!'] },
  aerin: { id: 'ali_aerin', papel: 'cura', oi: 'A lua me trouxe até você. Eu cuido de nós.', falas: ['Eu escuto a Fenda à noite. Ela não tem nome... e tem fome.', 'Lunária vai lembrar de você.', 'Respire. A luz da lua ainda está do nosso lado.', 'Gor, Sanvari, lunares... juntos. Como deveria ser.', 'Se eu cair, não olhe para trás.'] },
  rhaz: { id: 'ali_rhaz', papel: 'tanque', oi: 'Rhaz de Rakk\'Gor! Gor não deixa amigo lutar sozinho!', falas: ['Bate neles, eu aguento!', 'Meus guerreiros ouvem sussurros à noite. Hoje eles vão ouvir o meu grito.', 'Escudo no chão é escudo perdido!', 'Mais forte que a montanha!', 'Pela honra de Rakk\'Gor!'] },
  ozren: { id: 'ali_ozren', papel: 'magia', oi: 'Ozren, arquimago errante. Vamos acabar com isso depressa.', falas: ['Cada feitiço tem um preço. Este eu pago com gosto.', 'Interessante... muito interessante.', 'Fique longe da minha mira!', 'Já li sobre coisas assim. Nunca achei que veria.', 'A magia não é força. É paciência. Agora, força!'] },
  sola: { id: 'ali_sola', papel: 'arco', oi: 'Sola, vigia de Folháurea. Meu arco é seu.', falas: ['Eu vejo tudo lá de cima. Hoje vejo daqui.', 'O sol não erra, eu também não.', 'Mais um que não volta para a Fenda.', 'Os Sanvari lembram de quem luta ao lado deles.', 'Abaixe a cabeça!'] } };
Object.assign(ALI_DEF, {   // irmãos da Ordem do Leão (missões pessoais do Dallarian)
  esp_tome: { id: 'ali_esp_tome', papel: 'tanque', oi: 'Olha só, o caçula cresceu!', falas: ['Essa doeu? Em mim não dói mais nada!', 'Quem fez o pão hoje? Saudade de pão.', 'Pelo Leão!'] },
  esp_caio: { id: 'ali_esp_caio', papel: 'dps', oi: 'Esquerda, menino! Você sempre esquece a esquerda!', falas: ['Continua lento, hein?', 'Essa finta fui eu que te ensinei!', 'Dez anos sem treinar e ainda sou melhor!'] },
  esp_beatriz: { id: 'ali_esp_beatriz', papel: 'cura', oi: 'Segure firme. Desta vez, estamos todos aqui.', falas: ['Respire. Eu seguro a luz.', 'Você nunca esteve sozinho.', 'O Leão não abandona os seus.'] } });
const ALI_HP = { tanque: [400, 125], cura: [250, 60], dps: [320, 85], arco: [280, 70], magia: [260, 65] };
function aliQuem() {
  if (R.id === 'dg_covil' && (qst(DUNGEONS.covil.quest) === 'a' || dgFeita('covil'))) return ['aldric', 'seraphine', 'lyssa', 'thorgar'];
  const s = new Set(); for (const q of QUESTS) if (q.aliados && q.av === R.id && qst(q.id) === 'a' && pdAliSe(q)) q.aliados.forEach(a => s.add(a)); return [...s];
}
let aliT = 0;
// folhas próprias dos heróis (img/ali_<k>_idle/walk/attack, feitas com gpt/heroi_ini.py + heroi_anim2.py); sem folha, usa o desenho de NPC
const ALI_IM = {}, ALI_FOLHA = ['aldric', 'seraphine', 'lyssa', 'thorgar', 'teodora', 'livia', 'esp_tome', 'esp_beatriz', 'esp_caio'];
const FH_IM = {};   // NPCs desenhados com a folha de um herói (ex.: sentinelas e aventureiros elfos noturnos de Lunária)
function folhaHeroi(p) { if (!FH_IM[p]) { FH_IM[p] = {}; for (const s of ['idle', 'walk']) { const i = new Image(); i.src = 'img/' + p + '_' + s + '.png'; FH_IM[p][s] = i; } } return FH_IM[p]; }
function aliImg(k) { if (!ALI_FOLHA.includes(k)) return null; if (!ALI_IM[k]) { ALI_IM[k] = {}; for (const s of ['idle', 'walk', 'attack']) { const i = new Image(); i.src = 'img/ali_' + k + '_' + s + '.png'; ALI_IM[k][s] = i; } } return ALI_IM[k]; }
function aliDraw(A, cx, cy) { const I = aliImg(A.k); if (!I || !I.idle.complete || !I.idle.width) return false;
  const st = A.atk > 0 ? 'attack' : A.st === 'walk' ? 'walk' : 'idle', SH = I[st].complete && I[st].width ? I[st] : I.idle, c = celOf(SH), r = Math.max(0, ROWS.indexOf(A.dir));
  const f = frameOf(st === 'walk' ? PA_WALK2 : PA[st], st === 'attack' ? .5 - A.atk : A.t), x = Math.round(A.x - cx), y = Math.round(A.y - cy);
  ctx.fillStyle = 'rgba(30,18,10,.28)'; ctx.beginPath(); ctx.ellipse(x + 2, y + 4, 12, 9, 0, 0, 7); ctx.fill();
  const esp = A.k.startsWith('esp_'); if (esp) { ctx.save(); ctx.globalAlpha *= .72 + .1 * Math.sin(gt * 3 + A.x); }
  ctx.drawImage(SH, f * c, r * c, c, c, x - c / 2, y - c / 2, c, c); if (esp) ctx.restore(); txt(NPCS[A.id].n, x, y - 36, '#9fe0ff', 'center', 9); return true; }
function aliHit(A, v, m) { if (A.morto) return; v = Math.max(1, Math.round(v * (A.papel === 'tanque' ? .5 : 1))); A.hp -= v; num(A.x, A.y - 46, v, '#ff8a7a');
  if (A.hp <= 0) { A.hp = 0; A.morto = 8; A.st = 'idle'; A.say = { text: A.papel === 'tanque' ? 'Não... aguenta você!' : 'Eu... não consigo...', t: 3 }; msg(`${NPCS[A.id].n} caiu! Ele se levanta quando a luta acabar.`, '#ff8a7a'); for (const o of mobs) if (o.alvo === A) o.alvo = null; } }
function aliBate(A, m, v, cor) { if (m.dead || m.evade) return; A.atk = .5; m.hp -= v; m.flash = .12; m.show = 4; m.agg = true; num(m.x + rnd(-5, 5), m.y - 26, v, cor); if (m.hp <= 0) kill(m); }
function aliUpd(dt) {
  aliT -= dt;
  if (aliT <= 0) { aliT = .5; const quem = aliQuem();
    for (let i = ALI.length - 1; i >= 0; i--) if (!quem.includes(ALI[i].k) || ALI[i].region !== R.id) { for (const o of mobs) if (o.alvo === ALI[i]) o.alvo = null; ALI.splice(i, 1); }
    for (const k of quem) if (!ALI.some(a => a.k === k)) { const d = ALI_DEF[k]; if (!d) continue; const [h0, h1] = ALI_HP[d.papel] || ALI_HP.dps, mhp = h0 + SV.lvl * h1;
      ALI.push({ k, id: d.id, papel: d.papel, x: P.x + (d.papel === 'tanque' ? 40 : -40), y: P.y + 30, hx: 0, hy: 0, dir: 'down', st: 'idle', t: 0, an: 0, region: R.id, hp: mhp, mhp, cd: 0, cd2: 0, tau: 0, morto: 0, fala: rnd(14, 24), falas: d.falas, say: d.oi ? { text: d.oi, t: 4 } : null }); } }
  const inim = mobs.filter(m => !m.dead && m.agg && !m.evade && Math.hypot(m.x - P.x, m.y - P.y) < 520);
  const SLOT = [[45, 25], [-45, 25], [62, -22], [-62, -22]];
  ALI.forEach((A, i) => A.slot = SLOT[i % 4]);
  for (const A of ALI) {
    A.t += dt; A.an += dt; A.atk = Math.max(0, (A.atk || 0) - dt); A.cd -= dt; A.cd2 -= dt; A.tau -= dt; if (A.say) { A.say.t -= dt; if (A.say.t <= 0) A.say = null; }
    A.fala -= dt; if (A.fala <= 0) { A.fala = rnd(25, 45); A.say = { text: A.falas[Math.floor(Math.random() * A.falas.length)], t: 5 }; }
    if (A.morto) { if (!inim.length) { A.morto -= dt; if (A.morto <= 0) { A.morto = 0; A.hp = A.mhp * .5; A.say = { text: 'Ainda estou de pé.', t: 3 }; } } continue; }
    if (!inim.length) A.hp = Math.min(A.mhp, A.hp + A.mhp * .05 * dt);
    let gx, gy, alvo = null;
    if (A.papel === 'tanque' && inim.length) {
      alvo = P.target && !P.target.dead && inim.includes(P.target) ? P.target : inim.reduce((b, m) => Math.hypot(m.x - A.x, m.y - A.y) < Math.hypot(b.x - A.x, b.y - A.y) ? m : b);
      const d = Math.hypot(alvo.x - A.x, alvo.y - A.y) || 1, r = MOBS[alvo.k].r + 26; gx = alvo.x - (alvo.x - A.x) / d * r; gy = alvo.y - (alvo.y - A.y) / d * r;
      if (A.tau <= 0) { A.tau = 1; for (const m of inim) if (Math.hypot(m.x - A.x, m.y - A.y) < 340 && m.alvo !== A) { m.alvo = A; } }   // Provocar
      if (d < r + 20 && A.cd <= 0) { A.cd = 1.1; aliBate(A, alvo, Math.round((10 + SV.lvl * 5) * rnd(.9, 1.1)), '#9ac8ff'); fxs.push({ kind: 'risco', t: 0, x: alvo.x, y: alvo.y - 8, ang: Math.atan2(alvo.y - A.y, alvo.x - A.x), L: 40, c: '#cfe4ff' }); SND.play('espada'); A.dir = dirTo(alvo.x - A.x, alvo.y - A.y); }
    } else if (A.papel === 'cura') {
      gx = P.x - 70; gy = P.y + 40;
      if (A.cd <= 0) { const tq = ALI.find(a => a.papel === 'tanque' && !a.morto), op = [[P, P.hp / maxHp()], ...(tq ? [[tq, tq.hp / tq.mhp]] : [])].filter(([, f]) => f < .9).sort((a, b) => a[1] - b[1]);
        if (op.length && !P.dead) { const [o] = op[0], v = Math.round(o === P ? maxHp() * .16 : o.mhp * .12); if (o === P) P.hp = Math.min(maxHp(), P.hp + v); else o.hp = Math.min(o.mhp, o.hp + v);
          num(o.x, o.y - 50, '+' + v + ' vida', '#7fe07f'); fxs.push({ kind: 'clarao', t: 0, x: o.x, y: o.y }); SND.play('cura'); A.cd = 2.2; A.atk = .5; A.say = A.say || (Math.random() < .15 ? { text: o === P ? 'Segura firme!' : NPCS[tq.id].n + ', aguenta!', t: 2 } : null); } }
      const m = P.target && !P.target.dead && Math.hypot(P.target.x - A.x, P.target.y - A.y) < 320 ? P.target : null;
      if (m && A.cd2 <= 0) { A.cd2 = 1.8; fxs.push({ kind: 'raioluz', t: 0, x0: A.x, y0: A.y - 20, x1: m.x, y1: m.y - 10 }); fxs.push({ kind: 'luzinha', t: 0, x: m.x, y: m.y }); aliBate(A, m, Math.round((6 + SV.lvl * 2.5) * rnd(.9, 1.1)), '#b8ff9a'); }
    }
    else if (A.papel === 'dps' && inim.length) {   // corpo a corpo: vai no alvo do herói e bate forte
      alvo = P.target && !P.target.dead && inim.includes(P.target) ? P.target : inim.reduce((b, m) => Math.hypot(m.x - A.x, m.y - A.y) < Math.hypot(b.x - A.x, b.y - A.y) ? m : b);
      const d = Math.hypot(alvo.x - A.x, alvo.y - A.y) || 1, r = MOBS[alvo.k].r + 22; gx = alvo.x - (alvo.x - A.x) / d * r + 14; gy = alvo.y - (alvo.y - A.y) / d * r;
      if (d < r + 24 && A.cd <= 0) { A.cd = .9; aliBate(A, alvo, Math.round((12 + SV.lvl * 6) * rnd(.9, 1.15)), '#ffc890'); fxs.push({ kind: 'risco', t: 0, x: alvo.x, y: alvo.y - 8, ang: Math.atan2(alvo.y - A.y, alvo.x - A.x) + .6, L: 46, c: '#ffd9a0' }); SND.play('espada'); A.dir = dirTo(alvo.x - A.x, alvo.y - A.y); }
    } else if ((A.papel === 'arco' || A.papel === 'magia') && inim.length) {   // à distância: fica perto de você e atira no seu alvo
      gx = P.x + A.slot[0] * 1.4; gy = P.y + A.slot[1] + 30;
      const m = P.target && !P.target.dead && inim.includes(P.target) ? P.target : inim.reduce((b, o) => Math.hypot(o.x - A.x, o.y - A.y) < Math.hypot(b.x - A.x, b.y - A.y) ? o : b);
      const dm = Math.hypot(m.x - A.x, m.y - A.y);
      if (dm < 360 && A.cd <= 0) { A.cd = A.papel === 'arco' ? 1.1 : 1.6; A.dir = dirTo(m.x - A.x, m.y - A.y);
        if (A.papel === 'arco') { aliBate(A, m, Math.round((9 + SV.lvl * 4.5) * rnd(.9, 1.15)), '#ffe08a'); fxs.push({ kind: 'risco', t: 0, x: m.x, y: m.y - 10, ang: Math.atan2(m.y - A.y, m.x - A.x), L: Math.min(dm, 90), c: '#fff2b0' }); SND.play('flecha'); }
        else { aliBate(A, m, Math.round((13 + SV.lvl * 6.5) * rnd(.9, 1.15)), '#d8a8ff'); fxs.push({ kind: 'risco', t: 0, x: m.x, y: m.y - 10, ang: Math.atan2(m.y - A.y, m.x - A.x), L: dm, c: '#b080ff' }); fxs.push({ kind: 'blast', t: 0, x: m.x, y: m.y, r: 30, c: '#9c5cff' }); SND.play('arcano'); } }
    }
    if (gx === undefined) { gx = P.x + A.slot[0]; gy = P.y + A.slot[1]; }
    const dx = gx - A.x, dy = gy - A.y, d = Math.hypot(dx, dy);
    if (d > 500) { A.x = P.x; A.y = P.y + 30; }
    if (d > 14) { const sp = Math.min(d, (inim.length ? 150 : 160) * dt * (d > 160 ? 1.6 : 1)); A.x += dx / d * sp; A.y += dy / d * sp; collideCircle(A, 10); A.st = 'walk'; A.dir = dirTo(dx, dy); } else A.st = 'idle';
  }
}
// ---------------------------------------------------------------- totem da xamã (habilidade X): cura um pouco a cada segundo quem está no círculo
const totens = [], TOTEM_R = 130;
function totemUpd(dt) {
  for (let i = totens.length - 1; i >= 0; i--) { const t = totens[i]; t.t += dt; t.tick -= dt;
    if (t.t >= t.dur) { fxs.push({ kind: 'blast', t: .2, x: t.x, y: t.y, r: 20, c: '#6fe0a0' }); totens.splice(i, 1); continue; }
    if (t.tick <= 0) { t.tick = 1; t.pulso = .6; const perto = o => Math.hypot(o.x - t.x, (o.y - t.y) / .8) < TOTEM_R, k = .035 * (T('egide') ? 1.5 : 1) * spellPow();
      if (perto(P) && !P.dead && !P.fantasma && P.hp < maxHp()) curar(maxHp() * k);
      for (const A of ALI) if (!A.morto && A.hp < A.mhp && perto(A)) A.hp = Math.min(A.mhp, A.hp + A.mhp * k); }
    t.pulso = Math.max(0, (t.pulso || 0) - dt); }
}
function drawTotemChao(cx, cy) { for (const t of totens) { const x = Math.round(t.x - cx), y = Math.round(t.y - cy), a = Math.min(1, t.t / .3, (t.dur - t.t) / .4);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = .13 * a; ctx.fillStyle = '#3fe08a'; ctx.beginPath(); ctx.ellipse(x, y, TOTEM_R, TOTEM_R * .8, 0, 0, 7); ctx.fill();
  ctx.globalAlpha = .5 * a; ctx.strokeStyle = '#8affb0'; ctx.lineWidth = 2; ctx.beginPath(); ctx.ellipse(x, y, TOTEM_R, TOTEM_R * .8, 0, 0, 7); ctx.stroke();
  if (t.pulso) { const k = 1 - t.pulso / .6; ctx.globalAlpha = (1 - k) * .8 * a; ctx.lineWidth = 3; ctx.beginPath(); ctx.ellipse(x, y, TOTEM_R * k, TOTEM_R * .8 * k, 0, 0, 7); ctx.stroke(); } ctx.restore(); } }
function drawTotem(t, cx, cy) { const im = IM.totem, x = Math.round(t.x - cx), y = Math.round(t.y - cy), g = Math.min(1, t.t / .25), a = Math.min(1, (t.dur - t.t) / .4);
  ctx.globalAlpha = .3 * a; ctx.fillStyle = '#1e120a'; ctx.beginPath(); ctx.ellipse(x + 1, y + 1, 5 * g, 4 * g, 0, 0, 7); ctx.fill(); ctx.globalAlpha = a;
  if (im && im.width) { const w = Math.round(im.width * g), h = Math.round(im.height * g); ctx.drawImage(im, x - (w >> 1), y - (h >> 1), w, h); }
  const b = .5 + .5 * Math.sin(gt * 5); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = (.35 + .3 * b) * a; ctx.fillStyle = '#5affa0'; ctx.beginPath(); ctx.arc(x, y, 1.5 + b * .5, 0, 7); ctx.fill(); ctx.restore();
  ctx.globalAlpha = 1; bar(x - 7, y - 13, 14, 2, 1 - t.t / t.dur, '#6fe0a0'); }
function drawRelampago(f, cx, cy) {   // raio em zigue-zague que muda de forma a cada instante
  if (f.t < 0) return; const a = Math.max(0, 1 - f.t / .34), x0 = f.x0 - cx, y0 = f.y0 - cy, x1 = f.x1 - cx, y1 = f.y1 - cy, L = Math.hypot(x1 - x0, y1 - y0) || 1, n = Math.max(3, Math.round(L / 22)), q = Math.floor(f.t * 24), nx = -(y1 - y0) / L, ny = (x1 - x0) / L;
  const al = i => { const v = Math.sin((i + 1) * 127.1 + f.s * 31.7 + q * 74.7) * 43758.5; return (v - Math.floor(v)) * 2 - 1; }, pts = [[x0, y0]];
  for (let i = 1; i < n; i++) { const u = i / n, d = al(i) * 13; pts.push([x0 + (x1 - x0) * u + nx * d, y0 + (y1 - y0) * u + ny * d]); } pts.push([x1, y1]);
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  const tr = () => { ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.stroke(); }, g = .55 + .45 * f.k;
  for (const [w, c, o] of [[12, '#1a7ad0', .35], [6, '#4ad8ff', .65], [2.2, '#f0ffff', 1]]) { ctx.globalAlpha = a * o; ctx.strokeStyle = c; ctx.lineWidth = w * g; tr(); }
  ctx.lineWidth = 1.4; ctx.strokeStyle = '#a8f4ff'; ctx.globalAlpha = a * .8; for (let i = 1; i < n; i += 2) { const [x, y] = pts[i], d = al(i + 40) * 16, e = al(i + 80) * 14; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + nx * d + e * .4, y + ny * d + e * .4); ctx.lineTo(x + nx * d * 1.7 + e, y + ny * d * 1.6 + e * .6); ctx.stroke(); }
  ctx.globalAlpha = a * .9; ctx.fillStyle = '#bff8ff'; ctx.beginPath(); ctx.arc(x1, y1, 7 * g * a, 0, 7); ctx.fill(); ctx.restore(); }
// ---------------------------------------------------------------- plantas da druida (habilidade B)
const plantas = [];
function plantUpd(dt) {
  for (let i = plantas.length - 1; i >= 0; i--) { const p = plantas[i]; p.t += dt; p.cd -= dt; p.at = Math.max(0, p.at - dt);
    if (p.t >= p.dur || R.dg !== undefined && false) { fxs.push({ kind: 'blast', t: .2, x: p.x, y: p.y, r: 18, c: '#6fe060' }); plantas.splice(i, 1); continue; }
    let alvo = null, bd = 230; for (const m of alive()) { const d = Math.hypot(m.x - p.x, m.y - p.y); if (d < bd) { bd = d; alvo = m; } }
    if (alvo) p.dir = dirTo(alvo.x - p.x, alvo.y - p.y);
    if (alvo && p.cd <= 0) { p.cd = .5; p.at = .3;   // espinho verde: dano um pouco menor que o ataque básico
      const [v, c] = rollCrit(atkDmg() * .6 * spellPow() * (1 + .1 * T('pesado')) * rnd(.9, 1.1)); hurt(alvo, v, c, '#a8ff90'); SND.play('espinho'); if (T('dru_veneno')) sangra(alvo, atkDmg() * .15 * T('dru_veneno'), 4, '#9cf07a');
      fxs.push({ kind: 'raioluz', t: 0, x0: p.x, y0: p.y - 10, x1: alvo.x, y1: alvo.y - 10, verde: 1 }); fxs.push({ kind: 'blast', t: .2, x: alvo.x, y: alvo.y, r: 14, c: '#5fd04a' }); } }
}
function drawPlanta(p, cx, cy) {
  const img = IM.mob_planta, C = 112, x = Math.round(p.x - cx), y = Math.round(p.y - cy), cres = Math.min(1, p.t / .35), some = Math.min(1, (p.dur - p.t) / .4);
  ctx.fillStyle = 'rgba(30,18,10,.25)'; ctx.beginPath(); ctx.ellipse(x + 1, y + 2, 8, 6, 0, 0, 7); ctx.fill();
  ctx.globalAlpha = Math.max(0, some); const S = Math.round(C * .4 * cres), A = MA[p.at > 0 ? 'attack' : 'idle'], ri = ROWS.indexOf(p.dir), f = p.at > 0 ? Math.min(A.n - 1, Math.floor((.3 - p.at) * A.fps * 1.33)) : Math.floor(p.t * A.fps) % A.n;
  if (img && img.complete && img.width) ctx.drawImage(img, f * C, (A.row + ri) * C, C, C, x - S / 2, y - S / 2 - 3, S, S);
  else { ctx.fillStyle = '#4fd040'; ctx.beginPath(); ctx.arc(x, y - 6, 6 * cres, 0, 7); ctx.fill(); }
  ctx.globalAlpha = 1; bar(x - 9, y - 22, 18, 2, 1 - p.t / p.dur, '#6fe060');
}
// ---------------------------------------------------------------- objetivo da missão escolhida (toque na missão do lado direito)
// SV.foco = missão escolhida (sem escolha = a primeira da lista). alvoQ diz onde ir; se for em outra região, a seta aponta para a saída certa.
function focoQ() { const ativas = QUESTS.filter(q => qst(q.id) === 'a'); return ativas.find(q => q.id === SV.foco) || ativas.sort((a, b) => qReady(b) - qReady(a))[0] || null; }
function ptReg(reg, p) { const r = WORLD.regions[reg]; if (!r) return null; if (reg === R.id || p[0] > 1) return p[0] > 1 ? [p[0], p[1]] : avPt(p); return [p[0] * r.w, p[1] * r.h]; }
function centroSpawns(reg, k) { const L = (WORLD.regions[reg].spawns || []).filter(s => s.k === k); if (!L.length) return null; let x = 0, y = 0; for (const s of L) { x += s.x; y += s.y; } x /= L.length; y /= L.length;
  const s0 = L.reduce((b, s) => Math.hypot(s.x - x, s.y - y) < Math.hypot(b.x - x, b.y - y) ? s : b); return [s0.x, s0.y, Math.min(420, 80 + Math.sqrt(L.length) * 60)]; }
function regiaoDe(lista) { if (lista.includes(R.id)) return R.id; let best = null, bd = 1e9; for (const id of lista) { const d = rotaAte(id, true); if (d < bd) { bd = d; best = id; } } return best || lista[0]; }
function alvoQ(q) {
  if (!q) return null; const o = q.obj, nome = q.t;
  if (qReady(q) || o.type === 'talk') { const id = qReady(q) ? qTurnIn(q) : o.npc, n = R && npcs.find(n => n.id === id); if (n) return { region: R.id, x: n.x, y: n.y, r: 0, nome }; const sp = npcSpot(id); return sp && { region: sp.region, x: sp.x, y: sp.y, r: 0, nome }; }
  if (o.type === 'inspect') { const st = SV.quests[q.id] || {}, f = st.f || []; const i = o.pts.findIndex((p, k) => !f.includes(k)); if (i < 0) return null; const [x, y] = ptReg(q.av, o.pts[i]); return { region: q.av, x, y, r: 0, nome }; }
  if (o.type === 'escort') { if (escN && escN.q === q) return { region: R.id, x: escN.x, y: escN.y, r: 0, nome }; const [x, y] = ptReg(q.av, o.de); return { region: q.av, x, y, r: 0, nome }; }
  if (o.type === 'hold' || o.type === 'wave') { const [x, y] = ptReg(q.av, o.pt); return { region: q.av, x, y, r: 120, nome }; }
  if (q.spawns && q.av) { const [x, y] = ptReg(q.av, q.spawns[0][2]); return { region: q.av, x, y, r: 160, nome }; }
  const mob = o.mob; if (mob && MOBS[mob]) {
    const D = MOBS[mob], dg = D.dgBoss && DUNGEONS[D.dgBoss];
    if (dg) { if (R.id === 'dg_' + D.dgBoss) { const c = centroSpawns(R.id, mob); if (c) return { region: R.id, x: c[0], y: c[1], r: 0, nome }; } return { region: dg.region, x: dg.x, y: dg.y, r: 0, nome, dg: D.dgBoss }; }
    const regs = Object.keys(WORLD.regions).filter(id => (WORLD.regions[id].spawns || []).some(s => s.k === mob)); if (regs.length) { const rg = regiaoDe(regs), c = centroSpawns(rg, mob); return { region: rg, x: c[0], y: c[1], r: c[2], nome }; } }
  if (o.type === 'collect') { const regs = Object.keys(WORLD.regions).filter(id => (WORLD.regions[id].nodes || []).some(n => n.item === o.item)); if (regs.length) { const rg = regiaoDe(regs), L = WORLD.regions[rg].nodes.filter(n => n.item === o.item);
    const ref = rg === R.id ? P : { x: WORLD.regions[rg].w / 2, y: WORLD.regions[rg].h / 2 }, n = L.reduce((b, n) => Math.hypot(n.x - ref.x, n.y - ref.y) < Math.hypot(b.x - ref.x, b.y - ref.y) ? n : b); return { region: rg, x: n.x, y: n.y, r: 120, nome }; } }
  return null;
}
// caminho de regiões (pelas saídas) até a região do objetivo: devolve o ponto da saída a tomar (ou a distância, com so = true)
const SAIDA_PT = (r, side) => ({ W: [30, r.h / 2], E: [r.w - 30, r.h / 2], N: [r.w / 2, 30], S: [r.w / 2, r.h - 30] }[side]);
function rotaAte(dest, so) {
  if (!R || dest === R.id) return so ? 0 : null; const vem = { [R.id]: null }, fila = [R.id];
  while (fila.length) { const id = fila.shift(); if (id === dest) break; for (const ex of (WORLD.regions[id].exits || [])) if (WORLD.regions[ex.to] && !(ex.to in vem)) { vem[ex.to] = [id, ex]; fila.push(ex.to); } }
  if (!(dest in vem)) return so ? 1e9 : null; let id = dest, passos = 0, primeira = null; while (vem[id]) { passos++; if (vem[id][0] === R.id) primeira = vem[id][1]; id = vem[id][0]; }
  if (so) return passos; return primeira ? { x: SAIDA_PT(R, primeira.side)[0], y: SAIDA_PT(R, primeira.side)[1], para: WORLD.regions[primeira.to].name } : null;
}
let alvoT = 0, alvoCache = null;
function proxMain() {   // próxima missão da história quando nenhuma está ativa: o herói sempre sabe com quem falar (dono, dez/2026)
  if (QUESTS.some(q => q.esp === 'main' && qst(q.id) === 'a')) return null;
  const L = QUESTS.filter(q => q.esp === 'main' && !SV.quests[q.id] && (!q.req || qst(q.req) === 'd') && qFluent(q) && NPCS[q.giver]);
  const q = L.find(q => q.req) || L[0]; if (!q) return null;   // continuação da história que o herói já começou vem antes de um começo novo
  return { id: '__prox', t: q.t, giver: q.giver, real: q, lvOk: SV.lvl >= q.lv - 2, obj: { type: 'talk', npc: q.giver } };
}
function alvoAgora() {   // ponto NESTA região para onde a seta aponta: o objetivo, a saída a tomar, ou o portal da dungeon
  alvoT -= 1 / 60; if (alvoT > 0 && alvoCache !== undefined) return alvoCache; alvoT = .25;
  const pm = proxMain(), q = (SV.foco === '__prox' && pm) || focoQ() || pm, A = alvoQ(q); alvoCache = null; if (!A || !R) return null;
  if (A.region === R.id) alvoCache = { x: A.x, y: A.y, r: A.r, nome: A.nome, q };
  else if (R.dg) alvoCache = { x: R.saida[0], y: R.saida[1] - 90, r: 0, nome: 'Saída da dungeon', q };
  else { const rt = rotaAte(A.region); if (rt) alvoCache = { x: rt.x, y: rt.y, r: 0, nome: 'Vá para ' + rt.para, q, saida: 1 }; }
  return alvoCache;
}
function drawAlvo(cx, cy) {
  const A = alvoAgora(); if (!A || P.dead) return; const t = performance.now() / 1000;
  const sx = A.x - cx, sy = A.y - cy, dentro = sx > 20 && sy > 30 && sx < VW - 20 && sy < VH - 20;
  if (dentro) {   // marcador em cima do objetivo: área (se for área) + seta dourada pulando
    if (A.r) { ctx.save(); ctx.globalAlpha = .18 + .06 * Math.sin(t * 3); ctx.fillStyle = '#ffd23a'; ctx.beginPath(); ctx.ellipse(sx, sy, A.r, A.r * .75, 0, 0, 7); ctx.fill(); ctx.globalAlpha = .6; ctx.strokeStyle = '#ffd23a'; ctx.setLineDash([6, 6]); ctx.lineWidth = 2; ctx.stroke(); ctx.restore(); }
    const by = sy - 64 - 6 * Math.abs(Math.sin(t * 4)); ctx.fillStyle = '#ffd23a'; ctx.strokeStyle = '#1a1020'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(sx, by + 14); ctx.lineTo(sx - 9, by); ctx.lineTo(sx - 4, by); ctx.lineTo(sx - 4, by - 10); ctx.lineTo(sx + 4, by - 10); ctx.lineTo(sx + 4, by); ctx.lineTo(sx + 9, by); ctx.closePath(); ctx.fill(); ctx.stroke();
  }
  const d = Math.hypot(A.x - P.x, A.y - P.y); if (d < 90) return;
  const ang = Math.atan2(A.y - P.y, A.x - P.x), R0 = 54 + 4 * Math.sin(t * 5), px = P.x - cx + Math.cos(ang) * R0, py = P.y - cy - 16 + Math.sin(ang) * R0 * .8;
  ctx.save(); ctx.translate(px, py); ctx.rotate(ang); ctx.scale(1.4, 1.4); ctx.globalAlpha = .92; ctx.fillStyle = A.saida ? '#8cc8ff' : '#ffd23a'; ctx.strokeStyle = '#1a1020'; ctx.lineWidth = 2;
  ctx.beginPath(); ctx.moveTo(13, 0); ctx.lineTo(-6, -9); ctx.lineTo(-2, 0); ctx.lineTo(-6, 9); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore();
  if (A.saida) txt(A.nome, Math.round(P.x - cx), Math.round(P.y - cy) + 22, '#8cc8ff', 'center', 8);
}
function tocarTracker(x, y) {   // toque na missão do lado direito: escolhe/rastreia
  for (const el of document.querySelectorAll('#trk .tq')) { const b = el.getBoundingClientRect(); if (x >= b.left - 6 && x <= b.right + 6 && y >= b.top - 4 && y <= b.bottom + 4) {
    SV.foco = el.dataset.q; alvoT = 0; const q = SV.foco === '__prox' ? proxMain() : QBY[SV.foco]; if (!q) return true; const A = alvoQ(q); msg(A ? `Rastreando: ${q.t}${A.region !== R.id ? ' — em ' + WORLD.regions[A.region].name : ''}` : `Rastreando: ${q.t}`, '#ffd23a'); SND.play('quest'); save(); return true; } }
  return false;
}
document.addEventListener('pointerdown', e => { const el = e.target && e.target.closest && e.target.closest('#trk .tq'); if (!el || !R) return; e.preventDefault(); e.stopPropagation(); const b = el.getBoundingClientRect(); tocarTracker(b.left + 2, b.top + 2); }, true);
let last = performance.now(), saveT = 0;
function loop(now) {
  const dt = Math.min(.05, (now - last) / 1000); last = now; gt += dt;
  if (R && loadedN >= toLoad) {
    if (fadeDir === 1) { fade += dt * 4; if (fade >= 1) { fade = 1; fadeDir = -1; fadeCb && fadeCb(); fadeCb = null; } }
    else if (fadeDir === -1) { fade -= dt * 3; if (fade <= 0) { fade = 0; fadeDir = 0; } }
    if (!fadeDir && !conversando) update(dt);   // conversa em balões: o jogo inteiro espera
    SND.setMode(musicMode(), dayLight().a > .3);
    saveT += dt; if (saveT > 5) { saveT = 0; save(); }
  }
  render(); flushText(); window.__dbg = () => ({ x: P.x, y: P.y, r: R && R.id });
window.__t = { mobs: () => mobs, kill, SV: () => SV, teles: () => teles };
window.DBG = c => eval(c);   // testes automáticos (Playwright) comandam o jogo por dentro
requestAnimationFrame(loop);
}
window.__dbg = () => ({ x: P.x, y: P.y, r: R && R.id });
window.__t = { mobs: () => mobs, kill, SV: () => SV, teles: () => teles };
window.DBG = c => eval(c);   // testes automáticos (Playwright) comandam o jogo por dentro
requestAnimationFrame(loop);
}
