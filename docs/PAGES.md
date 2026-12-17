# PAGES, site-builder live sites

Host for all three: Cloudflare Pages (since 17 Dec 2026). Source: `preview/<domain>/`. `www.` serves the same files.
A path without the trailing slash gets a 308 to the slash form. Unknown paths get the site's `404.html` with status 404.

- earningfreemoney.co.uk: page list and links in `docs/PAGES-earningfreemoney.co.uk.md`.
- aimovieseller.co.uk: page list and links in `docs/PAGES-aimovieseller.co.uk.md`.
- manvanwithequipment.co.uk: page list and links in `docs/PAGES-manvanwithequipment.co.uk.md` (rebuilt 17 Dec 2026 as a man and van booking service).
- adminruhulamin.co.uk (not on Pages: static nginx on uk-vps): page list and links (new design live 17 Dec 2026) in `docs/PAGES-adminruhulamin.co.uk.md`.

## Walked on 17 Dec 2026

Every URL above on apex and www: 200, unknown path 404 with the site's page. Screenshots at 375 and 1280.
