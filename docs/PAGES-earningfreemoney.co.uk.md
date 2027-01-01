# earningfreemoney.co.uk: pages, links and research

Static site, files in `preview/earningfreemoney.co.uk/`. Edit the HTML directly (do not rebuild from `site/`, the Astro template adds other guides).

History: rebuilt 17 Dec 2026 (8 pages). Between 19 and 21 Dec the live site on Cloudflare Pages was replaced by direct upload with 142 pages, and that source was never in git. On 1 Jan 2027 R reopened the work; the live site was copied back into this folder and repaired. From now on this folder is the source.

Every page has one header (logo to `/`, Guides, Trending, Bank, Directory, Offers, About, current one marked), one footer (Explore, Programs, Trust, Cookie choices button, trading name line) and a phone bar (Home, Guides, Trending, Bank).

## Pages

| Name | Path | Buttons and links, and where they end |
|---|---|---|
| Home | `/` | "See what you must do to get it" to the bank switch guide; four start cards; tools card (WebHosting UK, Gumroad, Names.co.uk, ElevenLabs, all affiliate links); directory, roasts, trending |
| Guides | `/guides/` | three guide cards |
| Bank switch bonuses | `/guides/bank-switch-offers/` | the switch pages of Lloyds, Barclays, Nationwide, NatWest, first direct, The Co-operative Bank and Santander |
| Cashback sites | `/guides/cashback-sites/` | topcashback.co.uk, quidco.com |
| Paid surveys and studies | `/guides/paid-surveys-and-studies/` | prolific.com, yougov.com |
| Trending | `/trending/` and 25 guides | related guides, a few marked Gumroad and Awin links |
| Bank | `/bank/` and 5 guides | official bank pages, plain links, earn nothing |
| Directory | `/directory/` | search box; each program to its roast; ElevenLabs affiliate link |
| Roasts | `/articles/` and 79 roasts | category page, directory |
| Categories | `/categories/` and 16 pages | the roast of each program |
| Offers | `/referral-networks/` | 8 Gumroad and 8 Awin affiliate links |
| Income plan | `/income-plan/` | "Compare the networks" to Offers; "Side income guides" to Trending |
| Disclosure, About, Privacy, Terms, Contact | `/affiliate-disclosure/` `/about/` `/privacy/` `/terms/` `/contact/` | contact mailto support@earningfreemoney.co.uk; ico.org.uk |
| Cookie box | every page, first visit | Reject: nothing loads. Accept: GA4 `G-H0NC62FRJD`. Cookie choices in the footer reopens it |

Also in the folder: `llms.txt`, `data/programs.json`, `sitemap.xml`, `sitemap-index.xml` (the one Search Console has), `robots.txt`, `assets/affiliate.css`.

## Going live

Merging to main does not publish this site. It is uploaded by hand to the Cloudflare Pages project `earningfreemoney` (branch main), all files of the folder, with `_redirects` as its own form field. Rollback: deployment `0a634b1c` of 21 Dec 2026 in the Pages dashboard. After an upload, walk every address in `sitemap.xml` at 375 and 1280.

Rules for the words: never print our own earnings, approvals or tax status; mark each affiliate link; no income promise.

## Facts in the guides, checked on the provider's own page

| Guide | Fact | Source |
|---|---|---|
| Bank switch (rechecked 1 Jan 2027) | Nationwide £175, FlexDirect/FlexAccount/FlexPlus, from non Nationwide or Virgin Money, 2 Direct Debits, full switch within 28 days, pay in £1,000 and 1 debit card payment within 31 days, paid within 10 days | https://www.nationwide.co.uk/current-accounts/switch/ |
| Bank switch (rechecked 1 Jan 2027) | NatWest £200, Select or Reward, no NatWest current account on 06 May 2026 and no earlier switch offer, within 60 days pay in £1,250 (24 h) and log in to the app, paid within 30 days | https://www.natwest.com/current-accounts/switch-your-banking-to-natwest.html |
| Bank switch (read 1 Jan 2027) | Lloyds £200 until 8 January 2027, new Club Lloyds (Silver, Platinum) or Premier, 3 active Direct Debits, paid within 14 working days of the switch starting. **Take it out of both bank pages after 8 January if the page no longer shows it.** | https://www.lloydsbank.com/current-accounts/switch.html |
| Bank switch (read 1 Jan 2027) | Barclays £150 plus up to 5 x £30, new sole account in the app, 3 Direct Debits, salary £2,000 within 30 days, 10 card payments a month for the rest | https://www.barclays.co.uk/current-accounts/switch-offer/ |
| Bank switch (read 1 Jan 2027) | first direct £200, 60 days: 2 Direct Debits or standing orders, £1,000, 5 card payments | https://www.firstdirect.com/banking/switching-bank-accounts/ |
| Bank switch (read 1 Jan 2027) | Co-operative Bank £125 plus 3 x £25, 30 days: £1,500, 5 card payments, 2 Direct Debits | https://www.co-operativebank.co.uk/products/bank-accounts/switch-offer/ |
| Bank switch (read 1 Jan 2027) | Santander £240 ended 9 December 2026 | https://www.santander.co.uk/personal/support/current-accounts/switching |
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
