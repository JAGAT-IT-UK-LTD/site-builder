"""Generate the static pages of manvanwithequipment.co.uk into preview/<domain>/."""
import json, os, sys, html

ROOT = sys.argv[1]
DOMAIN = 'https://manvanwithequipment.co.uk'
BRAND = 'Man Van With Equipment'
MAIL = 'support@manvanwithequipment.co.uk'
WEBHOOK = 'https://n8n.srv1569293.hstgr.cloud/webhook/van-quote-lead'
CHECKED = '17 December 2026'

# Prices: typical = median of competitors' own published prices (docs/VAN-PRICE-RESEARCH.md), ours = typical minus 5.
P = {
    'one':    (50, 45),   # 1 person and a large van, per hour
    'two':    (85, 80),   # 2 people and a large van, per hour
    'helper': (20, 15),   # each extra helper, per hour
    'half':   (340, 335), # half day, up to 4 hours, 2 people
    'full':   (680, 675), # full day, up to 8 hours, 2 people
}

VAN = '<svg viewBox="0 0 64 40" aria-hidden="true"><rect x="2" y="6" width="38" height="24" rx="3" fill="#ea580c"/><path d="M40 13h11l9 9v8H40z" fill="#0f1b2d"/><path d="M44 16h6l5 5H44z" fill="#cfe3ff"/><circle cx="14" cy="32" r="5" fill="#0f1b2d"/><circle cx="14" cy="32" r="2" fill="#fff"/><circle cx="50" cy="32" r="5" fill="#0f1b2d"/><circle cx="50" cy="32" r="2" fill="#fff"/></svg>'
TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
WARN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 2 20h20L12 3z"/><path d="M12 10v4M12 17h.01"/></svg>'
SHIELD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6l-8-3z"/><path d="m9 12 2 2 4-4"/></svg>'
CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'


def head(title, desc, path, extra='', body=''):
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}/assets/img/hero-1400.jpg">
<meta name="theme-color" content="#0f1b2d">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
<script>document.documentElement.className='js'</script>
<script src="/ga-consent.js" defer></script>
{extra}</head>
<body{body}>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="/">{VAN}<span>{BRAND}</span></a>
<nav class="nav" aria-label="Main"><a href="/#what-we-move">What we move</a><a href="/#how-it-works">How it works</a><a href="/contact/">Contact</a><a class="btn" href="/quote/">Get a quote</a></nav>
</div></header>
'''


FOOT = f'''<footer class="site-foot"><div class="wrap">
<nav aria-label="Footer"><a href="/">Home</a><a href="/quote/">Get a quote</a><a href="/contact/">Contact</a><a href="/terms/">Terms</a><a href="/privacy/">Privacy</a><button type="button" data-cookie-reset>Cookie choices</button></nav>
<p>{BRAND} is a trading name of JAGAT IT UK LTD.</p>
<p><a href="mailto:{MAIL}">{MAIL}</a></p>
<p>Photos: Unsplash (Aleksi Partanen, Joseph Prospere, Richard Stachmann, Rosa Jakobi, Vitaly Gariev), Unsplash Licence.</p>
</div></footer>
'''

ROAD_JS = '''<script>(function(){var r=document.querySelector('.road');if(!r)return;if(!('IntersectionObserver' in window)){r.classList.add('go');return;}var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){r.classList.add('go');o.disconnect();}},{threshold:.4});o.observe(r);})();</script>
'''


def write(rel, content):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w') as f:
        f.write(content)


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>\n'


# ---------------- home ----------------
home_faq = [
    ('Is there a man and van near me?',
     'Put your pickup and drop off postcodes in the quote form. We find a driver with a van who covers that area and call you with a fixed price. If we cannot find one for your date, we tell you and you pay nothing.'),
    ('Why are you cheaper than other man and van firms?',
     f'We set every price band £5 under the typical rate on the published price pages of UK man and van firms, checked on {CHECKED}. We take the booking and pass the job to a driver who works with us, so you get one fixed price.'),
    ('What is the difference between a man and van and a removals company?',
     'A man and van is one van with a driver, and helpers if you add them, paid by the hour or by the half or full day. It suits flats, small houses, single items and store collections. A removals company usually sends a larger lorry and a crew, and packs for you, for a fixed house move price.'),
    ('Does the driver help to carry things?',
     'Yes. The driver loads and unloads with you. For heavy or bulky items such as a sofa, wardrobe or American fridge, choose the driver and 1 helper so two people carry.'),
    ('Do I pay anything when I ask for a quote?',
     'No. Asking for a quote is free and takes no card. We call or email you with the price and the driver, and the job is only booked when you say yes.'),
    ('What will a driver not move?',
     'Anything dangerous or illegal, such as gas bottles, fuel, chemicals or weapons, and people or animals in the back of the van. Tell us about pianos, safes and very heavy items in the form, as they need the right number of people.'),
]

home_ld = ld({
    '@context': 'https://schema.org', '@type': 'MovingCompany', 'name': BRAND, 'url': DOMAIN + '/',
    'email': MAIL, 'image': DOMAIN + '/assets/img/hero-1400.jpg', 'areaServed': 'GB',
    'description': 'Man and van hire with a driver who helps you load and unload. Fixed price confirmed before you book.',
    'parentOrganization': {'@type': 'Organization', 'name': 'JAGAT IT UK LTD', 'identifier': '17474995'},
}) + ld({
    '@context': 'https://schema.org', '@type': 'FAQPage',
    'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in home_faq],
})

home = head('Man and van near me | Cheap man and van hire with a driver',
            'Man and van hire with a driver who helps you lift. Every hourly rate £5 under the typical UK price. Tell us the job, get a fixed price before you book.',
            '/', home_ld, ' class="home"') + f'''<main id="main">
