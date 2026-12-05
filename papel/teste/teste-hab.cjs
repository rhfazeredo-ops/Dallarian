// Testa a vila, a taverna, o Mestre de Missões, uma missão até o fim, a troca de herói, a forja e o especial carregado.
// Uso: NODE_PATH=$(npm root -g) node papel/teste/teste-vila.cjs   (celular deitado 844x390)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const RAIZ = path.resolve(__dirname, '../jogo'), OUT = path.join(__dirname, 'prints');
fs.mkdirSync(OUT, { recursive: true });
const TIPOS = { '.html': 'text/html', '.json': 'application/json', '.webp': 'image/webp', '.png': 'image/png' };
const espera = ms => new Promise(r => setTimeout(r, ms));
let falhas = 0; const ok = (c, t) => { console.log((c ? 'OK   ' : 'FALHA') + ' ' + t); if (!c) falhas++; };
(async () => {
  const br = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const ctx = await br.newContext({ viewport: { width: 844, height: 390 }, deviceScaleFactor: 1, hasTouch: true });
  await ctx.route('**/*', route => {
    const u = new URL(route.request().url());
    if (u.host !== 'test.local') return route.abort();
    const f = path.join(RAIZ, decodeURIComponent(u.pathname === '/' ? '/index.html' : u.pathname));
    if (!fs.existsSync(f)) return route.fulfill({ status: 404, body: '' });
    let b = fs.readFileSync(f);
    if (f.endsWith('index.html')) b = b.toString().replace(/\n}\n<\/script>/, '\nwindow.__T={get ART(){return ART},get world(){return world},play,startPlay,skill,attack,openMissions,miStart,miEnd,chgStart,chgEnd,enterMap,trocarHeroi,openForge,closeShop,heroLivre,MISREG,skill2,hurtHero};\n}\n</script>');
    return route.fulfill({ body: b, contentType: TIPOS[path.extname(f)] || 'application/octet-stream' });
  });
  const pg = await ctx.newPage(); const erros = [];
  pg.on('pageerror', e => { erros.push(e.message); console.log('ERRO', e.message) });
  await pg.goto('http://test.local/'); await pg.evaluate(() => localStorage.clear()); await pg.reload();
  await pg.waitForFunction(() => window.__T && __T.ART.ok, null, { timeout: 30000 });
  const shot = n => pg.screenshot({ path: path.join(OUT, n + '.png') });
  await pg.evaluate(() => { const { play, startPlay } = __T; play.hi = 0; startPlay(); document.getElementById('title').style.display = 'none'; });
  await espera(500); await pg.evaluate(() => { __T.play.dlg = null; document.getElementById('dlg').style.display = 'none' });
  await pg.evaluate(() => __T.miStart('pradaria', 'pradaria', 'caca', 1, __T.MISREG.pradaria[0])); await espera(1200);
  await pg.evaluate(() => { const P = __T.play; P.dlg = null; document.getElementById('dlg').style.display = 'none'; P.mp = 999; P.h.x = 3.5; P.h.y = 9; P.h.fx = 1; P.h.fy = 0;
    P.en.slice(0, 3).forEach((a, i) => { a.x = P.h.x + 1.3 + i * .4; a.y = P.h.y + (i - 1) * .4; a.spd = 0; a.hp = a.max = 50 }); __T.skill(false) });
  await espera(400); await shot('h1_solo');
  const hp0 = await pg.evaluate(() => __T.play.en.slice(0, 3).map(a => a.hp));
  await espera(1600); await shot('h2_solo_dps');
  const hp1 = await pg.evaluate(() => __T.play.en.slice(0, 3).map(a => a.hp));
  ok(hp1.some((v, i) => v < hp0[i]), 'chão sagrado dá dano por segundo (' + hp0.map(v => v.toFixed(1)) + ' -> ' + hp1.map(v => v.toFixed(1)) + ')');
  await pg.evaluate(() => __T.skill2()); await espera(300); await shot('h3_egide');
  const vida = await pg.evaluate(() => { const P = __T.play, v = P.h.hp; P.h.inv = 0; __T.hurtHero(1, P.h.x + 1, P.h.y); return [v, P.h.hp] });
  ok(vida[0] === vida[1], 'a Égide absorve o golpe');
  ok(await pg.evaluate(() => document.getElementById('btnC').classList.contains('on')), 'botão da Égide aparece para o paladino');
  console.log(erros.length ? 'ERROS: ' + erros.join(' | ') : 'sem erros', '·', falhas ? falhas + ' falhas' : 'tudo certo');
  await br.close();
})();
