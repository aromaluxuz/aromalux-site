// AROMALUX site: mobile menu, floating Telegram button and the aroma quiz. No external libraries.
(function () {
  var b = document.querySelector('.burger'), n = document.getElementById('nav');
  if (b && n) {
    var close = function () { n.classList.remove('open'); b.setAttribute('aria-expanded', 'false'); };
    b.addEventListener('click', function (e) {
      e.stopPropagation();
      var o = n.classList.toggle('open');
      b.setAttribute('aria-expanded', o ? 'true' : 'false');
    });
    n.addEventListener('click', function (e) { if (e.target.tagName === 'A') close(); });
    document.addEventListener('click', function (e) { if (n.classList.contains('open') && !n.contains(e.target)) close(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  }

  // Floating Telegram button: hidden over the first screen and near the contacts, so it never covers the phone numbers.
  var fab = document.querySelector('.fab');
  if (fab) {
    var hide = document.querySelectorAll('.hero, .bhero, #kontakty, .cta-band, .ftr');
    var seen = {};
    var upd = function () {
      var any = false;
      for (var k in seen) if (seen[k]) any = true;
      fab.classList.toggle('show', !any);
    };
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { seen[Array.prototype.indexOf.call(hide, e.target)] = e.isIntersecting; });
        upd();
      });
      hide.forEach(function (el) { io.observe(el); });
    } else { fab.classList.add('show'); }
  }

  var dataEl = document.getElementById('quiz-data');
  if (!dataEl) return;
  var D = JSON.parse(dataEl.textContent);
  var $ = function (id) { return document.getElementById(id); };
  var T = D.t || {}, tr = function (k) { return T[k] || k; };
  var bizById = {}, moodById = {}, areaName = {};
  D.biz.forEach(function (x) { bizById[x.id] = x; });
  D.moods.forEach(function (x) { moodById[x.id] = x; });
  D.areas.forEach(function (x) { areaName[x[0]] = x[1]; });
  var startBiz = bizById.cafe ? 'cafe' : D.biz[0].id;
  var st = { biz: startBiz, area: 100, mood: bizById[startBiz].moods[0] };

  function pickModel(area, biz) {
    if (area > 1000) return { id: 'smart-500', name: 'Smart 500', note: tr('Через вентиляцию или несколько диффузоров. Сначала осмотрим объект.') };
    var m = null;
    D.models.forEach(function (x) { if (m === null && area <= x.max) m = x; });
    if (biz === 'hotel' && area > 350) m = D.models.filter(function (x) { return x.id === 'pro-hotel'; })[0];
    return { id: m.id, name: m.name, note: tr('Площадь: ') + m.area + (area > 350 ? tr('. Для больших объектов сначала осмотр.') : '') };
  }

  function render() {
    var biz = bizById[st.biz], mood = moodById[st.mood];
    document.querySelectorAll('[data-biz]').forEach(function (c) { c.setAttribute('aria-pressed', c.dataset.biz === st.biz ? 'true' : 'false'); });
    document.querySelectorAll('[data-area]').forEach(function (c) { c.setAttribute('aria-pressed', +c.dataset.area === st.area ? 'true' : 'false'); });
    document.querySelectorAll('[data-mood]').forEach(function (c) {
      c.setAttribute('aria-pressed', c.dataset.mood === st.mood ? 'true' : 'false');
      c.classList.toggle('fit', biz.moods.indexOf(c.dataset.mood) >= 0);
    });
    $('q-area-v').textContent = areaName[st.area];
    var m = pickModel(st.area, st.biz);
    $('q-model').textContent = m.name;
    $('q-model-note').textContent = m.note;
    $('q-img').src = D.img.replace('MODEL', m.id);
    $('q-img').alt = tr('Диффузор AROMALUX') + ' ' + m.name;
    $('q-aromas').innerHTML = mood.aromas.map(function (a) { return '<span>' + a + '</span>'; }).join('');
    $('q-tip').textContent = biz.tip;
    $('q-more').href = D.biznes + '#' + biz.anchor;
    $('q-more').textContent = tr('Подробнее: ') + (D.lower === false ? biz.name : biz.name.toLowerCase()) + ' →';
    var t = tr('Здравствуйте! Хочу подобрать аромат. Бизнес: ') + biz.name + tr(', площадь: ') + areaName[st.area] + tr(', настроение: ') +
      mood.name.toLowerCase() + tr('. На сайте предложили ') + m.name + tr(' и ') + mood.aromas.join(', ') + '.';
    $('q-tg').href = 'https://t.me/' + D.tg + '?text=' + encodeURIComponent(t);
  }

  // On a phone the result sits below the questions: bring it into view after the last choice.
  function showResult() {
    var r = document.querySelector('.qres');
    if (window.innerWidth < 900 && r && r.getBoundingClientRect().top > window.innerHeight - 120) r.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  document.querySelectorAll('[data-biz]').forEach(function (c) {
    c.addEventListener('click', function () { st.biz = c.dataset.biz; st.mood = bizById[st.biz].moods[0]; render(); });
  });
  document.querySelectorAll('[data-area]').forEach(function (c) {
    c.addEventListener('click', function () { st.area = +c.dataset.area; render(); });
  });
  document.querySelectorAll('[data-mood]').forEach(function (c) {
    c.addEventListener('click', function () { st.mood = c.dataset.mood; render(); showResult(); });
  });
  render();
})();

