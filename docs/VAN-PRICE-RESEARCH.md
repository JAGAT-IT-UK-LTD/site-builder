# Man and van price research, manvanwithequipment.co.uk

Checked 17 December 2026 by reading each firm's own price page. R's order (17 Dec 2026): set our price £5 under the competitors.

## Rule

For each band, take each firm's own published figure for a large (LWB) van or the nearest size the firm publishes, take the middle value (median) across firms, round it down to the nearest £5, and that is "typical". Our price is typical minus £5. Where a firm publishes only an hourly rate, its half day is 4 times and its full day 8 times its 2 person hourly rate.

## What each firm publishes

| # | Firm | Page | 1 person + van / hour | 2 people + van / hour | Extra helper / hour | Half day | Full day | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | Easy Man and Van Removals (London) | https://www.easymanandvanremovals.co.uk/hourly-rates/ | £60 (LWB), £70 (Luton) | £90 (LWB), £100 (Luton) | £30 (2 men minus 1 man) | £360 (4 x £90) | £720 (8 x £90) | 2 hour minimum, stairs +£10/h, about £1 a mile long distance |
| 2 | London Man Van | https://london-man-van.com/Prices | £65 (LWB), £75 (Luton) | £85 (LWB), £95 (Luton) | £20 (LWB and Luton steps) | £340 (4 x £85) | £680 (8 x £85) | 2 hour minimum, page says excl. VAT |
| 3 | Removals4London | https://www.removals4london.com/vans-prices/ | £70 (large), £80 (Luton) | £90 (large), £100 (Luton) | £20 | £360 (4 x £90) | £720 (8 x £90) | 2 hour minimum |
| 4 | Fantastic Services | https://www.fantasticservices.com/man-and-van/ and https://www.fantasticservices.com/cost-guides/removals/man-and-van/ | from £43 (1 driver, Transit) | not published | not published | £240 to £400 London guide (mid £320) | £450 to £750 London guide (mid £600) | 2 hour minimum; day figures are their "2026 market rates" guide, not their own price |
| 5 | AnyVan | https://www.anyvan.com/man-and-van/cost | £36 average equivalent | £51 average equivalent | £15 (2 person minus 1 person) | £200 Inner London, 5 hours, 1 person (not used for 2 person bands) | £400 Inner London, 10 hours, 1 person (not used) | fixed inventory pricing, averages |
| 6 | Getamover | https://www.getamover.co.uk/man-with-a-van/ | £40 (Transit), £50 (Luton) | £50 (Transit), £60 (Luton) | £10 (Transit 2 men minus 1 man) | £200 (4 x £50) | £400 (8 x £50) | averages of its listed movers, 2 hour minimum |

## Result

| Band | Values used | Median | Typical (rounded down to £5) | Ours |
|---|---|---|---|---|
| 1 person + large van, per hour | 36, 40, 43, 60, 65, 70 | 51.50 | £50 | **£45** |
| 2 people + large van, per hour | 50, 51, 85, 90, 90 | 85 | £85 | **£80** |
| Each extra helper, per hour | 10, 15, 20, 20, 30 | 20 | £20 | **£15** |
| Half day, 2 people, up to 4 hours | 200, 320, 340, 360, 360 | 340 | £340 | **£335** |
| Full day, 2 people, up to 8 hours | 400, 600, 680, 720, 720 | 680 | £680 | **£675** |

3 people (driver and 2 helpers) = £80 + £15 = £95 an hour.

## Our terms that make the bands fit together

- Hourly: 2 hour minimum, clock from when the driver sets off to the pickup (travel counted up to 30 minutes) until the last item is unloaded, then half hours.
- Half and full day: set price for up to 4 or 8 hours, travel included.
- Parking, congestion and clean air zone charges, tolls and ferries at cost, told before booking.
- No payment on the website. Staff call the customer with a fixed price and the driver; booked only when the customer says yes.

## Where the prices live

`preview/manvanwithequipment.co.uk/` (generated pages: quote page table and FAQ, llms.txt), `assets/quote.js` (live "from" price), and the n8n workflow "Van quote lead" (`Yw2xRiGEAsRXaOSC`, node Check quote) which writes the shown "from" price into the lead email. Change all three together.

## Caveats

- Firms 1 to 3 are London firms; 5 and 6 are national marketplaces with lower averages. The median sits between them.
- Prices can change at any time. Check again before changing ours.
