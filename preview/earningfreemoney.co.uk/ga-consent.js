/* GA4, loaded only after the visitor accepts analytics cookies. Nothing from Google loads before that. */
(function () {
  var GA_ID = 'G-H0NC62FRJD';
  var KEY = 'ga-consent';
  function choice() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function save(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function load() {
    if (!GA_ID || window.__gaLoaded) return;
    window.__gaLoaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GA_ID, { anonymize_ip: true });
    var s = document.createElement('script'); s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID; document.head.appendChild(s);
  }
  function banner() {
    if (document.getElementById('consent')) return;
    var d = document.createElement('div');
    d.id = 'consent'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'Cookie choice');
    d.innerHTML = '<p>May we use analytics cookies to see which pages help people? Nothing is set unless you accept. <a href="/privacy/">Privacy</a></p><div><button type="button" data-c="denied">Reject</button><button type="button" data-c="granted">Accept</button></div>';
    d.addEventListener('click', function (e) {
      var c = e.target.getAttribute && e.target.getAttribute('data-c');
      if (!c) return;
      save(c); d.remove(); if (c === 'granted') load();
    });
    document.body.appendChild(d);
  }
  function init() {
    var v = choice();
    if (v === 'granted') load(); else if (!v) banner();
    var r = document.querySelectorAll('[data-cookie-reset]');
    for (var i = 0; i < r.length; i++) r[i].addEventListener('click', function () { try { localStorage.removeItem(KEY); } catch (e) {} banner(); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
