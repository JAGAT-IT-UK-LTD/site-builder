#!/usr/bin/env python3
"""Builds every generated page of adminruhulamin.co.uk into preview/adminruhulamin.co.uk/.

Run from the repo root:
    python3 scripts/gen-adminruhulamin.py
Pages: home, services (index + one page per service), projects, about, contact, privacy,
terms, sources, demos, 404, /preview/* redirects, plus llms.txt, sitemap.xml and the
IndexNow key file. Facts about projects live in scripts/adminruhulamin_data.py.
Shared files live in /static/. Bump V whenever a file in /static/ changes:
Cloudflare keeps .css, .js, .svg and .png for 7 days.
The 3D demo pages under /demos/<name>/ and /dua-audio/ are hand-made, not generated here.
"""
import json
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from adminruhulamin_data import GROUPS, RING, CHECKED, count  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent / "preview" / "adminruhulamin.co.uk"
SITE = "https://adminruhulamin.co.uk"
S = "/static"
EMAIL = "info@adminruhulamin.co.uk"
V = "20261217live2"
TODAY = "2026-12-17"
INDEXNOW_TOKEN = "a7c3e19f5b2d48e6906f1d3c8b47e2a5"  # public by design: IndexNow serves it at /<value>.txt  gitleaks:allow
GITHUB = "https://github.com/JAGAT-IT-UK-LTD"
BODY = "Hi Ruhul,\n\nMy business:\nWhat I need built:\nA website or app I like:\nBest way to reach me:\n"


def mailto(subject: str) -> str:
    return f"mailto:{EMAIL}?subject={quote(subject)}&body={quote(BODY)}"


def ld(obj) -> str:
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "JAGAT IT UK LTD", "url": "https://gb.jagatitlimited.com/",
       "email": EMAIL, "address": {"@type": "PostalAddress", "addressCountry": "GB"},
       "sameAs": ["https://gb.jagatitlimited.com/", "https://jagatitlimited.com/", GITHUB]}
PERSON = {"@type": "Person", "@id": SITE + "/#ruhul", "name": "Ruhul Amin", "jobTitle": "Founder", "url": SITE + "/about/",
          "image": SITE + "/assets/founder-main.jpg", "email": EMAIL, "worksFor": {"@id": SITE + "/#org"},
          "knowsLanguage": ["English", "Bengali"],
          "sameAs": [GITHUB, "https://jagatitlimited.com/", "https://gb.jagatitlimited.com/", "https://geo.jagatitlimited.com/"]}

NAV = [("Services", "/services/"), ("Projects", "/projects/"), ("3D shops", "/demos/"), ("About", "/about/"), ("Contact", "/contact/")]


def head(title, desc, path, extra="", robots=""):
    url = SITE + path
    cur = lambda h: ' aria-current="page"' if path != "/" and path.startswith(h) else ""
    meta_robots = f'<meta name="robots" content="{robots}">' if robots else f'<link rel="canonical" href="{url}">'
    return f"""<!DOCTYPE html>
<html lang="en-GB" class="no-js"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}">
{meta_robots}
<link rel="icon" href="/favicon.svg?v={V}" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v={V}">
<link rel="alternate" type="text/plain" href="/llms.txt" title="llms.txt">
<meta name="author" content="Ruhul Amin">
<meta property="og:type" content="website"><meta property="og:site_name" content="Ruhul Amin"><meta property="og:locale" content="en_GB">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-founder.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Ruhul Amin, founder of JAGAT IT UK LTD">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}/og-founder.jpg">{extra}
<meta name="theme-color" content="#0b0b0b">
<link rel="preload" href="{S}/fonts/schibsted-var-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{S}/site.css?v={V}">
<script>document.documentElement.classList.remove('no-js')</script>
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar"><div class="frame">
<a class="word" href="/"><img src="/favicon.svg?v={V}" alt="" width="32" height="32">Ruhul Amin</a>
<nav aria-label="Main">{''.join(f'<a href="{h}"{cur(h)}>{n}</a>' for n, h in NAV)}</nav>
<a class="btn" href="{mailto('Free preview for my business')}">Free preview</a>
</div></header>
"""


WORDMARK = """<svg viewBox="0 0 1000 176" role="img" aria-label="Ruhul Amin"><text x="0" y="150" font-family="Schibsted Grotesk, Arial, sans-serif" font-weight="800" font-size="200" letter-spacing="-8" textLength="1000" lengthAdjust="spacingAndGlyphs">Ruhul Amin</text></svg>"""


def foot(extra_js=""):
    svc = "".join(f'<a href="/services/{s["slug"]}/">{s["name"]}</a>' for s in SERVICES)
    return f"""<footer class="site"><div class="frame">
<div class="cols">
<div><b>Services</b>{svc}</div>
<div><b>See it working</b><a href="/projects/">All projects</a><a href="/projects/#uk">UK projects</a><a href="/projects/#bd">Bangladesh projects</a><a href="/projects/#me">Middle East projects</a><a href="/demos/">3D shop demos</a><a href="/#prices">Prices</a></div>
<div><b>About</b><a href="/about/">Ruhul Amin</a><a href="{GITHUB}" rel="noopener">GitHub</a><a href="https://gb.jagatitlimited.com/" rel="noopener">Jagat IT UK</a><a href="https://jagatitlimited.com/" rel="noopener">Jagat IT</a><a href="/contact/">Contact</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/sources/">Sources</a></div>
<div><b>Write to us</b><a href="mailto:{EMAIL}">{EMAIL}</a><p>Reply the same working day, Monday to Friday, UK time.</p><p class="status"><span class="dot" aria-hidden="true"></span>Taking new projects now</p></div>
</div>
<div class="mark">{WORDMARK}</div>
<p class="legal">Ruhul Amin is a trading name of JAGAT IT UK LTD.</p>
</div></footer>
<script src="{S}/site.js?v={V}" defer></script>{extra_js}
<script src="/ga-consent.js" data-ga="G-CKCB9RMVHW" defer></script>
</body></html>
"""


# ---------- facts ----------
PRODUCTS = [
    ("landlord", "Landlord Licence Check", "Postcode check, locked report, card payment", "https://landlordlicencecheck.co.uk/"),
    ("sponsorjob", "SponsorJobUK", "Visa sponsor jobs, checked every day", "https://sponsorjobuk.com/"),
    ("lifeuk", "Life in the UK Mock Tests", "Exam practice in three languages", "https://lifeintheukmocktests.co.uk/"),
    ("seru", "SERU Mock Test", "Driver exam practice with accounts", "https://serumocktestonline.co.uk/"),
    ("tutorjagat", "TutorJagat UK", "Tutor matching with number protection", "https://tutorjagat.co.uk/"),
    ("geo", "Jagat GEO", "Get found in AI search, audit and plans", "https://geo.jagatitlimited.com/"),
]