// marquee pause button (moving content longer than 5 s needs a pause control)
(function(){var b=document.querySelector('.mq-pause');if(!b)return;var s=b.closest('.clients-sec');b.addEventListener('click',function(){var on=s.classList.toggle('paused');b.setAttribute('aria-pressed',on);b.textContent=on?b.dataset.off:b.dataset.on;});})();

// Diffuser and oil galleries: swipe or arrows inside each card, tap a photo to open it full screen (26.11.2026).
(function () {
  var gals = document.querySelectorAll('.ph.gal');
  if (!gals.length) return;
  var sec = document.querySelector('[data-lb-close]') || document.body;
  var L = { close: sec.dataset.lbClose || 'Закрыть', prev: sec.dataset.lbPrev || '‹', next: sec.dataset.lbNext || '›', title: sec.dataset.lbTitle || '' };
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  gals.forEach(function (g) {
    var track = g.querySelector('.gal-track'), slides = g.querySelectorAll('.gal-slide');
    var dots = g.querySelectorAll('.gal-dots i'), cnt = g.querySelector('.gal-count');
    var prev = g.querySelector('.gal-prev'), next = g.querySelector('.gal-next');
    var idx = function () { return Math.round(track.scrollLeft / (track.clientWidth || 1)); };
    var upd = function () {
      var i = idx();
      dots.forEach(function (d, k) { d.classList.toggle('on', k === i); });
      if (cnt) cnt.textContent = (i + 1) + '/' + slides.length;
      prev.disabled = i <= 0; next.disabled = i >= slides.length - 1;
    };
    var go = function (i) { track.scrollTo({ left: i * track.clientWidth, behavior: reduce ? 'auto' : 'smooth' }); };
    prev.addEventListener('click', function () { go(Math.max(0, idx() - 1)); });
    next.addEventListener('click', function () { go(Math.min(slides.length - 1, idx() + 1)); });
    var t = null;
    track.addEventListener('scroll', function () { if (t) cancelAnimationFrame(t); t = requestAnimationFrame(upd); }, { passive: true });
    window.addEventListener('resize', function () { upd(); });
    slides.forEach(function (s, k) { s.addEventListener('click', function () { open(g, k, s); }); });
    if (slides.length < 2) { prev.hidden = next.hidden = true; }
    upd();
  });

  var lb, img, cap, thumbs, items = [], cur = 0, back = null, srcGal = null;
  function build() {
    lb = document.createElement('div');
    lb.className = 'lb'; lb.hidden = true;
    lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', L.title);
    lb.innerHTML = '<button type="button" class="lb-btn lb-close" aria-label="' + L.close + '">&#10005;</button>' +
      '<button type="button" class="lb-btn lb-prev" aria-label="' + L.prev + '">&#8249;</button>' +
      '<button type="button" class="lb-btn lb-next" aria-label="' + L.next + '">&#8250;</button>' +
      '<figure class="lb-fig"><img alt=""></figure><p class="lb-cap" aria-live="polite"></p><div class="lb-thumbs"></div>';
    document.body.appendChild(lb);
    img = lb.querySelector('.lb-fig img'); cap = lb.querySelector('.lb-cap'); thumbs = lb.querySelector('.lb-thumbs');
    lb.querySelector('.lb-close').addEventListener('click', close);
    lb.querySelector('.lb-prev').addEventListener('click', function () { show(cur - 1); });
    lb.querySelector('.lb-next').addEventListener('click', function () { show(cur + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb || e.target.classList.contains('lb-fig')) close(); });
    document.addEventListener('keydown', function (e) {
      if (lb.hidden) return;
      if (e.key === 'Escape') close();
      else if (e.key === 'ArrowLeft') show(cur - 1);
      else if (e.key === 'ArrowRight') show(cur + 1);
      else if (e.key === 'Tab') {
        var f = lb.querySelectorAll('button'), a = f[0], z = f[f.length - 1];
        if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
        else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
      }
    });
    var x0 = null, y0 = null;
    lb.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    lb.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy)) show(cur + (dx < 0 ? 1 : -1));
      x0 = null;
    }, { passive: true });
  }
  function show(i) {
    if (!items.length) return;
    cur = (i + items.length) % items.length;
    var it = items[cur];
    img.src = it.full; img.alt = it.alt;
    cap.innerHTML = '';
    var b = document.createElement('b'); b.textContent = it.name; cap.appendChild(b);
    cap.appendChild(document.createTextNode(' · ' + it.cap + ' · ' + (cur + 1) + '/' + items.length));
    thumbs.querySelectorAll('button').forEach(function (t, k) { t.setAttribute('aria-current', k === cur ? 'true' : 'false'); });
    var th = thumbs.children[cur]; if (th && th.scrollIntoView) th.scrollIntoView({ block: 'nearest', inline: 'nearest' });
    if (items[cur + 1]) { var p = new Image(); p.src = items[(cur + 1) % items.length].full; }
  }
  function open(g, k, from) {
    if (!lb) build();
    srcGal = g; back = from;
    lb.setAttribute('aria-label', g.dataset.lbTitle || L.title);
    var name = g.dataset.name || '';
    items = Array.prototype.map.call(g.querySelectorAll('.gal-slide'), function (s) {
      var im = s.querySelector('img');
      return { full: s.dataset.full, thumb: im.currentSrc || im.src, cap: s.dataset.cap || '', alt: im.alt, name: name };
    });
    thumbs.innerHTML = '';
    items.forEach(function (it, n) {
      var t = document.createElement('button');
      t.type = 'button'; t.setAttribute('aria-label', it.cap);
      t.innerHTML = '<img alt="" loading="lazy">'; t.firstChild.src = it.thumb;
      t.addEventListener('click', function () { show(n); });
      thumbs.appendChild(t);
    });
    var many = items.length > 1;
    lb.querySelector('.lb-prev').hidden = lb.querySelector('.lb-next').hidden = !many; thumbs.hidden = !many;
    lb.hidden = false; document.body.classList.add('lb-open');
    show(k);
    lb.querySelector('.lb-close').focus();
  }
  function close() {
    lb.hidden = true; document.body.classList.remove('lb-open');
    if (srcGal) {
      var tr = srcGal.querySelector('.gal-track');
      tr.scrollTo({ left: cur * tr.clientWidth, behavior: 'auto' });
      back = srcGal.querySelectorAll('.gal-slide')[cur] || back;
    }
    if (back) back.focus({ preventScroll: true });
  }
})();
/* video case: load on click */
(function () {
  Array.prototype.forEach.call(document.querySelectorAll('.vplay'), function (b) {
    b.addEventListener('click', function () {
      var v = document.createElement('video');
      v.src = b.dataset.src; v.controls = true; v.playsInline = true; v.setAttribute('playsinline', '');
      v.preload = 'auto'; v.poster = b.querySelector('img').src;
      v.setAttribute('aria-label', b.getAttribute('aria-label'));
      b.parentNode.replaceChild(v, b);
      var p = v.play(); if (p && p.catch) p.catch(function () {});
      v.focus();
    });
  });
})();

