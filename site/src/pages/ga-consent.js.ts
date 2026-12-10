// /ga-consent.js — GA4 + Consent Mode v2. The GA ID comes from
// config/domains.json (gaMeasurementId) so each domain ships its own ID.
// Set GA_ID to the G- ID to enable; empty = nothing loads.
// (Reconciled 2026-12-10: this file previously existed only on the server,
// hand-placed per domain, which is why git builds lost analytics.)
import type { APIRoute } from 'astro';
import { siteData } from '../site-data.mjs';

const TEMPLATE = `/* GA4 + Consent Mode v2. Set GA_ID to the G- ID to enable; empty = nothing loads. */
(function () {
  var GA_ID = '__GA_ID__'; // e.g. 'G-XXXXXXXXXX'
  if (!GA_ID) return;
  var KEY = 'ga-consent', v = localStorage.getItem(KEY);
  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: v === 'granted' ? 'granted' : 'denied' });
  gtag('js', new Date()); gtag('config', GA_ID);
  var s = document.createElement('script'); s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID; document.head.appendChild(s);
  if (v) return;
  function banner() {
    var d = document.createElement('div');
    d.setAttribute('role', 'dialog');
    d.style.cssText = 'position:fixed;bottom:16px;left:16px;right:16px;max-width:560px;margin:0 auto;z-index:9999;background:#0B1220;color:#fff;padding:14px 16px;border-radius:10px;font:14px sans-serif;display:flex;gap:12px;align-items:center;flex-wrap:wrap';
    d.innerHTML = '<span style="flex:1;min-width:200px">We use analytics cookies to understand how this site is used. Accept?</span><button data-c="denied" style="background:transparent;color:#fff;border:1px solid #fff;border-radius:6px;padding:6px 12px">Reject</button><button data-c="granted" style="background:#10B981;color:#fff;border:0;border-radius:6px;padding:6px 12px">Accept</button>';
    d.onclick = function (e) { var c = e.target.getAttribute('data-c'); if (!c) return; localStorage.setItem(KEY, c); if (c === 'granted') gtag('consent', 'update', { analytics_storage: 'granted' }); d.remove(); };
    document.body.appendChild(d);
  }
  if (document.body) banner(); else document.addEventListener('DOMContentLoaded', banner);
})();`;

export const GET: APIRoute = () => {
  const js = TEMPLATE.replace('__GA_ID__', siteData.gaMeasurementId ?? '') + '\n';
  return new Response(js, {
    headers: { 'Content-Type': 'application/javascript; charset=utf-8' },
  });
};