<section class="hero">
<picture><source media="(min-width:800px)" srcset="/assets/img/hero-1400.jpg"><img src="/assets/img/hero-800.jpg" alt="A white van with its back doors open and furniture loaded inside" width="800" height="533" fetchpriority="high"></picture>
<div class="wrap">
<h1>Man and van hire, with a driver who lifts</h1>
<p class="lead">For flat and house moves, single items and store collections. Tell us the job and we send a driver with a van.</p>
<p class="pill">Every hourly rate <b>£5 under</b> the typical UK price</p>
<a class="btn" href="/quote/">Get a quote</a>
<p class="small">Free to ask. Nothing to pay now.</p>
</div>
<span class="credit">Photo: <a href="https://unsplash.com/photos/dQJiFROxTvg" rel="nofollow">Aleksi Partanen, Unsplash</a></span>
</section>

<section class="warm" style="padding:2rem 0">
<div class="wrap">
<ul class="truths">
<li>{SHIELD}<span>Fixed price told to you before anything is booked</span></li>
<li>{TICK}<span>Your driver loads and unloads with you</span></li>
<li>{CLOCK}<span>Quote form takes about two minutes</span></li>
</ul>
</div>
</section>

<section>
<div class="wrap center">
<p class="eyebrow">Cheap man and van hire</p>
<h2>A man and van for less, with the price agreed first</h2>
<p class="sub">Need a cheap man and van near you? We checked the published price pages of six UK man and van firms and set each of our prices £5 under the typical one.</p>
<div class="stack" style="text-align:left;max-width:46rem;margin:0 auto">
<ul>
<li class="loss">{WARN}<span>Hourly prices often grow on the day: stairs, extra miles and parking can be added on top. <b>We tell you the full price before you book.</b></span></li>
<li class="calm">{TICK}<span><span class="num">£5 under</span> the typical rate on every band: one person, two people, extra helper, half day and full day.</span></li>
<li class="calm">{SHIELD}<span>Rates set from <span class="num">6</span> UK firms' own price pages, checked {CHECKED}.</span></li>
<li class="calm">{CLOCK}<span>Ask today. It is free, and nothing is booked until you say yes.</span></li>
</ul>
</div>
<p style="margin-top:1.6rem"><a class="btn" href="/quote/">Get my quote</a></p>
</div>
</section>

