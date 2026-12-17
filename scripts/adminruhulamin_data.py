"""Facts for adminruhulamin.co.uk, read from the org repos on 17 Dec 2026.

Projects: name, one line, URL (only when the URL answered HTTP 200 on 17 Dec 2026),
status ("Live" or "In progress"), stack (package.json, pubspec.yaml or the repo's
main language) and the repo it lives in. Source: each repo's BRIEF.md, description
and a curl of the URL. Recheck before you change a status.
"""

CHECKED = "17 December 2026"

# (name, what it does, url or "", status, stack, repo)
UK = [
    ("Property checks", [
        ("Landlord Licence Check", "Does a rental in England need a licence: HMO, additional, selective, Article 4", "https://landlordlicencecheck.co.uk/", "Live", "Next.js, TypeScript, Capacitor, Stripe", "veh-licence-check"),
        ("FloodCheck UK", "Flood risk for an England postcode, with a dated PDF report", "https://floodriskpostcodecheck.co.uk/", "Live", "Next.js, TypeScript, Prisma, Stripe", "floodcheck"),
        ("RadonCheck UK", "Radon area check by postcode", "https://radoncheck.co.uk/", "Live", "JavaScript", "prop-radon-check"),
        ("Article4Check UK", "Article 4 Direction and HMO planning check by postcode", "https://article4check.projectlists.co.uk/", "Live", "Next.js, TypeScript, Tailwind", "prop-article4-check"),
        ("EPCGuard UK", "Minimum EPC rating to rent, the MEES check for landlords", "https://epcrentcheck.co.uk/", "Live", "Next.js, TypeScript, Drizzle, Stripe", "prop-epcguard"),
        ("StayAudit", "Can this address be a short let: the 90 night rule, Article 4, licences", "https://shorttermletcheck.co.uk/", "Live", "Next.js, TypeScript, Prisma, Stripe", "stayaudit"),
        ("Home Buyer Data Report", "Ten area sections for one postcode: crime, flood, planning, EPC, schools and more", "https://homebuyer.projectlists.co.uk/", "Live", "Next.js, TypeScript, Tailwind", "prop-homebuyer-report"),
        ("ListedCheck UK", "Listed building grade and conservation area for a property in England", "https://listedcheck.projectlists.co.uk/", "Live", "Next.js, TypeScript, Capacitor", "prop-listed-check"),
        ("TitleCheck", "Last registered sale and tenure for an address, then a full report", "https://titlecheck.projectlists.co.uk/", "Live", "JavaScript", "prop-title-check"),
        ("TreeCheck UK", "Is a tree protected: TPO check by postcode", "https://treecheck.projectlists.co.uk/", "Live", "React, TypeScript, Drizzle, Stripe", "prop-tree-check"),
        ("MineShaft Risk UK", "Coal mining risk screening by postcode", "https://mineshaft.projectlists.co.uk/", "Live", "Next.js, TypeScript, Drizzle, Stripe", "prop-mineshaft"),
        ("BlightCheck UK", "Major projects near a postcode", "https://blightcheck.projectlists.co.uk/", "Live", "Next.js, TypeScript, Drizzle, Stripe", "prop-blight-check"),
        ("CILCheck UK", "Community Infrastructure Levy calculator and filing steps", "https://cilcheck.projectlists.co.uk/", "Live", "Next.js, TypeScript, Drizzle, Stripe", "prop-cil-check"),
        ("CommonLandCheck UK", "Common land, village green and footpaths by postcode", "https://commonlandcheck.projectlists.co.uk/", "Live", "Next.js, TypeScript, Tailwind", "prop-commonland-check"),
        ("NearbyRadar UK", "What is on the public record within a radius of a postcode", "https://nearby.projectlists.co.uk/", "Live", "Next.js, TypeScript, Tailwind", "prop-nearbyradar"),
        ("PostcodeIQ", "Free UK postcode reports", "https://postcodeiq.projectlists.co.uk/", "Live", "Next.js, TypeScript, Tailwind", "prop-postcodeiq"),
        ("SmokeZoneCheck UK", "Is a home in a smoke control area, and what can be burned", "https://smokezone.projectlists.co.uk/", "Live", "JavaScript", "prop-smokezone-check"),
        ("Septic Check", "Septic tank rules check: the General Binding Rules", "https://septiccheck.projectlists.co.uk/", "Live", "JavaScript", "septiccheck-uk"),
        ("LeaseGuard UK", "Finds the ground rent clause in a lease before you offer", "https://leaseguard.projectlists.co.uk/", "Live", "JavaScript", "leaseguard-uk"),
    ]),
    ("Vehicle checks", [
        ("Vehicles History Check", "MOT history and mileage check by reg for any UK car or van", "https://writeoffchecker.co.uk/", "Live", "Next.js, TypeScript, Prisma, Stripe", "veh-car-check"),
        ("MOTCheck UK", "MOT history and mileage timeline by reg", "https://motcheck.projectlists.co.uk/", "Live", "Next.js, TypeScript, Tailwind", "veh-mot-check"),
        ("Bike MOT Check UK", "Free MOT history for any motorbike, plus a paid full report", "https://bikemotcheckuk.cloud/", "Live", "JavaScript (Node.js)", "veh-bike-mot-check"),
        ("Caravan Register", "Caravan and motorhome checks before you buy", "https://caravanhistorycheck.co.uk/", "Live", "Next.js, TypeScript, Prisma, Stripe", "veh-caravan-register"),
        ("Boat Register", "UK boat history register by hull number", "https://boatregister.co.uk/", "Live", "Next.js, TypeScript, Prisma, Stripe", "veh-boat-register"),
        ("MotorQuote", "AI used car finder, every car checked", "https://motorhomehistorycheck.co.uk/", "Live", "Next.js, TypeScript, Prisma, Stripe", "veh-motor-quote"),
        ("CarCoverCheck UK", "Free MOT check, then help to beat an insurance renewal", "https://carcover.projectlists.co.uk/", "Live", "Next.js, TypeScript, Prisma", "veh-car-cover"),
        ("Plant Check UK", "PIN check on plant and machinery before you buy", "https://plantmachinerycheck.co.uk/", "Live", "JavaScript", "veh-plant-check"),
        ("TaxiLicence Check", "Taxi licence points and offences by council", "https://taxilicencecheck.co.uk/", "Live", "JavaScript", "taxilicencecheck-uk"),
        ("PCNAppeal UK", "Free parking charge check and appeal help", "https://pcnappeal.projectlists.co.uk/", "Live", "Next.js, TypeScript, Tailwind", "veh-pcn-appeal"),
        ("Deal Check", "Is this used car advert overpriced", "https://dealcheck.projectlists.co.uk/", "Live", "JavaScript", "web-dealcheck"),
        ("EV Battery Check", "Used EV battery health report by reg", "https://evbattery.projectlists.co.uk/", "Live", "JavaScript", "web-evbattery"),
        ("Import Check", "Dealer service history by VIN for European imports", "https://importcheck.projectlists.co.uk/", "Live", "JavaScript", "web-importcheck"),
        ("Salvage Bid", "Predicted salvage auction bid by reg", "https://salvagebid.projectlists.co.uk/", "Live", "JavaScript", "web-salvagebid"),
        ("ExTaxi Check", "Was this car a taxi: MOT signs and licence report", "https://extaxi.projectlists.co.uk/", "Live", "JavaScript", "web-extaxi"),
        ("Future Value Check", "Car depreciation over one to three years by reg", "https://futurevalue.projectlists.co.uk/", "Live", "JavaScript", "web-futurevalue"),
        ("Mileage Check", "Is the car's mileage genuine", "https://mileagecheck.projectlists.co.uk/", "Live", "JavaScript", "web-mileagecheck"),
        ("Service History Check", "Dealer service records by reg", "https://servicehistory.projectlists.co.uk/", "Live", "JavaScript", "web-servicehistory"),
        ("Car Driving Instructor", "Learners tell us when they are free, we find the instructor", "https://cardrivinginstructor.co.uk/", "Live", "Next.js, TypeScript, Prisma, Stripe", "veh-find-instructor"),
    ]),
    ("People, phone and company checks", [
        ("PhoneCheck", "IMEI check: is this used phone safe to buy", "https://imeichecker.co.uk/", "Live", "Next.js, TypeScript, Prisma, Stripe", "check-phone"),
        ("DBSFast UK", "Which DBS check a job needs and what it costs", "https://dbscheck.projectlists.co.uk/", "Live", "Next.js, TypeScript, Tailwind", "check-dbs-fast"),
        ("DirectorScreen UK", "Company and director check against sanctions and disqualified directors", "https://directorcheck.projectlists.co.uk/", "Live", "Next.js, TypeScript, Tailwind", "check-director"),
        ("CompanyCheck", "Read the Companies House register before you pay (demo mode)", "https://companycheck.projectlists.co.uk/", "In progress", "JavaScript", "check-company"),
    ]),
    ("Exam practice", [
        ("Life in the UK Mock Tests", "Free mock tests in English, Bangla and Urdu, paid unlimited access", "https://lifeintheukmocktests.co.uk/", "Live", "Next.js, TypeScript, Capacitor, Prisma, Stripe", "exam-life-in-uk"),
        ("SERU Mock Test", "SERU practice for London private hire drivers, English and Bangla", "https://serumocktestonline.co.uk/", "Live", "Next.js, TypeScript, Capacitor, Prisma, Stripe", "exam-seru"),
        ("SIA Mock Test", "Practice exams for door supervisors and security", "https://siamocktests.co.uk/", "Live", "Next.js, TypeScript, Capacitor, Prisma, Stripe", "exam-sia"),
        ("CPC Mock Test", "Driver CPC module 2 case studies with answers", "https://cpcmocktest.co.uk/", "Live", "Next.js, TypeScript, Capacitor, Prisma, Stripe", "exam-cpc"),
        ("Car Theory Mock Test", "UK car theory practice with Bangla explanations", "https://cartheory.projectlists.co.uk/", "Live", "Next.js, TypeScript, Capacitor, Prisma, Stripe", "exam-theory"),
        ("PPL Mock Test", "UK PPL and LAPL pilot theory practice", "https://pplmocktest.projectlists.co.uk/", "Live", "Next.js, TypeScript, Capacitor, Prisma, Stripe", "exam-ppl"),
        ("Drone Mock Test", "UK A2 CofC and GVC drone theory practice", "https://dronemocktest.projectlists.co.uk/", "Live", "Next.js, TypeScript, Capacitor, Prisma, Stripe", "exam-drone"),
        ("Theory Test Mock UK: All in 1", "One app and site for every UK mock and theory test", "https://mockhub.projectlists.co.uk/", "Live", "Next.js, TypeScript, Capacitor, Prisma, Stripe", "mock-hub"),
    ]),
    ("Services, jobs and businesses", [
        ("SponsorJobUK", "UK visa sponsorship jobs, checked against the sponsor register every day", "https://sponsorjobuk.com/", "Live", "Next.js, TypeScript, Prisma, Stripe", "jobs-sponsor-uk"),
        ("TutorJagat UK", "Free UK tutor matching with number protection", "https://tutorjagat.co.uk/", "Live", "Next.js, TypeScript", "jagat-tutor"),
        ("Jagat GEO", "Get recommended by AI search, with SEO built in", "https://geo.jagatitlimited.com/", "Live", "Next.js, TypeScript, Tailwind", "web-jagat-geo"),
        ("SEO Autopilot", "Researched SEO articles for UK service businesses, owner approves before publishing", "https://seo.jagatitlimited.com/", "Live", "TypeScript", "tool-seo-autopilot"),
        ("BackOffice Bridge", "Managed remote assistants for UK accountancy practices and letting agents", "https://backofficebridge.jagatitlimited.com/", "Live", "Next.js, TypeScript, PostgreSQL, Stripe", "biz-remote-staff-uk"),
        ("TakaRate", "UK to Bangladesh money transfer rates side by side", "https://takarate.projectlists.co.uk/", "Live", "Next.js, TypeScript", "takarate"),
        ("ProjectLists", "Hub of our UK checks by reg, postcode or name", "https://projectlists.co.uk/", "Live", "HTML, Python build", "company-hq"),
        ("Jagat IT UK", "JAGAT IT UK LTD company site: software, web apps and SaaS", "https://gb.jagatitlimited.com/", "Live", "Next.js, TypeScript, Tailwind", "jagat-it-gb-site"),
        ("Man and Van With Equipment", "Man and van booking with a driver, quote by form", "https://manvanwithequipment.co.uk/", "Live", "HTML", "site-builder"),
        ("AI Movie Seller", "Custom AI video made to your brief", "https://aimovieseller.co.uk/", "Live", "HTML", "site-builder"),
        ("PhoneAnswering.uk", "Calls answered in your business name: early access list", "https://phoneanswering.uk/", "In progress", "Next.js, TypeScript, Stripe", "biz-phone-answering"),
        ("Care Staff Sync", "Rota, carer app and invoicing for care agencies: early access", "https://carestaffsync.co.uk/", "In progress", "HTML", "biz-care-staff-sync"),
        ("Jagat Data API", "UK open data and our own datasets by one API key", "", "In progress", "TypeScript", "web-jagat-api"),
    ]),
    ("Guides and content", [
        ("EarningMoneyOnline", "Guides to earning and saving money online in the UK", "https://earningmoneyonline.co.uk/", "Live", "HTML", "site-emo-blog"),
        ("Earning Free Money", "Free ways to earn money in the UK, checked", "https://earningfreemoney.co.uk/", "Live", "HTML", "site-builder"),
        ("Save Money Tricks", "Money saving tips for the UK", "https://savemoneytricks.co.uk/", "Live", "Astro", "site-builder"),
        ("Bangla Khobor UK", "Daily Bangla news for Bangladeshis in the UK, every item with source and date", "https://ainewspaper.projectlists.co.uk/", "Live", "JavaScript", "ainewspaper"),
    ]),
    ("Mobile apps", [
        ("MotoMate", "Reminds UK drivers before MOT, road tax and insurance dates", "", "In progress", "Flutter, Dart", "mobile-motomate"),
        ("DoseNudge", "Medicine reminder app, Android first", "", "In progress", "Flutter, Dart", "mobile-dosenudge"),
        ("QuickBite UK", "Food delivery: customer, restaurant and driver apps with an API", "", "In progress", "Flutter, Dart, Node.js", "app-food-delivery-uk"),
    ]),
]

