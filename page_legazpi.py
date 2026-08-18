"""Legazpi City LGU page, /albay/legazpi/.

This is the TEMPLATE for all 120 LGU pages, not a one-off. Everything that varies per LGU
lives in the LGU dict at the top; everything below it is the shared layout. Once this reads
right, the other 119 are a data exercise.

Honesty rule, and it is the whole reason this site ranks: sections we have not sourced yet
render as an explicit "not published yet" state with a link to the primary source. They do
not render as empty, and they never render as invented placeholder names. A fabricated mayor
or a made-up budget figure would be worse than a gap, because the homepage promises
"nothing on this site is estimated and presented as fact".

Every figure below is traceable:
  PSGC code, barangay count, 2024 population   PSA PSGC, /classification/psgc/barangays/0500506000
  Land area, city class, 2020 population        PhilAtlas Legazpi profile
"""
import os
import sys
# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from data import SERVICES
from assets import ICONS
import shell as S
import section_projects as PR

n = lambda v: f"{v:,}"

LGU = {
    "name": "Legazpi",
    "formal": "City of Legazpi",
    "slug": "legazpi",
    "province": "Albay",
    "province_slug": "albay",
    "psgc": "0500506000",
    "class": "Component city",
    "income_class": "1st income class",
    "population": 210616,       # 2024 PSA census
    "population_2020": 209533,  # 2020 PSA census, for the growth line
    "area_km2": 161.61,
    "barangays": 70,
    "role": "Capital of Albay and the regional centre of Bicol",
    "blurb": ("Legazpi is the capital of Albay and the administrative centre of the Bicol Region, "
              "sitting at the foot of Mayon Volcano on Albay Gulf. Regional offices of most "
              "national agencies are here, which is why a lot of Bicol paperwork ends in Legazpi "
              "even when it starts somewhere else."),
}

BASE = f'/{LGU["province_slug"]}/{LGU["slug"]}'

# Sections we can honestly publish today vs sections still to be sourced. Keeping this as
# data rather than prose means the page state is auditable at a glance.
SOURCED = ["PSGC identity", "Population and land area", "Barangay count"]

PENDING = [
    ("Elected officials", f"{BASE}/officials/",
     "Mayor, vice mayor and the Sangguniang Panlungsod, with terms and committee assignments.",
     "Commission on Elections and the city's own postings"),
    ("Departments and offices", f"{BASE}/departments/",
     "City hall departments, what each one actually does, where it sits and how to reach it.",
     "City of Legazpi citizens charter"),
    ("Annual budget", f"{BASE}/budget/",
     "Approved annual budget, statement of receipts and expenditures, and the 20 percent "
     "development fund.",
     "DILG Full Disclosure Policy Portal and BLGF"),
    ("Ordinances and resolutions", f"{BASE}/ordinances/",
     "What the Sangguniang Panlungsod has passed, searchable, with the full text linked.",
     "Sangguniang Panlungsod records"),
    ("Procurement and bids", f"{BASE}/procurement/",
     "Bid opportunities, awards and the contractors behind them.",
     "PhilGEPS and the city bids and awards committee"),
    ("Barangay directory", f"{BASE}/barangays/",
     f"All {LGU['barangays']} barangays with their officials, hall address and contact number.",
     "PSA PSGC and barangay postings"),
]

FAQ = [
    ("What is the population of Legazpi City?",
     f"{n(LGU['population'])} as of the 2024 census by the Philippine Statistics Authority, up "
     f"from {n(LGU['population_2020'])} in 2020."),
    ("How many barangays does Legazpi have?",
     f"{LGU['barangays']} barangays. Most are numbered rather than named, which is why addresses "
     "in the city centre read like Barangay 44 Pawa instead of a place name."),
    ("Is Legazpi the capital of Albay?",
     "Yes. Legazpi is the capital of Albay and also the regional centre of the Bicol Region, so it "
     "hosts the regional offices of most national government agencies."),
    ("What is Legazpi City's PSGC code?",
     f"{LGU['psgc']}. That is the Philippine Standard Geographic Code the PSA uses to identify the "
     "city in every official dataset."),
    ("Is Legazpi a highly urbanised city?",
     "No. Legazpi is a component city of Albay, so its residents still vote for provincial "
     "officials and it remains under provincial supervision."),
    ("How do I get a business permit in Legazpi?",
     "Through the Business Permits and Licensing Office at Legazpi City Hall. The requirements and "
     "the fee schedule are set out in the city's citizens charter, which we link to on the "
     "services page rather than paraphrasing."),
]

body = []
A = body.append

A('<div class="bb">')
A(S.TOPBAR)
A(S.header())

