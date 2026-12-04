/* =====================================================================
   TOCA — rede.js  (login, amigos, esquadrão e partida online)
   ---------------------------------------------------------------------
   Incluir no index.html, nesta ordem (sem build):
     <script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.119.1/dist/umd/supabase.js"></script>
     <script src="rede.js"></script>

   Todas as funções que falam com o servidor são async (devolvem Promise).
   Erros viram exceções com .codigo (ex.: 'codigo_nao_encontrado') e
   .message já em português (pode mostrar direto na tela).

   ---------------- CONTA ----------------
   await Rede.iniciar()               -> { logado, perfil }  (restaura sessão salva no aparelho)
   await Rede.entrarConvidado()       -> perfil   (login anônimo; erro .codigo='convidado_desligado' se o provedor estiver desligado)
   await Rede.entrarEmail(email, senha) -> perfil
   await Rede.criarConta(email, senha)  -> perfil | { precisaConfirmar:true } (se o projeto exigir confirmar e-mail)
   await Rede.vincularEmail(email, senha) -> converte o convidado em conta de e-mail (mantém amigos/código)
   await Rede.sair()
   Rede.logado()  Rede.perfil()  Rede.meuId()  Rede.meuCodigo()
   await Rede.definirApelido(nome)    -> nome (3–16 letras/números/espaço/_ . -, único)
   Rede.aoMudarConta(cb)              -> cb(perfil|null)

   ---------------- AMIGOS ----------------
   await Rede.adicionarAmigo(codigo)  -> { amizadeId, estado:'pedido'|'aceito', amigoId, apelido }
   await Rede.aceitarAmigo(amizadeId) / Rede.recusarAmigo(amizadeId) / Rede.removerAmigo(amigoId)
   await Rede.listarAmigos()          -> [{ id, amizadeId, apelido, codigo, estado:'aceito'|'pedido',
                                            pedidoRecebido, online, emPartida, ultimoVisto }]
   Rede.ouvirAmigos(cb)               -> cb(lista) sempre que alguém fica online/offline ou chega pedido
   (online = presença no canal Realtime 'toca-lobby')

   ---------------- CONVITES / ESQUADRÃO (lobby, até 10) ----------------
   await Rede.criarEsquadrao()        -> id (você vira líder e já entra no canal)
   await Rede.convidar(amigoId)       -> id do convite (cria esquadrão se você não tiver)
   Rede.ouvirConvites(cb)             -> cb({ id, de, deApelido, esquadraoId, expiraEm })  (expira em 5 min)
   await Rede.aceitarConvite(id)      -> entra no esquadrão do amigo
   await Rede.recusarConvite(id)
   await Rede.entrarEsquadrao(id)     (normalmente chamado sozinho por aceitarConvite/criarEsquadrao/iniciar)
   await Rede.sairEsquadrao()
   Rede.esquadrao()                   -> { id, liderId, souLider, membros:[{ id, apelido, pronto, online, lider }] } | null
   Rede.ouvirEsquadrao(cb)            -> cb(esquadrao) quando alguém entra/sai/muda pronto/líder
   await Rede.pronto(true|false)
   await Rede.iniciarPartida(extra)   -> SÓ O LÍDER. extra = { mapa, ... } livre. Manda 'iniciar' a todos.
   Rede.aoIniciarPartida(cb)          -> cb({ partidaId, hostId, semente, membros, ...extra }) em TODOS (líder incluso)
                                         -> o jogo então chama Rede.partida.entrar(info)
   await Rede.voltarLobby()           -> SÓ O LÍDER, depois da partida (esquadrão volta a aceitar convites)

   ---------------- PARTIDA (ETAPA 3) ----------------
   Topologia em ESTRELA para gastar poucas mensagens do Supabase:
     cliente --(canal 'toca-raid-<id>-u-<meuId>', só o host escuta)--> HOST
     HOST --(canal 'toca-raid-<id>', todos escutam)--> todos  (um "snap" com jogadores + robôs)
   O celular do host simula os robôs. Se o host sair, o próximo (quem entrou primeiro) assume sozinho.

   await Rede.partida.entrar(info)    info = o objeto recebido em aoIniciarPartida
   Rede.partida.souHost()  Rede.partida.hostId()  Rede.partida.jogadores() -> [{id, apelido}]
   Rede.partida.meuEstado(x, z, ang, anim, extra)   chame TODO quadro; o módulo envia na taxa certa (≤10/s)
        anim: número pequeno (0 parado,1 andando,2 correndo,3 mirando,4 caído...). extra: número livre (vida, arma...)
   Rede.partida.tiro(x, z, ang, arma)  registra um tiro (vai no próximo pacote; ninguém perde tiro)
   Rede.partida.robos(lista)           SÓ HOST, todo quadro: lista = [[id, x, z, ang, anim, vida], ...] (enviado ≤8/s)
   Rede.partida.evento(tipo, dados)    eventos importantes: 'dano','morte','caixa','extracao','fim'... (enviado na hora)
        - cliente -> vai para o host, que valida e REPASSA para todos (aoEvento dispara em todos, inclusive no autor)
        - host    -> vai direto para todos
   Rede.partida.aoJogador(cb)          cb(id, {x,z,ang,anim,extra}) a cada snap, para cada OUTRO jogador
   Rede.partida.aoTiro(cb)             cb(id, x, z, ang, arma)  tiros dos outros
   Rede.partida.aoRobos(cb)            cb(lista)  (não dispara no host)
   Rede.partida.aoEvento(cb)           cb(tipo, dados, deId)
   Rede.partida.aoValidarEvento(fn)    SÓ HOST (opcional): fn(tipo, dados, deId) -> false para descartar
   Rede.partida.aoHost(cb)             cb(novoHostId, souEu)  quando o host muda (o novo host passa a simular robôs)
   Rede.partida.aoEntrarSair(cb)       cb(listaDeJogadores)
   Rede.partida.interpolado(id)        -> {x,z,ang,anim,extra} suavizado (~120 ms atrás) para desenhar
   await Rede.partida.sair()

   FORMATO DAS MENSAGENS (JSON compacto, números arredondados):
     cliente->host  evento 'p': { s:[x,z,ang,anim,extra], t:[[x,z,ang,arma],...]? }
     cliente->host  evento 'e': { k:tipo, d:dados }
     host->todos    evento 's': { n:seq, j:{ <id>:[x,z,ang,anim,extra] }, t:{ <id>:[[x,z,ang,arma]...] }?, r:[[id,x,z,ang,anim,vida]...]? }
     host->todos    evento 'e': { k:tipo, d:dados, u:deId }
     esquadrão      evento 'iniciar': { partidaId, hostId, semente, ...extra }
   ===================================================================== */
