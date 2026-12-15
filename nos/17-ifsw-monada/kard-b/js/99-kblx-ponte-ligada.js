/* KBLX Ponte Ligada v2 — storage fala×soneto ligado painel a painel.
   Camada nova append-only: nenhum módulo original é editado, nenhuma chave antiga é apagada.
   Dono único de play em UMA chave: kblx:audio:state:v1 {kind,owner,tab,token,state,since,heartbeat,companions}.
   Regras: requestPlay ANTES de tocar; quem pede vira dono e para os outros motores;
   fala companheira do Soneto (readRemoteBlocks chamado pelo toggle) entra no mesmo dono, sem roubar;
   transição/SFX curto só toca com a pista livre (não rouba de fala/soneto);
   outra aba que vira dona faz esta parar via evento storage; release no stop/fim/pagehide;
   watchdog solta dono cujo motor já parou. Preferências antigas seguem como alias em prefs(). */
(function (global) {
  'use strict';
  if (global.__KBLX_PONTE_LIGADA__) return;
  global.__KBLX_PONTE_LIGADA__ = true;

  var KEY = 'kblx:audio:state:v1';
  var ALIAS = { tts: 'di_ttsEnabled', sfx: 'di_sfxEnabled', voiceClick: 'kob:voice:click',
                voiceAnnounce: 'kob:voice:announce', archTrack: 'kob:arch:track' };
  var me = Math.random().toString(36).slice(2) + Date.now().toString(36);
  var mine = null, beat = null, stopping = false;
  var companionUntil = 0, lastOwnerHint = null, lastOwnerAt = 0, authClickAt = 0;
  var trackedMedia = null;

  function read() { try { return JSON.parse(global.localStorage.getItem(KEY) || 'null'); } catch (e) { return null; } }
  function write(s) { try { global.localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} }
  function emit(s) {
    try { global.dispatchEvent(new global.CustomEvent('kblx:audio-state', { detail: s })); } catch (e) {}
  }
  function now() { return Date.now(); }

  /* ---- parar motor por kind (delegação) ---- */
  function stopKind(kind) {
    if (stopping) return;
    stopping = true;
    try {
      if (kind === 'fala') {
        try { global.speechSynthesis && global.speechSynthesis.cancel(); } catch (e) {}
        try { global.KOBLLUX && global.KOBLLUX.stopSpeech && global.KOBLLUX.stopSpeech(); } catch (e) {}
        try { global.KOBBus && global.KOBBus.stop && global.KOBBus.stop(); } catch (e) {}
      } else if (kind === 'soneto') {
        try { global.Delta62Soneto && global.Delta62Soneto.stop && global.Delta62Soneto.stop(); } catch (e) {}
        /* soneto parado leva a fala companheira junto */
        try { global.speechSynthesis && global.speechSynthesis.cancel(); } catch (e) {}
        try { global.KOBLLUX && global.KOBLLUX.stopSpeech && global.KOBLLUX.stopSpeech(); } catch (e) {}
      } else if (kind === 'auth' || kind === 'midia') {
        try { if (trackedMedia && !trackedMedia.paused) trackedMedia.pause(); } catch (e) {}
      }
      /* transicao/sfx/trilha/janela: sem stop exposto no motor original — nomeado;
         são curtos ou vivem no iframe; o dono novo apenas assume o estado. */
    } finally { stopping = false; }
  }
  var KINDS = ['fala', 'soneto', 'transicao', 'sfx', 'auth', 'midia', 'trilha', 'janela'];
  function stopOthers(kind) {
    KINDS.forEach(function (k) { if (k !== kind) stopKind(k); });
  }

  function startBeat() {
    clearInterval(beat);
    beat = setInterval(function () {
      if (mine) { mine.heartbeat = now(); write(mine); }
    }, 2000);
  }

  function requestPlay(kind, ownerId, opts) {
    opts = opts || {};
    /* fala companheira: entra no dono soneto vigente, sem parar o soneto */
    if (opts.companion && mine && mine.kind === 'soneto' && kind === 'fala') {
      mine.companions = Array.from(new Set([].concat(mine.companions || [], ['fala'])));
      mine.heartbeat = now(); write(mine); emit(mine);
      return mine.token;
    }
    /* pista livre: transição/SFX curto não rouba de quem está tocando */
    if (opts.ifFree && mine && mine.state === 'playing' && mine.kind !== kind) return null;
    var cur = read();
    if (opts.ifFree && cur && cur.tab !== me && cur.state === 'playing' &&
        now() - (cur.heartbeat || 0) < 6000) return null;
    stopOthers(kind);
    var t = now();
    mine = { kind: kind, owner: ownerId || kind, tab: me, token: me + ':' + t,
             state: 'playing', since: t, heartbeat: t, companions: [] };
    write(mine); emit(mine); startBeat();
    return mine.token;
  }

  function release(arg) {
    if (!mine || stopping) return false;
    if (arg && arg !== mine.token && arg !== mine.kind) return false;
    mine = null; clearInterval(beat);
    var s = { kind: null, owner: null, tab: me, state: 'idle', since: now(), heartbeat: now(), companions: [] };
    write(s); emit(s);
    return true;
  }
  function releaseKind(kind) { if (mine && mine.kind === kind) return release(mine.token); return false; }

  function prefs() {
    var g = function (k) { try { return global.localStorage.getItem(k); } catch (e) { return null; } };
    return { tts: g(ALIAS.tts) !== 'false', sfx: g(ALIAS.sfx) !== 'false',
             voiceClick: g(ALIAS.voiceClick) || 'auto',
             voiceAnnounce: g(ALIAS.voiceAnnounce) === '1',
             archTrack: g(ALIAS.archTrack) !== '0' };
  }

  /* outra aba virou dona: eu paro o meu motor */
  global.addEventListener('storage', function (e) {
    if (e.key !== KEY) return;
    var s = read();
    if (s && s.tab !== me && s.state === 'playing' && mine) {
      var k = mine.kind; mine = null; clearInterval(beat); stopKind(k);
    }
    emit(s);
  });
  global.addEventListener('pagehide', function () { release(); });

  global.KBLXAudioBus = {
    requestPlay: requestPlay, release: release, releaseKind: releaseKind,
    isMine: function (token) { return !!mine && token === mine.token; },
    owner: function () { return mine; }, state: read, prefs: prefs,
    KEY: KEY, ALIAS: ALIAS, tab: me
  };

  if (!global.document) return; /* núcleo testável fora do navegador */

  /* ================= ligação painel a painel ================= */
  var doc = global.document;
  function hint(owner) { lastOwnerHint = owner; lastOwnerAt = now(); }
  function ownerFor(fallback) { return (now() - lastOwnerAt < 3000 && lastOwnerHint) || fallback; }
  function wrap(obj, prop, make) {
    if (!obj || typeof obj[prop] !== 'function' || obj[prop].__kblxWrapped) return false;
    var orig = obj[prop];
    var fn = make(orig);
    fn.__kblxWrapped = true; fn.__kblxOrig = orig;
    try { obj[prop] = fn; } catch (e) { return false; }
    return true;
  }
  var falaPlay = function (owner) {
    return function (orig) {
      return function () { requestPlay('fala', ownerFor(owner)); return orig.apply(this, arguments); };
    };
  };
  var falaStop = function (orig) {
    return function () { var r = orig.apply(this, arguments); releaseKind('fala'); return r; };
  };

  /* 1 · Header TTS/SFX (59/60): preferência; desligar solta o dono do kind */
  wrap(global.DualTTS, 'toggle', function (orig) {
    return function () { var r = orig.apply(this, arguments);
      if (global.DualTTS && !global.DualTTS.get()) { stopKind('fala'); releaseKind('fala'); }
      emit(read()); return r; };
  });
  wrap(global.DualTTS, 'set', function (orig) {
    return function (on) { var r = orig.apply(this, arguments);
      if (!on) { stopKind('fala'); releaseKind('fala'); } emit(read()); return r; };
  });
  wrap(global.DualSFX, 'toggle', function (orig) {
    return function () { var r = orig.apply(this, arguments);
      if (global.DualSFX && !global.DualSFX.get()) { releaseKind('sfx'); releaseKind('transicao'); }
      emit(read()); return r; };
  });
  wrap(global.DualSFX, 'set', function (orig) {
    return function (on) { var r = orig.apply(this, arguments);
      if (!on) { releaseKind('sfx'); releaseKind('transicao'); } emit(read()); return r; };
  });

  /* 2 · KOBBus (64): clique que fala, say, stop, modo off */
  wrap(global.KOBBus, 'speak', falaPlay('kob-bus'));
  wrap(global.KOBBus, 'say', falaPlay('kob-bus:say'));
  wrap(global.KOBBus, 'stop', falaStop);
  wrap(global.KOBBus, 'setClickMode', function (orig) {
    return function (m) { var r = orig.apply(this, arguments);
      if (m === 'off') releaseKind('fala'); return r; };
  });

  /* 3 · Leitor arquétipos (67): say/speakText/start/toggle/next/prev/stop + companheira */
  wrap(global.KOBArchRuntime, 'say', falaPlay('leitor'));
  wrap(global.KOBLLUX, 'speakText', falaPlay('leitor'));
  wrap(global.KOBLLUX, 'startSpeech', falaPlay('leitor'));
  wrap(global.KOBLLUX, 'next', falaPlay('leitor:next'));
  wrap(global.KOBLLUX, 'prev', falaPlay('leitor:prev'));
  wrap(global.KOBLLUX, 'stopSpeech', falaStop);
  wrap(global.KOBLLUX, 'toggle', function (orig) {
    return function () {
      var playing = !!(global.KOBLLUX.state && (global.KOBLLUX.state.isSpeaking)) ||
                    !!(global.KOBLLUX.readingSessionId && global.KOBLLUX.readingSessionId());
      if (!playing) requestPlay('fala', ownerFor('leitor:toggle'));
      var r = orig.apply(this, arguments);
      if (playing) releaseKind('fala');
      return r;
    };
  });
  wrap(global.KOBLLUX, 'readRemoteBlocks', function (orig) {
    return function () {
      if (now() < companionUntil && mine && mine.kind === 'soneto') {
        requestPlay('fala', 'soneto:companheira', { companion: true });
        companionUntil = 0;
      } else {
        requestPlay('fala', ownerFor('leitor:blocos'));
      }
      return orig.apply(this, arguments);
    };
  });
  wrap(global.TrinityTTS, 'speak', falaPlay('trinity'));

  /* 4 · Soneto (91): toggle/playActive/stop — barra da aba (84) e painel sonoro
         chamam estes mesmos motores; o clique é marcado na delegação abaixo. */
  function sonetoToggle(orig) {
    return function () {
      requestPlay('soneto', ownerFor('soneto'));
      companionUntil = now() + 15000; /* fala que o toggle chama entra companheira */
      var p = orig.apply(this, arguments);
      if (p && typeof p.then === 'function') {
        return p.then(function (ok) {
          companionUntil = 0;
          var playing = (global.Delta62Soneto && global.Delta62Soneto.isPlaying &&
                         global.Delta62Soneto.isPlaying()) || global.__sonetoDocPlaying;
          if (!ok && !playing) releaseKind('soneto'); /* mesmo dono: toggle parou */
          emit(read());
          return ok;
        });
      }
      return p;
    };
  }
  wrap(global.Delta62Soneto, 'toggle', sonetoToggle);
  wrap(global.Delta62Soneto, 'playActive', sonetoToggle);
  wrap(global.Delta62Soneto, 'stop', function (orig) {
    return function () { var r = orig.apply(this, arguments); releaseKind('soneto'); return r; };
  });
  if (global.KOBSonoro) {
    wrap(global.KOBSonoro, 'playActive', sonetoToggle);
    wrap(global.KOBSonoro, 'stop', function (orig) {
      return function () { var r = orig.apply(this, arguments); releaseKind('soneto'); return r; };
    });
  }

  /* 5 · Transição melódica (71) + SFX curto (60): só com pista livre, solta ao fim */
  function shortPlay(kind, owner, ms) {
    return function (orig) {
      return function () {
        var token = requestPlay(kind, owner, { ifFree: true });
        if (!token) return Promise.resolve(false); /* pista ocupada: não rouba */
        var r = orig.apply(this, arguments);
        setTimeout(function () { if (mine && mine.token === token) release(token); }, ms);
        return r;
      };
    };
  }
  function installTransition() {
    var ok1 = wrap(global.KOBTransition, 'play', shortPlay('transicao', 'transicao-arquetipo', 1800));
    wrap(global.KOBTransition, 'preview', shortPlay('transicao', 'transicao-preview', 1800));
    if (global.KOBSonoro && typeof global.KOBSonoro.transition === 'function')
      wrap(global.KOBSonoro, 'transition', shortPlay('transicao', 'transicao-arquetipo', 1800));
    return ok1;
  }
  installTransition();
  var tries = 0;
  var iv = setInterval(function () { /* 71 instala transition de forma assíncrona */
    installTransition();
    if (++tries > 40) clearInterval(iv);
  }, 500);
  if (global.KOBSonoro) wrap(global.KOBSonoro, 'sfx', shortPlay('sfx', 'sfx', 800));
  wrap(global.DualSFX, 'sfx', shortPlay('sfx', 'sfx', 800));

  /* 6 · Book actions (68): trilha, soneto, ttsStop passam pelo dono */
  wrap(global.KOBBookActions, 'handle', function (orig) {
    return function (frame, data) {
      var a = data && data.action;
      if (a === 'play_trilha') requestPlay('trilha', 'book:trilha');
      else if (a === 'pause_trilha') releaseKind('trilha');
      else if (a === 'soneto') hint('book:soneto');
      else if (a === 'ttsStop') { /* stopSpeech embrulhado solta */ }
      return orig.apply(this, arguments);
    };
  });

  /* 7 · Login Soneto Full (97) + qualquer mídia do documento pai:
         play() de HTMLMediaElement pede dono antes; pause/ended solta. */
  if (global.HTMLMediaElement && global.HTMLMediaElement.prototype) {
    var proto = global.HTMLMediaElement.prototype;
    wrap(proto, 'play', function (orig) {
      return function () {
        var isAuth = now() - authClickAt < 30000 ||
                     (typeof this.src === 'string' && this.src.indexOf('blob:') === 0);
        requestPlay(isAuth ? 'auth' : 'midia', isAuth ? 'login:soneto-full' : 'midia');
        trackedMedia = this;
        var el = this;
        var done = function () { releaseKind(isAuth ? 'auth' : 'midia'); };
        el.addEventListener('ended', done, { once: true });
        return orig.apply(this, arguments);
      };
    });
    wrap(proto, 'pause', function (orig) {
      return function () {
        var r = orig.apply(this, arguments);
        if (trackedMedia === this) { releaseKind('auth'); releaseKind('midia'); }
        return r;
      };
    });
  }

  /* 8 · Janelas (39): setAudio playing vira dono janela; parar solta.
         A origem já é conferida no original (iframe por contentWindow). */
  if (global.IFSWCore) {
    wrap(global.IFSWCore, 'setAudio', function (orig) {
      return function (id, playing, source) {
        var was = false;
        try { was = global.IFSWCore.isPlaying && global.IFSWCore.isPlaying(id); } catch (e) {}
        var r = orig.apply(this, arguments);
        if (playing && !was) requestPlay('janela', 'janela:' + id);
        else if (!playing && mine && mine.kind === 'janela' && mine.owner === 'janela:' + id)
          releaseKind('janela');
        return r;
      };
    });
  }

  /* ---- delegação de clique: marca dono e redesenha (barra da aba, painel, header, login) ---- */
  var CLICK_MAP = [
    ['[data-d55-action="d41_read"]', 'fala', 'barra-aba:ler'],
    ['[data-d55-action="ttsPrev"]', 'fala', 'barra-aba:prev'],
    ['[data-d55-action="ttsNext"]', 'fala', 'barra-aba:next'],
    ['[data-d55-action="soneto"]', 'soneto', 'barra-aba:soneto'],
    ['#d65-sonoro-play', 'soneto', 'painel-sonoro'],
    ['#btn-play', 'fala', 'leitor:toggle'],
    ['#tts-on', 'fala', 'leitor:toggle'],
    ['#tts-reread', 'fala', 'leitor:reread'],
    ['#tts-sel', 'fala', 'leitor:selecao']
  ];
  doc.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    if (t.closest('#kblx-soneto-full')) { authClickAt = now(); hint('login:soneto-full'); return; }
    if (t.closest('#d65-sonoro-play') && mine && mine.kind === 'soneto' &&
        ((global.Delta62Soneto && global.Delta62Soneto.isPlaying && global.Delta62Soneto.isPlaying()) ||
         global.__sonetoDocPlaying)) {
      /* painel chama stop() interno direto: solta o dono logo após o clique */
      setTimeout(function () { releaseKind('soneto'); }, 300); return;
    }
    if (t.closest('[data-d55-action="ttsStop"], #tts-stop')) { hint('parar'); return; }
    for (var i = 0; i < CLICK_MAP.length; i++) {
      if (t.closest(CLICK_MAP[i][0])) { hint(CLICK_MAP[i][2]); return; }
    }
  }, true);

  /* ---- redesenho: todo botão lê o mesmo estado ---- */
  var BTN_KIND = [
    ['[data-d55-action="soneto"], #d65-sonoro-play', 'soneto'],
    ['[data-d55-action="d41_read"], #btn-play, #tts-on', 'fala'],
    ['#kblx-soneto-full', 'auth']
  ];
  function paint(s) {
    s = s || read();
    var kind = s && s.state === 'playing' ? s.kind : null;
    try {
      doc.documentElement.dataset.kblxAudioKind = kind || 'idle';
      doc.documentElement.dataset.kblxAudioOwner = (s && s.owner) || '';
    } catch (e) {}
    BTN_KIND.forEach(function (pair) {
      doc.querySelectorAll(pair[0]).forEach(function (b) {
        var active = kind === pair[1] ||
          (pair[1] === 'fala' && kind === 'soneto' && s.companions &&
           s.companions.indexOf('fala') >= 0);
        b.dataset.kblxPlaying = String(!!active);
        b.setAttribute('aria-pressed', String(!!active));
      });
    });
  }
  global.addEventListener('kblx:audio-state', function (e) { paint(e.detail); });
  if (global.MutationObserver && doc.body) {
    var queued = false;
    new global.MutationObserver(function () {
      if (queued) return; queued = true;
      setTimeout(function () { queued = false; paint(); }, 120);
    }).observe(doc.body, { childList: true, subtree: true });
  }
  paint();

  /* ---- watchdog: dono cujo motor parou solta a pista ---- */
  function engineAlive(kind) {
    try {
      if (kind === 'fala')
        return !!((global.speechSynthesis && (global.speechSynthesis.speaking || global.speechSynthesis.pending)) ||
                  (global.KOBLLUX && global.KOBLLUX.state && global.KOBLLUX.state.isSpeaking) ||
                  (global.KOBLLUX && global.KOBLLUX.readingSessionId && global.KOBLLUX.readingSessionId()));
      if (kind === 'soneto')
        return !!((global.Delta62Soneto && global.Delta62Soneto.isPlaying && global.Delta62Soneto.isPlaying()) ||
                  global.__sonetoDocPlaying);
      if (kind === 'auth' || kind === 'midia')
        return !!(trackedMedia && !trackedMedia.paused && !trackedMedia.ended);
      if (kind === 'janela') {
        var id = mine && String(mine.owner).replace('janela:', '');
        return !!(global.IFSWCore && global.IFSWCore.isPlaying && global.IFSWCore.isPlaying(id));
      }
    } catch (e) {}
    return null; /* desconhecido: só o teto de tempo solta */
  }
  var seenAliveToken = null;
  setInterval(function () {
    if (!mine) { seenAliveToken = null; return; }
    var age = now() - mine.since;
    var grace = (mine.kind === 'soneto' || mine.kind === 'auth') ? 20000 : 6000;
    var alive = engineAlive(mine.kind);
    if (alive === true) seenAliveToken = mine.token;
    if (alive === false && (age > grace || seenAliveToken === mine.token)) release(mine.token);
    else if (alive === null && age > 60000) release(mine.token);
  }, 1000);
})(typeof window !== 'undefined' ? window : globalThis);