# Hero
A('<section class="hr hrl"><div class="w">'
  + S.crumb([("Home", "/"), (LGU["province"], f'/{LGU["province_slug"]}/'),
             (LGU["name"], f'{BASE}/')]) +
  f'<p class="kick">{LGU["province"]} · Region V</p>'
  f'<h1>{LGU["formal"]}</h1>'
  f'<p class="ld">{LGU["role"]}. Officials, budgets, ordinances and public services, '
  'linked back to the record that published them.</p>'
  '<div class="btns"><a class="bt p" href="#services">City services</a>'
  '<a class="bt s" href="#government">Government and money</a></div>'
  '</div></section>')

# Facts strip. Every cell carries its own source note so no figure floats unattributed.
A('<section class="sec"><div class="w"><div class="sh">'
  '<p class="kick">At a glance</p><h2>What the record says</h2>'
  f'<p>{LGU["blurb"]}</p></div>'
  '<dl class="facts">'
  f'<div><dt>Population</dt><dd>{n(LGU["population"])}<small>2024 census, PSA</small></dd></div>'
  f'<div><dt>Barangays</dt><dd>{LGU["barangays"]}<small>as of 31 July 2025</small></dd></div>'
  f'<div><dt>Land area</dt><dd>{LGU["area_km2"]} km²<small>PhilAtlas</small></dd></div>'
  f'<div><dt>City class</dt><dd>Component<small>{LGU["income_class"]}</small></dd></div>'
  f'<div><dt>PSGC code</dt><dd>{LGU["psgc"]}<small>PSA standard code</small></dd></div>'
  '</dl></div></section>')

# Services, scoped to this LGU
A('<section class="sec alt" id="services"><div class="w"><div class="sh">'
  '<p class="kick">Public services</p><h2>What you came here to do</h2>'
  f'<p>The services Legazpi City Hall actually provides, with requirements, fees and steps. '
  'Where the city publishes a citizens charter, we link the charter rather than retyping it.</p>'
  '</div>')
# Points at the regional service pages, not LGU-scoped ones.
#
# This used to link {BASE}/services/<slug>/, i.e. /albay/legazpi/services/taxes-payments/, for
# all sixteen services. None of those pages exist and none are planned soon, so the page shipped
# sixteen links to 404s. page_tabaco.py and the city template both already point at the regional
# /services/<slug>/ pages, which do exist and which carry the requirements, fees and steps a
# resident is actually after. Legazpi was the outlier.
A('<div class="g g4">' + "".join(
    f'<div class="c" data-href="/services/{s}/"><div class="ic">'
    f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg></div>'
    f'<h3><a href="/services/{s}/">{t}</a></h3><p>{d}</p></div>'
    for t, s, d, i in SERVICES) + '</div></div></section>')

# Government and money. This is the honest-gaps section.
A('<section class="sec" id="government"><div class="w"><div class="sh">'
  '<p class="kick">Government and money</p><h2>What Legazpi has not published yet</h2>'
  '<p>These sections are not published yet. Rather than fill them with an estimate, here is '
  'exactly what each one will contain and which record it will come from.</p></div>')
A('<div class="g g3">' + "".join(
    f'<div class="todo"><b>{t}</b><p>{d}</p>'
    f'<p class="prov">Source: {src}</p></div>' for t, h, d, src in PENDING) + '</div>')
A('<div class="note"><b>Want one of these filled in first?</b> BetterBicol is open source and '
  'run by volunteers. If you have the records, or you live in Legazpi and know where they are '
  'posted, <a href="/about/#contribute">take a section</a>.</div>')
A('<div class="btns" style="margin-top:24px">'
  f'<a class="bt p" href="{BASE}/officials/">Mayor, vice mayor and the council</a>'
  '<a class="bt o" href="/government/officials/">Officials across Bicol</a>'
  '</div>')
A('</div></section>')

# The reusable public-money section, same template as every other LGU page.
A(PR.render(LGU["name"], "legazpi", "City of Legazpi", alt=True))

# Barangays
A('<section class="sec"><div class="w"><div class="sh">'
  f'<p class="kick">Barangays</p><h2>{LGU["barangays"]} barangays</h2>'
  '<p>Legazpi numbers most of its barangays instead of naming them, so the directory lists both '
  'the number and the local name where one exists. Officials and contact numbers are added as '
  'each barangay is verified.</p></div>'
  f'<div class="todo"><b>Barangay directory in progress</b>'
  f'<p>All {LGU["barangays"]} barangays are confirmed against the PSA PSGC list. Officials and '
  'hall contact details are being collected barangay by barangay.</p>'
  f'<p class="prov">Source: PSA PSGC, City of Legazpi, code {LGU["psgc"]}</p></div>'
  '</div></section>')

