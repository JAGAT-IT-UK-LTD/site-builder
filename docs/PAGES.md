# PAGES, site-builder live sites

Host: Cloudflare Pages (since 17 Dec 2026). Source: `preview/<domain>/`. Same map for all three sites:
earningfreemoney.co.uk, manvanwithequipment.co.uk, aimovieseller.co.uk. `www.` serves the same files.

| Page name | URL | File |
|---|---|---|
| Home | `/` | `index.html` |
| Contact | `/contact/` (`/contact` 308 to `/contact/`) | `contact/index.html` |
| Privacy | `/privacy/` | `privacy/index.html` |
| Terms | `/terms/` | `terms/index.html` |
| Not found | any unknown path, status 404 | `404.html` |
| robots | `/robots.txt` | `robots.txt`, Sitemap line is `https://<domain>/sitemap.xml` |
| Sitemap | `/sitemap.xml` (index) to `/sitemap-0.xml` (4 pages). `/sitemap-index.xml` is the same index | `sitemap.xml`, `sitemap-index.xml`, `sitemap-0.xml` |

## Where every link goes

Header (every page): brand to `/`, Services to `/#services` (home section), Contact to `/contact/`.
Footer (every page): Home to `/`, Privacy to `/privacy/`, Terms to `/terms/`, `info@<domain>` mail link.
Analytics banner (every page, `ga-consent.js`): Accept or Reject, stays on the same page.

| Page | Links in the body |
|---|---|
| Home | `#services` section on the same page. earningfreemoney also has `#about`, which has no target on the page (open item) |
| Contact | mail links `hello@`, `info@`, `support@`, `admin@` the site's own domain |
| Privacy | `support@jagatitlimited.com`, `https://ico.org.uk/` (new tab) |
| Terms | `support@jagatitlimited.com` |
| Not found | "Go to the home page" to `/` |

Mail links show as Cloudflare email protection links on the live domain (zone setting); they open the mail app the same way.

## Walked on 17 Dec 2026

Every URL above on apex and www of all three domains: 200 (unknown path 404 with the site's own 404 page). Screenshots at 375 and 1280 of each home and of the 404 page.