BD = [
    ("Marketplaces", [
        ("TutorJagat", "Free tuition media: checked tutors in your own area", "https://tutorjagat.com/", "Live", "Next.js, TypeScript, Tailwind", "jagat-tutor"),
        ("MarriageJagat", "Islamic marriage media for Bangladesh", "https://marriagejagat.com/", "Live", "Next.js, TypeScript, Tailwind", "jagat-marriage"),
        ("RentJagat", "Admin checked house rent listings across Bangladesh, no broker", "https://rentjagat.com/", "Live", "Next.js, TypeScript, Tailwind", "jagat-rent"),
        ("DriverJagat", "Driver jobs, admin moderated, no media fee", "https://driver.jagatitlimited.com/", "Live", "Next.js, TypeScript, Tailwind", "jagat-driver"),
        ("GhorJagat", "Flat and house sale listings across Bangladesh", "https://ghorjagat.com/", "In progress", "Next.js, TypeScript, Tailwind", "jagat-ghor"),
    ]),
    ("Services and training", [
        ("Training Jagat", "Live online courses on running a call centre and an AI call centre", "https://training.jagatitlimited.com/", "Live", "Next.js, TypeScript, Capacitor, Tailwind", "jagat-training"),
        ("247 Call Receiver", "Calls answered on an 096 number for small businesses", "https://247callreceiver.jagatitlimited.com/", "Live", "Next.js, TypeScript, Prisma", "bd-call-receiver"),
        ("Jagat Marketing", "Promotion tasks for Jagat sites with human checked proof", "https://marketing.jagatitlimited.com/", "Live", "TypeScript", "app-jagat-marketing-salesman"),
    ]),
    ("Company sites and apps", [
        ("Jagat IT", "Jagat IT company site: services, products and careers", "https://jagatitlimited.com/", "Live", "Next.js, TypeScript, Tailwind", "jagat-it-ltd-site"),
        ("Jagat IT Bangladesh", "Every Jagat service in one place, in Bangla", "https://bd.jagatitlimited.com/", "Live", "Next.js, TypeScript", "jagat-it-ltd-site"),
        ("Jagat app", "One store app for the Jagat services in Bangladesh", "", "In progress", "Capacitor, JavaScript", "jagat-app"),
    ]),
]