SHARED_FAQ = [
    ("Do I pay anything before I see the work?", "No. We build a free preview first. You click through it on your phone, and the agreed charge is due when the build is complete."),
    ("Do you charge VAT?", "No. JAGAT IT UK LTD is not VAT registered, so no VAT is added to our charges."),
    ("Who owns the finished work?", "You do. Ownership of the finished work passes to you on payment, and your data and accounts stay yours."),
    ("Are there other costs?", "Only third party costs, such as a domain, app store fees or call minutes. They are agreed with you first and charged at cost."),
]

SERVICES = [
    dict(slug="websites", id="websites", name="Websites", price="&pound;495", amount=495, note="from, after the free preview",
         q="How much does a small business website cost in the UK?",
         a="With us, a business website starts at &pound;495, and a website with online booking and card payments starts at &pound;995. You see a free working preview on your phone before you pay anything.",
         what="A clear website that sells your service, built phone first so customers can call, book and trust you in seconds.",
         inc=["Home, services, contact and legal pages", "Real photos, fast loading, ready for Google and AI search", "Call and WhatsApp buttons that work", "Enquiry form and map", "Business website Plus from &pound;795: more pages, galleries and local search pages"],
         shot="landlord", link=("https://landlordlicencecheck.co.uk/", "See a live check website"),
         faq=[("How long does a website take?", "We agree the pages and a date in writing before we start. Most of the time goes into your words and photos, so having those ready makes it faster."),
              ("Will it work on phones?", "Yes. We design for the phone first, then the desktop, and we check every page at both sizes before launch.")]),
    dict(slug="mobile-apps", id="apps", name="Mobile apps", price="&pound;2,995", amount=2995, note="after the free preview",
         q="How much does it cost to build a mobile app for a UK business?",
         a="Our customer or staff app is &pound;2,995, with accounts and a database, and we help you publish it to Google Play and the App Store. You try a free preview first.",
         what="A customer or staff app with accounts, notifications and payments, published to the stores with our help.",
         inc=["Accounts, bookings and payments inside", "Store listing and publishing help", "Works with your website and database", "Built in Flutter or Capacitor for Android and iPhone"],
         shot="seru", link=("https://serumocktestonline.co.uk/", "See a live exam product"),
         faq=[("Do you publish the app to the stores?", "Yes. We prepare the store listing and help you publish on Google Play and the App Store. Apple and Google charge their own developer fees, agreed with you first."),
              ("Can the app share data with my website?", "Yes. The app and the website can use the same accounts and the same database.")]),
    dict(slug="online-shops", id="shops", name="Online shops", price="&pound;1,495", amount=1495, note="from, after the free preview",
         q="How much does an online shop cost to build in the UK?",
         a="Our online shops start at &pound;1,495: product pages, basket, secure card payment, order emails and stock you control from your phone. The preview is free.",
         what="A shop for your products with basket, secure payment and orders you can manage from your phone.",
         inc=["Product pages with real photos", "Basket, checkout and order emails", "Stock and prices you control", "Optional products in 3D that customers can turn and zoom"],
         photo="/demos/fashion/assets/pexels-11671964.webp", link=("/demos/fashion/", "Turn the fashion shop demo"),
         faq=[("How do customers pay?", "By card through Stripe, on a secure checkout page."),
              ("Can I add products myself?", "Yes. You change stock, prices and photos from your phone.")]),
    dict(slug="booking-systems", id="booking", name="Booking systems", price="&pound;995", amount=995, note="from, after the free preview",
         q="How much does an online booking system cost for a small business?",
         a="From &pound;995 with us: customers pick a time and book themselves, and you get the diary, reminders and card payments in one place. You see it working first, free.",
         what="Customers pick a time and book themselves. You get the diary, reminders and payments in one place.",
         inc=["Online diary with your real hours", "Reminders so people turn up", "Deposits and card payments", "A simple admin view for you and your staff"],
         shot="tutorjagat", link=("https://tutorjagat.co.uk/", "See live tutor matching"),
         faq=[("Can customers pay a deposit?", "Yes. Deposits and full card payments can both be set up."),
              ("Do customers get reminders?", "Yes. Reminders go out before the booking so people turn up.")]),
    dict(slug="ai-assistant", id="assistant", name="AI assistant", price="&pound;495 setup", amount=495, note="then &pound;99 a month",
         q="How much does an AI assistant for a small business website cost?",
         a="&pound;495 to set up, then &pound;99 a month. The assistant answers customer questions on your website and WhatsApp from your own prices, services and opening hours.",
         what="An assistant trained on your business that answers customer questions on your website and WhatsApp.",
         inc=["Answers from your own prices and services", "Captures leads and booking requests", "Hands over to you when needed", "Setup and training included"],
         shot="geo", link=("https://geo.jagatitlimited.com/", "See Jagat GEO live"),
         faq=[("Where does the assistant get its answers?", "From the facts you give us: your prices, services, opening hours and policies. It does not make up offers."),
              ("What happens when it cannot answer?", "It hands the conversation over to you, with the customer's question and contact details."),
              ("Can I cancel the monthly plan?", "Yes. Monthly AI services can be cancelled with 30 days notice.")]),
    dict(slug="ai-call-centre", id="calls", name="AI call centre", price="&pound;995 setup", amount=995, note="then &pound;149 a month",
         q="How much does an AI call answering service cost for a UK business?",
         a="&pound;995 to set up, then &pound;149 a month. Calls are answered in your business name, details and bookings are taken, and every call is summarised to your phone.",
         what="Calls answered in your business name, bookings taken and messages sent to you, even out of hours.",
         inc=["Greets callers in your business name and takes details", "Books appointments into your diary", "Every call summarised to your phone", "Greeting and questions agreed with you"],
         photo="/assets/cat-ai-calls.webp", link=("/contact/", "Talk to us about calls"),
         faq=[("Does it answer in my business name?", "Yes. We agree the greeting and the questions with you before it goes live."),
              ("Is it a person or AI?", "It is an AI voice set up for your business. We build and test it with you before you pay."),
              ("Can I cancel the monthly plan?", "Yes. Monthly AI services can be cancelled with 30 days notice.")]),
    dict(slug="software-dashboards", id="software", name="Software and dashboards", price="&pound;1,495", amount=1495, note="from, after the free preview",
         q="How much does custom business software cost in the UK?",
         a="Our custom software and dashboards start at &pound;1,495: jobs, customers, staff and money in one place, replacing spreadsheets and paper. You see it working first.",
         what="Custom software for jobs, staff, customers and money, replacing spreadsheets and paper.",
         inc=["Jobs, customers and invoices in one place", "Staff logins with the right access", "Reports you can actually read", "Built on Next.js and PostgreSQL, like our own products"],
         shot="sponsorjob", link=("https://sponsorjobuk.com/", "See SponsorJobUK live"),
         faq=[("Can you replace our spreadsheets?", "Yes. We bring your current data across and build the screens around how your team really works."),
              ("Can staff have different access?", "Yes. Each person logs in with the access their job needs.")]),
    dict(slug="api-database", id="api", name="API and database", price="&pound;395", amount=395, note="from, after the free preview",
         q="How much does it cost to connect an API and set up a database?",
         a="From &pound;395 with us: your website, app, payments and tools connected properly, with a database that is backed up and fast.",
         what="Your website, app, payments and tools connected properly, with a database that stays safe and fast.",
         inc=["Payment, email and map connections", "Database setup and backups", "Keys and security handled for you", "Tested end to end"],
         photo="/assets/cat-api.webp", link=("https://landlordlicencecheck.co.uk/", "See a data check live"),
         faq=[("Which services can you connect?", "Payments such as Stripe, email, maps, public data and most services that offer an API."),
              ("Do you set up backups?", "Yes. Database setup includes backups.")]),
    dict(slug="3d-product-demos", id="3d", name="3D product demos", price="Quoted", amount=None, note="after the free preview",
         q="Can my shop show products in 3D on a phone?",
         a="Yes. We build product views customers can turn, zoom and explore in 3D in the phone's browser, with no app to install. The price is quoted after a free preview.",
         what="Products customers can turn, zoom and explore in 3D on their phone, like our car, cream, book and fashion demos.",
         inc=["Drag to turn, pinch to zoom", "Tap a point and the camera flies to it", "Fast on phones, no app to install", "Linked to a real shop with basket and options"],
         photo="/demos/car/assets/card-night.webp", link=("/demos/", "Open the 3D shop demos"),
         faq=[("Do customers need an app?", "No. The 3D view opens in the phone's normal browser."),
              ("Can I see an example?", "Yes. Our car, skin care, book and fashion demo shops are open to try.")]),
]