<section class="warm" id="what-we-move">
<div class="wrap">
<div class="center"><p class="eyebrow">What we move</p><h2>Van with driver hire for the jobs people really have</h2><p class="sub">One van, one driver, and a helper when you need two people to carry.</p></div>
<div class="cards">
<article class="card"><img src="/assets/img/house-move.jpg" alt="Two movers carrying a sofa from a removal truck into a block of flats" width="640" height="640" loading="lazy"><div class="in"><h3>Flat and house moves</h3><p>Studios, one and two bedroom flats and small houses. Add a helper for a faster move.</p><a href="/quote/?job=move">Quote a move</a></div></article>
<article class="card"><img src="/assets/img/single-item.jpg" alt="A man carrying a mattress along a street" width="640" height="424" loading="lazy"><div class="in"><h3>Single items</h3><p>A sofa, bed, wardrobe, fridge or washing machine, from one address to another.</p><a href="/quote/?job=item">Quote one item</a></div></article>
<article class="card"><img src="/assets/img/street-move.jpg" alt="A man wheeling boxes on a trolley beside a white van" width="640" height="424" loading="lazy"><div class="in"><h3>Store and marketplace pickups</h3><p>Furniture from a shop, or something you bought on a marketplace, collected and brought home.</p><a href="/quote/?job=collection">Quote a collection</a></div></article>
<article class="card"><img src="/assets/img/customer.jpg" alt="A couple holding a moving box and a plant in a new home" width="640" height="360" loading="lazy"><div class="in"><h3>Student and small office moves</h3><p>Rooms, halls, storage units and small offices, packed by you and moved by us.</p><a href="/quote/?job=student">Quote a small move</a></div></article>
</div>
</div>
</section>

<section id="how-it-works">
<div class="wrap center">
<p class="eyebrow">How it works</p>
<h2>Three steps to a booked van</h2>
<p class="sub">We take the booking and pass your job to a driver who works with us.</p>
<div class="road" aria-hidden="true">{VAN}</div>
<ol class="steps" style="text-align:left">
<li><h3>Tell us the job</h3><p>Postcodes, date, van size, how many people and what is moving.</p></li>
<li><h3>We call you with a fixed price</h3><p>You hear the price and the driver's name before anything is booked.</p></li>
<li><h3>The driver does the lifting</h3><p>The van arrives, the driver loads, drives and unloads with you.</p></li>
</ol>
</div>
</section>

<section class="warm">
<div class="wrap">
<div class="center"><p class="eyebrow">Questions</p><h2>Man and van questions, answered</h2></div>
<div class="faq">
''' + ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>\n' for q, a in home_faq) + f'''</div>
</div>
</section>

