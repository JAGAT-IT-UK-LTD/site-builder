# savemoneytricks.co.uk, every page and where it goes

49 pages in the sitemap. Source `site/` (Astro). The site sells nothing.

| Page | Buttons and links |
|---|---|
| `/` | "See who pays today" to the bank page. "Is this message a scam?" and "Check it now" to `/scam/`. Three cards: bank, energy, card debt. List of guides. |
| `/guides/` | every money guide |
| `/scam/` | every scam guide |
| Topic folders (`/banking/`, `/savings/`, `/energy/`, `/credit-cards/`, `/council-tax/`, `/benefits/`, `/groceries/`, `/christmas/`, `/side-hustles/`) | one or two guides each, related guides, "Our sites" box |
| `/contact/` | email buttons |
| `/privacy/`, `/terms/` | text |

For AI assistants: `/llms.txt`, `/openapi.json`, `/data/guides.json`, `/data/bank-switch-offers.json`.
Written by `python3 scripts/savemoneytricks_agent_files.py`; run it after changing a guide or an offer.

Going live: a merge does not publish. `cd site && DOMAIN=savemoneytricks.co.uk npx astro build`, back up
`/root/savemoneytricks/site` on uk-vps as a tgz, copy the build over it. `og-default.jpg` lives only on the box.
Check: 1 January 2027, 49 pages at 375 and 1280, no sideways scroll, all text centred, no dead link.
