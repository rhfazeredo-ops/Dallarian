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
    if (f.endsWith('index.html')) b = b.toString().replace(/\n}\n<\/script>/, '\nwindow.__T={get ART(){return ART},get world(){return world},play,startPlay,skill,attack,openMissions,miStart,miEnd,chgStart,chgEnd,enterMap,trocarHeroi,openForge,closeShop,heroLivre};\n}\n</script>');
    return route.fulfill({ body: b, contentType: TIPOS[path.extname(f)] || 'application/octet-stream' });
  });
  const pg = await ctx.newPage(); const erros = [];
  pg.on('pageerror', e => { erros.push(e.message); console.log('ERRO', e.message) });
  await pg.goto('http://test.local/'); await pg.evaluate(() => localStorage.clear()); await pg.reload();
  await pg.waitForFunction(() => window.__T && __T.ART.ok, null, { timeout: 30000 });
  const shot = n => pg.screenshot({ path: path.join(OUT, n + '.png') });
  await pg.evaluate(() => { const { play, startPlay } = __T; play.hi = 0; startPlay(); document.getElementById('title').style.display = 'none'; });
  await espera(500); await pg.evaluate(() => { __T.play.dlg = null; document.getElementById('dlg').style.display = 'none' });
  ok(await pg.evaluate(() => __T.play.m.id === 'cidade'), 'começa na Cidade de Dallarian'); await shot('v1_cidade');
  ok(await pg.evaluate(() => [0, 1, 2].every(__T.heroLivre) && !__T.heroLivre(3) && !__T.heroLivre(4)), '3 heróis livres, 2 travados');
  await pg.evaluate(() => __T.enterMap(__T.world.maps.taverna_int, null, [7, 5])); await espera(300); await shot('v2_taverna');
  await pg.evaluate(() => __T.openMissions()); await espera(300); await shot('v3_missoes');
  await pg.evaluate(() => { __T.trocarHeroi(2); __T.openMissions() }); await espera(300);
  ok(await pg.evaluate(() => __T.play.hi === 2), 'troca para a Maga de Fogo'); await shot('v4_troca');
  await pg.evaluate(() => __T.miStart('aldren', 'pradaria', 'caca', 1)); await espera(1200);
  await pg.evaluate(() => { __T.play.dlg = null; document.getElementById('dlg').style.display = 'none' });
  ok(await pg.evaluate(() => __T.play.m.id === 'pradaria' && !!__T.play.mi), 'missão começou na Pradaria'); await shot('v5_missao');
  // especial carregado
  await pg.evaluate(() => { __T.play.mp = 999; __T.chgStart() }); await espera(750); await shot('v6_carregando');
  await pg.evaluate(() => __T.chgEnd()); await espera(200); await shot('v7_carregado');
  // termina a missão
  await pg.evaluate(() => { const M = __T.play.mi; M.prog = M.obj.map(o => o.n - 1); const a = __T.play.en.find(e => !e.boss); __T.play.mi.obj[0].k = '*'; a.hp = .1; __T.attack(); });
  await pg.evaluate(() => { const M = __T.play.mi; if (!M.fim) { M.prog = M.obj.map(o => o.n); __T.miEnd(true) } }); await espera(1500); await shot('v8_fim');
  ok(await pg.evaluate(() => __T.play.reg.aldren.p >= 1), 'ganhou pontos de rank no Vale de Aldren');
  await pg.evaluate(() => __T.closeShop()); await espera(900);
  ok(await pg.evaluate(() => __T.play.m.id === 'taverna_int' && !__T.play.mi), 'voltou para a taverna');
  await pg.evaluate(() => { __T.play.loot = { i_pele_lobo: 12 }; __T.play.gold = 500; __T.openForge({ name: 'Ferreira Gema' }) }); await espera(300); await shot('v9_forja');
  console.log(erros.length ? 'ERROS: ' + erros.join(' | ') : 'sem erros', '·', falhas ? falhas + ' falhas' : 'tudo certo');
  await br.close();
})();
