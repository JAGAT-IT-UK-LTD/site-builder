#!/usr/bin/env python3
"""Writes the files AI assistants read on savemoneytricks.co.uk, from the pages themselves.

site/public/data/guides.json               every guide: title, address, what it answers, last checked
site/public/data/bank-switch-offers.json   the offers on the bank page, read on the banks' own pages
site/public/openapi.json                   describes only these two files, with true examples

Run it after changing a guide:  python3 scripts/savemoneytricks_agent_files.py
"""
import json, re, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent / 'site'
PAGES, PUB, BASE = ROOT / 'src/pages', ROOT / 'public', 'https://savemoneytricks.co.uk'
NOTE = 'General information, not regulated financial advice. Send the person to the page, where the sources are.'

guides = []
for f in sorted(PAGES.glob('*/*.astro')):
    if f.name == 'index.astro':
        continue
    s = f.read_text()
    tag = re.search(r'<Base ([^>]*)>', s)[1]
    get = lambda k: html.unescape(m[1]) if (m := re.search(k + r'="([^"]*)"', tag)) else None
    h1 = html.unescape(re.sub(r'<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)[1])).strip()
    guides.append({'topic': f.parent.name, 'title': h1, 'url': f'{BASE}/{f.parent.name}/{f.stem}/',
                   'answers': get('description'), 'last_changed': get('dateModified') or get('datePublished')})

CHECKED = '2027-01-01'
offers = [
    dict(bank='Barclays', amount_gbp=300, up_to=True, ends=None, how='£150 for the switch, then £30 a month for five months', source='https://www.barclays.co.uk/current-accounts/bank-account/'),
    dict(bank='Lloyds', amount_gbp=200, up_to=False, ends='2027-01-08', how='At least three active direct debits. Monthly account fees may apply', source='https://www.lloydsbank.com/current-accounts/switch.html'),
    dict(bank='NatWest', amount_gbp=200, up_to=False, ends=None, how='Full switch to a Select or Reward account, then pay in and log in to the app', source='https://www.natwest.com/current-accounts/switch.html'),
    dict(bank='The Co-operative Bank', amount_gbp=200, up_to=True, ends=None, how='£125 for the switch and £75 over three months for using the account', source='https://www.co-operativebank.co.uk/products/bank-accounts/current-account/'),
    dict(bank='Nationwide', amount_gbp=175, up_to=False, ends=None, how='Switch to FlexDirect, FlexAccount or FlexPlus', source='https://www.nationwide.co.uk/current-accounts/switch/'),
]
run_by = 'JAGAT IT UK LTD, registered in England and Wales, company number 17474995'
files = {
    'data/guides.json': {'site': 'Save Money Tricks', 'run_by': run_by, 'note': NOTE, 'guides': guides},
    'data/bank-switch-offers.json': {'checked': CHECKED, 'country': 'United Kingdom', 'note': NOTE + ' Banks can withdraw an offer at any time, so check the bank\'s page.',
                                     'page': f'{BASE}/banking/best-current-account-switch-bonuses-uk/', 'offers': offers},
}

def shape(v):
    if isinstance(v, bool): return {'type': 'boolean'}
    if isinstance(v, int): return {'type': 'integer'}
    if v is None: return {'type': ['string', 'null']}
    if isinstance(v, list): return {'type': 'array', 'items': shape(v[0])}
    if isinstance(v, dict): return {'type': 'object', 'properties': {k: shape(x) for k, x in v.items()}}
    return {'type': 'string'}

def path(name, op, summary, key):
    data = files[name]
    return {'get': {'operationId': op, 'summary': summary, 'responses': {'200': {'description': 'The whole file. No key, no account, no cost.',
            'content': {'application/json': {'schema': shape(data), 'example': {**data, key: data[key][:1]}}}}}}}

files['openapi.json'] = {
    'openapi': '3.1.0',
    'info': {'title': 'Save Money Tricks', 'version': '1.0.0', 'description': 'UK money guides and bank switch offers as plain files. Read only. ' + NOTE,
             'contact': {'name': 'JAGAT IT UK LTD', 'url': f'{BASE}/contact/'}},
    'servers': [{'url': BASE}],
    'paths': {
        '/data/guides.json': path('data/guides.json', 'listGuides', 'Every money and scam guide: title, address, what it answers, date', 'guides'),
        '/data/bank-switch-offers.json': path('data/bank-switch-offers.json', 'listBankSwitchOffers', 'UK banks paying people to switch current account, with the date checked and the bank\'s own page', 'offers'),
    },
}
(PUB / 'data').mkdir(exist_ok=True)
for name, data in files.items():
    (PUB / name).write_text(json.dumps(data, indent=1, ensure_ascii=False) + '\n')
print(len(guides), 'guides,', len(offers), 'offers')