PRICES = [
    ("Business website", "&pound;495", "from", "Clear mobile first website, services, photos, enquiry form, map, pages ready for Google, and launch.", "websites"),
    ("Business website Plus", "&pound;795", "from", "More pages, stronger design, galleries and local search pages for growing businesses.", "websites"),
    ("Website with booking and payments", "&pound;995", "from", "Everything above, plus online booking, card payments, customer emails and a simple admin view.", "booking-systems"),
    ("Online shop", "&pound;1,495", "from", "Product pages, basket, secure payment, order emails and stock you control from your phone.", "online-shops"),
    ("Software and dashboard", "&pound;1,495", "from", "Custom system for bookings, jobs, customers or stock, with reports your team can use.", "software-dashboards"),
    ("Mobile app", "&pound;2,995", "", "Customer or staff app with accounts and database, plus help publishing to the app stores.", "mobile-apps"),
    ("API and database setup", "&pound;395", "from", "Database, API connections, payments, email and automation set up and tested end to end.", "api-database"),
    ("AI assistant", "&pound;495", "setup, then &pound;99 a month", "Answers, lead capture, booking and follow-up, trained on your services, prices and opening hours.", "ai-assistant"),
    ("AI call answering", "&pound;995", "setup, then &pound;149 a month", "Calls answered in your business name, bookings taken and every call summarised to your phone.", "ai-call-centre"),
    ("Care plans", "&pound;49", "a month, from", "Updates, backups, checks and small changes. Plans at &pound;49, &pound;99 and &pound;149 a month.", ""),
]

DEMOS = [
    ("/demos/car/", "/demos/car/assets/card-night.webp", "Car showroom", "Real glTF car, paint colours, wheel, brake and cabin"),
    ("/demos/beauty/", "/demos/beauty/assets/hero-cream.webp", "Cream and face wash shop", "Jar and bottle, zoom to the label and lid"),
    ("/demos/book/", "/demos/book/assets/shop-hero.webp", "Book shop", "A book that opens, spine, edges and first page"),
    ("/demos/fashion/", "/demos/fashion/assets/pexels-11671964.webp", "Fashion shop", "T-shirt in five colours, weave, stitching, label"),
]

STACK = ["TypeScript", "Next.js", "React", "Flutter", "Dart", "Kotlin", "Python", "Node.js", "PostgreSQL", "Prisma", "Drizzle", "Stripe", "PayStation", "Capacitor", "three.js", "Docker", "n8n"]
TOTAL = sum(count(g) for _, _, _, g in GROUPS)
LIVE = sum(count(g, "Live") for _, _, _, g in GROUPS)


def figure_for(s):
    if "shot" in s:
        return f'<figure><div class="shot"><img src="{S}/work/{s["shot"]}.webp" alt="{s["link"][1]}: phone screen" width="320" height="692" loading="lazy"></div></figure>'
    return f'<figure class="photo"><img src="{s["photo"]}" alt="{s["name"]}" width="960" height="720" loading="lazy"></figure>'


def badge(status):
    return f'<span class="badge {"live" if status == "Live" else "wip"}">{status}</span>'


def ring_html():
    items = "".join(f'''<a class="ring-item" href="{u}" style="--i:{i}"><img src="{im}" alt="" width="240" height="240" loading="lazy" decoding="async"><span class="ri-text"><b>{n}</b><span>{c}</span><em>{p} <small>demo price</small></em></span></a>''' for i, (n, c, p, im, u) in enumerate(RING))
    return f'''<div class="ring-wrap" id="ring" data-count="{len(RING)}">
<div class="ring-stage"><div class="ring">{items}</div></div>
<div class="ring-ctl"><button type="button" data-turn="-1" aria-label="Turn left">&larr;</button><p class="ring-now" aria-live="polite">Drag or swipe to turn. Tap the front item to open its shop.</p><button type="button" data-turn="1" aria-label="Turn right">&rarr;</button></div>
</div>'''