<section class="cta">
<div class="wrap narrow">
<h2>Moving something soon?</h2>
<p>Tell us the job. We find the driver and agree the price with you first.</p>
<a class="btn" href="/quote/">Get a quote</a>
</div>
</section>
</main>
{FOOT}{ROAD_JS}</body>
</html>
'''
write('index.html', home)

# ---------------- quote ----------------
quote_faq = [
    ('How much does a man and van cost?',
     f'Here one person and a van is £{P["one"][1]} an hour and two people and a van is £{P["two"][1]} an hour, with a 2 hour minimum. Each extra helper is £{P["helper"][1]} an hour. A half day with two people is £{P["half"][1]} and a full day £{P["full"][1]}.'),
    ('How is the hourly time counted?',
     'Hourly time runs from when the driver sets off to your pickup, with travel counted up to 30 minutes, until the last item is unloaded. After the 2 hour minimum it is counted in half hours. Half and full days are a set price for up to 4 or 8 hours, travel included.'),
    ('Is anything added on top?',
     'Parking charges, congestion or clean air zone charges, tolls and ferry fares on your route are added at cost. We tell you about them when we confirm the price, so the price you agree is the price you pay.'),
    ('When do I pay?',
     'Nothing is paid on this website. When we call to confirm your driver and price, we tell you how to pay. The job is only booked when you agree.'),
]
quote_ld = ld({'@context': 'https://schema.org', '@type': 'FAQPage',
               'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in quote_faq]})

rows = [
    ('1 person and a van, per hour', 'one', 'Driver helps load and unload. 2 hour minimum.'),
    ('2 people and a van, per hour', 'two', 'Driver and 1 helper. 2 hour minimum.'),
    ('Each extra helper, per hour', 'helper', 'Add to either of the above.'),
    ('Half day, 2 people and a van', 'half', 'Up to 4 hours, travel included.'),
    ('Full day, 2 people and a van', 'full', 'Up to 8 hours, travel included.'),
]
table = ''.join(f'<tr><td>{n}<br><span class="note">{note}</span></td><td class="typ"><span class="was">£{P[k][0]}</span></td><td class="our">£{P[k][1]}</td></tr>\n' for n, k, note in rows)

quote = head('Man and van quote | Prices £5 under the typical rate',
             'Get a man and van quote in about two minutes. One person and a van from £45 an hour, two people from £80. Fixed price agreed before you book, nothing to pay now.',
             '/quote/', quote_ld) + f'''<main id="main">
<div class="wrap">
<div class="page-head">
<h1>Get a man and van quote</h1>
<p class="sub" style="margin-bottom:0">About two minutes. We call or email you with a fixed price and your driver. Nothing to pay now.</p>
</div>
<div class="quote-grid" style="padding-bottom:3rem">
<div>
<div class="stack">
<ul>
<li class="loss">{WARN}<span>Stairs, extra miles and parking can turn a cheap hourly rate into a big bill on the day. <b>We tell you the full price first.</b></span></li>
<li class="calm">{SHIELD}<span>Prices set from <span class="num">6</span> UK firms' own price pages, checked {CHECKED}.</span></li>
<li class="calm">{TICK}<span>Two people and a van: typical <span class="was">£{P["two"][0]}</span> an hour. Here <span class="num">£{P["two"][1]}</span>.</span></li>
<li class="calm">{CLOCK}<span>Nothing is booked and nothing is paid until you say yes.</span></li>
</ul>
</div>
<form class="quote" action="{WEBHOOK}" method="post" novalidate>
<div class="err" id="err" role="alert" hidden>That did not go through. Please check the fields and try again, or email <a href="mailto:{MAIL}">{MAIL}</a>.</div>
<div class="row2">
<label>Pickup postcode<input name="pickup_postcode" required autocomplete="postal-code" placeholder="e.g. E1 6AN" maxlength="10"></label>
<label>Drop off postcode<input name="drop_postcode" required placeholder="e.g. N7 8DB" maxlength="10"></label>
</div>
<div class="row2">
<label>Date<input type="date" name="move_date" required></label>
<label>Start time<select name="move_time"><option value="Morning (8am to 12pm)">Morning, 8am to 12pm</option><option value="Afternoon (12pm to 5pm)">Afternoon, 12pm to 5pm</option><option value="Evening (after 5pm)">Evening, after 5pm</option><option value="Any time">Any time</option></select></label>
</div>
<div class="row2">
<label>Van size<select name="van_size"><option value="Small van">Small van, a few boxes or one item</option><option value="Medium van">Medium van, a room or a studio</option><option value="Large van (LWB)" selected>Large van (LWB), 1 to 2 bedrooms</option><option value="Luton van">Luton van, 2 to 3 bedrooms</option><option value="Not sure">Not sure, please advise</option></select></label>
<label>People<select name="helpers" id="helpers"><option value="Driver only">Driver only, driver helps</option><option value="Driver and 1 helper" selected>Driver and 1 helper</option><option value="Driver and 2 helpers">Driver and 2 helpers</option></select></label>
</div>
<div class="from" aria-live="polite"><span>Your price starts</span><strong id="from">from £{P["two"][1] * 2}</strong></div>
<p class="note" id="fromnote" style="margin:-.5rem 0 0">£{P["two"][1]} an hour for 2 people, 2 hour minimum. Your fixed price comes with the call.</p>
<label>What is moving<span class="hint">Main items, number of boxes, floors and lifts at each end.</span><textarea name="items" id="items" maxlength="3000" placeholder="e.g. 2 seater sofa, double bed, 15 boxes. 2nd floor, no lift at pickup."></textarea></label>
<label>Your name<input name="name" required autocomplete="name" maxlength="120"></label>
<div class="row2">
<label>Phone<input type="tel" name="phone" required autocomplete="tel" maxlength="30" placeholder="07..."></label>
<label>Email<input type="email" name="email" required autocomplete="email" maxlength="200"></label>
</div>
<div class="hp" aria-hidden="true"><label>Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></div>
<input type="hidden" name="t0" value="">
<label class="tick"><input type="checkbox" name="consent" value="yes" required><span>I accept the <a href="/terms/" target="_blank">Terms</a> and the <a href="/privacy/" target="_blank">Privacy notice</a>, and I am happy to be called or emailed about this quote.</span></label>
<button class="btn btn-wide" type="submit">Get my quote</button>
<p class="note" style="margin:0;text-align:center">Free. No card. We reply with your fixed price.</p>
</form>
</div>
<aside>
<h2 style="font-size:1.4rem">Our prices</h2>
<table class="prices">
<thead><tr><th>What you book</th><th>Typical</th><th>Ours</th></tr></thead>
<tbody>
{table}</tbody>
</table>
<p class="note" style="margin-top:.8rem">Typical is the middle price on the published price pages of six UK man and van firms, checked {CHECKED}. Parking, congestion and clean air zone charges and tolls on your route are added at cost and told to you before you book.</p>
<div class="faq" style="margin-top:1.5rem">
''' + ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>\n' for q, a in quote_faq) + f'''</div>
</aside>
</div>
</div>
</main>
{FOOT}<script src="/assets/quote.js" defer></script>
</body>
</html>
'''
write('quote/index.html', quote)

# ---------------- thanks ----------------
thanks = head('Thank you, we have your quote request | ' + BRAND,
              'We have your man and van quote request and will contact you with a fixed price.',
              '/quote/thanks/', '<meta name="robots" content="noindex">\n') + f'''<main id="main">
