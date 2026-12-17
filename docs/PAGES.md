# PAGES, site-builder live sites

Host for all three: Cloudflare Pages (since 17 Dec 2026). Source: `preview/<domain>/`. `www.` serves the same files.
A path without the trailing slash gets a 308 to the slash form. Unknown paths get the site's `404.html` with status 404.

- earningfreemoney.co.uk: page list and links in `docs/PAGES-earningfreemoney.co.uk.md`.
- aimovieseller.co.uk: page list and links in `docs/PAGES-aimovieseller.co.uk.md`.
- manvanwithequipment.co.uk: below.

## manvanwithequipment.co.uk

| Page name | URL | File |
|---|---|---|
| Home | `/` | `index.html` |
| Contact | `/contact/` | `contact/index.html` |
| Privacy | `/privacy/` | `privacy/index.html` |
| Terms | `/terms/` | `terms/index.html` |
| Not found | any unknown path, status 404 | `404.html` |
| robots | `/robots.txt`, Sitemap line `https://manvanwithequipment.co.uk/sitemap.xml` | `robots.txt` |
| Sitemap | `/sitemap.xml` (index, same as `/sitemap-index.xml`) to `/sitemap-0.xml` (4 pages) | |

Header (every page): brand to `/`, Services to `/#services`, Contact to `/contact/`.
Footer (every page): Home `/`, Privacy `/privacy/`, Terms `/terms/`, `info@manvanwithequipment.co.uk`.
Analytics banner (`ga-consent.js`): Accept or Reject, stays on the page.

| Page | Links in the body |
|---|---|
| Home | `#services` on the same page |
| Contact | mail links `hello@`, `info@`, `support@`, `admin@manvanwithequipment.co.uk` |
| Privacy | `support@jagatitlimited.com`, `https://ico.org.uk/` |
| Terms | `support@jagatitlimited.com` |
| Not found | "Go to the home page" to `/` |

Mail links show as Cloudflare email protection links on the live domain (zone setting); they open the mail app the same way.

## Walked on 17 Dec 2026

Every URL above on apex and www: 200, unknown path 404 with the site's page. Screenshots at 375 and 1280.
