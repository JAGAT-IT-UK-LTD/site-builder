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
})();
