#!/usr/bin/env python3
"""Builds the adminruhulamin.co.uk pages (design approved by R, 17 Dec 2026) into
preview/adminruhulamin.co.uk/. Static pages, one shared header and footer.
Run from the repo root:
    python3 scripts/gen-adminruhulamin.py
Shared files live in /static/ (site.css, site.js, phone3d.js, car3d.js, fonts, work screenshots).
Bump V whenever a file in /static/ changes: Cloudflare keeps .css and .js for 7 days.
The 3D demo pages under /demos/<name>/ and /dua-audio/ are hand-made and not generated here.
/preview/* are redirect pages kept for links R and the Manager already have.
"""
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent / "preview" / "adminruhulamin.co.uk"
SITE = "https://adminruhulamin.co.uk"
S = "/static"  # shared files
P = ""  # path prefix (was "/preview" while R judged the design)
EMAIL = "info@adminruhulamin.co.uk"
V = "20261217live1"  # bump when site.css or a script changes: Cloudflare keeps .js and .css for 7 days
BODY = "Hi Ruhul,\n\nMy business:\nWhat I need built:\nA website or app I like:\nBest way to reach me:\n"


def mailto(subject: str) -> str:
    return f"mailto:{EMAIL}?subject={quote(subject)}&body={quote(BODY)}"


NAV = [("Services", f"{P}/#services"), ("Work", f"{P}/#work"), ("3D shops", f"{P}/demos/"), ("Prices", f"{P}/#prices"), ("Contact", f"{P}/contact/")]


def head(title: str, desc: str, path: str, extra: str = "") -> str:
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en-GB" class="no-js"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg?v={V}" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v={V}">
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
<a class="word" href="{P}/"><img src="/favicon.svg?v={V}" alt="" width="32" height="32">Ruhul Amin</a>
<nav aria-label="Main">{''.join(f'<a href="{h}"' + (' aria-current="page"' if h.rstrip("/").endswith(path.rstrip("/")) and path not in ("/", "") else '') + f'>{n}</a>' for n, h in NAV)}</nav>
<a class="btn" href="{mailto('Free preview for my business')}">Free preview</a>
</div></header>
"""


WORDMARK = """<svg viewBox="0 0 1000 176" role="img" aria-label="Ruhul Amin"><text x="0" y="150" font-family="Schibsted Grotesk, Arial, sans-serif" font-weight="800" font-size="200" letter-spacing="-8" textLength="1000" lengthAdjust="spacingAndGlyphs">Ruhul Amin</text></svg>"""


def foot() -> str:
    return f"""<footer class="site"><div class="frame">