# ---------- home ----------
def home():
    first = PRODUCTS[0]
    side = lambda items, start: "".join(
        f'<button type="button" data-pick="{start + i}" aria-pressed="{"true" if start + i == 0 else "false"}"><b>{n}</b><span>{d}</span></button>'
        for i, (k, n, d, u) in enumerate(items))
    picks = "".join(f'<button type="button" data-pick="{i}" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>' for i, (k, n, d, u) in enumerate(PRODUCTS))
    prod_json = escape(json.dumps([{"img": f"{S}/work/{k}.webp", "name": n, "url": u} for k, n, d, u in PRODUCTS]), quote=True)

    tabs, panels = [], []
    for i, s in enumerate(SERVICES):
        sel = "true" if i == 0 else "false"
        tabs.append(f'<button type="button" role="tab" id="t-{s["id"]}" aria-controls="p-{s["id"]}" aria-selected="{sel}" tabindex="{0 if i == 0 else -1}">{s["name"]}</button>')
        lis = "".join(f"<li>{x}</li>" for x in s["inc"][:3])
        panels.append(f'''<div class="panel" role="tabpanel" id="p-{s["id"]}" aria-labelledby="t-{s["id"]}">
<div><h3>{s["name"]}</h3><p class="what">{s["what"]}</p>
<p class="price"><b>{s["price"]}</b><span>{s["note"]}</span></p><ul>{lis}</ul>
<div class="acts"><a class="btn" href="{mailto("Free preview: " + s["name"])}">Ask for a free preview <span class="arr" aria-hidden="true">&rarr;</span></a><a class="textlink" href="/services/{s["slug"]}/">Prices, examples and questions</a><a class="textlink" href="{s["link"][0]}">{s["link"][1]}</a></div></div>
{figure_for(s)}</div>''')

    tiles = [("w1 wide", "", 0), ("w2", "sage", 1), ("w3", "dark", 2), ("w4", "", 3), ("w5 wide", "dark", 4), ("w6", "sage", 5)]
    work = "".join(f'''<a class="rise {cls}" href="{PRODUCTS[i][3]}" rel="noopener"><div class="tile {tone}"><img src="{S}/work/{PRODUCTS[i][0]}.webp" alt="{PRODUCTS[i][1]} on a phone" width="320" height="492" loading="lazy"></div><div class="cap"><b>{PRODUCTS[i][1]}</b><span>{PRODUCTS[i][2]}</span></div></a>''' for cls, tone, i in tiles)

    groups = []
    for key, name, line, g in GROUPS:
        feat = [r for _, rows in g for r in rows if r[2] and r[3] == "Live"][:5]
        lis = "".join(f'<li><a href="{r[2]}" rel="noopener">{r[0]}</a><span>{r[1]}</span></li>' for r in feat)
        groups.append(f'''<div class="pgroup rise"><h3>{name}</h3><p class="pcount"><b>{count(g, "Live")}</b> live <span>&middot;</span> <b>{count(g, "In progress")}</b> in progress</p><p>{line}</p><ul>{lis}</ul><a class="textlink" href="/projects/#{key}">All {name} projects</a></div>''')

    board = "".join(f'<a href="{u}"><img src="{im}" alt="" width="96" height="96" loading="lazy"><div><b>{n}</b><span>{d}</span></div><em>Open in 3D</em></a>' for u, im, n, d in DEMOS)
    rows = "".join(f'<div><b>{n}</b><span class="amt">{a}<small>{s}</small></span><p>{d}{f" <a href=/services/{sl}/>Details</a>" if sl else ""}</p></div>' for n, a, s, d, sl in PRICES)
    home_ld = ld({"@context": "https://schema.org", "@graph": [
        {"@type": "ProfessionalService", "@id": SITE + "/#service", "name": "Ruhul Amin", "url": SITE + "/", "image": SITE + "/og-founder.jpg",
         "description": "Websites, mobile apps, online shops, booking systems, AI assistants, AI call answering and software for UK businesses.",
         "email": EMAIL, "areaServed": "GB", "priceRange": "£395 to £2,995", "founder": {"@id": SITE + "/#ruhul"}, "parentOrganization": {"@id": SITE + "/#org"}},
        PERSON, ORG]})

    return head("Ruhul Amin: websites, apps and AI for UK businesses",
                "Websites, apps, online shops, booking, AI assistants and software for UK businesses. See a free working preview on your phone first.", "/", home_ld) + f"""
<main id="main">
<section class="hero"><div class="frame">
<h1 class="rise">Websites, apps and AI</h1>
<p class="hook rise" style="--d:80ms">See it working on your phone <mark>before you pay anything.</mark></p>
<p class="sub rise" style="--d:140ms">For UK salons, trades, clinics, shops and start-ups. We design it, build it, launch it and look after it.</p>
<div class="cta rise" style="--d:200ms"><a class="btn" href="{mailto('Free preview for my business')}">Ask for my free preview <span class="arr" aria-hidden="true">&rarr;</span></a><small>Reply the same working day, Monday to Friday.</small></div>
<div class="stage" aria-label="Our own live products on a phone you can turn">
<div class="side l">{side(PRODUCTS[:3], 0)}</div>
<div><div class="phone3d" id="phone3d" data-src="{S}/phone3d.js?v={V}" data-products="{prod_json}">
<div class="poster"><img src="{S}/work/{first[0]}.webp" alt="{first[1]} on a phone" width="320" height="692" fetchpriority="high"></div></div>
<div class="picks">{picks}</div>
<p class="nowshowing" aria-live="polite">Our own live product: <a href="{first[3]}" rel="noopener">{first[1]}</a>. Drag to turn the phone.</p></div>
<div class="side r">{side(PRODUCTS[3:], 3)}</div>
</div>
</div></section>

<section class="block" id="services"><div class="frame">
<div class="head-row"><h2 class="rise">What we build</h2><p class="rise" style="--d:80ms">Pick what your business needs. Each one shows a real example you can open today and what it costs, agreed in writing before we build. <a class="textlink" href="/services/">All services</a></p></div>
<div class="picker rise" style="--d:120ms"><div class="tabs" role="tablist" aria-label="What we build">{''.join(tabs)}</div>
{''.join(panels)}</div>
</div></section>

<section class="block" id="projects"><div class="frame">
<div class="head-row"><h2 class="rise">{TOTAL} projects, three regions</h2><p class="rise" style="--d:80ms">Everything we run, with its real status. {LIVE} are live today; the rest are still being built. Every link goes to the live site.</p></div>
<div class="pgroups">{''.join(groups)}</div>
<p style="margin-top:28px"><a class="btn ink" href="/projects/">See every project <span class="arr" aria-hidden="true">&rarr;</span></a></p>
</div></section>

<section class="block" id="work"><div class="frame">
<div class="head-row"><h2 class="rise">Our live products</h2><p class="rise" style="--d:80ms">Not mock-ups. These are our own UK products, open to the public today, built by the same team and on the same stack we use for your work.</p></div>
<div class="work">{work}</div>
</div></section>

<section class="field-black" id="demos"><div class="frame">
<div class="head-row"><h2 class="rise">Turn the shop in your hand</h2><p class="rise" style="--d:80ms">Eight items from our four demo shops, set in a ring. Drag or swipe to turn it, tap the front item to open its shop, then turn the product itself in 3D.</p></div>
{ring_html()}
<div class="board" style="margin-top:28px">{board}</div>
</div></section>

<section class="block" id="how"><div class="frame">
<h2 class="vh">How it works</h2>
<div class="stairs">
<div class="st rise"><p>First, you email us.</p><p>A few lines about your business is enough. Screenshots of sites you like help.</p></div>
<div class="st rise"><p>Then we build a free preview.</p><p>Pages, features and one charge are agreed in writing, then we build it. You pay nothing to start.</p></div>
<div class="st rise"><p>You click it on your phone.</p><p>Every page and button. Tell us what to change and we change it before launch.</p></div>
<div class="st rise"><p><span>We launch, then you pay.</span></p><p>We test it with you, put it live, and the agreed charge is due when the build is complete.</p></div>
</div>
</div></section>

<section class="field-sage" id="prices"><div class="frame">
<div class="head-row"><h2 class="rise">Starting charges</h2><p class="rise" style="--d:80ms">Fixed and agreed in writing before we build. No VAT is charged. The preview is free.</p></div>
<div class="rows rise" style="--d:120ms">{rows}</div>
<p class="after-rows">Bigger builds are quoted before we start. Third party costs, such as a domain, app store fees or call minutes, are agreed with you first and charged at cost. If paying in one go is hard, talk to us about a plan.</p>
</div></section>

<section class="block" id="about"><div class="frame">
<h2 class="vh">About Ruhul Amin</h2>
<div class="about">
<div class="facts"><div><b>Company</b>JAGAT IT UK LTD, registered in England and Wales</div><div><b>Also runs</b>Jagat IT in Bangladesh</div><div><b>Reply</b>Same working day, Mon to Fri</div><div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
<div><p class="bio rise"><img src="/assets/founder-main.webp" alt="Ruhul Amin" width="700" height="894" loading="lazy">Ruhul Amin founded JAGAT IT UK LTD. He builds websites, apps and AI systems for UK businesses, and runs live products of his own.</p>
<p class="biotext rise">The same team runs {LIVE} live sites in the UK, Bangladesh and the Middle East: property and vehicle checks, exam practice, job boards and marketplaces. Every method is tested on real customers first. Straight talk, one agreed charge, and you see the work on your phone before you pay. <a class="textlink" href="/about/">More about Ruhul Amin</a></p></div>
</div>
</div></section>

<div class="strip shutter" aria-hidden="true"><img src="/assets/hero-6248959.webp" alt="" width="780" height="521" loading="lazy"><img src="/assets/hero-10376233.webp" alt="" width="780" height="520" loading="lazy"><img src="/assets/hero-7289720.webp" alt="" width="780" height="520" loading="lazy"></div>
<section class="field-orange" id="start"><div class="frame">
<div><h2>Tell us what your business needs.</h2><p class="say" style="margin-top:18px">We build a free preview and send you the link. You decide after you have clicked through it.</p>
<p style="margin-top:28px"><a class="btn ink" href="{mailto('Free preview for my business')}">Ask for my free preview <span class="arr" aria-hidden="true">&rarr;</span></a></p><p style="margin-top:14px">Or write to <a class="textlink" href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div class="who"><img src="/assets/founder-avatar.jpg" alt="Ruhul Amin" width="160" height="200" loading="lazy"><p><b>Ruhul Amin</b>reads every email</p></div>
</div></section>
</main>
<script type="importmap">{{"imports":{{"three":"/demos/vendor/three.module.min.js","three/addons/":"/demos/vendor/addons/"}}}}</script>
""" + foot()


