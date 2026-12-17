# PAGES, adminruhulamin.co.uk

Host: uk-vps, static nginx container `adminruhulamin` (bind mount `/root/adminruhulamin/site`, read only). Source of truth: `preview/adminruhulamin.co.uk/` in this repo (brought in from the box on 17 Dec 2026). Not on Cloudflare Pages and not in `deploy.yml`.

Deploy: merge to main, then copy the folder to the box after a dated backup of `site/` (`site.bak-YYYYMMDD-<what>`). No build, no container restart: nginx serves the files as they land.

Footer on every site page: "Ruhul Amin is a trading name of JAGAT IT UK LTD." Company number, ICO number and registered office only on Terms, Privacy and Contact.

## Live site (current design)

| Page | URL | Buttons and links, where they end |
|---|---|---|
| Home | `/` | Start free and every "Start free" button: mailto info@ with a subject. Category links: landlordlicencecheck.co.uk, serumocktestonline.co.uk, /demos/fashion/, tutorjagat.co.uk, geo.jagatitlimited.com, /contact/, sponsorjobuk.com, /demos/. Live work cards: the six live products. 3D cards: /demos/car/, /demos/beauty/, /demos/book/, /demos/fashion/. Footer: GitHub, jagatitlimited.com, Contact, Privacy, Terms, Sources, mailto |
| Contact | `/contact/` | mailto buttons, a form that opens the visitor's mail app, company details |
| Privacy | `/privacy/` | mailto, Cookie settings (asks again) |
| Terms | `/terms/` | mailto, Contact |
| Sources | `/sources/` | Pexels photo pages, CC BY 4.0, /demos/car/ |
| 3D shop demos | `/demos/` | the four demos, mailto, /#categories |
| Car demo | `/demos/car/` | real glTF car, paint swatches, hotspots, shop with bag, Home, All demos |
| Cream and face wash demo | `/demos/beauty/` | jar and bottle in 3D, hotspots, shop, Back to home, Back to demos |
| Book demo | `/demos/book/` | opening book in 3D, hotspots, shop, All demos, Home |
| Fashion demo | `/demos/fashion/` | t-shirt in 3D, colours, hotspots, shop, Back to home, All demos |
| 404 | any unknown path | site footer links |
| Dua audio | `/dua-audio/` | separate sticker QR page (DUANARA), not linked from the site |
| Client previews | `/demos/client-hunting/*/` | one-off preview pages for prospects, not linked from the site |

## New design, waiting for R at /preview/ (17 Dec 2026)

Built by `python3 scripts/gen-admin-preview.py`. Every page carries `noindex, nofollow` while it lives under /preview/.

| Page | URL | Buttons and links, where they end |
|---|---|---|
| Home | `/preview/` | Header: Services, Work, 3D shops (/preview/demos/), Prices, Contact (/preview/contact/), Free preview (mailto). Hero: Ask for my free preview (mailto), 3D phone with the six live products (drag turns it, tap or the product buttons switch it; caption links to the live product). What we build: nine tabs, each with Ask for a free preview (mailto with the category) and a real example (live product, /demos/fashion/, /preview/contact/ for calls, /preview/demos/ for 3D). Our live products: six tiles to the live sites. Real 3D shops: live glTF car (Touch to turn and zoom, + and −), four rows to /demos/car/, /demos/beauty/, /demos/book/, /demos/fashion/. Starting charges: text only. Closing: Ask for my free preview (mailto). |
| Contact | `/preview/contact/` | Email button (mailto), form opens the visitor's mail app with name, email, need and message filled in, mailto link, company details |
| Privacy | `/preview/privacy/` | mailto, Cookie settings (asks again) |
| Terms | `/preview/terms/` | mailto |
| Sources | `/preview/sources/` | Pexels photo pages, CC BY 4.0 |
| 3D shop demos | `/preview/demos/` | the four demos (same demo pages as live), mailto |
| Footer, every preview page | | Contact, Privacy, Terms, Sources, 3D shop demos, Live products, Prices, GitHub, jagatitlimited.com, mailto |

To make the preview live after R says yes: change `P = "/preview"` to `P = ""` in the script, drop the noindex line, write the pages to the site root, keep the old pages for one release as `*.bak` on the box only.