<div class="cols">
<div><b>Pages</b><a href="{P}/contact/">Contact</a><a href="{P}/privacy/">Privacy</a><a href="{P}/terms/">Terms</a><a href="{P}/sources/">Sources</a></div>
<div><b>See it working</b><a href="{P}/demos/">3D shop demos</a><a href="{P}/#work">Live products</a><a href="{P}/#prices">Prices</a></div>
<div><b>Elsewhere</b><a href="https://github.com/JAGAT-IT-UK-LTD" rel="noopener">GitHub</a><a href="https://jagatitlimited.com" rel="noopener">jagatitlimited.com</a></div>
<div><b>Write to us</b><a href="mailto:{EMAIL}">{EMAIL}</a><p>Reply the same working day, Monday to Friday.</p></div>
</div>
<div class="mark">{WORDMARK}</div>
<p class="legal">Ruhul Amin is a trading name of JAGAT IT UK LTD.</p>
</div></footer>
<script src="{S}/site.js?v={V}" defer></script>
<script src="/ga-consent.js" data-ga="G-CKCB9RMVHW" defer></script>
</body></html>
"""


# ---------- home ----------
PRODUCTS = [
    ("landlord", "Landlord Licence Check", "Postcode check, locked report, card payment", "https://landlordlicencecheck.co.uk/", "landlordlicencecheck.co.uk"),
    ("sponsorjob", "SponsorJobUK", "Visa sponsor jobs, checked every day", "https://sponsorjobuk.com/", "sponsorjobuk.com"),
    ("lifeuk", "Life in the UK Mock Tests", "Exam practice in three languages", "https://lifeintheukmocktests.co.uk/", "lifeintheukmocktests.co.uk"),
    ("seru", "SERU Mock Test", "Driver exam practice with accounts", "https://serumocktestonline.co.uk/", "serumocktestonline.co.uk"),
    ("tutorjagat", "TutorJagat UK", "Tutor matching with number protection", "https://tutorjagat.co.uk/", "tutorjagat.co.uk"),
    ("geo", "Jagat GEO", "Get found in AI search, audit and plans", "https://geo.jagatitlimited.com/", "geo.jagatitlimited.com"),
]

SERVICES = [
    dict(id="websites", name="Websites", what="A clear website that sells your service, built phone first so customers can call, book and trust you in seconds.",
         inc=["Home, services, contact and legal pages", "Real photos, fast loading, ready for Google", "Call and WhatsApp buttons that work"],
         price="&pound;495", note="from, after the free preview", shot="landlord", link=("https://landlordlicencecheck.co.uk/", "See a live check website")),
    dict(id="apps", name="Mobile apps", what="A customer or staff app with accounts, notifications and payments, published to the stores with our help.",
         inc=["Accounts, bookings and payments inside", "Store listing and publishing help", "Works with your website and database"],
         price="&pound;2,995", note="after the free preview", shot="seru", link=("https://serumocktestonline.co.uk/", "See a live exam product")),
    dict(id="shops", name="Online shops", what="A shop for your products with basket, secure payment and orders you can manage from your phone.",
         inc=["Product pages with real photos", "Basket, checkout and order emails", "Stock and prices you control"],
         price="&pound;1,495", note="from, after the free preview", photo="/demos/fashion/assets/pexels-11671964.webp", link=("/demos/fashion/", "Turn the fashion shop demo")),
    dict(id="booking", name="Booking systems", what="Customers pick a time and book themselves. You get the diary, reminders and payments in one place.",
         inc=["Online diary with your real hours", "Reminders so people turn up", "Deposits and card payments"],
         price="&pound;995", note="from, after the free preview", shot="tutorjagat", link=("https://tutorjagat.co.uk/", "See live tutor matching")),
    dict(id="assistant", name="AI assistant", what="An assistant trained on your business that answers customer questions on your website and WhatsApp.",
         inc=["Answers from your own prices and services", "Hands over to you when needed", "Setup and training included"],
         price="&pound;495 setup", note="then &pound;99 a month", shot="geo", link=("https://geo.jagatitlimited.com/", "See Jagat GEO live")),
    dict(id="calls", name="AI call centre", what="Calls answered in your business name, bookings taken and messages sent to you, even out of hours.",
         inc=["Greets callers and takes details", "Books appointments into your diary", "Every call summarised to your phone"],
         price="&pound;995 setup", note="then &pound;149 a month", photo="/assets/cat-ai-calls.webp", link=(f"{P}/contact/", "Talk to us about calls")),
    dict(id="software", name="Software and dashboards", what="Custom software for jobs, staff, customers and money, replacing spreadsheets and paper.",
         inc=["Jobs, customers and invoices in one place", "Staff logins with the right access", "Reports you can actually read"],
         price="&pound;1,495", note="from, after the free preview", shot="sponsorjob", link=("https://sponsorjobuk.com/", "See SponsorJobUK live")),
    dict(id="api", name="API and database", what="Your website, app, payments and tools connected properly, with a database that stays safe and fast.",
         inc=["Payment, email and map connections", "Database setup and backups", "Keys and security handled for you"],
         price="&pound;395", note="from, after the free preview", photo="/assets/cat-api.webp", link=("https://landlordlicencecheck.co.uk/", "See a data check live")),
    dict(id="3d", name="3D product demos", what="Products customers can turn, zoom and explore in 3D on their phone, like our car, cream, book and fashion demos.",
         inc=["Drag to turn, pinch to zoom", "Tap a point and the camera flies to it", "Fast on phones, no app to install"],
         price="Quoted", note="after the free preview", photo="/demos/car/assets/card-night.webp", link=(f"{P}/demos/", "Open the 3D shop demos")),
]

PRICES = [
    ("Business website", "&pound;495", "from", "Clear mobile first website, services, photos, enquiry form, map, pages ready for Google, and launch."),
    ("Business website Plus", "&pound;795", "from", "More pages, stronger design, galleries and local search pages for growing businesses."),
    ("Website with booking and payments", "&pound;995", "from", "Everything above, plus online booking, card payments, customer emails and a simple admin view."),
    ("Online shop", "&pound;1,495", "from", "Product pages, basket, secure payment, order emails and stock you control from your phone."),
    ("Software and dashboard", "&pound;1,495", "from", "Custom system for bookings, jobs, customers or stock, with reports your team can use."),
    ("Mobile app", "&pound;2,995", "", "Customer or staff app with accounts and database, plus help publishing to the app stores."),
    ("API and database setup", "&pound;395", "from", "Database, API connections, payments, email and automation set up and tested end to end."),
    ("AI assistant", "&pound;495", "setup, then &pound;99 a month", "Answers, lead capture, booking and follow-up, trained on your services, prices and opening hours."),
    ("AI call answering", "&pound;995", "setup, then &pound;149 a month", "Calls answered in your business name, bookings taken and every call summarised to your phone."),
    ("Care plans", "&pound;49", "a month, from", "Updates, backups, checks and small changes. Plans at &pound;49, &pound;99 and &pound;149 a month."),
]

DEMOS = [
    ("/demos/car/", "/demos/car/assets/card-night.webp", "Car showroom", "Real glTF car, paint colours, wheel, brake and cabin"),
    ("/demos/beauty/", "/demos/beauty/assets/hero-cream.webp", "Cream and face wash shop", "Jar and bottle, zoom to the label and lid"),
    ("/demos/book/", "/demos/book/assets/shop-hero.webp", "Book shop", "A book that opens, spine, edges and first page"),
    ("/demos/fashion/", "/demos/fashion/assets/pexels-11671964.webp", "Fashion shop", "T-shirt in five colours, weave, stitching, label"),
]


def home() -> str:
    first = PRODUCTS[0]
    side = lambda items, start: "".join(
        f'<button type="button" data-pick="{start + i}" aria-pressed="{"true" if start + i == 0 else "false"}"><b>{n}</b><span>{d}</span></button>'
        for i, (k, n, d, u, h) in enumerate(items))
    picks = "".join(f'<button type="button" data-pick="{i}" aria-pressed="{"true" if i == 0 else "false"}">{n}</button>' for i, (k, n, d, u, h) in enumerate(PRODUCTS))
    prod_json = "[" + ",".join(f'{{"img":"{S}/work/{k}.webp","name":"{n}","url":"{u}","host":"{h}"}}' for k, n, d, u, h in PRODUCTS) + "]"

    tabs, panels = [], []
    for i, s in enumerate(SERVICES):
        sel = "true" if i == 0 else "false"
        tabs.append(f'<button type="button" role="tab" id="t-{s["id"]}" aria-controls="p-{s["id"]}" aria-selected="{sel}" tabindex="{0 if i == 0 else -1}">{s["name"]}</button>')
        if "shot" in s:
            fig = f'<figure><div class="shot"><img src="{S}/work/{s["shot"]}.webp" alt="{s["link"][1]}: phone screen" width="320" height="692" loading="lazy"></div></figure>'
        else:
            fig = f'<figure class="photo"><img src="{s["photo"]}" alt="{s["name"]}" width="960" height="720" loading="lazy"></figure>'
        lis = "".join(f"<li>{x}</li>" for x in s["inc"])
        panels.append(f'''<div class="panel" role="tabpanel" id="p-{s["id"]}" aria-labelledby="t-{s["id"]}">
<div><h3>{s["name"]}</h3><p class="what">{s["what"]}</p>
<p class="price"><b>{s["price"]}</b><span>{s["note"]}</span></p><ul>{lis}</ul>
<div class="acts"><a class="btn" href="{mailto("Free preview: " + s["name"])}">Ask for a free preview <span class="arr" aria-hidden="true">&rarr;</span></a><a class="textlink" href="{s["link"][0]}">{s["link"][1]}</a></div></div>
{fig}</div>''')

    tiles = [("w1 wide", "", 0), ("w2", "sage", 1), ("w3", "dark", 2), ("w4", "", 3), ("w5 wide", "dark", 4), ("w6", "sage", 5)]
    work = "".join(f'''<a class="rise {cls}" href="{PRODUCTS[i][3]}" rel="noopener"><div class="tile {tone}"><img src="{S}/work/{PRODUCTS[i][0]}.webp" alt="{PRODUCTS[i][1]} on a phone" width="320" height="492" loading="lazy"></div><div class="cap"><b>{PRODUCTS[i][1]}</b><span>{PRODUCTS[i][2]}</span></div></a>''' for cls, tone, i in tiles)

    board = "".join(f'<a href="{u}"><img src="{im}" alt="" width="96" height="96" loading="lazy"><div><b>{n}</b><span>{d}</span></div><em>Open in 3D</em></a>' for u, im, n, d in DEMOS)
    rows = "".join(f'<div><b>{n}</b><span class="amt">{a}<small>{s}</small></span><p>{d}</p></div>' for n, a, s, d in PRICES)

    ld = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"Ruhul Amin","url":"https://adminruhulamin.co.uk/","description":"Websites, mobile apps, online shops, booking systems, AI assistants and software for UK businesses.","email":"info@adminruhulamin.co.uk","areaServed":"GB","image":"https://adminruhulamin.co.uk/og-founder.jpg","founder":{"@type":"Person","name":"Ruhul Amin"},"parentOrganization":{"@type":"Organization","name":"JAGAT IT UK LTD","url":"https://jagatitlimited.com"},"sameAs":["https://github.com/JAGAT-IT-UK-LTD","https://jagatitlimited.com"]}</script>'
    return head("Ruhul Amin: websites, apps and AI for UK businesses",
                "Websites, apps, online shops, booking, AI assistants and software for UK businesses. See a free working preview on your phone first.", "/", ld) + f"""