# ---------- shared bits for inner pages ----------
def page(path, title, desc, h1, intro, body, extra="", robots=""):
    return head(title, desc, path, extra, robots) + f"""<main id="main" class="page"><div class="frame">
<h1 class="rise">{h1}</h1>
<p class="intro rise" style="--d:80ms">{intro}</p>
{body}
</div></main>
""" + foot()


COMPANY = "JAGAT IT UK LTD, registered in England and Wales, company number 17474995, registered office 164 High Street, London Colney, St Albans, Hertfordshire, AL2 1QF. ICO registration ZC257468."


def sec(h, *ps):
    return f'<section class="rise"><h2>{h}</h2><div>' + "".join(f"<p>{p}</p>" for p in ps) + "</div></section>"


def preview_box(subject, line="See it working on your phone before you pay anything."):
    return f'''<div class="endcta rise"><p class="hook"><mark>{line}</mark></p><p>Email a few lines about your business. We build a free preview and send you the link, and you decide after you have clicked through it.</p><p><a class="btn" href="{mailto(subject)}">Ask for my free preview <span class="arr" aria-hidden="true">&rarr;</span></a></p><p class="small">Or write to <a class="textlink" href="mailto:{EMAIL}">{EMAIL}</a>. Reply the same working day, Monday to Friday.</p></div>'''


def faq_html(items):
    return '<div class="faq">' + "".join(f'<details class="rise"><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + "</div>"


def faq_ld(items):
    clean = lambda t: t.replace("&pound;", "£").replace("&amp;", "&")
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": clean(q), "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in items]}


# ---------- services ----------
def service_page(s):
    path = f"/services/{s['slug']}/"
    items = [(s["q"], s["a"])] + s["faq"] + SHARED_FAQ
    lis = "".join(f"<li>{x}</li>" for x in s["inc"])
    svc = {"@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["what"], "url": SITE + path,
           "provider": {"@id": SITE + "/#org"}, "areaServed": "GB"}
    if s["amount"]:
        svc["offers"] = {"@type": "Offer", "priceCurrency": "GBP", "price": str(s["amount"]),
                         "priceSpecification": {"@type": "PriceSpecification", "price": s["amount"], "minPrice": s["amount"], "priceCurrency": "GBP", "valueAddedTaxIncluded": False}}
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "/services/"},
        {"@type": "ListItem", "position": 3, "name": s["name"], "item": SITE + path}]}
    extra = ld({"@context": "https://schema.org", "@graph": [svc, faq_ld(items), crumbs, ORG]})
    others = "".join(f'<a href="/services/{o["slug"]}/">{o["name"]}</a>' for o in SERVICES if o is not s)
    body = f"""<div class="svc">
<div class="svc-main">
<p class="price"><b>{s["price"]}</b><span>{s["note"]}</span></p>
<div class="prose">
<section class="rise"><h2>What you get</h2><div><ul class="ticks">{lis}</ul></div></section>
<section class="rise"><h2>A real example</h2><div><p>{s["what"]}</p><p><a class="textlink" href="{s["link"][0]}">{s["link"][1]}</a></p></div></section>
<section class="rise"><h2>How it works</h2><div><p>You email a few lines about your business. We agree the pages, features and one charge in writing, then build a free preview. You click through it on your phone and tell us what to change. We launch it, and the agreed charge is due when the build is complete.</p></div></section>
</div>
<h2 class="faqh rise">Questions people ask</h2>
{faq_html(items)}
</div>
<aside class="svc-side">{figure_for(s)}</aside>
</div>
{preview_box("Free preview: " + s["name"])}
<nav class="more" aria-label="Other services"><b>Other services</b>{others}</nav>"""
    return page(path, f"{s['q']} | {s['name']}, Ruhul Amin", f"{s['a'].replace('&pound;', '£')}"[:155], s["q"], s["a"], body, extra)