ME = [
    ("Gulf websites", [
        ("Tajrib", "Saudi driving theory mock test, free questions", "https://tajrib.adminruhulamin.co.uk/", "Live", "HTML, JavaScript, PWA", "middle-east-expansion"),
        ("Tarkhis", "Dubai RTA and SIRA mock tests", "https://tarkhis.adminruhulamin.co.uk/", "Live", "HTML, JavaScript, PWA", "middle-east-expansion"),
        ("Istiqsa", "Saudi salary, rent and end of service calculator", "https://istiqsa.adminruhulamin.co.uk/", "Live", "HTML, JavaScript, PWA", "middle-east-expansion"),
        ("Muhaqqiq", "Check a UAE company, trade licence and VAT TRN", "https://muhaqqiq.adminruhulamin.co.uk/", "Live", "HTML, JavaScript, PWA", "middle-east-expansion"),
        ("Ihtiyat", "Check a Gulf job offer before you pay anything", "https://ihtiyat.adminruhulamin.co.uk/", "Live", "HTML, JavaScript, PWA", "middle-east-expansion"),
        ("Tamrin", "IELTS and PMP practice, every answer explained in Bangla", "https://tamrin.adminruhulamin.co.uk/", "Live", "HTML, JavaScript, PWA", "middle-east-expansion"),
    ]),
]

