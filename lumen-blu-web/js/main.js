/* Lumen Blu · interacciones. Sin dependencias. Configuración en js/config.js */
(function () {
  'use strict';
  var LB = window.LB || {};
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Seguimiento de eventos ----------
     Publica en window.dataLayer (Google Tag Manager) y en gtag si hay ID de GA4. */
  window.dataLayer = window.dataLayer || [];
  function track(name, params) {
    params = params || {};
    var payload = { event: name };
    for (var k in params) payload[k] = params[k];
    window.dataLayer.push(payload);
    if (typeof window.gtag === 'function') window.gtag('event', name, params);
  }
  if (LB.ga4Id && /^G-[A-Z0-9]+$/.test(LB.ga4Id)) {
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', LB.ga4Id);
    var gs = document.createElement('script');
    gs.async = true;
    gs.src = 'https://www.googletagmanager.com/gtag/js?id=' + LB.ga4Id;
    document.head.appendChild(gs);
  }

  /* ---------- WhatsApp por contexto ---------- */
  function waLink(ctx) {
    var msg = (LB.mensajes && (LB.mensajes[ctx] || LB.mensajes.general)) || '';
    return 'https://wa.me/' + LB.whatsapp + (msg ? '?text=' + encodeURIComponent(msg) : '');
  }
  $$('[data-wa]').forEach(function (a) {
    var ctx = a.getAttribute('data-wa');
    if (LB.whatsapp) a.href = waLink(ctx);
    a.addEventListener('click', function () {
      track('whatsapp_click', { contexto: ctx });
      if (a.hasAttribute('data-pack')) track('select_pack', { pack: a.getAttribute('data-pack') + '_videos' });
    });
  });

  /* ---------- Aparición al hacer scroll ---------- */
  var rv = $$('.rv, .steps li');
  if (reduce || !('IntersectionObserver' in window)) {
    rv.forEach(function (e) { e.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    rv.forEach(function (e) { io.observe(e); });
  }

  /* ---------- Menú móvil ---------- */
  var mb = $('.menu-btn'), menu = $('#menu');
  function closeMenu() { menu.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); mb.setAttribute('aria-label', 'Abrir menú'); }
  mb.addEventListener('click', function () {
    var open = menu.classList.toggle('open');
    mb.setAttribute('aria-expanded', String(open));
    mb.setAttribute('aria-label', open ? 'Cerrar menú' : 'Abrir menú');
  });
  $$('a', menu).forEach(function (a) { a.addEventListener('click', closeMenu); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenu(); });

  /* ---------- Botón flotante de WhatsApp (móvil) ---------- */
  var fab = $('[data-fab]'), hero = $('.hero'), fin = $('#contacto');
  if (fab && 'IntersectionObserver' in window) {
    var heroOut = false, finIn = false;
    var upd = function () { fab.classList.toggle('show', heroOut && !finIn); };
    new IntersectionObserver(function (e) { heroOut = !e[0].isIntersecting; upd(); }).observe(hero);
    new IntersectionObserver(function (e) { finIn = e[0].isIntersecting; upd(); }).observe(fin);
  }

  /* ---------- Showreel del Hero ---------- */
  (function () {
    var box = $('[data-reel]'); if (!box) return;
    var v = $('video', box), btn = $('.reel-toggle', box), dots = $('.reel-dots', box), ttl = $('[data-reel-title]', box);
    var clips = (LB.showreel || []).filter(function (c) { return c && c.video; });
    if (!clips.length) { box.hidden = true; return; }
    var i = 0, userPaused = false, wasOutOfView = false;
    dots.innerHTML = clips.length > 1 ? clips.map(function () { return '<i></i>'; }).join('') : '';

    function setDots() { $$('i', dots).forEach(function (d, n) { d.classList.toggle('on', n === i); }); }
    function load(n, play) {
      i = n; var c = clips[i];
      box.dataset.orientation = c.orientacion === 'vertical' ? 'vertical' : 'horizontal';
      if (ttl && c.titulo) ttl.textContent = c.titulo;
      box.classList.add('loading');
      if (c.poster) v.poster = c.poster;
      if (v.getAttribute('src') !== c.video) v.src = c.video;
      v.loop = clips.length === 1;
      setDots();
      if (play) v.play().catch(function () { box.classList.add('paused'); });
    }
    v.addEventListener('playing', function () { box.classList.remove('loading', 'paused'); });
    v.addEventListener('loadeddata', function () { box.classList.remove('loading'); });
    v.addEventListener('pause', function () { box.classList.add('paused'); });
    v.addEventListener('ended', function () { if (clips.length > 1) load((i + 1) % clips.length, true); });
    btn.addEventListener('click', function () {
      if (v.paused) { userPaused = false; v.play().catch(function () {}); btn.setAttribute('aria-label', 'Pausar showreel'); }
      else { userPaused = true; v.pause(); btn.setAttribute('aria-label', 'Reproducir showreel'); }
    });
    v.removeAttribute('autoplay');
    load(0, false);
    if (reduce) { v.pause(); box.classList.add('paused'); btn.setAttribute('aria-label', 'Reproducir showreel'); userPaused = true; }
    else v.play().catch(function () { box.classList.add('paused'); });
    /* Pausa fuera de pantalla para ahorrar batería y datos */
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (e) {
        if (e[0].isIntersecting) { if (wasOutOfView && !userPaused) v.play().catch(function () {}); wasOutOfView = false; }
        else { wasOutOfView = true; v.pause(); }
      }, { threshold: 0.2 }).observe(box);
    }
  })();

  /* ---------- Portfolio ---------- */
  (function () {
    var gal = $('[data-gallery]'), fil = $('[data-filters]'); if (!gal || !fil) return;
    var cats = LB.categorias || [], works = LB.trabajos || [];
    var catName = function (id) { var c = cats.filter(function (x) { return x.id === id; })[0]; return c ? c.nombre : ''; };
    var current = 'todos';
    var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (m) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]; }); };

    var chips = [{ id: 'todos', nombre: 'Todos' }].concat(cats);
    fil.innerHTML = chips.map(function (c) {
      return '<button type="button" class="chip" data-cat="' + esc(c.id) + '" aria-pressed="' + (c.id === current) + '">' + esc(c.nombre) + '</button>';
    }).join('');

    function render() {
      var list = works.filter(function (w) { return current === 'todos' || w.categoria === current; });
      var tiles = list.map(function (w) { return { real: w, L: w.orientacion !== 'vertical' }; });
      var span = function (t) { return t.L ? 6 : 3; };
      var used = tiles.reduce(function (a, t) { return a + span(t); }, 0);
      var min = current === 'todos' ? 6 : 3, guard = 0;
      /* completa la grilla con tarjetas "Próximamente" para que la sección se vea terminada */
      while ((tiles.length < min || used % 12 !== 0) && guard++ < 24) {
        var rem = 12 - (used % 12 || 0); if (used % 12 === 0) rem = 12;
        var L = rem >= 6 && tiles.length % 2 === 0;
        tiles.push({ real: null, L: L });
        used += L ? 6 : 3;
      }
      gal.innerHTML = tiles.map(function (t, n) {
        var d = 'style="--d:' + (n * 0.05).toFixed(2) + 's"';
        if (t.real) {
          var w = t.real;
          return '<button type="button" class="tile ' + (t.L ? 'L' : 'V') + '" ' + d + ' data-id="' + esc(w.id) + '" aria-label="Reproducir: ' + esc(w.titulo) + '">' +
            (w.poster ? '<img src="' + esc(w.poster) + '" alt="Miniatura de ' + esc(w.titulo) + '" loading="lazy" width="640" height="360">' : '') +
            '<span class="shade"></span><span class="pl"><svg width="22" height="22" aria-hidden="true"><use href="#play"/></svg></span>' +
            '<span class="meta"><small>' + esc(catName(w.categoria)) + '</small><b>' + esc(w.titulo) + '</b></span></button>';
        }
        var label = current === 'todos' ? 'Tu marca' : catName(current);
        return '<div class="tile slot ' + (t.L ? 'L' : 'V') + '" ' + d + '><span class="pl"><svg width="22" height="22" aria-hidden="true"><use href="#play"/></svg></span><b>' + esc(label) + '</b><small>Próximamente</small></div>';
      }).join('');
      $$('.tile img', gal).forEach(function (im) {
        var ok = function () { im.classList.add('ok'); im.parentNode.classList.add('ready'); };
        if (im.complete && im.naturalWidth) ok(); else { im.addEventListener('load', ok); im.addEventListener('error', function () { im.parentNode.classList.add('ready'); }); }
      });
    }
    fil.addEventListener('click', function (e) {
      var b = e.target.closest('.chip'); if (!b) return;
      current = b.getAttribute('data-cat');
      $$('.chip', fil).forEach(function (c) { c.setAttribute('aria-pressed', String(c === b)); });
      render();
    });
    render();

    /* Reproductor */
    var dlg = $('#player'), pv = $('video', dlg), box = $('.player-box', dlg), media = $('.player-media', dlg);
    var title = $('#player-title'), desc = $('.player-desc', dlg);
    function close() { if (dlg.open) dlg.close(); }
    gal.addEventListener('click', function (e) {
      var t = e.target.closest('button.tile'); if (!t) return;
      var w = works.filter(function (x) { return x.id === t.getAttribute('data-id'); })[0]; if (!w || !w.video) return;
      title.textContent = w.titulo; desc.textContent = w.descripcion || '';
      box.dataset.orientation = w.orientacion === 'vertical' ? 'vertical' : 'horizontal';
      media.classList.add('loading');
      pv.poster = w.poster || ''; pv.src = w.video;
      if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
      pv.play().catch(function () {});
      track('portfolio_play', { trabajo: w.id, categoria: w.categoria });
    });
    pv.addEventListener('playing', function () { media.classList.remove('loading'); });
    pv.addEventListener('loadeddata', function () { media.classList.remove('loading'); });
    $('[data-close]', dlg).addEventListener('click', close);
    dlg.addEventListener('click', function (e) { if (e.target === dlg) close(); });
    dlg.addEventListener('close', function () { pv.pause(); pv.removeAttribute('src'); pv.load(); });
  })();

  /* ---------- Condiciones comerciales (solo si están definidas) ---------- */
  (function () {
    var c = LB.condiciones || {};
    var rows = [['plazo', 'Plazo de entrega'], ['revisiones', 'Revisiones'], ['duracion', 'Duración'], ['pago', 'Forma de pago']]
      .filter(function (r) { return c[r[0]]; });
    if (rows.length) {
      $$('[data-cond]').forEach(function (ul) {
        if (ul.tagName !== 'UL') return;
        ul.innerHTML = rows.map(function (r) { var li = document.createElement('li'); var b = document.createElement('b'); b.textContent = r[1] + ': '; li.appendChild(b); li.appendChild(document.createTextNode(c[r[0]])); return li.outerHTML; }).join('');
        ul.hidden = false;
      });
    }
    if (c.plazo) {
      var q = $('.qa[data-cond="plazo"] [data-pend-text]');
      if (q) { q.textContent = 'El plazo de entrega es: ' + c.plazo + '.'; q.parentNode.parentNode.parentNode.removeAttribute('data-pendiente'); }
    }
  })();

  /* ---------- Preguntas frecuentes ---------- */
  $$('[data-faq] .qa').forEach(function (qa) {
    var b = $('button', qa);
    b.addEventListener('click', function () {
      var open = qa.classList.toggle('open');
      b.setAttribute('aria-expanded', String(open));
      if (open) track('faq_open', { pregunta: b.textContent.trim() });
    });
  });
})();