<main id="main">
<section class="hero"><div class="frame">
<h1 class="rise">Websites, apps and AI</h1>
<p class="hook rise" style="--d:80ms">See it working on your phone <mark>before you pay anything.</mark></p>
<p class="sub rise" style="--d:140ms">For UK salons, trades, clinics, shops and start-ups. We design it, build it, launch it and look after it.</p>
<div class="cta rise" style="--d:200ms"><a class="btn" href="{mailto('Free preview for my business')}">Ask for my free preview <span class="arr" aria-hidden="true">&rarr;</span></a><small>Reply the same working day, Monday to Friday.</small></div>
<div class="stage" aria-label="Our own live products on a phone you can turn">
<div class="side l">{side(PRODUCTS[:3], 0)}</div>
<div><div class="phone3d" id="phone3d" data-products='{prod_json}'>
<div class="poster"><img src="{S}/work/{first[0]}.webp" alt="{first[1]} on a phone" width="320" height="692" fetchpriority="high"></div></div>
<div class="picks">{picks}</div>
<p class="nowshowing" aria-live="polite">Our own live product: <a href="{first[3]}" rel="noopener">{first[1]}</a>. Drag to turn the phone.</p></div>
<div class="side r">{side(PRODUCTS[3:], 3)}</div>
</div>
</div></section>

