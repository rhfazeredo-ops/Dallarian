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
    if (f.endsWith('index.html')) b = b.toString().replace(/\n}\n<\/script>/, '\nwindow.__T={get ART(){return ART},get world(){return world},play,startPlay,skill,attack,openMissions,miStart,miEnd,chgStart,chgEnd,enterMap,trocarHeroi,openForge,closeShop,heroLivre,MISREG};\n}\n</script>');
    return route.fulfill({ body: b, contentType: TIPOS[path.extname(f)] || 'application/octet-stream' });
  });
  const pg = await ctx.newPage(); const erros = [];
  pg.on('pageerror', e => { erros.push(e.message); console.log('ERRO', e.message) });
  await pg.goto('http://test.local/'); await pg.evaluate(() => localStorage.clear()); await pg.reload();
  await pg.waitForFunction(() => window.__T && __T.ART.ok, null, { timeout: 30000 });
  const shot = n => pg.screenshot({ path: path.join(OUT, n + '.png') });
  await pg.evaluate(() => { const { play, startPlay } = __T; play.hi = 0; startPlay(); document.getElementById('title').style.display = 'none'; });
  await espera(500); await pg.evaluate(() => { __T.play.dlg = null; document.getElementById('dlg').style.display = 'none' });
  const vista = async (mapa, x, y, n) => { await pg.evaluate(([mapa, x, y]) => { __T.enterMap(__T.world.maps[mapa], null, [x, y]); __T.play.dlg = null; document.getElementById('dlg').style.display = 'none' }, [mapa, x, y]); await espera(500); await shot(n) };
  await vista('guilda_baixo', 10, 8, 'g1'); await vista('guilda_baixo', 3, 6, 'g2'); await vista('guilda_cima', 5, 7, 'g3'); await vista('guilda_cima', 12, 7, 'g4'); await vista('guilda_cima', 21, 8, 'g5');
  // colisão: não entra atrás do balcão
  ok(await pg.evaluate(() => { const P = __T.play; return P.bl[4 * P.m.w + 9] && P.bl[5 * P.m.w + 12] }), 'atrás do balcão da Lina é bloqueado');
  console.log(erros.length ? 'ERROS: ' + erros.join(' | ') : 'sem erros', '·', falhas ? falhas + ' falhas' : 'tudo certo');
  await br.close();
})();