<section><div class="wrap narrow center">
<div class="road go" aria-hidden="true">{VAN}</div>
<h1 style="font-size:clamp(1.9rem,5vw,2.6rem)">Thank you. We have your request.</h1>
<p class="sub">We are finding a driver for your date. We will call or email you with the fixed price and the driver's name. Nothing is booked until you say yes.</p>
<p>Something to add, or a change of date? Email <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<p><a class="btn btn-line" href="/">Back to the home page</a></p>
</div></section>
</main>
{FOOT}</body>
</html>
'''
write('quote/thanks/index.html', thanks)

# ---------------- contact ----------------
contact = head('Contact | ' + BRAND, 'Contact Man Van With Equipment about a man and van quote or booking.', '/contact/') + f'''<main id="main">
<section><div class="wrap prose">
<h1>Contact us</h1>
<p>For a price, the quickest way is the <a href="/quote/">quote form</a>. It takes about two minutes and we reply with a fixed price.</p>
<h2>Email</h2>
<p><a href="mailto:{MAIL}">{MAIL}</a>. Bookings, changes and anything else about a job.</p>
<h2>Drivers with a van</h2>
<p>If you own a van and want work moving people's things, email <a href="mailto:{MAIL}">{MAIL}</a> with your area, your van size and whether you have a helper.</p>
<h2>Company</h2>
<p>{BRAND} is a trading name of JAGAT IT UK LTD, registered in England and Wales, company number 17474995. Registered office: 164 High Street, London Colney, St Albans, Hertfordshire, AL2 1QF. Registered with the Information Commissioner's Office, registration ZC257468.</p>
<p>The registered office is a postal address, not a depot. Please do not bring items there.</p>
</div></section>
</main>
{FOOT}</body>
</html>
'''
write('contact/index.html', contact)

# ---------------- privacy ----------------
privacy = head('Privacy | ' + BRAND, 'How Man Van With Equipment handles your information.', '/privacy/') + f'''<main id="main">
<section><div class="wrap prose">
<h1>Privacy notice</h1>
<p>Last updated {CHECKED}.</p>
<h2>Who is responsible</h2>
<p>{BRAND} is a trading name of JAGAT IT UK LTD, 164 High Street, London Colney, St Albans, Hertfordshire, AL2 1QF, registered in England and Wales, company number 17474995. We are registered with the Information Commissioner's Office, registration ZC257468. Contact: <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>What we collect when you ask for a quote</h2>
<p>Your name, phone number, email, the two postcodes, the date and time, the van size, how many people and what is moving. We use it to find a driver, to give you a price and to run the job if you book. The legal basis is taking steps at your request before a contract.</p>
<h2>Who sees it</h2>
<p>Our own staff, and the driver we offer the job to. The driver gets only what is needed for the job: your first name, phone number, the addresses or postcodes, the date and what is moving. We do not sell your details and we do not use them for advertising.</p>
<h2>Where it is kept and for how long</h2>
<p>The form sends your answers to our own automation server, which stores them in a table and emails them to our support inbox. If you do not book, we delete the request within 12 months. If you book, we keep the job record for six years for tax and accounting.</p>
<h2>Spam protection</h2>
<p>The form has a hidden field and a timer to stop automated spam. We count how many requests come from one connection in an hour to stop floods, and we do not store your IP address with your request.</p>
<h2>Cookies and analytics</h2>
<p>We use Google Analytics to see which pages help people, only if you accept it in the cookie banner. Until you accept, no Google script loads and no analytics cookie is set. If you accept, Google Analytics sets cookies (named _ga and _ga_ followed by an ID) for up to two years, and Google receives your browsing on this site. Your choice is saved in your browser's local storage under ga-consent. You can change it at any time with the Cookie choices button at the bottom of every page. Google's privacy policy is at <a href="https://policies.google.com/privacy" rel="nofollow">policies.google.com/privacy</a>.</p>
<h2>Server logs</h2>
<p>Our hosting keeps short lived access logs, such as IP address, page and time, to keep the site running and safe.</p>
<h2>Your rights</h2>
<p>You can ask for a copy of what we hold about you, ask us to correct it, or ask us to delete it. Email <a href="mailto:{MAIL}">{MAIL}</a>. If you are unhappy with how we handled your information you can complain to the Information Commissioner at <a href="https://ico.org.uk/" rel="nofollow">ico.org.uk</a>.</p>
</div></section>
</main>
{FOOT}</body>
</html>
'''
write('privacy/index.html', privacy)

# ---------------- terms ----------------
terms = head('Terms | ' + BRAND, 'Terms for man and van quotes and bookings with Man Van With Equipment.', '/terms/') + f'''<main id="main">
<section><div class="wrap prose">
<h1>Terms</h1>
<p>Last updated {CHECKED}. These terms cover quotes and bookings with {BRAND}.</p>
<h2>Who we are</h2>
<p>{BRAND} is a trading name of JAGAT IT UK LTD, registered in England and Wales, company number 17474995. Registered office: 164 High Street, London Colney, St Albans, Hertfordshire, AL2 1QF. ICO registration ZC257468. Contact <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>How a booking is made</h2>
<p>Sending the quote form does not book anything and costs nothing. We contact you by phone or email with a fixed price, the van size and the driver. A booking exists only when you say yes to that price. We take the booking and the job is carried out by a self employed driver who works with us.</p>
<h2>Prices</h2>
<p>Hourly prices have a 2 hour minimum. Hourly time runs from when the driver sets off to your pickup, with travel counted up to 30 minutes, until the last item is unloaded, and after the minimum it is counted in half hours. Half day and full day prices are a set price for up to 4 or 8 hours, travel included. Parking charges, congestion or clean air zone charges, tolls and ferry fares on your route are added at cost. We tell you all of this when we confirm, so the price you agree is the price you pay unless the job changes on the day, for example more items, extra stops or more floors than you told us, which we agree with you before carrying on.</p>
<h2>Paying</h2>
<p>No payment is taken on this website. When we confirm your booking we tell you how and when to pay. We do not take cash.</p>
<h2>What you need to do</h2>
<p>Tell us what is moving, the floors and whether there are lifts. Be there, or have someone there, at both ends. Arrange any parking permit needed. Pack small things in boxes and empty drawers.</p>
<h2>What we will not carry</h2>
<p>Dangerous or illegal goods such as gas bottles, fuel, chemicals or weapons, and people or animals in the back of the van. A driver may refuse an item that cannot be moved safely.</p>
<h2>Changing or cancelling</h2>
<p>You can change or cancel by email to <a href="mailto:{MAIL}">{MAIL}</a>. If we cannot find a driver for your date, we tell you and you pay nothing.</p>
<h2>If something goes wrong</h2>
<p>Tell us by email as soon as you can, with photos. Nothing in these terms limits your rights under the Consumer Rights Act 2015, or liability for death or personal injury caused by negligence, or for fraud.</p>
<h2>Law</h2>
<p>These terms are governed by the law of England and Wales.</p>
</div></section>
</main>
{FOOT}</body>
</html>
'''
write('terms/index.html', terms)

# ---------------- 404 ----------------
nf = head('Page not found | ' + BRAND, 'This page does not exist.', '/404', '<meta name="robots" content="noindex">\n') + f'''<main id="main">
<section><div class="wrap narrow center">
<h1 style="font-size:clamp(1.9rem,5vw,2.6rem)">This page has moved or never existed</h1>
<p class="sub">Looking for a man and van? The quote form takes about two minutes.</p>
<p><a class="btn" href="/quote/">Get a quote</a></p>
<p><a href="/">Go to the home page</a></p>
</div></section>
</main>
{FOOT}</body>
</html>
'''
write('404.html', nf)

# ---------------- llms.txt ----------------
write('llms.txt', f'''# {BRAND}