<section class="block" id="services"><div class="frame">
<div class="head-row"><h2 class="rise">What we build</h2><p class="rise" style="--d:80ms">Pick what your business needs. Each one shows a real example you can open today and what it costs, agreed in writing before we build.</p></div>
<div class="picker rise" style="--d:120ms"><div class="tabs" role="tablist" aria-label="What we build">{''.join(tabs)}</div>
{''.join(panels)}</div>
</div></section>

<section class="block" id="work"><div class="frame">
<div class="head-row"><h2 class="rise">Our live products</h2><p class="rise" style="--d:80ms">Not mock-ups. These are our own UK products, open to the public today, built by the same team and on the same stack we use for your work.</p></div>
<div class="work">{work}</div>
</div></section>

<section class="field-black" id="demos"><div class="frame">
<div class="head-row"><h2 class="rise">Real 3D shops you can turn</h2><p class="rise" style="--d:80ms">Live 3D in your browser, built by us. Drag the car round, zoom right into the wheel, then open a full shop demo with basket and options.</p></div>
<div class="shops">
<div class="car3d" id="car3d"><img class="poster" src="/demos/car/assets/poster.webp" alt="Concept car in the 3D showroom" width="1200" height="800" loading="lazy"><span class="hint">Real glTF model, live in your browser</span><div class="zoom"><button type="button" data-z="in" aria-label="Zoom in">+</button><button type="button" data-z="out" aria-label="Zoom out">&minus;</button></div><button type="button" class="btn go">Touch to turn and zoom</button><div class="load"></div></div>
<div class="board">{board}</div>
</div>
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
<div class="facts"><div><b>Company</b>UK registered, JAGAT IT UK LTD</div><div><b>Reply</b>Same working day, Mon to Fri</div><div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
<div><p class="bio rise"><img src="/assets/founder-main.webp" alt="Ruhul Amin" width="700" height="894" loading="lazy">Ruhul Amin founded JAGAT IT UK LTD. He builds websites, apps and AI systems for UK businesses, and runs live products of his own.</p>
<p class="biotext rise">The same team runs a landlord licence checker, a visa sponsor job board and exam practice sites, so every method is tested on real customers first. Straight talk, one agreed charge, and you see the work on your phone before you pay. If our own sites did not work properly, we would not ask you to trust us with yours.</p></div>
</div>
</div></section>

