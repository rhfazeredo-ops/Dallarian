// Teste do TOCA online com 2 abas (rede=fake): entrada, amigos, convite, lobby, partida, troca de host, offline.
// Uso: node teste/teste-rede.js   (rodar de /home/claude/toca)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const RAIZ = path.resolve(__dirname, '..'), OUT = path.join(__dirname, 'prints');
fs.mkdirSync(OUT, { recursive: true });
const TIPOS = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png' };
const espera = ms => new Promise(r => setTimeout(r, ms));
let falhas = 0;
const ok = (c, t) => { console.log((c ? 'OK   ' : 'FALHA') + ' ' + t); if (!c) falhas++; };

async function rotear(ctx, semRede) {
  await ctx.route('**/*', route => {
    const u = new URL(route.request().url());
    if (u.host === 'test.local') {
      let f = path.join(RAIZ, decodeURIComponent(u.pathname === '/' ? '/index.html' : u.pathname));
      if (!fs.existsSync(f)) return route.fulfill({ status: 404, body: '' });
      let body = fs.readFileSync(f);
      if (f.endsWith('index.html')) body = body.toString().replace('resize();montar(SUP);', 'window.DBG=c=>eval(c);resize();montar(SUP);');
      return route.fulfill({ status: 200, contentType: TIPOS[path.extname(f)] || 'application/octet-stream', body });
    }
    if (u.host === 'cdnjs.cloudflare.com' && u.pathname.endsWith('three.min.js'))
      return route.fulfill({ status: 200, contentType: 'text/javascript', body: fs.readFileSync(path.join(RAIZ, 'three.min.js')) });
    return route.abort(); // fontes, supabase real (o shell não acessa)
  });
}
const D = (pg, c) => pg.evaluate(c => window.DBG(c), c);
async function pagina(ctx, q, nome) {
  const pg = await ctx.newPage();
  pg.on('pageerror', e => { console.log('[' + nome + '] ERRO:', e.message); falhas++; });
  pg.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|net::ERR/.test(m.text())) console.log('[' + nome + '] console:', m.text()); });
  await pg.goto('https://test.local/' + q);
  return pg;
}
const shot = (pg, n) => pg.screenshot({ path: path.join(OUT, n + '.png') });

