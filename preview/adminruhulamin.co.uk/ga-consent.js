(function () {
  var script = document.currentScript;
  var GA_ID = (script && script.getAttribute('data-ga')) || 'G-CKCB9RMVHW';
  if (!GA_ID) return;
  var KEY = 'ga-consent';
  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function store(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  var choice = stored();
  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = gtag;
  var loaded = false;
  function load() {
    if (loaded) return;
    loaded = true;
    gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'granted' });
    gtag('js', new Date());
    gtag('config', GA_ID);
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
  }
  if (choice === 'granted') { load(); return; }
  if (choice) return;
  function banner() {
    var mobile = window.matchMedia('(max-width: 760px)').matches;
    var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var d = document.createElement('div');
    d.setAttribute('role', 'dialog');
    d.setAttribute('aria-label', 'Cookie choices');
    d.style.cssText = 'position:fixed;left:10px;right:10px;max-width:620px;margin:0 auto;z-index:9999;'
      + 'bottom:' + (mobile ? 'calc(74px + env(safe-area-inset-bottom))' : '16px') + ';'
      + 'background:rgba(11,18,32,.97);color:#fff;padding:10px 12px;border-radius:16px;'
      + 'font:13px/1.4 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;'
      + 'display:flex;gap:10px;align-items:center;box-shadow:0 18px 40px rgba(0,0,0,.35);'
      + (reduced ? '' : 'transition:transform .35s ease,opacity .35s ease;transform:translateY(12px);opacity:0;');
    d.innerHTML = '<span style="flex:1;min-width:0">Analytics cookies only if you accept. '
      + '<a href="/privacy/" style="color:#ffd968;padding:.85rem .25rem;text-underline-offset:3px">Privacy</a></span>'
      + '<button type="button" data-c="denied" style="background:transparent;color:#fff;border:1px solid rgba(255,255,255,.75);border-radius:10px;padding:10px 14px;min-height:44px;min-width:76px;font:inherit;font-weight:700;cursor:pointer">Reject</button>'
      + '<button type="button" data-c="granted" style="background:#047857;color:#fff;border:0;border-radius:10px;padding:10px 14px;min-height:44px;min-width:76px;font:inherit;font-weight:700;cursor:pointer">Accept</button>';
    function finish(c) {
      store(c);
      if (c === 'granted') load();
      d.remove();
      document.body.classList.remove('cookie-open');
      document.removeEventListener('keydown', onKey);
    }
    function onKey(e) { if (e.key === 'Escape') finish('denied'); }
    d.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('button[data-c]') : null;
      if (b) finish(b.getAttribute('data-c'));
    });
    document.addEventListener('keydown', onKey);
    document.body.classList.add('cookie-open');
    document.body.appendChild(d);
    if (!reduced) requestAnimationFrame(function () { d.style.transform = 'none'; d.style.opacity = '1'; });
  }
  if (document.body) banner();
  else document.addEventListener('DOMContentLoaded', banner);
})();