# FAQ
A('<section class="sec alt"><div class="w"><div class="sh">'
  '<p class="kick">Questions</p><h2>People also ask about Legazpi</h2></div><div class="faq">' +
  "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ) +
  '</div></div></section>')

# Sources
A('<section class="sec"><div class="w"><div class="sh">'
  '<p class="kick">Provenance</p><h2>Where these figures come from</h2>'
  '<p>Every number on this page is traceable. Check any of them.</p></div>'
  '<ul class="prov2">'
  f'<li><a href="https://psa.gov.ph/classification/psgc/barangays/{LGU["psgc"]}" rel="noopener nofollow">'
  'PSA PSGC, City of Legazpi</a><span>PSGC code, barangay count, 2024 census population, '
  'income class</span></li>'
  '<li><a href="https://www.philatlas.com/luzon/r05/albay/legazpi.html" rel="noopener nofollow">'
  'PhilAtlas, Legazpi City</a><span>Land area, city classification, 2020 census population</span></li>'
  '<li><a href="https://fdpp.dilg.gov.ph/" rel="noopener nofollow">'
  'DILG Full Disclosure Policy Portal</a><span>Budgets and procurement, once published</span></li>'
  '</ul></div></section>')

A('<section class="sec alt"><div class="w"><div class="cta">'
  '<h2>Know Legazpi better than we do?</h2>'
  '<p>Officials, budgets and barangay contacts are still open. If you can source one, it goes up '
  'with your name on the contribution.</p>'
  '<a class="bt p" href="/about/#contribute">Take a section</a>'
  '</div></div></section>')

A(S.footer())
A('</div>')

CSS = """
.bb .hrl{min-height:0;padding:34px 0 64px}
.bb .hrl h1{max-width:none;font-size:clamp(2rem,1.2rem+2.4vw,3.1rem);line-height:1.08}
.bb .hrl .ld{max-width:58ch}
.bb .todo .prov{margin:10px 0 0;font-size:.8rem;color:var(--ink3);font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
.bb .prov2{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.bb .prov2 li{background:var(--pg);border:1px solid var(--ln);border-radius:11px;padding:14px 18px;display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline}
.bb .prov2 a{font-weight:700;font-size:.94rem}
.bb .prov2 span{color:var(--ink2);font-size:.87rem}
.bb .faq details{border-bottom:1px solid var(--ln)}
.bb .faq summary{cursor:pointer;list-style:none;padding:17px 30px 17px 0;font-family:var(--fh);font-weight:700;color:var(--d);position:relative;font-size:1rem}
.bb .faq summary::-webkit-details-marker{display:none}
.bb .faq summary::after{content:"";position:absolute;right:6px;top:24px;width:9px;height:9px;border-right:2px solid var(--ink3);border-bottom:2px solid var(--ink3);transform:rotate(45deg)}
.bb .faq details[open] summary::after{transform:rotate(-135deg);top:27px}
.bb .faq p{margin:0 0 18px;color:var(--ink2);font-size:.94rem;max-width:78ch}
.bb .faq details::details-content{content-visibility:visible;block-size:auto}
.bb .faq details:not([open])::details-content{content-visibility:hidden;block-size:0}
"""

TITLE = "Legazpi City Government | Services, Officials, Budget"
META = ("Legazpi City government guide: 70 barangays, 210,616 residents, public services, "
        "officials and budgets, each figure linked back to the PSA or DILG record.")

LD = [
    {"@type": "City", "@id": f'{S.SITE}{BASE}/#city', "name": LGU["formal"],
     "alternateName": "Legazpi", "url": f'{S.SITE}{BASE}/',
     "description": LGU["blurb"],
     "containedInPlace": {"@type": "AdministrativeArea", "name": "Albay",
                          "containedInPlace": {"@type": "AdministrativeArea",
                                               "name": "Bicol Region",
                                               "addressCountry": "PH"}},
     "identifier": {"@type": "PropertyValue", "propertyID": "PSGC", "value": LGU["psgc"]}},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{S.SITE}/"},
        {"@type": "ListItem", "position": 2, "name": "Albay",
         "item": f'{S.SITE}/{LGU["province_slug"]}/'},
        {"@type": "ListItem", "position": 3, "name": LGU["name"], "item": f'{S.SITE}{BASE}/'}]},
    {"@type": "ItemList", "name": f'Public services in {LGU["formal"]}',
     "numberOfItems": len(SERVICES),
     "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t,
                          "url": f'{S.SITE}/services/{s}/'}
                         for i, (t, s, _, _) in enumerate(SERVICES)]},
    {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
]

S.build(f'{LGU["province_slug"]}/{LGU["slug"]}/', TITLE, META, "".join(body), LD, "legazpi", page_css=CSS + PR.CSS)