(async () => {
  const br = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const ctx = await br.newContext({ viewport: { width: 844, height: 390 }, deviceScaleFactor: 1, hasTouch: true });
  await rotear(ctx);

  // ---------- entrada + apelido
  const A = await pagina(ctx, '?rede=fake', 'A');
  await A.waitForSelector('#eConv', { timeout: 15000 });
  await espera(800);
  await shot(A, '01-entrada');
  await A.click('#eConv');
  await A.waitForSelector('#eN');
  await shot(A, '02-apelido');
  await A.fill('#eN', 'Ana');
  await A.click('#eNs');
  await A.waitForSelector('#toca', { state: 'visible' });
  const B = await pagina(ctx, '?rede=fake', 'B');
  await B.waitForSelector('#eConv', { timeout: 15000 });
  await B.click('#eConv'); await B.waitForSelector('#eN'); await B.fill('#eN', 'Beto'); await B.click('#eNs');
  await B.waitForSelector('#toca', { state: 'visible' });
  await espera(600);
  await shot(A, '03-toca');

  // ---------- amigos
  await A.click('#aAmg');
  const codA = await A.textContent('.cod');
  ok(/^[A-Z2-9]{6}$/.test(codA), 'código de amigo da Ana: ' + codA);
  await B.click('#aAmg');
  await B.fill('#amIn', codA); await B.click('#amAdd');
  await espera(1500); console.log('B msg:', await B.textContent('#amMsg'), 'A amigos:', await D(A,'JSON.stringify(AMIGOS)'), await D(A,'PAINEL'));
  await A.waitForSelector('[data-ac]', { timeout: 5000 });
  await shot(A, '04-amigos-pedido');
  for (let i = 0; i < 10 && !(await A.$('[data-cv]')); i++) { const b = await A.$('[data-ac]'); if (b) await b.click().catch(() => {}); await espera(500); }
  await A.waitForSelector('[data-cv]', { timeout: 5000 });
  await espera(1500);
  const online = await A.$eval('#amL .dot', e => e.classList.contains('on'));
  ok(online, 'Beto aparece online na lista da Ana');
  await shot(A, '05-amigos-lista');
  await B.click('#pX');

  // ---------- convite + lobby
  await A.click('[data-cv]');
  await B.waitForSelector('.aviso', { timeout: 6000 });
  await shot(B, '06-convite-recebido');
  await B.click('.aviso .big.tq');
  await B.waitForSelector('#lbPr', { timeout: 6000 });
  await A.click('#pX'); await A.click('#aEsq');
  await espera(800);
  ok(await A.$eval('#lbIni', b => b.disabled), 'Iniciar travado enquanto o Beto não está pronto');
  await B.click('#lbPr');
  await espera(1200);
  ok(!(await A.$eval('#lbIni', b => b.disabled)), 'Iniciar liberado quando o Beto fica pronto');
  await shot(A, '07-lobby-lider');
  await shot(B, '08-lobby-membro');

  // ---------- partida
  await A.click('#lbIni'); await espera(1500); console.log('A:', await D(A,'JSON.stringify([!!NET,S.fim,S.toca,$("hudJogo").style.display,$("fimT").style.display,$("fimH").textContent,EU.hp])'));
  await A.waitForSelector('#ficha', { state: 'visible', timeout: 10000 });
  await B.waitForSelector('#ficha', { state: 'visible', timeout: 10000 });
  await espera(2500);
  const semA = await D(A, 'SUP.semente'), semB = await D(B, 'SUP.semente');
  ok(semA === semB, 'mesma semente de mapa (' + semA + ')');
  ok(await D(A, 'Rede.partida.souHost()') && !(await D(B, 'Rede.partida.souHost()')), 'Ana é host, Beto não');
  const nA = await D(A, 'AT.filter(a=>a.tipo!=="sob"&&a.vivo).length'), nB = await D(B, 'AT.filter(a=>a.tipo!=="sob"&&a.vivo&&a.sombra).length');
  ok(nA > 10 && Math.abs(nA - nB) <= 1, `robôs: host ${nA}, Beto vê ${nB}`);
  const sobA = await D(A, 'AT.filter(a=>a.tipo==="sob"&&(a.vivo||a.caido>0)).length'), sobB = await D(B, 'AT.filter(a=>a.tipo==="sob").length');
  ok(sobA === 10 && sobB === 10, `sobreviventes no mapa: host ${sobA}, Beto ${sobB}`);
  // Beto anda para perto da Ana e atira
  await D(B, 'EU.x=38;EU.z=62;IN.tiro=1');
  await espera(1500);
  const remA = await D(A, 'JSON.stringify(AT.filter(a=>a.rem).map(a=>[a.nm,+a.x.toFixed(1),+a.z.toFixed(1)]))');
  ok(/Beto/.test(remA), 'Ana vê o Beto: ' + remA);
  const remB = await D(B, 'JSON.stringify(AT.filter(a=>a.rem).map(a=>[a.nm,+a.x.toFixed(1),+a.z.toFixed(1)]))');
  ok(/Ana/.test(remB), 'Beto vê a Ana: ' + remB);
  await shot(A, '09-partida-ana-host');
  await shot(B, '10-partida-beto');
  await D(B, 'IN.tiro=0');
  // dano do Beto num robô chega no host
  const alvo = await D(B, '(()=>{const r=AT.find(a=>a.sombra&&a.tipo==="atirador"&&a.vivo);return r&&r.id})()');
  const hpAntes = await D(A, `(AT.find(a=>a.id===${alvo})||{}).hp+(AT.find(a=>a.id===${alvo})||{}).esc`);
  await D(B, `ferir(AT.find(a=>a.id===${alvo}),150,true)`);
  await espera(800);
  const hpDepois = await D(A, `(AT.find(a=>a.id===${alvo})||{}).hp+(AT.find(a=>a.id===${alvo})||{}).esc`);
  ok(hpDepois < hpAntes, `dano do Beto aplicado pelo host (${hpAntes} -> ${hpDepois})`);
  // caixa aberta pelo Beto some para a Ana e solta itens
  const ci = await D(B, 'SUP.caixas.findIndex(c=>!c.ab)');
  await D(B, `acao('caixa',{c:${ci}})`);
  await espera(800);
  ok(await D(A, `SUP.caixas[${ci}].ab`) === 1 && await D(B, `SUP.caixas[${ci}].ab`) === 1, 'caixa aberta pelo Beto fecha para os dois');
  const drops = await D(B, 'DROP.length');
  ok(drops >= 1, 'drops do host chegaram no Beto: ' + drops);
  // Beto pega um drop
  await D(B, 'const d=DROP[0];EU.x=d.m.position.x;EU.z=d.m.position.z');
  await espera(800);
  ok(await D(B, 'usados()') >= 1, 'Beto pegou item (confirmado pelo host)');
  // saque: mesmo conteúdo nos contêineres; o host confirma quem pega cada item (os dois tentam o mesmo)
  const cA = await D(A, 'JSON.stringify(SUP.cont.map(c=>c.it.map(i=>i.t+i.r)))'), cB = await D(B, 'JSON.stringify(SUP.cont.map(c=>c.it.map(i=>i.t+i.r)))');
  ok(cA === cB && cA.length > 50, 'conteúdo dos contêineres igual nos dois celulares (semente)');
  const uA = await D(A, 'usados()+contar("municao")'), uB = await D(B, 'usados()+contar("municao")');
  await Promise.all([D(B, 'tirar(SUP.cont[0],0)'), D(A, 'tirar(SUP.cont[0],0)')]);
  await espera(1200);
  const tkA = await D(A, 'SUP.cont[0].it[0].tk'), tkB = await D(B, 'SUP.cont[0].it[0].tk');
  const gA = (await D(A, 'usados()+contar("municao")')) > uA, gB = (await D(B, 'usados()+contar("municao")')) > uB;
  ok(tkA && tkA === tkB && (gA !== gB), `item disputado ficou com um só (${gA ? 'Ana' : 'Beto'}), os dois concordam`);
  await D(B, 'acao("abre",{c:1})'); await espera(600);
  ok(await D(A, 'SUP.cont[1].ab') === 1, 'contêiner revistado pelo Beto abre para a Ana');
  ok(await D(A, 'DROP.length') === await D(B, 'DROP.length'), 'listas de drops iguais nos dois');

  // ---------- host sai (Ana extrai) -> Beto assume os robôs
  await D(A, 'extraiu()');
  await espera(5000);
  ok(await D(B, 'Rede.partida.souHost()'), 'Beto virou host depois que a Ana saiu');
  ok(await D(B, 'AT.filter(a=>a.tipo!=="sob"&&a.vivo&&!a.sombra).length') > 5, 'Beto agora simula os robôs');
  await shot(A, '11-ana-extraiu');
  await shot(B, '12-beto-host');
  await D(B, 'morreu()');
  await espera(1200);
  await B.click('#fimB'); await A.click('#fimB');
  await espera(800);
  ok(await D(B, 'S.toca') === 1, 'Beto voltou para a toca');
  await A.close(); await B.close();

  // ---------- convidado desligado
  const C = await pagina(ctx, '?rede=fake&convidado=off', 'C');
  await C.waitForSelector('#eConv', { timeout: 15000 });
  await C.click('#eConv');
  await C.waitForSelector('#eE');
  ok(/desligado/.test(await C.textContent('#entrada')), 'mensagem de convidado desligado');
  await shot(C, '13-convidado-desligado');
  await C.fill('#eE', 'carla@teste.com'); await C.fill('#eS', '123456'); await C.click('#eCri');
  await C.waitForSelector('#eN', { timeout: 5000 });
  ok(true, 'conta por e-mail criada');
  await C.close();
  await ctx.close();

  // ---------- sem internet: joga offline
  const ctx2 = await br.newContext({ viewport: { width: 844, height: 390 }, hasTouch: true });
  await rotear(ctx2);
  const O = await pagina(ctx2, '', 'O');
  await O.waitForSelector('#eOff2', { timeout: 15000 });
  await shot(O, '14-offline');
  await O.click('#eOff2');
  await O.waitForSelector('#toca', { state: 'visible' });
  ok(!(await O.isVisible('#aAmg')), 'offline: sem botão de amigos');
  await O.click('#aSubir');
  await espera(2500);
  ok(await D(O, 'AT.filter(a=>a.tipo==="sob").length') === 10 && await D(O, 'NET') === null, 'solo offline com 10 sobreviventes');
  ok(await D(O, 'S.dur') === 1200, 'expedição de 20 minutos');
  await D(O, 'EU.x=30;EU.z=40;IN.tiro=1');
  await espera(1500);
  await shot(O, '15-solo-offline');
  await D(O, 'IN.tiro=0');
  // close nos sprites
  await D(O, 'EU.x=36;EU.z=60;["vigia","cao","atirador"].forEach((t,i)=>{const a=AT.find(o=>o.tipo===t&&o.vivo);a.x=37+i*1.6;a.z=58.6-i*1.6;a.vx=a.vz=0;a.b.g.position.set(a.x,0,a.z)});AT.filter(a=>a.tipo==="sob"&&!a.eu).forEach((a,i)=>{a.x=32.5+i*.9;a.z=62+i*.5;a.b.g.position.set(a.x,0,a.z)})');
  await espera(300); await D(O, 'S.fim="pausa"');
  await espera(500);
  await shot(O, '16-sprites');
  await br.close();
  console.log(falhas ? `\n${falhas} FALHA(S)` : '\nTUDO OK');
  process.exit(falhas ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
