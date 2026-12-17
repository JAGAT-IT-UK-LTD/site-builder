# Project passport: site-builder

> Family: **Content / Media** · Owner: @ruhulamin0001 · Completeness: **39%** · Generated 2026-10-15
> Auto-filled from repo files only; `TBC` = unknown. **Never put secret values here.** Update after every change.

## Domain & DNS
adminruhulamin.co.uk, aimovieseller.co.uk, cardrivinginstructor.co.uk (found in repo; verify DNS + registrar)

## Hosting/VPS & deploy
Since 17 Dec 2026: earningfreemoney.co.uk, manvanwithequipment.co.uk, aimovieseller.co.uk are served by Cloudflare Pages (projects of the same names) from `preview/<domain>/`, deployed by `.github/workflows/deploy.yml`. See BRIEF.md for deploy and rollback. Older notes below:
Docker image (Dockerfile); compose: docker-compose.yml; Caddy reverse proxy; VPS (mentioned in docs)

## GitHub
https://github.com/JAGAT-IT-UK-LTD/site-builder (public), default branch main

## Brand
Uses design-system: https://github.com/JAGAT-IT-UK-LTD/design-system (logo/colours TBC)

## Website
https://adminruhulamin.co.uk

## Email
TBC

## Phone/web phone
TBC

## Apps
TBC

## Payment gateway
TBC

## Paperwork/legal
TBC

## ENV (names only)
`CF_API_TOKEN`, `GSC_TXT` (values in server env, never in git)

## Credentials
TBC

## Code/stack
TBC

## Database
TBC

## Data store/backups
TBC

## Marketing
TBC

## Sales plan
TBC

## AI/agents
TBC

## Progress
Last push 2026-07-27. Description: TBC

2026-12-10 — Scam protection category added to savemoneytricks.co.uk (Task #26): 22 guides under /scam/ + index page, header nav link, homepage service card. Template drift reconciled: privacy/terms pages and ga-consent.js (GA G-DVFRRBB9CK) now live in the template instead of server-only. Deployed live to uk-vps /root/savemoneytricks/site/; 24/24 URLs verified HTTP 200. Agent: Muse (Muse Spark subagent).

2026-12-10 — Privacy page fixed on savemoneytricks.co.uk (Task #28, PR #29): removed the false "sets no cookies, runs no analytics" claims; now honestly discloses Google Analytics 4 (G-DVFRRBB9CK), analytics cookies only after banner acceptance (Consent Mode v2, denied by default), consent choice remembered in local storage, GA opt-out + Google privacy policy links. Deployed live to uk-vps /root/savemoneytricks/site/; privacy page verified HTTP 200 with the new wording. Agent: Muse (Muse Spark subagent).

2026-12-10 — SEO + GEO + 10 new articles on savemoneytricks.co.uk (Task #31, PR #32): 10 money-saving guides (savings, energy cap, balance transfer, cash ISA, Christmas dinner, switch bonuses, council tax, winter fuel, Vinted, loyalty) in 9 new categories + /guides/ hub, homepage service cards linked to real pages, "Latest guides" section. SEO: 21 over-long titles shortened (0 served titles >60), Article/Breadcrumb/FAQ schema (113 Q&As), related-links blocks, sitemap lastmod, og:image + branded 404. GEO: llms.txt + llms-full.txt at site root. CoS fee £525 and HMRC 60599 added, both verified from GOV.UK. Deployed live to uk-vps /root/savemoneytricks/site/. Infra: www→apex 301 and trailing-slash http downgrade fixed on the VPS (Traefik labels + mounted nginx config). Still open: GSC verification (no token exists); og-default.jpg binary is not in the repo (GitHub MCP push is UTF-8 only, Mac unreachable) — needs upload via github.com or a Mac push so a fresh clone builds complete. Agent: Muse (Muse Spark subagent).

2026-12-15 — robots.txt and sitemaps (audit): aimovieseller, earningfreemoney, manvanwithequipment served `Sitemap: https://REPLACE_DOMAIN/sitemap-index.xml`; adminruhulamin had no Sitemap line and /sitemap.xml 404. preview/<domain>/robots.txt now names https://<domain>/sitemap.xml and each folder has sitemap.xml (copy of its sitemap-index.xml). New scripts/check-sitemaps.mjs runs in CI on site/dist and preview/. NOT live until the four files per domain are copied to the uk-vps nginx webroots. Do not rebuild these four from the Astro template: main builds 45 savemoneytricks guides and its llms.txt into every domain. PR #35.

2026-12-17, agent site-builder subagent (Claude Opus 5.5): earningfreemoney.co.uk rebuilt (3 dated guides: bank switch, cashback, surveys; privacy, terms, contact; GA only after consent) and aimovieseller.co.uk made honest (custom AI video to a brief, /brief/ form to n8n workflow hxyrKxZQwqy5lGyB, thanks page). Docs in docs/PAGES-earningfreemoney.co.uk.md and docs/PAGES-aimovieseller.co.uk.md. Merged to main; live only after the files reach the server or the Cloudflare Pages move.

2026-12-17 — Moved earningfreemoney, manvanwithequipment, aimovieseller from uk-vps nginx containers to Cloudflare Pages (projects of the same names). preview/<domain>/ is what Pages serves; manvanwithequipment got the live box files (privacy, terms, ga-consent.js) plus 404.html. DNS apex and www CNAME to <project>.pages.dev. Box containers stopped, files kept for rollback.

2026-12-17: manvanwithequipment.co.uk rebuilt as a man and van booking service (R's order 17 Dec): home with real photos (Unsplash) and a one time van animation, /quote/ form (postcodes, date, time, van, people, items, contact, Terms tick, honeypot and timer) to n8n workflow Yw2xRiGEAsRXaOSC which stores in data table van_quote_leads and mails support@jagatitlimited.com, /quote/thanks/, new Terms for bookings, privacy made true for GA4 after consent, llms.txt, sitemap. Prices £5 under the median of six UK firms' own price pages (docs/VAN-PRICE-RESEARCH.md). Agent: Claude (Manager subagent).

## Competitors
TBC

## Google traffic/SEO
sitemap present (Search Console property / GA4 id TBC)

## Owner
@ruhulamin0001

## Risks
TBC
