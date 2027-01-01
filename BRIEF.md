# BRIEF, site-builder

## 31 Dec 2026, Grok এর issue #31
- savemoneytricks.co.uk: ১০টা article, schema, og:image, 404, llms.txt আগে থেকেই live ছিল। এবার WhatsApp পাতার title আর "Does Royal Mail send WhatsApp messages?" এর উত্তর, ৮টা লম্বা meta ছোট, robots.txt এ AI crawler এর নাম। পুরো site এর লেখা এখন মাঝখানে, footer এ শুধু trading name। Deploy: `DOMAIN=savemoneytricks.co.uk npx astro build`, তারপর `dist/savemoneytricks.co.uk/` কে uk-vps এর `/root/savemoneytricks/site/` এ (আগে tgz backup; `og-default.jpg` শুধু box এ আছে, মুছবে না)।
- আসল keyword (Search Console, 2 থেকে 30 Dec, মোট 36 click, 13,248 বার দেখা, place 52.7): the gade royal mail whatsapp (1 click, 218 বার দেখা, place 8.3); royal mail whatsapp scam (1 click, 115, 9.6); hifi care royal mail whatsapp (37, 9.3); do royal mail send whatsapp messages (19, 5.8); does royal mail use whatsapp (9, 6.3); facebook marketplace rental scams (1 click, 11); 0 apr and no balance transfer fee (19, 82)।
- Keyword বসেছে: 0 balance transfer no fee (`credit-cards/best-0-percent-balance-transfer-cards-uk` এর title, H2, FAQ, পাতায় আগে থেকে থাকা তথ্য দিয়ে); facebook marketplace rental scams (title)।
- মাপা: February 2027 এ একই পাতার click আর place, উপরের সংখ্যার সাথে।

## কী
এক repo থেকে কয়েকটা ছোট static site। এখানে তিনটা live site এর আসল file আছে `preview/<domain>/` এ:
earningfreemoney.co.uk (home, guides hub, ৩টা guide, contact, privacy, terms), aimovieseller.co.uk (home, /brief/ form যা n8n webhook এ যায়, /brief/thanks/, contact, privacy, terms), manvanwithequipment.co.uk (man and van booking service: home, /quote/ form যা n8n webhook এ যায়, /quote/thanks/, contact, privacy, terms; pages `scripts/gen-manvan.py` দিয়ে তৈরি)। প্রতিটায় 404, robots.txt, sitemap। কোনো login বা payment নেই। পাতার তালিকা `docs/PAGES.md` আর `docs/PAGES-<domain>.md`।

`site/` এর Astro template এখন savemoneytricks.co.uk এর জন্য। এই তিনটা site Astro দিয়ে আবার build করবে না: main এর template সব domain এ savemoneytricks এর ৪৫টা guide আর তার llms.txt ঢুকিয়ে দেয়। এই তিনটার আসল উৎস `preview/<domain>/`।

savemoneytricks এর layout এক জায়গায়: `site/src/layouts/Base.astro`, style টা `is:global`। ওটা সরালে পাতার লেখায় কোনো style পৌঁছায় না, লেখা পর্দার কিনারায় চলে যায় (25 Dec 2026 এর আগে live এ তাই ছিল)।

## কোথায় চলে (১৭ ডিসেম্বর ২০২৬ থেকে)
1. Host: Cloudflare Pages, free plan, account `3799dd28…` (Ruhulsedu001)। uk-vps আর এদের চালায় না।
   | Site | Pages project | pages.dev |
   |---|---|---|
   | earningfreemoney.co.uk, www | earningfreemoney | https://earningfreemoney.pages.dev |
   | manvanwithequipment.co.uk, www | manvanwithequipment | https://manvanwithequipment.pages.dev |
   | aimovieseller.co.uk, www | aimovieseller | https://aimovieseller.pages.dev |
2. DNS: প্রতিটা zone এ apex আর www এখন proxied CNAME, `<project>.pages.dev` এ। আগে ছিল apex A 72.62.213.196 আর www CNAME apex। MX, SPF, DKIM, DMARC, Google TXT ছোঁয়া হয়নি।
3. Email obfuscation zone এ চালু, তাই live HTML এ mailto link Cloudflare এর `/cdn-cgi/l/email-protection` হয়ে যায়। File এ mailto ঠিক আছে।
4. Zone এ Cloudflare managed robots.txt (AI crawl control) চালু, তাই live robots.txt এর উপরে Cloudflare এর লেখা AI bot block তালিকা থাকে, নিচে আমাদের Sitemap লাইন। GEO এর জন্য এটা বন্ধ করা দরকার কিনা Manager ঠিক করবে।