(function () {
  'use strict';

  var SUPABASE_URL = 'https://vopbcslkjwumphjqmlbl.supabase.co';
  // Chave PUBLICÁVEL (pode ficar no cliente). Nunca coloque a service_role aqui.
  var SUPABASE_CHAVE = 'sb_publishable_D3SLeM8s03XBBgOsBMoyoQ_gxNR09rl';

  var config = {
    // Orçamento de mensagens Realtime por segundo para UMA partida.
    // Plano Free do Supabase = 100/s no projeto inteiro (enviadas + entregues). Plano Pro = 500/s.
    // Com Pro, suba para ~400 e 10 jogadores rodam a 10/s cheios.
    orcamentoMsgs: 80,
    taxaJogadorMax: 10, // envios por segundo de cada cliente
    taxaHostMax: 8,     // snaps por segundo do host
    taxaMin: 2,
    atrasoInterp: 120,  // ms
    pingMs: 60000,
    maxEsquadrao: 2     // esquadrão = solo ou duo (o banco também trava em 2)
  };

  var ERROS = {
    precisa_estar_logado: 'Você precisa entrar primeiro.',
    apelido_invalido: 'Apelido precisa ter de 3 a 16 letras ou números.',
    apelido_em_uso: 'Esse apelido já está em uso.',
    sem_perfil: 'Perfil não encontrado.',
    codigo_nao_encontrado: 'Nenhum sobrevivente com esse código.',
    codigo_e_seu: 'Esse é o seu próprio código.',
    pedido_nao_encontrado: 'Pedido de amizade não encontrado.',
    nao_esta_no_esquadrao: 'Você não está nesse esquadrão.',
    esquadrao_fechado: 'Esse esquadrão já saiu para a partida ou acabou.',
    nao_e_amigo: 'Só dá para convidar amigos.',
    ja_esta_no_esquadrao: 'Esse amigo já está no esquadrão.',
    convite_nao_encontrado: 'Convite não encontrado.',
    convite_expirado: 'Esse convite expirou.',
    esquadrao_cheio: 'O esquadrão está cheio (máximo 2: solo ou duo).',
    so_o_lider_no_lobby: 'Só o líder pode iniciar a partida.',
    convidado_desligado: 'Entrar como convidado está desligado no servidor. Use e-mail e senha.',
    sem_supabase: 'Biblioteca do Supabase não carregou (sem internet?).',
    sem_internet: 'Sem conexão com o servidor.'
  };

  function erro(codigo, original) {
    var e = new Error(ERROS[codigo] || (original && original.message) || codigo);
    e.codigo = codigo;
    e.original = original;
    return e;
  }
  function traduzir(e) {
    if (!e) return erro('desconhecido');
    if (e.codigo) return e;
    var msg = String(e.message || e);
    for (var k in ERROS) if (msg.indexOf(k) >= 0 || msg.indexOf(k.replace(/_/g, ' ')) >= 0) return erro(k, e);
    if (/anonymous.*disabled|anonymous_provider_disabled/i.test(msg + ' ' + (e.code || ''))) return erro('convidado_desligado', e);
    if (/Invalid login credentials/i.test(msg)) { var x = new Error('E-mail ou senha errados.'); x.codigo = 'login_invalido'; return x; }
    if (/already registered|already been registered/i.test(msg)) { var y = new Error('Esse e-mail já tem conta. Use "Entrar".'); y.codigo = 'email_em_uso'; return y; }
    if (/Password should be|weak_password/i.test(msg)) { var w = new Error('Senha fraca: use pelo menos 6 caracteres.'); w.codigo = 'senha_fraca'; return w; }
    if (/Failed to fetch|NetworkError|network/i.test(msg)) return erro('sem_internet', e);
    var g = new Error(msg); g.codigo = e.code || 'erro'; g.original = e; return g;
  }

  // ---------------------------------------------------------------- estado
  var sb = null;
  var eu = null;          // perfil { id, apelido, codigo_amigo, convidado, ... }
  var lobby = null;       // canal de presença global
  var lobbyEstado = {};   // id -> { a: apelido, s: 'lobby'|'partida' }
  var cacheAmigos = [];
  var canalConvites = null;
  var pingTimer = null;
  var cbs = { conta: [], amigos: [], convites: [], esq: [], iniciar: [] };
  var convitesVistos = {};
  var esq = null;         // { id, liderId, canal, membrosDB:[{id,apelido}], pres:{} }
  var meuPronto = false;

  function emitir(lista, a, b, c) {
    for (var i = 0; i < lista.length; i++) { try { lista[i](a, b, c); } catch (e) { console.error('[Rede]', e); } }
  }
  function exigir() { if (!eu) throw erro('precisa_estar_logado'); }
  async function rpc(nome, args) {
    var r = await sb.rpc(nome, args || {});
    if (r.error) throw traduzir(r.error);
    return r.data;
  }
  function r2(v) { return Math.round(v * 100) / 100; }

  // ---------------------------------------------------------------- conta
  async function iniciar(opcoes) {
    if (opcoes) for (var k in opcoes) config[k] = opcoes[k];
    if (!sb) {
      if (!window.supabase || !window.supabase.createClient) throw erro('sem_supabase');
      sb = window.supabase.createClient(SUPABASE_URL, SUPABASE_CHAVE, {
        auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: false, storageKey: 'toca-auth' },
        realtime: { params: { eventsPerSecond: 40 } }
      });
      sb.auth.onAuthStateChange(function (ev, sess) {
        if (ev === 'SIGNED_OUT') { aoDeslogar(); }
        else if (ev === 'TOKEN_REFRESHED' && sess) { try { sb.realtime.setAuth(sess.access_token); } catch (e) {} }
      });
    }
    var s = await sb.auth.getSession();
    if (s.data && s.data.session) {
      try { await aoLogar(); } catch (e) { console.warn('[Rede] sessão salva inválida', e); }
    }
    return { logado: !!eu, perfil: eu };
  }

  async function aoLogar() {
    var linhas = await rpc('toca_garantir_perfil');
    eu = linhas && linhas[0];
    if (!eu) throw erro('sem_perfil');
    await entrarLobby();
    ligarConvites();
    clearInterval(pingTimer);
    pingTimer = setInterval(function () { if (eu) sb.rpc('toca_ping'); }, config.pingMs);
    // estava num esquadrão (app fechou e abriu)? volta pro canal dele
    try {
      var m = await rpc('toca_meu_esquadrao');
      if (m && m.length && m[0].estado === 'lobby') await entrarEsquadrao(m[0].esquadrao_id);
    } catch (e) { /* sem esquadrão */ }
    emitir(cbs.conta, eu);
    return eu;
  }

  function aoDeslogar() {
    clearInterval(pingTimer);
    if (partidaAtiva) Partida.sair();
    if (esq) fecharCanalEsq();
    if (lobby) { sb.removeChannel(lobby); lobby = null; }
    if (canalConvites) { sb.removeChannel(canalConvites); canalConvites = null; }
    lobbyEstado = {}; cacheAmigos = []; convitesVistos = {};
    if (eu) { eu = null; emitir(cbs.conta, null); }
  }

  async function entrarConvidado() {
    if (!sb) await iniciar();
    var r = await sb.auth.signInAnonymously();
    if (r.error) throw traduzir(r.error);
    return aoLogar();
  }
  async function entrarEmail(email, senha) {
    if (!sb) await iniciar();
    var r = await sb.auth.signInWithPassword({ email: String(email).trim(), password: senha });
    if (r.error) throw traduzir(r.error);
    return aoLogar();
  }
  async function criarConta(email, senha) {
    if (!sb) await iniciar();
    var r = await sb.auth.signUp({ email: String(email).trim(), password: senha });
    if (r.error) throw traduzir(r.error);
    if (!r.data.session) return { precisaConfirmar: true };
    return aoLogar();
  }
  async function vincularEmail(email, senha) {
    exigir();
    var r = await sb.auth.updateUser({ email: String(email).trim(), password: senha });
    if (r.error) throw traduzir(r.error);
    return { precisaConfirmar: !(r.data.user && r.data.user.email_confirmed_at) };
  }
  async function sair() {
    if (!sb) return;
    try { if (esq) await sairEsquadrao(); } catch (e) {}
    await sb.auth.signOut();
    aoDeslogar();
  }

  async function definirApelido(nome) {
    exigir();
    var n = await rpc('toca_definir_apelido', { novo: nome });
    eu.apelido = n;
    if (lobby) lobby.track(presencaLobby());
    if (esq && esq.canal) esq.canal.track({ a: n, p: meuPronto });
    emitir(cbs.conta, eu);
    return n;
  }

  // ---------------------------------------------------------------- lobby (online/offline)
  function presencaLobby() { return { a: eu ? eu.apelido : '', s: partidaAtiva ? 'partida' : 'lobby' }; }

  function entrarLobby() {
    return new Promise(function (ok) {
      if (lobby) { sb.removeChannel(lobby); lobby = null; }
      var ch = sb.channel('toca-lobby', { config: { presence: { key: eu.id } } });
      lobby = ch;
      ch.on('presence', { event: 'sync' }, function () {
        var st = ch.presenceState(), novo = {};
        for (var id in st) if (st[id] && st[id][0]) novo[id] = st[id][0];
        lobbyEstado = novo;
        atualizarOnlineAmigos();
      });
      var pronto = false;
      ch.subscribe(function (status) {
        if (status === 'SUBSCRIBED') { ch.track(presencaLobby()); if (!pronto) { pronto = true; ok(); } }
        else if (!pronto && (status === 'CHANNEL_ERROR' || status === 'TIMED_OUT')) { pronto = true; ok(); }
      });
      setTimeout(function () { if (!pronto) { pronto = true; ok(); } }, 5000);
    });
  }

  function marcarOnline(lista) {
    for (var i = 0; i < lista.length; i++) {
      var p = lobbyEstado[lista[i].id];
      lista[i].online = !!p && lista[i].estado === 'aceito';
      lista[i].emPartida = !!p && p.s === 'partida' && lista[i].estado === 'aceito';
    }
    return lista;
  }
  function atualizarOnlineAmigos() { if (cacheAmigos.length) emitir(cbs.amigos, marcarOnline(cacheAmigos)); }

  // ---------------------------------------------------------------- amigos
  function meuCodigo() { return eu ? eu.codigo_amigo : null; }

  async function adicionarAmigo(codigo) {
    exigir();
    var r = (await rpc('toca_adicionar_amigo', { codigo: String(codigo || '').trim().toUpperCase() }))[0];
    listarAmigos();
    return { amizadeId: r.amizade_id, estado: r.estado, amigoId: r.amigo_id, apelido: r.amigo_apelido };
  }
  async function aceitarAmigo(amizadeId) { exigir(); await rpc('toca_responder_amizade', { amizade: amizadeId, aceitar: true }); return listarAmigos(); }
  async function recusarAmigo(amizadeId) { exigir(); await rpc('toca_responder_amizade', { amizade: amizadeId, aceitar: false }); return listarAmigos(); }
  async function removerAmigo(amigoId) { exigir(); await rpc('toca_remover_amigo', { amigo: amigoId }); return listarAmigos(); }

  async function listarAmigos() {
    exigir();
    var linhas = await rpc('toca_listar_amigos');
    cacheAmigos = (linhas || []).map(function (l) {
      return {
        id: l.amigo_id, amizadeId: l.amizade_id, apelido: l.apelido, codigo: l.codigo_amigo,
        estado: l.estado, pedidoRecebido: l.estado === 'pedido' && !l.enviado_por_mim,
        ultimoVisto: l.ultimo_visto ? new Date(l.ultimo_visto) : null, online: false, emPartida: false
      };
    });
    marcarOnline(cacheAmigos);
    emitir(cbs.amigos, cacheAmigos);
    return cacheAmigos;
  }
  function ouvirAmigos(cb) { cbs.amigos.push(cb); return function () { remover(cbs.amigos, cb); }; }
  function remover(lista, cb) { var i = lista.indexOf(cb); if (i >= 0) lista.splice(i, 1); }

  // ---------------------------------------------------------------- convites
  function ligarConvites() {
    if (canalConvites) sb.removeChannel(canalConvites);
    canalConvites = sb.channel('toca-conv-' + eu.id)
      .on('postgres_changes', { event: 'INSERT', schema: 'public', table: 'toca_convites', filter: 'para=eq.' + eu.id },
        function () { buscarConvites(); })
      .on('postgres_changes', { event: '*', schema: 'public', table: 'toca_amizades', filter: 'para=eq.' + eu.id },
        function () { listarAmigos().catch(function () {}); })
      .on('postgres_changes', { event: 'UPDATE', schema: 'public', table: 'toca_amizades', filter: 'de=eq.' + eu.id },
        function () { listarAmigos().catch(function () {}); })
      .subscribe(function (st) { if (st === 'SUBSCRIBED') buscarConvites(); });
  }
  async function buscarConvites() {
    if (!eu) return [];
    var lista;
    try { lista = await rpc('toca_meus_convites'); } catch (e) { return []; }
    var saida = (lista || []).map(function (c) {
      return { id: c.id, de: c.de, deApelido: c.de_apelido, esquadraoId: c.esquadrao_id, expiraEm: new Date(c.expira_em) };
    });
    saida.forEach(function (c) { if (!convitesVistos[c.id]) { convitesVistos[c.id] = 1; emitir(cbs.convites, c); } });
    return saida;
  }
  function ouvirConvites(cb) { cbs.convites.push(cb); if (eu) buscarConvites(); return function () { remover(cbs.convites, cb); }; }

  async function convidar(amigoId) {
    exigir();
    if (!esq) await criarEsquadrao();
    if (esq.membrosDB.length >= config.maxEsquadrao) throw erro('esquadrao_cheio');
    return rpc('toca_convidar', { amigo: amigoId, esquadrao: esq.id });
  }
  async function aceitarConvite(id) {
    exigir();
    if (esq) fecharCanalEsq();
    var esqId = await rpc('toca_responder_convite', { convite: id, aceitar: true });
    await entrarEsquadrao(esqId);
    return esquadrao();
  }
  async function recusarConvite(id) { exigir(); await rpc('toca_responder_convite', { convite: id, aceitar: false }); }

  // ---------------------------------------------------------------- esquadrão
  async function criarEsquadrao() {
    exigir();
    if (esq) fecharCanalEsq();
    var id = await rpc('toca_criar_esquadrao');
    await entrarEsquadrao(id);
    return id;
  }

  async function lerEsquadraoDB() {
    var linhas = await rpc('toca_meu_esquadrao');
    if (!linhas || !linhas.length) return null;
    return {
      id: linhas[0].esquadrao_id, liderId: linhas[0].lider, estado: linhas[0].estado, partidaId: linhas[0].partida_id,
      membros: linhas.map(function (l) { return { id: l.usuario, apelido: l.apelido }; })
    };
  }

  async function entrarEsquadrao(id) {
    exigir();
    var db = await lerEsquadraoDB();
    if (!db || db.id !== id) throw erro('nao_esta_no_esquadrao');
    if (esq && esq.id === id && esq.canal) return esquadrao();
    if (esq) fecharCanalEsq();
    meuPronto = false;
    esq = { id: id, liderId: db.liderId, membrosDB: db.membros, pres: {}, canal: null };
    var ch = sb.channel('toca-esq-' + id, { config: { presence: { key: eu.id }, broadcast: { self: false } } });
    esq.canal = ch;
    ch.on('presence', { event: 'sync' }, function () {
      if (!esq || esq.canal !== ch) return;
      var st = ch.presenceState(), p = {};
      for (var k in st) if (st[k] && st[k][0]) p[k] = st[k][0];
      var mudouGente = Object.keys(p).sort().join() !== Object.keys(esq.pres).sort().join();
      esq.pres = p;
      if (mudouGente) recarregarEsq(); else emitir(cbs.esq, esquadrao());
    });
    ch.on('broadcast', { event: 'iniciar' }, function (m) { receberIniciar(m.payload); });
    ch.on('broadcast', { event: 'mudou' }, function () { recarregarEsq(); });
    await new Promise(function (ok) {
      var feito = false;
      ch.subscribe(function (status) {
        if (status === 'SUBSCRIBED') { ch.track({ a: eu.apelido, p: meuPronto }); if (!feito) { feito = true; ok(); } }
      });
      setTimeout(function () { if (!feito) { feito = true; ok(); } }, 5000);
    });
    emitir(cbs.esq, esquadrao());
    return esquadrao();
  }

  async function recarregarEsq() {
    if (!esq) return;
    try {
      var db = await lerEsquadraoDB();
      if (!esq) return;
      if (!db || db.id !== esq.id) { fecharCanalEsq(); emitir(cbs.esq, null); return; }
      esq.liderId = db.liderId; esq.membrosDB = db.membros;
    } catch (e) {}
    emitir(cbs.esq, esquadrao());
  }

  function fecharCanalEsq() {
    if (esq && esq.canal) { try { esq.canal.untrack(); } catch (e) {} sb.removeChannel(esq.canal); }
    esq = null; meuPronto = false;
  }

  async function sairEsquadrao() {
    exigir();
    var canal = esq && esq.canal;
    fecharCanalEsq();
    await rpc('toca_sair_esquadrao');
    if (canal) { /* outros recarregam pelo presence leave */ }
    emitir(cbs.esq, null);
  }

  function esquadrao() {
    if (!esq) return null;
    var lista = esq.membrosDB.map(function (m) {
      var p = esq.pres[m.id];
      return { id: m.id, apelido: (p && p.a) || m.apelido, pronto: !!(p && p.p), online: !!p, lider: m.id === esq.liderId };
    });
    return { id: esq.id, liderId: esq.liderId, souLider: !!eu && esq.liderId === eu.id, membros: lista };
  }
  function ouvirEsquadrao(cb) { cbs.esq.push(cb); return function () { remover(cbs.esq, cb); }; }

  async function pronto(v) {
    meuPronto = !!v;
    if (esq && esq.canal) await esq.canal.track({ a: eu.apelido, p: meuPronto });
    emitir(cbs.esq, esquadrao());
  }

  async function iniciarPartida(extra) {
    exigir();
    if (!esq) throw erro('nao_esta_no_esquadrao');
    var partidaId = await rpc('toca_iniciar_partida', { esquadrao: esq.id });
    var info = { partidaId: partidaId, hostId: eu.id, semente: Math.floor(Math.random() * 1e9), esquadraoId: esq.id };
    if (extra) for (var k in extra) if (!(k in info)) info[k] = extra[k];
    info.membros = esquadrao().membros.filter(function (m) { return m.online; }).map(function (m) { return { id: m.id, apelido: m.apelido }; });
    await esq.canal.send({ type: 'broadcast', event: 'iniciar', payload: info });
    emitir(cbs.iniciar, info);
    return info;
  }

  async function receberIniciar(info) {
    if (!esq || !info || !info.partidaId) return;
    // confere no banco que a partida é verdadeira (ninguém consegue forjar o "iniciar")
    var db = await lerEsquadraoDB().catch(function () { return null; });
    if (!db || db.estado !== 'em_partida' || db.partidaId !== info.partidaId || db.liderId !== info.hostId) return;
    emitir(cbs.iniciar, info);
  }
  function aoIniciarPartida(cb) { cbs.iniciar.push(cb); return function () { remover(cbs.iniciar, cb); }; }

  async function voltarLobby() {
    exigir();
    if (!esq) return;
    await rpc('toca_voltar_lobby', { esquadrao: esq.id });
    if (esq.canal) esq.canal.send({ type: 'broadcast', event: 'mudou', payload: {} });
    meuPronto = false;
    if (esq.canal) esq.canal.track({ a: eu.apelido, p: false });
  }

  // ================================================================ PARTIDA (etapa 3)
  var partidaAtiva = null;

  var Partida = (function () {
    var P = null; // estado da partida
    var cb = { jog: [], tiro: [], robos: [], ev: [], host: [], gente: [] };
    var validar = null;

    function taxas() {
      var n = Math.max(1, P ? Object.keys(P.pres).length : 1);
      // estrela: 2*(n-1)*s (cliente envia + host recebe) + n*h (host envia + n-1 recebem)
      var custo = 2 * (n - 1) * config.taxaJogadorMax + n * config.taxaHostMax;
      var k = Math.min(1, config.orcamentoMsgs / Math.max(1, custo));
      return {
        jog: Math.max(config.taxaMin, config.taxaJogadorMax * k),
        host: Math.max(config.taxaMin, config.taxaHostMax * k)
      };
    }

    function escolherHost() {
      // quem está há mais tempo na partida; empate pelo id. Todos calculam igual.
      var ids = Object.keys(P.pres);
      if (!ids.length) return P.hostId;
      // CORREÇÃO: a presença chega fora de ordem. Se o cliente entra antes de "ver" o líder,
      // ele não pode se promover a host (dois hosts = robôs duplicados). O host original
      // sempre vence quando está presente, e há 6 s de tolerância até ele aparecer.
      var orig = P.info && P.info.hostId;
      if (orig && P.pres[orig]) { P.origVisto = true; return orig; }
      if (P.pres[P.hostId]) return P.hostId;
      if (orig && !P.origVisto && Date.now() - P.entrouEm < 6000) return P.hostId;
      ids.sort(function (a, b) { var ta = P.pres[a].h || 0, tb = P.pres[b].h || 0; return ta - tb || (a < b ? -1 : 1); });
      return ids[0];
    }

    function canalEntrada(uid) { return 'toca-raid-' + P.id + '-u-' + uid; }

    function sincronizarEntradas() {
      // host escuta o canal de entrada de cada outro jogador; quem não é host só tem o seu
      var querer = {};
      if (P.hostId === eu.id) { for (var id in P.pres) if (id !== eu.id) querer[id] = 1; }
      else querer[eu.id] = 1;
      for (var k in P.entradas) if (!querer[k]) { sb.removeChannel(P.entradas[k]); delete P.entradas[k]; }
      for (var u in querer) if (!P.entradas[u]) P.entradas[u] = abrirEntrada(u);
    }

    function abrirEntrada(uid) {
      var ch = sb.channel(canalEntrada(uid), { config: { broadcast: { self: false, ack: false } } });
      if (uid !== eu.id) {
        ch.on('broadcast', { event: 'p' }, function (m) { hostRecebePos(uid, m.payload); });
        ch.on('broadcast', { event: 'e' }, function (m) { hostRecebeEvento(uid, m.payload); });
      }
      ch.subscribe();
      return ch;
    }

    function hostRecebePos(uid, d) {
      if (!d || !d.s) return;
      P.estados[uid] = d.s;
      if (d.t && d.t.length) {
        (P.tirosPend[uid] = P.tirosPend[uid] || []).push.apply(P.tirosPend[uid], d.t.slice(0, 20));
        d.t.forEach(function (t) { emitir(cb.tiro, uid, t[0], t[1], t[2], t[3]); });
      }
      guardarSnap(uid, d.s);
      emitir(cb.jog, uid, desempacotar(d.s));
    }
    function hostRecebeEvento(uid, d) {
      if (!d || !d.k) return;
      if (validar && validar(d.k, d.d, uid) === false) return;
      P.canal.send({ type: 'broadcast', event: 'e', payload: { k: d.k, d: d.d, u: uid } });
      emitir(cb.ev, d.k, d.d, uid);
    }

    function desempacotar(s) { return { x: s[0], z: s[1], ang: s[2], anim: s[3], extra: s[4] }; }

    function guardarSnap(uid, s) {
      var b = P.buf[uid] || (P.buf[uid] = []);
      b.push({ t: performance.now(), s: s });
      if (b.length > 6) b.shift();
    }

    function receberSnap(d) {
      if (!d || P.hostId === eu.id) return;
      if (d.n <= P.ultimoSnap && P.ultimoSnap - d.n < 1000) return;
      P.ultimoSnap = d.n;
      for (var id in d.j) {
        if (id === eu.id) continue;
        guardarSnap(id, d.j[id]);
        emitir(cb.jog, id, desempacotar(d.j[id]));
      }
      if (d.t) for (var u in d.t) if (u !== eu.id) d.t[u].forEach(function (t) { emitir(cb.tiro, u, t[0], t[1], t[2], t[3]); });
      if (d.r) { P.robos = d.r; emitir(cb.robos, d.r); }
    }

    function tick() {
      if (!P) return;
      if (!P.graca && Date.now() - P.entrouEm > 6500) { P.graca = true; atualizarPresenca(); }
      var agora = performance.now(), tx = taxas();
      var souHost = P.hostId === eu.id;
      if (!souHost && P.meu && agora - P.ultEnvio >= 1000 / tx.jog) {
        P.ultEnvio = agora;
        var pac = { s: P.meu };
        if (P.meusTiros.length) { pac.t = P.meusTiros; P.meusTiros = []; }
        var ch = P.entradas[eu.id];
        if (ch) ch.send({ type: 'broadcast', event: 'p', payload: pac });
      }
      if (souHost && agora - P.ultSnap >= 1000 / tx.host) {
        P.ultSnap = agora;
        var j = {};
        for (var id in P.estados) if (P.pres[id]) j[id] = P.estados[id];
        if (P.meu) j[eu.id] = P.meu;
        var snap = { n: ++P.seq, j: j };
        if (P.meusTiros.length) { P.tirosPend[eu.id] = (P.tirosPend[eu.id] || []).concat(P.meusTiros); P.meusTiros = []; }
        var temTiro = false; for (var k in P.tirosPend) { temTiro = true; break; }
        if (temTiro) { snap.t = P.tirosPend; P.tirosPend = {}; }
        if (P.robosNovos) { snap.r = P.robosNovos; P.robosNovos = null; }
        P.canal.send({ type: 'broadcast', event: 's', payload: snap });
      }
    }

    function atualizarPresenca() {
      var st = P.canal.presenceState(), p = {};
      for (var k in st) if (st[k] && st[k][0]) p[k] = st[k][0];
      P.pres = p;
      for (var id in P.estados) if (!p[id]) { delete P.estados[id]; delete P.buf[id]; }
      var novo = escolherHost();
      if (novo !== P.hostId) {
        P.hostId = novo;
        P.ultimoSnap = -1; // o novo host recomeça a contagem
        P.tirosPend = {};
        emitir(cb.host, novo, novo === eu.id);
      }
      sincronizarEntradas();
      emitir(cb.gente, jogadores());
    }

    function jogadores() {
      if (!P) return [];
      return Object.keys(P.pres).map(function (id) { return { id: id, apelido: P.pres[id].a, host: id === P.hostId }; });
    }

    async function entrar(info) {
      exigir();
      if (P) await sair();
      P = {
        id: info.partidaId, hostId: info.hostId, info: info, canal: null, entradas: {}, pres: {},
        estados: {}, buf: {}, meu: null, meusTiros: [], tirosPend: {}, robos: [], robosNovos: null,
        seq: 0, ultimoSnap: -1, ultEnvio: 0, ultSnap: 0, timer: null, entrouEm: Date.now()
      };
      partidaAtiva = P;
      if (lobby) lobby.track(presencaLobby());
      var ch = sb.channel('toca-raid-' + P.id, { config: { presence: { key: eu.id }, broadcast: { self: false, ack: false } } });
      P.canal = ch;
      ch.on('presence', { event: 'sync' }, function () { if (P && P.canal === ch) atualizarPresenca(); });
      ch.on('broadcast', { event: 's' }, function (m) { if (P && P.canal === ch) receberSnap(m.payload); });
      ch.on('broadcast', { event: 'e' }, function (m) {
        if (!P || P.canal !== ch || !m.payload) return;
        // eventos dos clientes chegam aqui já repassados pelo host (inclusive o meu próprio)
        emitir(cb.ev, m.payload.k, m.payload.d, m.payload.u);
      });
      await new Promise(function (ok) {
        var feito = false;
        ch.subscribe(function (status) {
          if (status === 'SUBSCRIBED') {
            ch.track({ a: eu.apelido, h: P.entrouEm });
            if (!feito) { feito = true; ok(); }
          }
        });
        setTimeout(function () { if (!feito) { feito = true; ok(); } }, 6000);
      });
      sincronizarEntradas();
      P.timer = setInterval(tick, 25);
      return jogadores();
    }

    async function sair() {
      if (!P) return;
      clearInterval(P.timer);
      for (var k in P.entradas) sb.removeChannel(P.entradas[k]);
      try { P.canal.untrack(); } catch (e) {}
      sb.removeChannel(P.canal);
      P = null; partidaAtiva = null;
      if (lobby && eu) lobby.track(presencaLobby());
    }

    function meuEstado(x, z, ang, anim, extra) {
      if (!P) return;
      P.meu = [r2(x), r2(z), r2(ang), anim | 0, extra == null ? 0 : (typeof extra === 'number' ? r2(extra) : extra)];
    }
    function tiro(x, z, ang, arma) {
      if (!P) return;
      if (P.meusTiros.length < 20) P.meusTiros.push([r2(x), r2(z), r2(ang), arma == null ? 0 : arma]);
    }
    function robos(lista) {
      if (!P || P.hostId !== eu.id) return;
      P.robosNovos = lista.map(function (r) { return r.map(function (v) { return typeof v === 'number' ? r2(v) : v; }); });
      P.robos = P.robosNovos;
    }
    function evento(tipo, dados) {
      if (!P) return;
      if (P.hostId === eu.id) {
        P.canal.send({ type: 'broadcast', event: 'e', payload: { k: tipo, d: dados, u: eu.id } });
        emitir(cb.ev, tipo, dados, eu.id);
      } else {
        var ch = P.entradas[eu.id];
        if (ch) ch.send({ type: 'broadcast', event: 'e', payload: { k: tipo, d: dados } });
      }
    }

    function interpolado(id) {
      if (!P) return null;
      var b = P.buf[id];
      if (!b || !b.length) return null;
      var alvo = performance.now() - config.atrasoInterp;
      if (b.length === 1 || alvo <= b[0].t) return desempacotar(b[0].s);
      for (var i = b.length - 1; i > 0; i--) {
        var a0 = b[i - 1], a1 = b[i];
        if (alvo >= a0.t) {
          if (alvo >= a1.t) return desempacotar(a1.s);
          var f = (alvo - a0.t) / Math.max(1, a1.t - a0.t), s0 = a0.s, s1 = a1.s;
          var da = s1[2] - s0[2];
          while (da > Math.PI) da -= 2 * Math.PI;
          while (da < -Math.PI) da += 2 * Math.PI;
          return { x: s0[0] + (s1[0] - s0[0]) * f, z: s0[1] + (s1[1] - s0[1]) * f, ang: s0[2] + da * f, anim: s1[3], extra: s1[4] };
        }
      }
      return desempacotar(b[b.length - 1].s);
    }

    function on(lista) { return function (f) { lista.push(f); return function () { remover(lista, f); }; }; }

    return {
      entrar: entrar, sair: sair,
      souHost: function () { return !!P && !!eu && P.hostId === eu.id; },
      hostId: function () { return P ? P.hostId : null; },
      id: function () { return P ? P.id : null; },
      info: function () { return P ? P.info : null; },
      jogadores: jogadores,
      taxas: function () { return taxas(); },
      meuEstado: meuEstado, tiro: tiro, robos: robos, evento: evento, interpolado: interpolado,
      ultimosRobos: function () { return P ? P.robos : []; },
      aoJogador: on(cb.jog), aoTiro: on(cb.tiro), aoRobos: on(cb.robos), aoEvento: on(cb.ev),
      aoHost: on(cb.host), aoEntrarSair: on(cb.gente),
      aoValidarEvento: function (fn) { validar = fn; }
    };
  })();

  // ---------------------------------------------------------------- exporta
  window.Rede = {
    config: config,
    iniciar: iniciar,
    entrarConvidado: entrarConvidado, entrarEmail: entrarEmail, criarConta: criarConta,
    vincularEmail: vincularEmail, sair: sair,
    logado: function () { return !!eu; },
    perfil: function () { return eu; },
    meuId: function () { return eu ? eu.id : null; },
    meuCodigo: meuCodigo, definirApelido: definirApelido,
    aoMudarConta: function (cb) { cbs.conta.push(cb); return function () { remover(cbs.conta, cb); }; },
    adicionarAmigo: adicionarAmigo, aceitarAmigo: aceitarAmigo, recusarAmigo: recusarAmigo,
    removerAmigo: removerAmigo, listarAmigos: listarAmigos, ouvirAmigos: ouvirAmigos,
    convidar: convidar, ouvirConvites: ouvirConvites, buscarConvites: buscarConvites,
    aceitarConvite: aceitarConvite, recusarConvite: recusarConvite,
    criarEsquadrao: criarEsquadrao, entrarEsquadrao: entrarEsquadrao, sairEsquadrao: sairEsquadrao,
    esquadrao: esquadrao, ouvirEsquadrao: ouvirEsquadrao, pronto: pronto,
    iniciarPartida: iniciarPartida, aoIniciarPartida: aoIniciarPartida, voltarLobby: voltarLobby,
    partida: Partida,
    erroAmigavel: function (e) { return traduzir(e).message; },
    cliente: function () { return sb; }
  };
})();
