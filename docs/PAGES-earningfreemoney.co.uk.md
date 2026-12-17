# earningfreemoney.co.uk: pages, links and research

Static site, files in `preview/earningfreemoney.co.uk/`. Edit the HTML directly (do not rebuild from `site/`, the Astro template adds other guides). Rebuilt 17 Dec 2026.

Every page shares one header (logo to `/`, Guides to `/guides/`, Contact to `/contact/`) and one footer (Home, Guides, Contact, Privacy, Terms, a Cookie choices button that reopens the cookie box, the trading name line, and the StockSnap CC0 credit linking to https://stocksnap.io/license). Company number, ICO number and registered office are on Terms, Privacy and Contact.

## Pages

| Name | Path | Buttons and links, and where they end |
|---|---|---|
| Home | `/` | "Read the guides" (twice) to `/guides/`; three guide cards to each guide page; "contact page" to `/contact/` |
| Guides | `/guides/` | three guide cards to each guide page |
| Bank switch bonuses | `/guides/bank-switch-offers/` | "Guides" to `/guides/`; source links to nationwide.co.uk switch page and natwest.com switch page; More guides chips to the other two guides and `/guides/` |
| Cashback sites | `/guides/cashback-sites/` | "Guides"; source links to topcashback.co.uk and quidco.com; More guides chips |
| Paid surveys and studies | `/guides/paid-surveys-and-studies/` | "Guides"; source links to prolific.com/participants and yougov.com; More guides chips |
| Contact | `/contact/` | "Email support@earningfreemoney.co.uk" mailto |
| Privacy | `/privacy/` | mailto support@; ico.org.uk complaint page |
| Terms | `/terms/` | mailto support@ |
| Cookie box (every page, first visit) | n/a | Reject: closes, nothing loads. Accept: loads GA4 `G-H0NC62FRJD`. "Privacy" to `/privacy/` |

Also in the folder: `ga-consent.js` (GA loads only after Accept), `assets/site.css`, `assets/img/*.jpg` (StockSnap CC0, 27 to 96 KB each), `favicon.svg`, `robots.txt`, `sitemap.xml`, `sitemap-index.xml`, `sitemap-0.xml` (all 8 pages).

## Walk, 17 Dec 2026

Playwright, chromium, local static server, 375 and 1280 wide: all 8 pages 200, no sideways scroll, every internal link followed. Cookie box: Reject hides it and Google's script does not load; Cookie choices reopens it. External sources: nationwide, natwest, prolific, yougov and ico answer 200 to curl; topcashback, quidco and stocksnap answer 403 to curl (bot block) and load in a browser fetch.

Screenshots: `/private/tmp/claude-501/s/403518847152/scratchpad/shots/earningfreemoney-*.png` (scratch, not kept).

## Facts in the guides, checked 17 Dec 2026 on the provider's own page

| Guide | Fact | Source |
|---|---|---|
| Bank switch | Nationwide £175, FlexDirect/FlexAccount/FlexPlus, from non Nationwide or Virgin Money, 2 Direct Debits, full switch within 28 days, pay in £1,000 and 1 debit card payment within 31 days, paid within 10 days | https://www.nationwide.co.uk/current-accounts/switch/ |
| Bank switch | NatWest £200, Select or Reward, no NatWest current account on 06 May 2026 and no earlier switch offer, within 60 days pay in £1,250 (24 h) and log in to the app, paid within 30 days | https://www.natwest.com/current-accounts/switch-your-banking-to-natwest.html |
| Cashback | TopCashback free, Plus takes £5 of yearly cashback, no minimum payout, 7 days to show, payable after returns period | https://www.topcashback.co.uk/ |
| Cashback | Quidco Basic free, Premium £1 in months used, withdraw to PayPal, bank or gift cards | https://www.quidco.com/ |
| Surveys | Prolific minimum £6 an hour, cash out at £6 to PayPal, waitlist, email, mobile and ID checks | https://www.prolific.com/participants |
| Surveys | YouGov panel members earn points | https://yougov.com/ |

Bank offers end without notice. Recheck the two switch pages at least monthly and change the date on the page when you do.

## Competitors looked at, 17 Dec 2026

1. MoneySavingExpert, make money online guide (https://www.moneysavingexpert.com/family/make-money-online/). Better: named author and updated date at the top, a jump list, and a "quick summary" box per option (who it suits, payout threshold, payment method). Weaker: very long, the answer sits under a heavy menu. We copied the per option fact box and the date; we kept our pages short and phone first.
2. Finder, best bank switching deals (https://www.finder.com/uk/best-bank-switching-deals). Better: a comparison table on the first screen, fact checked label, expiry column. Weaker: dates on the page disagree, commercial placement disclosed. We answer in the first lines and link the bank's own page for every condition.
3. Which?, best bank account switching deals (https://www.which.co.uk/news/article/best-bank-account-switching-deals-a2D4e7f98lL3). Better: same layout per bank (how to qualify, small print, end date), back to top links. Weaker: listed a deal whose deadline had already passed, no summary table. We print one checked date and say plainly that offers end without notice.

Where we are now ahead: answer first in two lines (GEO), dated provider sources under every fact list, no affiliate links, real photos, a page that reads well at 375 wide. Where they are still ahead: more offers covered, author names and a track record. Next steps: add a dated comparison table on the bank page, and one guide per month only when the facts can be checked the same day.
