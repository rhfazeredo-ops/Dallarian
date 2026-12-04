/* TOCA — banco do simulador (SharedWorker): uma única cópia do "banco" para todas as abas do teste. */
var d = { users: {}, perfis: {}, amizades: [], esq: {}, membros: [], convites: [], seq: 1 };
var portas = [], pgFila = [], sess = null;
var LETRAS = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
function uid() { return 'u' + Math.random().toString(36).slice(2, 10) + Math.random().toString(36).slice(2, 6); }
function codigo() { var s = ''; for (var i = 0; i < 6; i++) s += LETRAS[Math.random() * LETRAS.length | 0]; return s; }
function pg(table, event, row) { pgFila.push({ k: 'pg', table: table, event: event, row: JSON.parse(JSON.stringify(row)) }); }
// ------------------------------------------------------------ RPC (mesmas regras do SQL)
  function eu() { return sess && sess.user.id; }
  function apelidoDe(d, id) { return d.perfis[id] ? d.perfis[id].apelido : '?'; }
  function par(a, x, y) { return (a.de === x && a.para === y) || (a.de === y && a.para === x); }
  function meuEsq(d, u) { var m = d.membros.find(function (m) { return m.usuario === u; }); return m ? d.esq[m.esquadrao_id] : null; }
  function sairDeTodos(d, u) {
    var m = d.membros.find(function (m) { return m.usuario === u; }); if (!m) return;
    var e = d.esq[m.esquadrao_id];
    d.membros = d.membros.filter(function (x) { return x !== m; });
    var resto = d.membros.filter(function (x) { return x.esquadrao_id === e.id; }).sort(function (a, b) { return a.entrou - b.entrou; });
    if (!resto.length) e.estado = 'encerrado'; else if (e.lider === u) e.lider = resto[0].usuario;
  }
  var RPC = {
    toca_garantir_perfil: function (d, u) {
      if (!d.perfis[u]) { var c = codigo(); d.perfis[u] = { id: u, apelido: 'Rato' + c, codigo_amigo: c, convidado: !!sess.user.is_anonymous }; }
      d.perfis[u].ultimo_visto = new Date().toISOString();
      return [d.perfis[u]];
    },
    toca_ping: function (d, u) { if (d.perfis[u]) d.perfis[u].ultimo_visto = new Date().toISOString(); return null; },
    toca_definir_apelido: function (d, u, a) {
      var n = String(a.novo || '').trim();
      if (!/^[\p{L}0-9 _.\-]{3,16}$/u.test(n)) throw 'apelido_invalido';
      for (var k in d.perfis) if (k !== u && d.perfis[k].apelido.toLowerCase() === n.toLowerCase()) throw 'apelido_em_uso';
      d.perfis[u].apelido = n; return n;
    },
    toca_adicionar_amigo: function (d, u, a) {
      var alvo = null; for (var k in d.perfis) if (d.perfis[k].codigo_amigo === a.codigo) alvo = d.perfis[k];
      if (!alvo) throw 'codigo_nao_encontrado'; if (alvo.id === u) throw 'codigo_e_seu';
      var am = d.amizades.find(function (x) { return par(x, u, alvo.id); });
      if (am && am.estado === 'pedido' && am.para === u) { am.estado = 'aceito'; pg('toca_amizades', 'UPDATE', am); }
      else if (!am || am.estado === 'recusado') {
        if (am) d.amizades.splice(d.amizades.indexOf(am), 1);
        am = { id: d.seq++, de: u, para: alvo.id, estado: 'pedido' }; d.amizades.push(am); pg('toca_amizades', 'INSERT', am);
      }
      return [{ amizade_id: am.id, estado: am.estado, amigo_id: alvo.id, amigo_apelido: alvo.apelido }];
    },
    toca_responder_amizade: function (d, u, a) {
      var am = d.amizades.find(function (x) { return x.id === a.amizade && x.para === u && x.estado === 'pedido'; });
      if (!am) throw 'pedido_nao_encontrado'; am.estado = a.aceitar ? 'aceito' : 'recusado'; pg('toca_amizades', 'UPDATE', am); return null;
    },
    toca_remover_amigo: function (d, u, a) {
      var am = d.amizades.find(function (x) { return par(x, u, a.amigo); });
      if (am) { d.amizades.splice(d.amizades.indexOf(am), 1); am.estado = 'removido'; pg('toca_amizades', 'UPDATE', am); }
      return null;
    },
    toca_listar_amigos: function (d, u) {
      return d.amizades.filter(function (x) { return (x.de === u || x.para === u) && x.estado !== 'recusado'; }).map(function (x) {
        var o = x.de === u ? x.para : x.de, p = d.perfis[o] || {};
        return { amigo_id: o, amizade_id: x.id, apelido: p.apelido, codigo_amigo: p.codigo_amigo, estado: x.estado, enviado_por_mim: x.de === u, ultimo_visto: x.estado === 'aceito' ? p.ultimo_visto : null };
      });
    },
    toca_criar_esquadrao: function (d, u) {
      sairDeTodos(d, u);
      var id = 'e' + uid(); d.esq[id] = { id: id, lider: u, estado: 'lobby', partida_id: null };
      d.membros.push({ esquadrao_id: id, usuario: u, entrou: Date.now() }); return id;
    },
    toca_sair_esquadrao: function (d, u) { sairDeTodos(d, u); return null; },
    toca_convidar: function (d, u, a) {
      var e = d.esq[a.esquadrao];
      if (!e || !d.membros.some(function (m) { return m.esquadrao_id === e.id && m.usuario === u; })) throw 'nao_esta_no_esquadrao';
      if (e.estado !== 'lobby') throw 'esquadrao_fechado';
      if (!d.amizades.some(function (x) { return par(x, u, a.amigo) && x.estado === 'aceito'; })) throw 'nao_e_amigo';
      if (d.membros.some(function (m) { return m.esquadrao_id === e.id && m.usuario === a.amigo; })) throw 'ja_esta_no_esquadrao';
      if (d.membros.filter(function (m) { return m.esquadrao_id === e.id; }).length >= 2) throw 'esquadrao_cheio';
      d.convites.forEach(function (c) { if (c.de === u && c.para === a.amigo && c.esquadrao_id === e.id && c.estado === 'pendente') c.estado = 'cancelado'; });
      var c = { id: d.seq++, de: u, para: a.amigo, esquadrao_id: e.id, estado: 'pendente', expira_em: new Date(Date.now() + 300000).toISOString() };
      d.convites.push(c); pg('toca_convites', 'INSERT', c); return c.id;
    },
    toca_meus_convites: function (d, u) {
      return d.convites.filter(function (c) { return c.para === u && c.estado === 'pendente' && new Date(c.expira_em) > new Date(); })
        .map(function (c) { return { id: c.id, de: c.de, de_apelido: apelidoDe(d, c.de), esquadrao_id: c.esquadrao_id, expira_em: c.expira_em }; });
    },
    toca_responder_convite: function (d, u, a) {
      var c = d.convites.find(function (x) { return x.id === a.convite && x.para === u; });
      if (!c || c.estado !== 'pendente') throw 'convite_nao_encontrado';
      if (!a.aceitar) { c.estado = 'recusado'; return null; }
      if (new Date(c.expira_em) <= new Date()) throw 'convite_expirado';
      var e = d.esq[c.esquadrao_id]; if (!e || e.estado !== 'lobby') throw 'esquadrao_fechado';
      if (d.membros.filter(function (m) { return m.esquadrao_id === e.id; }).length >= 2) throw 'esquadrao_cheio';
      sairDeTodos(d, u); d.membros.push({ esquadrao_id: e.id, usuario: u, entrou: Date.now() }); c.estado = 'aceito'; return e.id;
    },
    toca_meu_esquadrao: function (d, u) {
      var e = meuEsq(d, u); if (!e) return [];
      return d.membros.filter(function (m) { return m.esquadrao_id === e.id; }).map(function (m) {
        return { esquadrao_id: e.id, lider: e.lider, estado: e.estado, partida_id: e.partida_id, usuario: m.usuario, apelido: apelidoDe(d, m.usuario) };
      });
    },
    toca_iniciar_partida: function (d, u, a) {
      var e = d.esq[a.esquadrao]; if (!e || e.lider !== u || e.estado !== 'lobby') throw 'so_o_lider_no_lobby';
      e.estado = 'em_partida'; e.partida_id = 'p' + uid(); return e.partida_id;
    },
    toca_voltar_lobby: function (d, u, a) { var e = d.esq[a.esquadrao]; if (e && e.lider === u) e.estado = 'lobby'; return null; }
  };


var AUTH = {
  signUp: function (a) { if (d.users[a.email]) throw 'User already registered'; var u = { id: uid(), email: a.email }; d.users[a.email] = { senha: a.password, user: u }; return u; },
  signIn: function (a) { var r = d.users[a.email]; if (!r || r.senha !== a.password) throw 'Invalid login credentials'; return r.user; }
};
onconnect = function (e) {
  var porta = e.ports[0]; portas.push(porta);
  porta.onmessage = function (ev) {
    var m = ev.data, r = { id: m.id };
    try {
      if (m.auth) r.data = AUTH[m.auth](m.args);
      else { sess = { user: m.user }; var f = RPC[m.nome]; if (!f) throw 'função ' + m.nome + ' não existe no fake'; r.data = f(d, m.user.id, m.args || {}); }
    } catch (x) { r.error = String(x); pgFila = []; }
    porta.postMessage(r);
    var fila = pgFila; pgFila = [];
    fila.forEach(function (ev2) { portas.forEach(function (p) { p.postMessage(ev2); }); });
  };
};
