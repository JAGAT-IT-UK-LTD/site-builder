(function () {
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Section entrances: once, staggered by the --d set in the markup.
  var items = document.querySelectorAll('.rise, .shutter');
  if (reduced || !('IntersectionObserver' in window)) {
    items.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el, i) {
      if (!el.style.getPropertyValue('--d') && el.parentElement) {
        var sib = Array.prototype.indexOf.call(el.parentElement.children, el);
        if (sib > 0) el.style.setProperty('--d', Math.min(sib, 6) * 70 + 'ms');
      }
      io.observe(el);
    });
  }

  // Services picker: tabs with arrow keys. Without script every panel shows.
  var list = document.querySelector('[role=tablist]');
  if (list) {
    var tabs = Array.prototype.slice.call(list.querySelectorAll('[role=tab]'));
    function select(tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tab.focus();
      if (window.innerWidth < 900) tab.scrollIntoView({ block: 'nearest', inline: 'center', behavior: reduced ? 'auto' : 'smooth' });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t, false); });
      t.addEventListener('keydown', function (e) {
        var k = e.key, n = null;
        if (k === 'ArrowRight' || k === 'ArrowDown') n = tabs[(i + 1) % tabs.length];
        if (k === 'ArrowLeft' || k === 'ArrowUp') n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (k === 'Home') n = tabs[0];
        if (k === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n, true); }
      });
    });
    select(tabs[0], false);
  }

  // Contact form: compose an email in the visitor's own mail app.
  var form = document.getElementById('brief');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var f = form.elements;
      var subject = 'Free preview: ' + f.need.value;
      var body = 'Name: ' + f.name.value + '\nEmail: ' + f.email.value + '\nNeed: ' + f.need.value + '\n\n' + f.message.value + '\n';
      window.location.href = 'mailto:info@adminruhulamin.co.uk?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    });
  }

  // Cookie settings: forget the choice so the banner asks again.
  document.querySelectorAll('[data-cookie-settings]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      try { localStorage.removeItem('ga-consent'); } catch (err) {}
      window.location.reload();
    });
  });

  // Turning ring of shop items: CSS 3D, drag or swipe to turn, tap the front item to open it.
  var wrap = document.getElementById('ring');
  if (wrap) {
    var stage = wrap.querySelector('.ring-stage'), ring = wrap.querySelector('.ring');
    var items = Array.prototype.slice.call(ring.querySelectorAll('.ring-item'));
    var n = items.length, step = 360 / n, now = wrap.querySelector('.ring-now');
    var test = document.createElement('div'); test.style.transformStyle = 'preserve-3d';
    if (test.style.transformStyle !== 'preserve-3d') { wrap.classList.add('flat'); }
    else {
      var angle = 0, target = 0, vel = 0, dragging = false, moved = 0, lastX = 0, sx = 0, sy = 0, axis = '', raf = 0, idleT = 0, inView = false;
      var layout = function () {
        var w = items[0].offsetWidth;
        var r = Math.round((w / 2) / Math.tan(Math.PI / n) + 18);
        ring.style.setProperty('--step', step + 'deg');
        ring.style.setProperty('--r', r + 'px');
        ring.style.setProperty('--depth', r + 'px');
      };
      layout(); window.addEventListener('resize', layout);
      var front = function () { return ((Math.round(-angle / step) % n) + n) % n; };
      var mark = function () {
        var f = front();
        items.forEach(function (it, i) { it.classList.toggle('front', i === f); it.tabIndex = i === f ? 0 : -1; });
        var b = items[f].querySelector('b').textContent, c = items[f].querySelector('.ri-text span').textContent;
        now.innerHTML = '<span>' + b + ', ' + c + '. <a href="' + items[f].getAttribute('href') + '">Open in 3D</a></span>';
      };
      var draw = function () {
        if (!dragging) { angle += (target - angle) * 0.12 + vel; vel *= 0.9; if (Math.abs(vel) < 0.01) vel = 0; }
        ring.style.transform = 'translateZ(calc(var(--depth) * -1)) rotateY(' + angle + 'deg)';
        if (dragging || Math.abs(target - angle) > 0.05 || vel) { raf = requestAnimationFrame(draw); } else { raf = 0; angle = target; ring.style.transform = 'translateZ(calc(var(--depth) * -1)) rotateY(' + angle + 'deg)'; mark(); }
      };
      var go = function () { if (!raf) raf = requestAnimationFrame(draw); };
      var snap = function () { target = Math.round(angle / step) * step; vel = 0; go(); };
      var turn = function (d) { target = Math.round(target / step) * step - d * step; go(); };
      wrap.querySelectorAll('[data-turn]').forEach(function (b) { b.addEventListener('click', function () { turn(+b.dataset.turn); bump(); }); });
      stage.addEventListener('pointerdown', function (e) { dragging = true; moved = 0; axis = ''; sx = lastX = e.clientX; sy = e.clientY; bump(); });
      stage.addEventListener('pointermove', function (e) {
        if (!dragging) return;
        var dx = e.clientX - sx, dy = e.clientY - sy;
        if (!axis && (Math.abs(dx) > 6 || Math.abs(dy) > 6)) { axis = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y'; if (axis === 'x') stage.setPointerCapture(e.pointerId); }
        if (axis === 'x') { var d = (e.clientX - lastX) * 0.35; angle += d; target = angle; moved += Math.abs(d); lastX = e.clientX; go(); }
      });
      var end = function () { if (!dragging) return; dragging = false; if (axis === 'x') snap(); };
      stage.addEventListener('pointerup', end); stage.addEventListener('pointercancel', end);
      items.forEach(function (it, i) {
        it.addEventListener('click', function (e) {
          if (moved > 4) { e.preventDefault(); moved = 0; return; }
          if (i !== front()) { e.preventDefault(); var diff = ((i - front()) % n + n) % n; turn(diff > n / 2 ? diff - n : diff); }
        });
      });
      stage.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { turn(1); e.preventDefault(); } if (e.key === 'ArrowLeft') { turn(-1); e.preventDefault(); } });
      // Turn slowly by itself while on screen, pause when the visitor touches it.
      var bump = function () { idleT = Date.now(); };
      if (!reduced && 'IntersectionObserver' in window) {
        new IntersectionObserver(function (es) { inView = es[0].isIntersecting; }).observe(stage);
        setInterval(function () { if (inView && !dragging && !document.hidden && Date.now() - idleT > 4000) turn(1); }, 3200);
      }
      ring.style.transform = 'translateZ(calc(var(--depth) * -1)) rotateY(0deg)';
      mark();
    }
  }

  // Hero 3D phone: load three.js only when the phone is on screen and the page is idle.
  var phone = document.getElementById('phone3d');
  if (phone && 'IntersectionObserver' in window) {
    var started = false;
    var start = function () {
      if (started) return; started = true;
      var s = document.createElement('script'); s.type = 'module'; s.src = phone.getAttribute('data-src'); document.body.appendChild(s);
    };
    var io2 = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return; io2.disconnect();
      var later = function () { (window.requestIdleCallback || function (f) { setTimeout(f, 200); })(start, { timeout: 1500 }); };
      if (document.readyState === 'complete') later(); else window.addEventListener('load', later);
    }, { rootMargin: '200px 0px' });
    io2.observe(phone);
  }
})();