<div class="strip shutter" aria-hidden="true"><img src="/assets/hero-6248959.webp" alt="" width="780" height="521" loading="lazy"><img src="/assets/hero-10376233.webp" alt="" width="780" height="520" loading="lazy"><img src="/assets/hero-7289720.webp" alt="" width="780" height="520" loading="lazy"></div>
<section class="field-orange" id="start"><div class="frame">
<div><h2>Tell us what your business needs.</h2><p class="say" style="margin-top:18px">We build a free preview and send you the link. You decide after you have clicked through it.</p>
<p style="margin-top:28px"><a class="btn ink" href="{mailto('Free preview for my business')}">Ask for my free preview <span class="arr" aria-hidden="true">&rarr;</span></a></p></div>
<div class="who"><img src="/assets/founder-avatar.jpg" alt="Ruhul Amin" width="160" height="200" loading="lazy"><p><b>Ruhul Amin</b>reads every email</p></div>
</div></section>
</main>
<script type="importmap">{{"imports":{{"three":"/demos/vendor/three.module.min.js","three/addons/":"/demos/vendor/addons/"}}}}</script>
<script type="module" src="{S}/phone3d.js?v={V}"></script>
<script type="module" src="{S}/car3d.js?v={V}"></script>
""" + foot()


# ---------- inner pages ----------
def page(path, title, desc, h1, intro, body):
    return head(f"{title}, Ruhul Amin", desc, path) + f"""<main id="main" class="page"><div class="frame">
<h1 class="rise">{h1}</h1>
<p class="intro rise" style="--d:80ms">{intro}</p>
{body}
</div></main>
""" + foot()


COMPANY = "JAGAT IT UK LTD, registered in England and Wales, company number 17474995, registered office 164 High Street, London Colney, St Albans, Hertfordshire, AL2 1QF. ICO registration ZC257468."


def sec(h, *ps):
    return f'<section class="rise"><h2>{h}</h2><div>' + "".join(f"<p>{p}</p>" for p in ps) + "</div></section>"


def contact():
    body = f"""<p style="margin-top:28px"><a class="btn" href="{mailto('Free preview for my business')}">Email us for a free preview <span class="arr" aria-hidden="true">&rarr;</span></a></p>
