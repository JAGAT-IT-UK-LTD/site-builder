# aimovieseller.co.uk: pages, links, form and research

Static site, files in `preview/aimovieseller.co.uk/`. Edit the HTML directly (do not rebuild from `site/`). Rebuilt 17 Dec 2026 as an honest "custom AI video made to your brief" service: no video library, no prices, no payment on the site.

Every page shares one header (logo to `/`, "How it works" to `/#how` (hidden under 480 px wide), "Send a brief" to `/brief/`) and one footer (Home, Send a brief, Contact, Privacy, Terms, Cookie choices button, trading name line, StockSnap CC0 credit to https://stocksnap.io/license). Company number, ICO number and registered office are on Terms, Privacy and Contact.

## Pages

| Name | Path | Buttons and links, and where they end |
|---|---|---|
| Home | `/` | "Send your brief" (twice) to `/brief/`; "brief form" in How it works to `/brief/`; animated demo (CSS only, labelled as an illustration, not a client video) |
| Send a brief | `/brief/` | form POST to `https://n8n.srv1569293.hstgr.cloud/webhook/aimovieseller-brief`; success ends on `/brief/thanks/`, error ends on `/brief/?failed=1` (red note shown); "privacy notice" to `/privacy/`; mailto support@ in the error note |
| Brief received | `/brief/thanks/` | "Back to the home page" to `/`; mailto support@. noindex, not in the sitemap |
| Contact | `/contact/` | "Email support@aimovieseller.co.uk" mailto; "Send a brief instead" to `/brief/` |
| Privacy | `/privacy/` | mailto support@; ico.org.uk complaint page |
| Terms | `/terms/` | mailto support@ |
| Cookie box (every page, first visit) | n/a | Reject: closes, nothing loads. Accept: loads GA4 `G-Z292BT3QJD`. "Privacy" to `/privacy/` |

Also: `ga-consent.js`, `assets/site.css`, `assets/img/*.jpg` (StockSnap CC0), `favicon.svg`, `robots.txt`, sitemaps (5 pages).

## Brief form, n8n

- Workflow "AI Movie Seller brief form (enquiry to table and support mail)", id `hxyrKxZQwqy5lGyB`, published 17 Dec 2026, error workflow `wH6SZYCMafpwnPrS` (Jagat error alert).
- Webhook: `POST /webhook/aimovieseller-brief`.
- Spam: hidden `website` field (filled: silent ok, nothing stored); `t0` set by page script at load, under 4 s or missing: stored as `suspect`, not mailed; 5 posts an hour per IP (IP kept only in workflow memory, not in the table).
- Valid brief: saved to n8n data table `aimovieseller_enquiries` (id `5qZLJEK4KEqrjbqX`) and mailed to support@jagatitlimited.com through the existing "SMTP account" credential, with Bcc to the `report_to` address and Reply-To the visitor.
- Proof 17 Dec 2026: TEST brief sent through the real form at 375 wide, browser landed on `/brief/thanks/`, table row 1 status `new`, `mailed: true`, mail found in the Gmail of the SMTP account (subject starts "TEST, please ignore"). A fast TEST post (1 s) became row 2, status `suspect`, `mailed: false`. Empty post got 400 with an error; honeypot post got ok and no row.
- Someone must answer each brief by email. The site promises a reply with a plan and a price, nothing faster.

## Walk, 17 Dec 2026

Playwright, chromium, 375 and 1280 wide: all pages 200, no sideways scroll, every internal link followed, cookie box Reject and reopen checked. Screenshots in `/private/tmp/claude-501/s/403518847152/scratchpad/shots/aimovieseller-*.png` (scratch, not kept).

## Competitors looked at, 17 Dec 2026

1. South West Film, AI video production (https://www.southwestfilm.co.uk/ai-video-production). Better: two named case studies with numbers and turnaround, offices listed. Weaker: no showreel, no process steps, no form, prices hidden behind a contact page. We give a three step process and a two minute form on the site.
2. MAD CGI, London AI video and CGI studio (https://www.designrush.com/agency/profile/mad-cgi). Better: named brand clients and indicative budgets, quote within one business day. Weaker: aimed at big fashion and beauty budgets. We are for small businesses and creators and quote per brief.
3. Synthesia, AI video platform (https://www.synthesia.io/). Better: looping product clips next to each feature, free plan, logo wall and reviews. Weaker for our buyer: you make the video yourself. We make it for you.

Where we are now ahead: honest offer (no fake library or invented clients), first screen says what, for whom and one button, phone first demo animation, short form with spam guard and a thanks page. Where they are still ahead: real showreels and named clients. Next step: once the first real jobs are delivered and the clients agree, add those clips with permission. Do not add stock or invented samples.
