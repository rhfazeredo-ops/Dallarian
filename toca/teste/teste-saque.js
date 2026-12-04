// Teste do saque (casas com interior, contêineres, inventário, curas, granadas, armas novas, estoque da toca).
// Uso: node teste/teste-saque.js   (rodar de /home/claude/toca). Modo offline/solo, celular deitado 844x390.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const RAIZ = path.resolve(__dirname, '..'), OUT = path.join(__dirname, 'prints');
fs.mkdirSync(OUT, { recursive: true });
const TIPOS = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png' };
const espera = ms => new Promise(r => setTimeout(r, ms));
let falhas = 0;
const ateQue = async (D, c, ms) => { const t0 = Date.now(); while (Date.now() - t0 < ms) { if (await D(c)) return true; await espera(100); } return false; };
const ok = (c, t) => { console.log((c ? 'OK   ' : 'FALHA') + ' ' + t); if (!c) falhas++; };

(async () => {
  const br = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const ctx = await br.newContext({ viewport: { width: 844, height: 390 }, deviceScaleFactor: 1, hasTouch: true });
  await ctx.route('**/*', route => {
    const u = new URL(route.request().url());
    if (u.host === 'test.local') {
      const f = path.join(RAIZ, decodeURIComponent(u.pathname === '/' ? '/index.html' : u.pathname));
      if (!fs.existsSync(f)) return route.fulfill({ status: 404, body: '' });
      let body = fs.readFileSync(f);
      if (f.endsWith('index.html')) body = body.toString().replace('resize();montar(SUP);', 'window.DBG=c=>eval(c);resize();montar(SUP);');
      return route.fulfill({ status: 200, contentType: TIPOS[path.extname(f)] || 'application/octet-stream', body });
    }
    if (u.host === 'cdnjs.cloudflare.com' && u.pathname.endsWith('three.min.js'))
      return route.fulfill({ status: 200, contentType: 'text/javascript', body: fs.readFileSync(path.join(RAIZ, 'three.min.js')) });
    return route.abort();
  });
  const pg = await ctx.newPage();
  pg.on('pageerror', e => { console.log('ERRO:', e.message); falhas++; });
  pg.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|net::ERR/.test(m.text())) console.log('console:', m.text()); });
  const D = c => pg.evaluate(c => window.DBG(c), c);
  const shot = n => pg.screenshot({ path: path.join(OUT, n + '.png') });
  await pg.goto('https://test.local/');
  await pg.waitForSelector('#eOff2', { timeout: 15000 });
  await pg.click('#eOff2');
  await pg.waitForSelector('#toca', { state: 'visible' });
  await D('localStorage.clear()');

  // ---------- toca: equipamento inicial
  await pg.click('#aEquip');
  await espera(400);
  ok(await D('SAVE.load.maos[0].t') === 'rifle' && await D('SAVE.load.bolso[0].t') === 'curativo', 'loadout inicial: rifle, escopeta, curativos');
  await shot('20-toca-equipamento');
  await pg.click('#pX');

  // ---------- subir
  await pg.click('#aSubir');
  await espera(2500);
  const nCasas = await D('SUP.casas.filter(h=>h.int).length'), nCont = await D('SUP.cont.length');
  ok(nCasas >= 6, 'casas com interior no mapa: ' + nCasas);
  ok(nCont >= 30, 'contêineres no mapa: ' + nCont + ' ' + await D('JSON.stringify(SUP.cont.reduce((o,c)=>(o[c.tipo]=(o[c.tipo]||0)+1,o),{}))'));
  ok(await D('SUP.cont.filter(c=>SUP.casas.some(h=>h.int&&c.x>h.x0&&c.x<h.x1&&c.z>h.z0&&c.z<h.z1)).length') > nCont / 2, 'a maioria dos contêineres fica dentro das casas');
  ok(await D('SUP.cont.every(c=>c.it.length>=1)'), 'todo contêiner tem itens');
  // tira os robôs de perto e trava o Colosso para o teste
  await D('COL.vivo=0;COL.g.visible=false;robos().forEach(e=>{e.x=3;e.z=3;e.vx=e.vz=0;e.aggro=null});EU.hp=EU.mx=99999');
  // casa com porta para a frente (s)
  await D('window.H=SUP.casas.find(h=>h.int&&h.porta==="s"&&h.dois)||SUP.casas.find(h=>h.int&&h.porta==="s")');
  // parede: andando para dentro fora da porta não atravessa
  await D('EU.x=H.x0+1;EU.z=H.z1+1;alvoC.set(EU.x,0,EU.z);IN.x=.707;IN.y=-.707');
  await espera(900);
  await D('IN.x=IN.y=0');
  ok(await D('EU.z') > await D('H.z1+.3'), 'parede da frente bloqueia (z=' + (await D('EU.z.toFixed(2)')) + ', parede ' + (await D('H.z1.toFixed(2)')) + ')');
  await D('EU.x=H.pt;EU.z=H.z1+1.4;alvoC.set(EU.x,0,EU.z)');
  await espera(600);
  ok(await D('H.teto.visible') === true, 'de fora, o telhado aparece');
  await shot('21-fora-da-casa');
  // entra pela porta
  await D('IN.x=.707;IN.y=-.707');
  await espera(800);
  await D('IN.x=IN.y=0');
  await espera(700);
  ok(await D('S.dentro===H'), 'entrou pela porta (z=' + (await D('EU.z.toFixed(2)')) + ')');
  ok(await D('H.teto.visible') === false && await D('H.fr.filter(m=>m.userData.y0===0).every(m=>m.scale.y<.3)'), 'dentro: telhado some e paredes da frente baixam');
  await shot('22-dentro-da-casa');
  // parede dos fundos bloqueia
  await D('EU.x=H.x0+(H.dois?2.9:3.3);EU.z=H.z0+1.6;IN.x=.707;IN.y=-.707');
  await espera(900); await D('IN.x=IN.y=0');
  ok(await D('EU.z') > await D('H.z0+.3'), 'parede dos fundos / móveis bloqueiam (z=' + (await D('EU.z.toFixed(2)')) + ')');

  // ---------- revistar um armário/geladeira da casa
  await D(`window.C=SUP.cont.filter(c=>c.x>H.x0&&c.x<H.x1&&c.z>H.z0&&c.z<H.z1&&!c.g.position.y).sort((a,b)=>b.H-a.H)[0];
    const s=Math.sin(C.ry),c=Math.cos(C.ry),d=C.D/2+.55;EU.x=C.x+s*d;EU.z=C.z+c*d;alvoC.set(EU.x,0,EU.z);EU.vx=EU.vz=0`);
  // um atirador a ~8 m, fora da visão (para ver o barulho atrair)
  await D('window.RB=robos().find(e=>e.tipo==="atirador");RB.x=Math.min(70,EU.x+8.5);RB.z=EU.z;RB.aggro=null;RB.inv=null;RB.vx=RB.vz=0');
  await espera(300);
  ok(await D('$("usarT").textContent') === 'REVISTAR', 'botão USAR vira REVISTAR perto do ' + await D('C.tipo'));
  await pg.click('#bUsar');
  await espera(Math.round(await D('TAB[C.tipo].T') * 450));
  ok(await D('!!S.rev') && await pg.isVisible('#prog'), 'barra de revistar aparece');
  ok(await D('!!RB.inv||!!RB.aggro'), 'barulho de revistar atraiu o robô perto');
  await D('RB.x=3;RB.z=3;RB.inv=null;RB.aggro=null');
  await shot('23-revistando');
  await espera(Math.round(await D('TAB[C.tipo].T') * 700) + 300);
  ok(await pg.isVisible('#saque'), 'janela de itens abriu');
  ok(await D('C.ab===1&&C.ap>0'), 'porta/tampa do contêiner abriu');
  await shot('24-janela-de-itens');
  const antes = await D('usados()');
  await pg.click('#saque [data-sq]');
  await espera(300);
  ok(await D('usados()') > antes || await D('C.it[0].n>1'), 'tocar num item pega ele');
  if (await pg.$('#sqTudo')) await pg.click('#sqTudo');
  await espera(300);
  ok(await D('C.it.every(i=>i.tk)'), 'Pegar tudo esvaziou o contêiner');
  await shot('25-contêiner-vazio');
  await pg.click('#sqX');

  // ---------- inventário: usar cura
  await D('S.mochEq=novoItem("mochila",3);ajustarInv();EU.mx=1200;EU.hp=300;guardar(novoItem("kit",1,1));guardar(novoItem("adren",2,1));guardar(novoItem("colete",2));guardar(novoItem("pistola",3));guardar(novoItem("lanca",2));guardar(novoItem("gpulso",2,2));guardar(novoItem("agua",0,1));hud()');
  await pg.click('#bMoch');
  await espera(400);
  ok(await pg.isVisible('#inv'), 'inventário abre pelo botão MOCHILA');
  await pg.click('#invC [data-ii]');
  await espera(200);
  await shot('26-inventario');
  // usa o curativo (cura pequena, 1 s)
  const iCur = await D('S.inv.findIndex(i=>i&&i.t==="curativo")');
  await pg.click(`#invC [data-ii="${iCur}"]`);
  await espera(200);
  await shot('27-inventario-curativo');
  await pg.click('#invC [data-ac="usar"]');
  await ateQue(D, 'EU.hp>=540', 5000);
  ok(await D('EU.hp') >= 540, 'curativo curou (vida ' + await D('Math.round(EU.hp)') + ')');
  // veste o colete
  const iCol = await D('S.inv.findIndex(i=>i&&i.t==="colete"&&i.r===2)');
  await pg.click(`#invC [data-ii="${iCol}"]`); await pg.click('#invC [data-ac="equip"]');
  await ateQue(D, 'S.colete&&S.colete.r===2', 2000);
  ok(await D('S.colete&&S.colete.r===2'), 'colete raro vestido');
  await D('const h=EU.hp;ferir(EU,100);window.DANO=h-EU.hp');
  ok(await D('DANO') < 100, 'colete absorveu dano (levou ' + await D('Math.round(DANO)') + ' de 100)');
  await pg.click('#invX');
  // kit médico pelo atalho (vida baixa = kit)
  await D('EU.hp=200;hud()');
  await pg.click('#bCura');
  await espera(1500);
  ok(await D('S.uso&&S.uso.t==="kit"') && await pg.isVisible('#prog'), 'atalho CURA com vida baixa usa o kit médico (3 s)');
  await shot('28-usando-kit');
  await ateQue(D, '!S.uso', 8000);
  ok(await D('EU.hp') > 900, 'kit médico curou (vida ' + await D('Math.round(EU.hp)') + ')');

  // ---------- granada de pregos e de pulso
  await D('window.AL=robos().filter(e=>e.tipo==="cao").slice(0,2);AL.forEach((e,i)=>{e.x=EU.x+4;e.z=EU.z+i*.6;e.hp=e.mx=2000;e.aggro=null;e.inv=null});EU.alvo=AL[0]');
  await pg.click('#bGran');
  await ateQue(D, 'AL[0].hp<2000', 5000);
  ok(await D('AL[0].hp<2000'), 'granada de pregos feriu o robô (' + await D('Math.round(AL[0].hp)') + ')');
  await D('S.gcd=0;lancarGranada("gpulso")');
  await ateQue(D, 'AL[0].atord>0', 5000);
  ok(await D('AL[0].atord>0'), 'granada de pulso atordoou');
  // ---------- armas novas: lança (pula para 2 alvos) e pistola carregada
  await D('const j=S.inv.findIndex(i=>i&&i.t==="lanca");SEL={w:"i",k:j};acaoInv("equip")');
  ok(await D('armaAt().t') === 'lanca', 'lança na mão');
  await D('window.TR=robos().filter(e=>e.tipo==="vigia").slice(0,3);TR.forEach((e,i)=>{e.x=EU.x+2+i*1.5;e.z=EU.z;e.voa=0;e.hp=e.mx=5000;e.vx=e.vz=0});AL.forEach(e=>{e.x=3;e.z=3});EU.cd=0;S.rec=0;IN.tiro=1');
  await espera(150); await D('IN.tiro=0');
  await espera(100);
  ok(await D('TR.filter(e=>e.hp<5000).length') === 3, 'arco voltaico acertou 3 robôs: ' + await D('JSON.stringify(TR.map(e=>Math.round(e.hp)))'));
  await shot('29-arco-voltaico');
  await D('const j=S.inv.findIndex(i=>i&&i.t==="pistola");SEL={w:"i",k:j};acaoInv("equip")');
  await D('EU.x=36;EU.z=48;EU.fx=1;EU.fz=0;EU.alvo=null;EU.cd=0;S.rec=0;IN.tiro=1');
  await ateQue(D, 'S.carga>.95', 6000);
  ok(await D('S.carga') > .8, 'pistola carregando segurando ATIRAR');
  await D('IN.tiro=0;window.MAXB=0;window.__t=setInterval(()=>{BAL.forEach(b=>{if(b.eu)MAXB=Math.max(MAXB,b.dano)})},16)'); await espera(400); await D('clearInterval(__t)');
  ok(await D('MAXB>200'), 'tiro carregado com dano alto (' + await D('Math.round(MAXB)') + ')');
  await D('TR.forEach(e=>{e.x=3;e.z=3})');
  // largar no chão
  await D('const j=S.inv.findIndex(i=>i&&i.t==="agua");SEL={w:"i",k:j};acaoInv("largar")');
  ok(await D('DROP.some(d=>d.it&&d.it.t==="agua")') && await D('contar("agua")') === 0, 'largar põe o item no chão');

  // ---------- extrair: tudo vai para a toca
  const carregados = await D('usados()');
  await D('extraiu()');
  await espera(600);
  await shot('30-extracao');
  ok(await D('SAVE.load.maos.filter(Boolean).length') === 2 && await D('!!SAVE.load.colete'), 'armas e colete voltam equipados para a toca');
  ok(await D('SAVE.arm.length+SAVE.load.bolso.filter(Boolean).length') >= 3, 'itens no estoque da toca (' + carregados + ' slots extraídos)');
  await pg.click('#fimB');
  await espera(500);
  await pg.click('#aEquip');
  await espera(400);
  await shot('31-toca-estoque');
  // tira uma arma do loadout e põe outra do estoque
  await pg.click('#painelC [data-le="m1"]');
  await espera(200);
  const nArm = await D('SAVE.arm.filter(i=>ITD[i.t].cat==="arma").length');
  ok(nArm >= 1, 'arma devolvida ao estoque');
  await pg.click('#pX');

  // ---------- morrer perde tudo o que levou
  await pg.click('#aSubir');
  await espera(1500);
  ok(await D('SAVE.load.maos.every(x=>!x)'), 'ao subir, o loadout sai do estoque (fica em risco)');
  await D('morreu()');
  await espera(400);
  ok(await D('SAVE.load.maos.every(x=>!x)&&!SAVE.load.colete'), 'morreu: perdeu o equipamento');
  await pg.click('#fimB');
  await espera(400);
  await pg.click('#aSubir');
  await espera(1500);
  ok(await D('armaAt()&&armaAt().t==="rifle"&&armaAt().r===0'), 'sem arma: sobe com Rifle de pregos comum de graça');
  await br.close();
  console.log(falhas ? `\n${falhas} FALHA(S)` : '\nTUDO OK');
  process.exit(falhas ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
