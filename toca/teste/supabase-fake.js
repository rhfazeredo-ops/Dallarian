/* =====================================================================
   TOCA — supabase-fake.js  (SÓ PARA TESTE: index.html?rede=fake)
   Imita o pedaço do supabase-js que o rede.js usa, sem servidor:
     - "banco" (perfis, amizades, esquadrões, convites) num SharedWorker (fake-banco-worker.js), com as mesmas RPC toca_*
     - Realtime (broadcast, presence, postgres_changes) entre abas pelo BroadcastChannel
   Cada aba é um usuário diferente (sessão no sessionStorage). Assim o rede.js DE VERDADE
   roda em cima disto, e duas abas conseguem fazer amizade, esquadrão e partida.
   Parâmetros: &convidado=off  -> login anônimo desligado (testa a mensagem do jogo)
   ===================================================================== */
(function () {
  'use strict';
  var Q = new URLSearchParams(location.search);
  var bc = new BroadcastChannel('toca-fake-rt');
  var TAB = Math.random().toString(36).slice(2, 8);
  var SK = 'toca-fake-sess';
  var LETRAS = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  var canais = window.__fakeCanais = [];
  var authCbs = [];
  var sess = null;
  try { sess = JSON.parse(sessionStorage.getItem(SK) || 'null'); } catch (e) {}

  function uid() { return 'u' + Math.random().toString(36).slice(2, 10) + Math.random().toString(36).slice(2, 6); }
  function codigo() { var s = ''; for (var i = 0; i < 6; i++) s += LETRAS[Math.random() * LETRAS.length | 0]; return s; }
  function esperar(v) { return new Promise(function (ok) { setTimeout(function () { ok(v); }, 15); }); }
  function falha(msg, code) { return esperar({ data: null, error: { message: msg, code: code } }); }

  // ------------------------------------------------------------ Realtime
  function entregar(m) {
    canais.forEach(function (ch) {
      if (!ch.sub) return;
      if (m.k === 'pg') {
        ch.hs.forEach(function (h) {
          if (h.tipo !== 'postgres_changes' || h.filtro.table !== m.table) return;
          if (h.filtro.event !== '*' && h.filtro.event !== m.event) return;
          if (h.filtro.filter) { var f = h.filtro.filter.split('=eq.'); if (String(m.row[f[0]]) !== f[1]) return; }
          h.cb({ eventType: m.event, new: m.row });
        });
        return;
      }
      if (ch.topic !== m.topic) return;
      if (m.k === 'bc') ch.hs.forEach(function (h) { if (h.tipo === 'broadcast' && h.filtro.event === m.event) h.cb({ payload: m.payload }); });
      else if (m.k === 'pres' && m.key !== ch.key) {
        var novo = !ch.pres[m.key] || JSON.stringify(ch.pres[m.key].p) !== JSON.stringify(m.p);
        ch.pres[m.key] = { p: m.p, ts: Date.now() };
        if (novo) ch.sync();
      } else if (m.k === 'leave' && m.key !== ch.key) { if (ch.pres[m.key]) { delete ch.pres[m.key]; ch.sync(); } }
      else if (m.k === 'req') ch.anunciar();
    });
  }
  bc.onmessage = function (e) { entregar(e.data); };

  function Canal(topic, opts) {
    this.topic = topic;
    this.key = (opts && opts.config && opts.config.presence && opts.config.presence.key) || null;
    this.hs = []; this.pres = {}; this.meu = null; this.sub = false;
  }
  Canal.prototype.on = function (tipo, filtro, cb) { this.hs.push({ tipo: tipo, filtro: filtro || {}, cb: cb }); return this; };
  Canal.prototype.subscribe = function (cb) {
    var self = this; canais.push(this); this.sub = true;
    setTimeout(function () { if (cb) cb('SUBSCRIBED'); bc.postMessage({ k: 'req', topic: self.topic }); self.sync(); }, 20);
    return this;
  };
  Canal.prototype.anunciar = function () { if (this.meu && this.key && this.sub) bc.postMessage({ k: 'pres', topic: this.topic, key: this.key, p: this.meu }); };
  Canal.prototype.track = function (p) { this.meu = p; if (this.key) this.pres[this.key] = { p: p, ts: Date.now(), meu: 1 }; this.anunciar(); this.sync(); return Promise.resolve('ok'); };
  Canal.prototype.untrack = function () {
    if (this.key && this.meu) bc.postMessage({ k: 'leave', topic: this.topic, key: this.key });
    this.meu = null; if (this.key) delete this.pres[this.key]; this.sync(); return Promise.resolve('ok');
  };
  Canal.prototype.presenceState = function () { var o = {}; for (var k in this.pres) o[k] = [Object.assign({ presence_ref: 'f' }, this.pres[k].p)]; return o; };
  Canal.prototype.sync = function () {
    var self = this; clearTimeout(this.st);
    this.st = setTimeout(function () { if (!self.sub) return; self.hs.forEach(function (h) { if (h.tipo === 'presence' && h.filtro.event === 'sync') h.cb(); }); }, 8);
  };
  Canal.prototype.send = function (m) { if (this.sub) bc.postMessage({ k: 'bc', topic: this.topic, event: m.event, payload: m.payload }); return Promise.resolve('ok'); };

  // batimento: reanuncia presença e expira quem sumiu (aba fechada)
  setInterval(function () {
    var agora = Date.now();
    canais.forEach(function (ch) {
      ch.anunciar(); if (ch.meu && ch.key && ch.pres[ch.key]) ch.pres[ch.key].ts = agora;
      var mudou = false;
      for (var k in ch.pres) if (!ch.pres[k].meu && agora - ch.pres[k].ts > 3500) { delete ch.pres[k]; mudou = true; }
      if (mudou) ch.sync();
    });
  }, 1000);
  addEventListener('pagehide', function () { canais.forEach(function (ch) { if (ch.meu && ch.key) bc.postMessage({ k: 'leave', topic: ch.topic, key: ch.key }); }); });

  // ------------------------------------------------------------ RPC: o banco fica num SharedWorker (mesmas regras do SQL)
  var sw = new SharedWorker('teste/fake-banco-worker.js'), pend = {}, nid = 1;
  sw.port.onmessage = function (e) {
    var m = e.data;
    if (m.k === 'pg') { entregar(m); return; }
    var p = pend[m.id]; delete pend[m.id];
    if (p) setTimeout(function () { p(m.error ? { data: null, error: { message: m.error } } : { data: m.data, error: null }); }, 10);
  };
  sw.port.start();
  function pedir(m) { return new Promise(function (ok) { m.id = nid++; pend[m.id] = ok; sw.port.postMessage(m); }); }
  function rpc(nome, args) {
    if (!sess) return falha('precisa estar logado');
    return pedir({ nome: nome, args: args, user: sess.user });
  }

  // ------------------------------------------------------------ Auth
  function entrar(user) {
    sess = { access_token: 'fake-' + user.id, user: user };
    sessionStorage.setItem(SK, JSON.stringify(sess));
    authCbs.forEach(function (cb) { cb('SIGNED_IN', sess); });
    return esperar({ data: { session: sess, user: user }, error: null });
  }
  var auth = {
    getSession: function () { return esperar({ data: { session: sess }, error: null }); },
    onAuthStateChange: function (cb) { authCbs.push(cb); return { data: { subscription: { unsubscribe: function () {} } } }; },
    signInAnonymously: function () {
      if (Q.get('convidado') === 'off') return falha('Anonymous sign-ins are disabled', 'anonymous_provider_disabled');
      return entrar({ id: uid(), is_anonymous: true });
    },
    signUp: function (o) {
      if (!o.password || o.password.length < 6) return falha('Password should be at least 6 characters', 'weak_password');
      return pedir({ auth: 'signUp', args: o }).then(function (r) { return r.error ? r : entrar(r.data); });
    },
    signInWithPassword: function (o) {
      return pedir({ auth: 'signIn', args: o }).then(function (r) { return r.error ? r : entrar(r.data); });
    },
    updateUser: function (o) { if (!sess) return falha('precisa estar logado'); sess.user.email = o.email; return esperar({ data: { user: sess.user }, error: null }); },
    signOut: function () {
      sess = null; sessionStorage.removeItem(SK);
      authCbs.forEach(function (cb) { cb('SIGNED_OUT', null); });
      return esperar({ error: null });
    }
  };

  window.supabase = {
    fake: true,
    createClient: function () {
      return {
        auth: auth,
        rpc: rpc,
        channel: function (topic, opts) { return new Canal(topic, opts); },
        removeChannel: function (ch) {
          if (!ch) return; if (ch.meu) ch.untrack();
          ch.sub = false; var i = canais.indexOf(ch); if (i >= 0) canais.splice(i, 1);
          return Promise.resolve('ok');
        },
        realtime: { setAuth: function () {} }
      };
    }
  };
})();