## adminruhulamin.co.uk (১৭ ডিসেম্বর ২০২৬)
1. চলে uk-vps এর static nginx container `adminruhulamin` এ, files `/root/adminruhulamin/site` (read only mount)। Box এর copy git এর চেয়ে অনেক এগিয়ে ছিল, PR #41 এ পুরোটা `preview/adminruhulamin.co.uk/` এ আনা হয়েছে। এখন থেকে আগে git, তারপর box এ copy (dated backup সহ)। Pages বা deploy.yml এ নেই।
2. Live এ ঠিক হয়েছে (PR #41): প্রতিটা পাতার footer এ "Ruhul Amin is a trading name of JAGAT IT UK LTD.", company number, ICO, ঠিকানা শুধু Terms, Privacy, Contact এ; "pay only when happy" ধরনের সব লাইন সরানো; beauty demo phone এ পাশে বেরিয়ে যেত, ঠিক।
3. নতুন design ১৭ ডিসেম্বর live, R এর হ্যাঁ (Manager এর মাধ্যমে)। Generator `scripts/gen-adminruhulamin.py`, shared file `/static/`, পাতার তালিকা `docs/PAGES-adminruhulamin.co.uk.md`। `/preview/*` এখন root এ redirect। পুরনো design box এ `site.bak-20261217-newdesign`।
5. ১৭ ডিসেম্বর রাতে (R এর কথা, Manager এর মাধ্যমে): ৯টা service পাতা (প্রশ্নের title, FAQPage JSON-LD), `/projects/` (UK, বাংলাদেশ, মধ্যপ্রাচ্য, status আর stack, repo র BRIEF আর curl থেকে, তথ্য `scripts/adminruhulamin_data.py`), `/about/` (Person আর Organization JSON-LD), `llms.txt`, IndexNow key, home এ ঘোরানো দোকানের ring (CSS 3D, WebGL ছাড়া), গাড়ির 3D home থেকে সরানো, phone এর three.js শুধু পর্দায় এলে লোড হয়।
4. অপ্রমাণিত: preview এর mailto বাটন আসল mail app এ খুলে পাঠানো হয়নি; Lighthouse মাপা হয়নি।

## Deploy
1. `preview/<domain>/` এ বদলাও, PR, main এ merge।
2. `.github/workflows/deploy.yml` main এ push হলে বদলানো folder টা `wrangler pages deploy` দিয়ে upload করে, তারপর live এ ৬টা path 200 কিনা দেখে।
3. এর জন্য repo বা org secret লাগে: `CLOUDFLARE_API_TOKEN` (Account > Cloudflare Pages > Edit) আর `CLOUDFLARE_ACCOUNT_ID`। ১৭ ডিসেম্বর এখনো নেই, তাই workflow শুধু notice দেয়, upload করে না।
4. Secret না থাকলে হাতে: Cloudflare dashboard > Workers & Pages > project > Create deployment > Production > folder এর zip upload।
5. Upload এর পরে robots.txt আর sitemap edge cache এ ৪ ঘণ্টা থাকতে পারে: zone > Caching > Purge।
6. `node scripts/check-sitemaps.mjs preview` সবুজ না হলে merge না।

## Rollback
1. পুরনো Pages deploy এ ফেরা: dashboard > project > Deployments > আগের deployment > Rollback to this deployment।
2. পুরো box এ ফেরা (৭ দিন রাখা): uk-vps এ container গুলো থামানো আছে, file আছে `/root/<name>/site/`, compose `/root/<name>/docker-compose.yml`।
   `docker update --restart=unless-stopped <name> && docker compose -f /root/<name>/docker-compose.yml start`
   তারপর DNS: apex কে A 72.62.213.196 proxied, www কে CNAME apex proxied। Box এর file এ পুরনো robots.txt (REPLACE_DOMAIN) আছে, ফেরালে `preview/<domain>/` থেকে robots.txt আর sitemap.xml copy করো।

## হয়েছে
1. ১৫ ডিসেম্বর ২০২৬, PR #35: robots.txt এ আসল domain, /sitemap.xml, CI check।
2. ১৭ ডিসেম্বর ২০২৬ (PR #39): তিনটা site uk-vps থেকে Cloudflare Pages এ। প্রথমে box এর live file হুবহু Pages এ তুলে DNS বদলানো হয়, pages.dev এ পাতা box এর file এর সাথে byte by byte মিলেছে। তারপর একই দিনে PR #38 এর নতুন content (earningfreemoney, aimovieseller) Pages এ preview হয়ে production এ, প্রতিটা file live এ apex আর www দুটোতেই 200। manvanwithequipment এ box এর file (privacy, terms, ga-consent.js) repo তে আনা হয়েছে। তিনটাতেই নিজের 404.html, /sitemap.xml 200, robots.txt এ আসল Sitemap লাইন। Box এর ৩টা container থামানো, restart=no।

## অপ্রমাণিত, পরের কাজ
1. Deploy secret (`CLOUDFLARE_API_TOKEN`, Pages Edit) বসানো, তারপর একবার workflow চালিয়ে দেখা।
2. ঠিক হয়েছে ১৭ ডিসেম্বর: manvanwithequipment এর privacy এখন সত্যি বলে (GA4 শুধু Accept এর পরে লোড হয়, ga-consent.js বদলানো)। aimovieseller এর /brief/ form PR #38 এ TEST দিয়ে পাঠানো, n8n table এ row আর mail দেখা।
3. manvanwithequipment: driver খোঁজা আর গ্রাহককে ফোন করা এখন মানুষের কাজ। Lead আসে support@jagatitlimited.com এ আর n8n table `van_quote_leads` এ। দাম `docs/VAN-PRICE-RESEARCH.md`।
5. Zone এর Cloudflare managed robots.txt AI bot block করে; GEO আগে নিয়মে এটা বন্ধ করা উচিত কিনা Manager ঠিক করবে।
4. ২৪ ডিসেম্বরের পরে box এর পুরনো container আর folder সরানো (R এর হ্যাঁ সহ, মোছা বলে)।

## 1 Jan 2027: earningfreemoney.co.uk আবার চালু

- R, 1 Jan 2027: "ata ajke theke korbe"। 17 Dec এর থামা উঠে গেছে।
- 19 থেকে 21 Dec এ live site সরাসরি Pages এ বদলানো হয়েছিল, code git এ ছিল না। এখন `preview/earningfreemoney.co.uk` এ পুরোটা আছে, এটাই উৎস।
- বদল: ভেতরের হিসাব (আয়, approval, tax) বাদ; প্রথম পর্দা নতুন; সব পাতা এক design এ, মাঝখানে; home এ FAQ schema; Terms আর Privacy তে affiliate link এর কথা।
- পরের কাজ: January 2027 এর নতুন তথ্য দিয়ে December লেখাগুলো হালনাগাদ, লম্বা roast title ছোট করা।