def services_index():
    rows = "".join(f'<a class="svcrow rise" href="/services/{s["slug"]}/"><b>{s["name"]}</b><span>{s["q"]}</span><em>{s["price"]} <small>{s["note"]}</small></em></a>' for s in SERVICES)
    extra = ld({"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/services/{s['slug']}/", "name": s["name"]} for i, s in enumerate(SERVICES)]})
    body = f'<div class="svclist">{rows}</div>{preview_box("Free preview for my business")}'
    return page("/services/", "Services and prices: websites, apps, shops, AI, Ruhul Amin",
                "What we build for UK businesses and what it costs: websites from £495, booking from £995, shops from £1,495, apps £2,995, AI assistant and AI call answering.",
                "What we build, and what it costs", "Nine things we build for UK businesses. Every one starts with a free preview you can click on your phone.", body, extra)


# ---------- projects ----------
def projects():
    parts, items = [], []
    for key, name, line, g in GROUPS:
        subs = ""
        for sub, rows in g:
            lis = ""
            for n, d, u, st, stack, repo in rows:
                title = f'<a href="{u}" rel="noopener">{n}</a>' if u else n
                host = f'<span class="host">{u.split("//")[1].rstrip("/")}</span>' if u else '<span class="host">not public yet</span>'
                lis += f'<li class="proj"><div class="pt">{title}{badge(st)}</div><p>{d}</p><p class="meta">{host}<span>{stack}</span></p></li>'
                if u:
                    items.append({"@type": "ListItem", "position": len(items) + 1, "url": u, "name": n})
            subs += f'<div class="psub rise"><h3>{sub}</h3><ul>{lis}</ul></div>'
        parts.append(f'''<section class="pregion" id="{key}"><div class="pr-head"><h2>{name}</h2><p class="pcount"><b>{count(g, "Live")}</b> live <span>&middot;</span> <b>{count(g, "In progress")}</b> in progress</p><p>{line}</p></div>{subs}</section>''')
    jump = "".join(f'<a href="#{k}">{n} <small>{count(g)}</small></a>' for k, n, _, g in GROUPS)
    extra = ld({"@context": "https://schema.org", "@graph": [{"@type": "ItemList", "name": "Projects by Ruhul Amin and JAGAT IT UK LTD", "itemListElement": items}, PERSON, ORG]})
    body = f'''<nav class="jump rise" aria-label="Regions">{jump}</nav>
<p class="checked rise">Status checked on {CHECKED}: "Live" means the site answered and is open to the public; "In progress" means it is still being built or is not taking customers yet.</p>
{"".join(parts)}
{preview_box("Free preview for my business", "Want one like these for your business?")}'''
    return page("/projects/", "Projects: UK, Bangladesh and Middle East, Ruhul Amin",
                f"{TOTAL} projects by Ruhul Amin and JAGAT IT UK LTD: UK property, vehicle and exam sites, Bangladesh marketplaces and Gulf websites, with live status and stack.",
                "Every project, with its real status", f"{TOTAL} projects in three regions, {LIVE} of them live today. Each name links to the live site.", body, extra)


# ---------- about ----------
def about():
    stack = "".join(f"<li>{t}</li>" for t in STACK)
    regions = "".join(f'<li><a href="/projects/#{k}">{n}</a>: {count(g, "Live")} live, {count(g, "In progress")} in progress</li>' for k, n, _, g in GROUPS)
    extra = ld({"@context": "https://schema.org", "@graph": [dict(PERSON, description="Founder of JAGAT IT UK LTD. Builds websites, apps and AI systems for UK businesses and runs live products in the UK, Bangladesh and the Middle East."),
                                                             ORG, {"@type": "ProfilePage", "url": SITE + "/about/", "mainEntity": {"@id": SITE + "/#ruhul"}}]})
    body = f'''<div class="aboutpage">
<img class="portrait rise" src="/assets/founder-main.webp" alt="Ruhul Amin" width="700" height="894">
<div class="prose">
{sec("What I do", "I build websites, mobile apps, online shops, booking systems, AI assistants and software for UK businesses, and I run live products of my own with the same team.", "Every method we sell is tested on our own sites first. If our own sites did not work properly, we would not ask you to trust us with yours.")}
{sec("My companies", "JAGAT IT UK LTD, registered in England and Wales, is the UK company. Ruhul Amin is one of its trading names.", "Jagat IT is the Bangladesh business: marketplaces and services in Bangla, paid in taka through PayStation.")}
<section class="rise"><h2>What we run</h2><div><p>{TOTAL} projects, {LIVE} live today:</p><ul class="ticks">{regions}</ul><p><a class="textlink" href="/projects/">See every project with its status</a></p></div></section>
{sec("How I work", "Straight talk, one charge agreed in writing, and a free preview you click on your phone before you pay. The charge is due when the build is complete.")}
<section class="rise"><h2>Tools I build with</h2><div><ul class="chipsline">{stack}</ul><p>The code lives on <a class="textlink" href="{GITHUB}" rel="noopener">GitHub, JAGAT-IT-UK-LTD</a>.</p></div></section>
{sec("Languages", "English and Bangla. Our sites also run in Arabic and Urdu where the customers need it.")}
<section class="rise"><h2>Find me</h2><div><p><a class="textlink" href="mailto:{EMAIL}">{EMAIL}</a>, reply the same working day, Monday to Friday.</p><p><a class="textlink" href="https://gb.jagatitlimited.com/" rel="noopener">Jagat IT UK</a> &nbsp; <a class="textlink" href="https://jagatitlimited.com/" rel="noopener">Jagat IT</a> &nbsp; <a class="textlink" href="https://geo.jagatitlimited.com/" rel="noopener">Jagat GEO</a> &nbsp; <a class="textlink" href="{GITHUB}" rel="noopener">GitHub</a></p></div></section>
</div></div>
{preview_box("Free preview for my business")}'''
    return page("/about/", "About Ruhul Amin, founder of JAGAT IT UK LTD",
                "Ruhul Amin, founder of JAGAT IT UK LTD: websites, apps and AI for UK businesses, and live products in the UK, Bangladesh and the Middle East.",
                "About Ruhul Amin", f"Founder of JAGAT IT UK LTD. I build websites, apps and AI for UK businesses, and run {LIVE} live sites in the UK, Bangladesh and the Middle East.", body, extra)