GROUPS = [
    ("uk", "United Kingdom", "JAGAT IT UK LTD, registered in England and Wales.", UK),
    ("bd", "Bangladesh", "Jagat IT, our Bangladesh business, paid in taka through PayStation.", BD),
    ("me", "Middle East", "Websites for Saudi Arabia, the UAE and the wider Gulf, in English, Arabic and Bangla.", ME),
]


def count(group, status=None):
    return sum(1 for _, rows in group for r in rows if status is None or r[3] == status)


# Demo shop items for the turning ring (real items from our four 3D demo shops).
RING = [
    ("Aurelia GT", "Car showroom", "&pound;64,900", "/demos/car/assets/poster.webp", "/demos/car/"),
    ("Night Pack", "Car showroom", "&pound;1,295", "/demos/car/assets/card-night.webp", "/demos/car/#shop"),
    ("Rose Renewal Cream", "Skin care shop", "&pound;24", "/demos/beauty/assets/card-jar.webp", "/demos/beauty/"),
    ("Gentle Foam Face Wash", "Skin care shop", "&pound;14", "/demos/beauty/assets/card-hands.webp", "/demos/beauty/#shop"),
    ("The Quiet Hours", "Book shop", "&pound;18", "/demos/book/assets/cover.webp", "/demos/book/"),
    ("Paris Bookshop Walks", "Book shop", "&pound;16", "/demos/book/assets/shop-paris.webp", "/demos/book/#shop"),
    ("Heavy Cotton Tee", "Fashion shop", "&pound;24", "/demos/fashion/assets/pexels-11671964.webp", "/demos/fashion/"),
    ("Everyday Shirt", "Fashion shop", "&pound;39", "/demos/fashion/assets/pexels-26601197.webp", "/demos/fashion/#shop"),
]