<div class="prose">
{sec("What to include", "What you want built, and what it should do for your customers.", "Which tools you use now, for example email, spreadsheets or a booking system.", "A site or app you like, and what a good result looks like for you. Plain words and a screenshot are enough.")}
<section class="rise"><h2>Or write it here</h2><div><form class="form" id="brief" action="mailto:{EMAIL}" method="post" enctype="text/plain">
<label>Your name<input name="name" autocomplete="name" required></label>
<label>Your email<input name="email" type="email" autocomplete="email" required></label>
<label>What do you need<select name="need"><option>Website</option><option>Mobile app</option><option>Online shop</option><option>Booking system</option><option>AI assistant</option><option>AI call centre</option><option>Software and dashboard</option><option>API and database</option><option>3D product demo</option><option>Not sure yet</option></select></label>
<label>Tell us about your business<textarea name="message" required></textarea></label>
<small>We use this only to reply. Pressing the button opens your email app with your words filled in. Nothing is sent until you press send there.</small>
<button class="btn" type="submit">Open in my email app <span class="arr" aria-hidden="true">&rarr;</span></button>
</form></div></section>
{sec("Email", f'<a class="textlink" href="mailto:{EMAIL}">{EMAIL}</a>', "We reply the same working day, Monday to Friday, UK time, with a clear plan and a fixed price.")}
</div>
<p class="company rise">{COMPANY}</p>"""
    return page("/contact/", "Contact", "Email Ruhul Amin for a free preview of your website, app or AI system.", "Start with a free preview",
                "Email a few lines about your business, or ask for a short call. Every email is read and answered the same working day.", body)


def privacy():
    body = f"""<div class="prose">
{sec("Who we are", f"This site is run by {COMPANY} We are the controller of your personal data. Questions about this notice go to <a class='textlink' href='mailto:{EMAIL}'>{EMAIL}</a>.")}
{sec("What we collect", "If you email us, we keep your message and email address so we can reply and do the work we agree. We do not sell your details, and we do not add you to a mailing list.")}
{sec("Cookies and analytics", "This site uses Google Analytics only if you accept on the cookie banner. If you reject, no analytics cookies are set. The choice itself is stored on your device so it does not ask every visit, and you can change it with the Cookie settings link on this page.")}
{sec("How long we keep it", "Emails are kept while we work together and for normal business records after that. Ask any time and we will delete what we no longer need to keep.")}
{sec("Your rights", "You can ask what we hold about you, ask for a copy, or ask us to correct or delete it, by emailing the address above. You can complain to the Information Commissioner's Office at ico.org.uk.")}
{sec("Your cookie choice", "Analytics loads only after you accept. You can withdraw consent at any time: <a class='textlink' href='#' data-cookie-settings>Cookie settings</a>.", "Notice updated 17 December 2026.")}
</div>"""
    return page("/privacy/", "Privacy", "How Ruhul Amin, a trading name of JAGAT IT UK LTD, handles your personal data.", "Privacy notice",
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
    return page("/terms/", "Terms", "Plain terms for websites, apps, AI and software built by Ruhul Amin, a trading name of JAGAT IT UK LTD.", "Terms of work",
                "Plain terms for websites, apps, AI and software work agreed by email.", body)


def sources():
    photos = [("6248959", "", "Business dashboard on a laptop"), ("10376233", "", "Business owner reviewing documents"), ("7289720", "", "Online seller packing orders"),
              ("7689734", "Jep Gambardella", "Call centre team with headsets"), ("442150", "Field Engineer", "Network cables and server rack")]
    plist = "".join(f'<p><a class="textlink" href="https://www.pexels.com/photo/{i}/" rel="noopener">Pexels photo {i}</a>{" by " + b if b else ""}: {d}.</p>' for i, b, d in photos)
    body = f"""<div class="prose">
{sec("Product screens", "The phone screens on the home page are screenshots of our own live products, taken on 17 December 2026: Landlord Licence Check, SponsorJobUK, Life in the UK Mock Tests, SERU Mock Test, TutorJagat UK and Jagat GEO.")}
<section class="rise"><h2>Photographs</h2><div>{plist}<p>Used under the Pexels licence. They show the kind of work described, they are not pictures of clients. Photographs of the founder are our own.</p></div></section>
{sec("3D models", "The car is the Khronos glTF Sample Assets Car Concept, copyright 2024 Darmstadt Graphics Group GmbH, model and textures by Eric Chadwick, used under <a class='textlink' href='https://creativecommons.org/licenses/by/4.0/' rel='noopener'>Creative Commons Attribution 4.0</a>, compressed for the web. The phone on the home page, the cream jar, face wash bottle, book and t-shirt are real-time 3D models built in code by us. Demo photographs come from Pexels, credited on each demo page.")}
{sec("Software and type", "three.js, MIT licence. Schibsted Grotesk, SIL Open Font License, served from this site.")}
</div>"""
    return page("/sources/", "Sources", "Where the pictures, 3D models and type on this site come from.", "Sources",
                "Where every picture, model and typeface on this site comes from.", body)


def demos():
    cards = "".join(f'<a class="rise" href="{u}"><img src="{im}" alt="" width="96" height="96" loading="lazy"><div><b>{n}</b><span>{d}</span></div><em>Open in 3D</em></a>' for u, im, n, d in DEMOS)
    body = f"""<div class="field-black" style="margin-top:clamp(40px,5vw,72px);padding:clamp(16px,2vw,24px)"><div class="board" style="margin:0">{cards}</div></div>
