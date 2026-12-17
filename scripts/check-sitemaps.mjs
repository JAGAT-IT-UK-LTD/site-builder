#!/usr/bin/env node
/**
 * Every site folder must point robots.txt at a real sitemap on its own host, and every sitemap must list
 * only that host. Audit 15 Dec 2026: three live sites said "Sitemap: https://REPLACE_DOMAIN/sitemap-index.xml"
 * and adminruhulamin.co.uk had no Sitemap line and a 404 at /sitemap.xml.
 *
 *   node scripts/check-sitemaps.mjs site/dist     the fresh Astro build (CI)
 *   node scripts/check-sitemaps.mjs preview       the static copies the four live sites are served from
 *
 * Folder names are the domains. Exit 1 on any problem.
 */
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const root = process.argv[2] ?? 'site/dist';
const domains = readdirSync(root).filter((d) => /\.[a-z]{2,}$/.test(d) && statSync(join(root, d)).isDirectory());
if (domains.length === 0) {
  console.error(`no domain folders under ${root}`);
  process.exit(1);
}

const bad = [];
const read = (d, f) => (existsSync(join(root, d, f)) ? readFileSync(join(root, d, f), 'utf8') : null);
const locs = (xml) => [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1].trim());

for (const d of domains) {
  const origin = `https://${d}`;
  const robots = read(d, 'robots.txt');
  if (robots === null) { bad.push(`${d}: no robots.txt`); continue; }
  if (robots.includes('REPLACE_DOMAIN')) bad.push(`${d}: robots.txt still has the REPLACE_DOMAIN placeholder`);
  const lines = [...robots.matchAll(/^Sitemap:\s*(\S+)/gim)].map((m) => m[1]);
  if (lines.length === 0) bad.push(`${d}: robots.txt has no Sitemap line`);

  for (const url of lines) {
    if (!url.startsWith(`${origin}/`)) { bad.push(`${d}: robots Sitemap ${url} is not on ${origin}`); continue; }
    const file = new URL(url).pathname.slice(1);
    const index = read(d, file);
    if (index === null) { bad.push(`${d}: robots Sitemap ${url} has no file ${file}`); continue; }
    // A sitemap index points at page sitemaps; follow one level.
    const children = /<sitemapindex/.test(index) ? locs(index) : [url];
    for (const child of children) {
      if (!child.startsWith(`${origin}/`)) { bad.push(`${d}: ${file} lists ${child}, another host`); continue; }
      const xml = child === url ? index : read(d, new URL(child).pathname.slice(1));
      if (xml === null) { bad.push(`${d}: ${child} has no file`); continue; }
      const pages = locs(xml);
      if (pages.length === 0) bad.push(`${d}: ${child} lists no pages`);
      for (const p of pages) {
        if (!p.startsWith(`${origin}/`)) bad.push(`${d}: ${child} lists ${p}, another host`);
        if (p.includes('?')) bad.push(`${d}: ${child} lists ${p} with a query string`);
      }
    }
  }
  // The conventional address must answer too.
  if (read(d, 'sitemap.xml') === null) bad.push(`${d}: no /sitemap.xml`);
}

if (bad.length) {
  console.error(`${bad.length} sitemap problem(s) under ${root}:`);
  for (const b of bad) console.error(`  ${b}`);
  process.exit(1);
}
console.log(`sitemaps ok under ${root}: ${domains.join(', ')}`);