def contact():
    body = f"""<div class="contactcard rise"><p class="status"><span class="dot" aria-hidden="true"></span>Taking new projects now</p><p class="big"><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>Reply the same working day, Monday to Friday, UK time, with a clear plan and a fixed price.</p><p><a class="btn" href="{mailto('Free preview for my business')}">Email us for a free preview <span class="arr" aria-hidden="true">&rarr;</span></a></p></div>
<div class="prose">
{sec("What to include", "What you want built, and what it should do for your customers.", "Which tools you use now, for example email, spreadsheets or a booking system.", "A site or app you like, and what a good result looks like for you. Plain words and a screenshot are enough.")}
<section class="rise"><h2>Or write it here</h2><div><form class="form" id="brief" action="mailto:{EMAIL}" method="post" enctype="text/plain">
<label>Your name<input name="name" autocomplete="name" required></label>
<label>Your email<input name="email" type="email" autocomplete="email" required></label>
<label>What do you need<select name="need">{''.join(f'<option>{s["name"]}</option>' for s in SERVICES)}<option>Not sure yet</option></select></label>
<label>Tell us about your business<textarea name="message" required></textarea></label>
<small>We use this only to reply. Pressing the button opens your email app with your words filled in. Nothing is sent until you press send there.</small>
<button class="btn" type="submit">Open in my email app <span class="arr" aria-hidden="true">&rarr;</span></button>
</form></div></section>
</div>
<p class="company rise">{COMPANY}</p>"""
    extra = ld({"@context": "https://schema.org", "@graph": [{"@type": "ContactPage", "url": SITE + "/contact/", "mainEntity": {"@id": SITE + "/#ruhul"}}, PERSON, ORG]})
    return page("/contact/", "Contact Ruhul Amin: free preview of your website or app", "Email info@adminruhulamin.co.uk for a free preview of your website, app or AI system. Reply the same working day.", "Start with a free preview",
                "Email a few lines about your business, or ask for a short call. Every email is read and answered the same working day.", body, extra)


def privacy():
    body = f"""<div class="prose">
{sec("Who we are", f"This site is run by {COMPANY} We are the controller of your personal data. Questions about this notice go to <a class='textlink' href='mailto:{EMAIL}'>{EMAIL}</a>.")}
{sec("What we collect", "If you email us, we keep your message and email address so we can reply and do the work we agree. We do not sell your details, and we do not add you to a mailing list.")}
{sec("Cookies and analytics", "This site uses Google Analytics only if you accept on the cookie banner. If you reject, no analytics cookies are set. The choice itself is stored on your device so it does not ask every visit, and you can change it with the Cookie settings link on this page.")}
{sec("How long we keep it", "Emails are kept while we work together and for normal business records after that. Ask any time and we will delete what we no longer need to keep.")}
{sec("Your rights", "You can ask what we hold about you, ask for a copy, or ask us to correct or delete it, by emailing the address above. You can complain to the Information Commissioner's Office at ico.org.uk.")}
{sec("Your cookie choice", "Analytics loads only after you accept. You can withdraw consent at any time: <a class='textlink' href='#' data-cookie-settings>Cookie settings</a>.", "Notice updated 17 December 2026.")}
</div>"""
    return page("/privacy/", "Privacy notice, Ruhul Amin", "How Ruhul Amin, a trading name of JAGAT IT UK LTD, handles your personal data.", "Privacy notice",
                "What we collect when you contact us, why, and what you can ask us to do with it.", body)


def terms():
    body = f"""<div class="prose">
{sec("Who you deal with", f"Ruhul Amin is a trading name of {COMPANY} Email <a class='textlink' href='mailto:{EMAIL}'>{EMAIL}</a>.")}
{sec("Free preview first", "The preview is free and carries no obligation. You see the work before you pay anything. We build the preview, you check it and tell us what to change, then you decide whether to go ahead.")}
{sec("Fixed price first", "Work starts only after a clear plan and a fixed price are agreed in writing. If the scope grows, the extra is priced and agreed before it is done. No VAT is charged.")}
{sec("Payment", "Payment terms are stated in the agreed plan, normally by bank transfer or card link, and the charge is due when the agreed build is complete. No work is billed that was not agreed. Monthly AI services can be cancelled with 30 days notice.")}
{sec("What you get", "The system described in the plan, tested with you, plus simple handover notes. Your data and accounts stay yours, and access you give us can be removed at any time. Ownership of the finished work transfers on payment.")}
{sec("Fair limits", "We take care to build reliable systems and we fix faults in what we built. We cannot promise results that depend on third party services, your market, or decisions outside the agreed work. English law applies.")}
</div>"""
    return page("/terms/", "Terms of work, Ruhul Amin", "Plain terms for websites, apps, AI and software built by Ruhul Amin, a trading name of JAGAT IT UK LTD.", "Terms of work",
                "Plain terms for websites, apps, AI and software work agreed by email.", body)