<div class="prose">
{sec("What each demo does", "Every demo works like a real shop: search, filter, tap a product, choose options and quantity, add to the bag and see the total. No payment is taken in demos.", "Drag to turn the product all the way round, pinch or tap plus to zoom right in, and tap a point so the camera flies to that detail.")}
{sec("A shop like this for you", f'We build your preview free first, then agree one charge. <a class="textlink" href="{mailto("Free preview: 3D product demo")}">Ask for a 3D preview of your product</a>.')}
</div>"""
    return page("/demos/", "3D shop demos", "Four real-time 3D shop demos: car, cream and face wash, book and fashion. Drag, zoom, tap.", "Real 3D shops you can turn",
                "Four live demos, real 3D in your browser, no video. Open one on your phone and turn the product with your finger.", body)


def notfound():
    return head("Page not found, Ruhul Amin", "This page does not exist.", "/404.html").replace('<link rel="canonical" href="https://adminruhulamin.co.uk/404.html">', '<meta name="robots" content="noindex">') + f"""<main id="main" class="page"><div class="frame">
<h1>This page is not here</h1>
<p class="intro">The link may be old. Everything we build, and what it costs, is on the home page.</p>
<p style="margin-top:28px"><a class="btn" href="/">Go to the home page <span class="arr" aria-hidden="true">&rarr;</span></a></p>
<p style="margin-top:20px"><a class="textlink" href="/demos/">3D shop demos</a> &nbsp; <a class="textlink" href="/contact/">Contact</a></p>
</div></main>
""" + foot()


def redirect(to):
    return f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><title>Moved</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{to}">
<meta http-equiv="refresh" content="0; url={to}"><script>location.replace({to!r} + location.hash)</script>
</head><body><p><a href="{to}">This page has moved to {SITE}{to}</a></p></body></html>
"""


def write(rel, html):
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", out.relative_to(ROOT.parent.parent.parent))


if __name__ == "__main__":
    write("index.html", home())
    write("contact/index.html", contact())
    write("privacy/index.html", privacy())
    write("terms/index.html", terms())
    write("sources/index.html", sources())
    write("demos/index.html", demos())
    write("404.html", notfound())
    for rel, to in [("", "/"), ("contact/", "/contact/"), ("privacy/", "/privacy/"), ("terms/", "/terms/"), ("sources/", "/sources/"), ("demos/", "/demos/")]:
        write(f"preview/{rel}index.html", redirect(to))