// Ad and analytics events (09.12.2026). Works only on the published site, where the tags from build.py TRACKING are on the page.
// Contact = a click on Telegram, phone, Instagram or email; Lead = the quiz result sent to Telegram; QuizStart = first quiz choice;
// ViewContent = any page except the home pages. Meta gets an eventID, so the same event sent later by Conversions API is counted once.
(function () {
  var C = window.ALX_T;
  if (!C) return;
  var path = location.pathname, home = path === '/' || path === '/uz/';
  var desktop = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  function eid() { return Date.now().toString(36) + '.' + Math.random().toString(36).slice(2, 10); }
  function send(name, p) {
    p = p || {};
    var id = eid();
    try {
      if (C.pixel && window.fbq) {
        var std = { Contact: 1, Lead: 1, ViewContent: 1 };
        window.fbq(std[name] ? 'track' : 'trackCustom', name,
          { content_name: p.method || path, content_category: p.place || '', page: path }, { eventID: id });
      }
      if (C.ga && window.gtag) {
        var ga = { Contact: 'generate_lead', Lead: 'generate_lead', QuizStart: 'quiz_start' }[name];  // page views GA counts itself
        if (ga) window.gtag('event', ga, { method: p.method || '', place: p.place || '', page_path: path, transport_type: 'beacon' });
        if ((name === 'Contact' || name === 'Lead') && C.gadsContact) window.gtag('event', 'conversion', { send_to: C.gadsContact, transport_type: 'beacon' });
      }
      if (C.ym && window.ym && name !== 'ViewContent') window.ym(C.ym, 'reachGoal', name === 'Contact' ? 'contact_' + p.method : name.toLowerCase(), p);
    } catch (e) { /* tracking must never break the site */ }
  }

  if (!home) send('ViewContent', { place: 'page' });

  function kind(a) {
    var h = a.getAttribute('href') || '';
    if (/^tel:/.test(h)) return 'phone';
    if (/^mailto:/.test(h)) return 'email';
    if (/^https:\/\/(www\.)?instagram\.com\//.test(h)) return 'instagram';
    var m = h.match(/^https:\/\/t\.me\/([\w]+)\/?(\?|$)/);
    if (m && m[1] === C.tg) return 'telegram';  // video review posts of the channel are not contacts
    return '';
  }
  function place(a) {
    if (a.id === 'q-tg') return 'quiz';
    if (a.classList.contains('fab')) return 'float';
    if (a.closest('.hdr')) return 'header';
    if (a.closest('.ftr')) return 'footer';
    if (a.closest('#kontakty')) return 'contacts';
    var s = a.closest('section[id]');
    return s ? s.id : 'page';
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var k = kind(a);
    if (!k) return;
    var pl = place(a);
    send(pl === 'quiz' ? 'Lead' : 'Contact', { method: k, place: pl });
    // On a computer Telegram and Instagram open in the same tab: give the tags a moment before the page is left.
    // Not on phones: there the app opens over the page, and a delayed jump could open the web page instead of the app.
    var same = !a.target || a.target === '_self';
    if (same && desktop && /^https:/.test(a.href) && !e.defaultPrevented && e.button === 0 && !(e.ctrlKey || e.metaKey || e.shiftKey || e.altKey)) {
      e.preventDefault();
      setTimeout(function () { location.href = a.href; }, 250);
    }
  });

  var started = false;
  document.addEventListener('click', function (e) {
    if (started || !e.target.closest || !e.target.closest('[data-biz],[data-area],[data-mood]')) return;
    started = true;
    send('QuizStart', { place: 'quiz' });
  });
})();