def sources():
    photos = [("6248959", "", "Business dashboard on a laptop"), ("10376233", "", "Business owner reviewing documents"), ("7289720", "", "Online seller packing orders"),
              ("7689734", "Jep Gambardella", "Call centre team with headsets"), ("442150", "Field Engineer", "Network cables and server rack")]
    plist = "".join(f'<p><a class="textlink" href="https://www.pexels.com/photo/{i}/" rel="noopener">Pexels photo {i}</a>{" by " + b if b else ""}: {d}.</p>' for i, b, d in photos)
    body = f"""<div class="prose">
{sec("Product screens", "The phone screens on this site are screenshots of our own live products, taken on 17 December 2026: Landlord Licence Check, SponsorJobUK, Life in the UK Mock Tests, SERU Mock Test, TutorJagat UK and Jagat GEO.")}
{sec("Project list", f"The project list on /projects/ was read from each project's own repository notes on GitHub and each live address was checked on {CHECKED}.")}
<section class="rise"><h2>Photographs</h2><div>{plist}<p>Used under the Pexels licence. They show the kind of work described, they are not pictures of clients. Photographs of the founder are our own.</p></div></section>
{sec("3D models", "The car is the Khronos glTF Sample Assets Car Concept, copyright 2024 Darmstadt Graphics Group GmbH, model and textures by Eric Chadwick, used under <a class='textlink' href='https://creativecommons.org/licenses/by/4.0/' rel='noopener'>Creative Commons Attribution 4.0</a>, compressed for the web. The phone on the home page, the cream jar, face wash bottle, book and t-shirt are real-time 3D models built in code by us. Demo photographs come from Pexels, credited on each demo page.")}
{sec("Software and type", "three.js, MIT licence. Schibsted Grotesk, SIL Open Font License, served from this site.")}
</div>"""
    return page("/sources/", "Sources, Ruhul Amin", "Where the pictures, 3D models, project facts and type on this site come from.", "Sources",
                "Where every picture, model, fact and typeface on this site comes from.", body)


def demos():
    cards = "".join(f'<a class="rise" href="{u}"><img src="{im}" alt="" width="96" height="96" loading="lazy"><div><b>{n}</b><span>{d}</span></div><em>Open in 3D</em></a>' for u, im, n, d in DEMOS)
    body = f"""<div class="field-black" style="margin-top:clamp(40px,5vw,72px);padding:clamp(16px,2vw,24px)">{ring_html()}<div class="board" style="margin-top:20px">{cards}</div></div>
<div class="prose">
{sec("What each demo does", "Every demo works like a real shop: search, filter, tap a product, choose options and quantity, add to the bag and see the total. No payment is taken in demos.", "Drag to turn the product all the way round, pinch or tap plus to zoom right in, and tap a point so the camera flies to that detail.")}
{sec("A shop like this for you", f'We build your preview free first, then agree one charge. <a class="textlink" href="/services/3d-product-demos/">How 3D product views work</a>.')}
</div>
{preview_box("Free preview: 3D product demo")}"""
    return page("/demos/", "3D shop demos you can turn, Ruhul Amin", "Four real-time 3D shop demos: car, cream and face wash, book and fashion. Drag, zoom, tap.", "Real 3D shops you can turn",
                "Four live demo shops, real 3D in your browser, no video. Turn the ring, open a shop, then turn the product with your finger.", body)


def notfound():
    return head("Page not found, Ruhul Amin", "This page does not exist.", "/404.html", robots="noindex") + f"""<main id="main" class="page"><div class="frame">
<h1>This page is not here</h1>
<p class="intro">The link may be old. Everything we build, and what it costs, is on the home page.</p>
<p style="margin-top:28px"><a class="btn" href="/">Go to the home page <span class="arr" aria-hidden="true">&rarr;</span></a></p>
<p style="margin-top:20px"><a class="textlink" href="/services/">Services</a> &nbsp; <a class="textlink" href="/projects/">Projects</a> &nbsp; <a class="textlink" href="/contact/">Contact</a></p>
</div></main>
""" + foot()


def redirect(to):
    return f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><title>Moved</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{to}">
<meta http-equiv="refresh" content="0; url={to}"><script>location.replace({to!r} + location.hash)</script>
</head><body><p><a href="{to}">This page has moved to {SITE}{to}</a></p></body></html>
"""


# ---------- machine files ----------
SITEMAP_PATHS = ["/", "/services/"] + [f"/services/{s['slug']}/" for s in SERVICES] + ["/projects/", "/about/", "/contact/", "/privacy/", "/terms/", "/sources/",
                                                                                        "/demos/", "/demos/car/", "/demos/beauty/", "/demos/book/", "/demos/fashion/"]


def sitemap():
    urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod></url>\n" for p in SITEMAP_PATHS)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'


def llms():
    t = lambda x: x.replace("&pound;", "£").replace("&middot;", "·").replace("&amp;", "&")
    out = ["# Ruhul Amin (adminruhulamin.co.uk)", "",
           "> Websites, mobile apps, online shops, booking systems, AI assistants, AI call answering, software and API work for UK businesses, by Ruhul Amin, a trading name of JAGAT IT UK LTD. Every build starts with a free preview the customer clicks on their phone; one charge is agreed in writing and is due when the build is complete. No VAT is charged.", "",
           f"Contact: {EMAIL} (reply the same working day, Monday to Friday, UK time). Company details: {SITE}/contact/", "",
           "## Services and prices"]
    for s in SERVICES:
        out.append(f"- [{s['name']}]({SITE}/services/{s['slug']}/): {t(s['a'])}")
    out += ["- Care plans: from £49 a month (plans at £49, £99 and £149): updates, backups, checks and small changes.", "",
            "## About", f"- [About Ruhul Amin]({SITE}/about/): founder of JAGAT IT UK LTD (UK) and Jagat IT (Bangladesh).",
            f"- [3D shop demos]({SITE}/demos/): car, skin care, book and fashion shops in real-time 3D.", "",
            f"## Projects ({TOTAL}, {LIVE} live, status checked {CHECKED})"]
    for key, name, line, g in GROUPS:
        out.append(f"### {name}")
        for sub, rows in g:
            for n, d, u, st, stack, repo in rows:
                out.append(f"- {'[' + n + '](' + u + ')' if u else n}: {d}. {st}. Stack: {stack}.")
    out += ["", "## Pages", f"- [Projects]({SITE}/projects/)", f"- [Services]({SITE}/services/)", f"- [Contact]({SITE}/contact/)", f"- [Terms]({SITE}/terms/)", f"- [Privacy]({SITE}/privacy/)", ""]
    return "\n".join(out)


def write(rel, text):
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print("wrote", rel)


if __name__ == "__main__":
    write("index.html", home())
    write("services/index.html", services_index())
    for s in SERVICES:
        write(f"services/{s['slug']}/index.html", service_page(s))
    write("projects/index.html", projects())
    write("about/index.html", about())
    write("contact/index.html", contact())
    write("privacy/index.html", privacy())
    write("terms/index.html", terms())
    write("sources/index.html", sources())
    write("demos/index.html", demos())
    write("404.html", notfound())
    for rel, to in [("", "/"), ("contact/", "/contact/"), ("privacy/", "/privacy/"), ("terms/", "/terms/"), ("sources/", "/sources/"), ("demos/", "/demos/")]:
        write(f"preview/{rel}index.html", redirect(to))
    write("sitemap.xml", sitemap())
    write("llms.txt", llms())
    write(f"{INDEXNOW_TOKEN}.txt", INDEXNOW_TOKEN)