> Man and van hire with a driver who helps load and unload, in Great Britain. Quote by form at {DOMAIN}/quote/, fixed price agreed by phone or email before booking. Nothing paid on the website.

## Prices (checked {CHECKED})
- 1 person and a van: £{P["one"][1]} an hour, 2 hour minimum (typical £{P["one"][0]})
- 2 people and a van: £{P["two"][1]} an hour, 2 hour minimum (typical £{P["two"][0]})
- Each extra helper: £{P["helper"][1]} an hour (typical £{P["helper"][0]})
- Half day, 2 people, up to 4 hours: £{P["half"][1]} (typical £{P["half"][0]})
- Full day, 2 people, up to 8 hours: £{P["full"][1]} (typical £{P["full"][0]})
- Typical = middle price on six UK man and van firms' published price pages.

## Pages
- [Get a quote]({DOMAIN}/quote/)
- [Contact]({DOMAIN}/contact/)
- [Terms]({DOMAIN}/terms/)
- [Privacy]({DOMAIN}/privacy/)

{BRAND} is a trading name of JAGAT IT UK LTD, company number 17474995.
''')

# ---------------- sitemap ----------------
urls = ['/', '/quote/', '/contact/', '/terms/', '/privacy/']
sm = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(
    f'<url><loc>{DOMAIN}{u}</loc><lastmod>2026-12-17</lastmod></url>' for u in urls) + '</urlset>\n'
write('sitemap-0.xml', sm)
print('ok')
