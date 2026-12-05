// Testa os efeitos das habilidades dos 5 heróis (celular deitado 844x390). Uso: NODE_PATH=$(npm root -g) node papel/teste/teste-fx.cjs
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const RAIZ = path.resolve(__dirname, '../jogo'), OUT = path.join(__dirname, 'prints');
fs.mkdirSync(OUT, { recursive: true });
const TIPOS = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.webp': 'image/webp' };
const espera = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const br = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const ctx = await br.newContext({ viewport: { width: 844, height: 390 }, deviceScaleFactor: 1, hasTouch: true });
  await ctx.route('**/*', route => {
    const u = new URL(route.request().url());
    if (u.host === 'test.local') {
      const f = path.join(RAIZ, decodeURIComponent(u.pathname === '/' ? '/index.html' : u.pathname));
      if (!fs.existsSync(f)) return route.fulfill({ status: 404, body: '' });
      let b = fs.readFileSync(f); if (f.endsWith('index.html')) b = b.toString().replace(/\n}\n<\/script>/, '\nwindow.__T={get ART(){return ART},play,startPlay,skill};\n}\n</script>');
      return route.fulfill({ body: b, contentType: TIPOS[path.extname(f)] || 'application/octet-stream' });
    }
    return route.abort();
  });
  const pg = await ctx.newPage(); const erros = []; 
  pg.on('pageerror', e => { erros.push(e.message); console.log('ERRO', e.message) }); pg.on('requestfailed', r => console.log('falhou', r.url()));
  await pg.goto('http://test.local/'); await pg.waitForFunction(() => window.__T && __T.ART.ok, null, { timeout: 15000 });
  const heróis = ['paladino', 'sacerdotisa', 'maga', 'duelista', 'lamina'];
  for (let i = 0; i < 5; i++) {
    await pg.evaluate(i => { const {play,startPlay}=__T; play.hi = i; startPlay(); play.h.x = 20; play.h.y = 16; play.h.fx = 1; play.h.fy = 0; play.mp = 999; play.h.cd = 0;
      document.getElementById('title').style.display='none'; }, i);
    await espera(400);
    await pg.evaluate(() => { const {play,skill}=__T; play.dlg = null; play.mp = 999; play.h.cd = 0; skill(); });
    let t0 = 0; for (const ms of [60, 180, 380, 900]) { await espera(ms - t0); t0 = ms; await pg.screenshot({ path: path.join(OUT, `fx_${heróis[i]}_${ms}.png`) }); }
  }
  console.log(erros.length ? 'ERROS: ' + erros.join(' | ') : 'sem erros');
  await br.close();
})();
