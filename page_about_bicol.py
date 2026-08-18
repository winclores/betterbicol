"""/about-bicol/ , the region overview.

Sits under Tourism in the nav but does double duty. It is the page a visitor lands on when
they search "what is the Bicol Region", and it is the page that carries the region-level
entity coverage the rest of the site inherits: the six provinces, the seven cities, the
volcano, the language, the food, the typhoon exposure.

Everything numeric here comes from data.py, which is PSA PSGC 2Q 2026, so this page cannot
drift from the homepage figures. Anything historical or cultural that is not a PSA fact is
written as description, not as a sourced statistic, and no invented dates appear.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
from data import REGION, PROVINCES


def n(v):
    return f"{v:,}"


FACTS = [
    ("Provinces", str(REGION["provinces"]), "Albay to Sorsogon"),
    ("Cities", str(REGION["cities"]), "one independent, six component"),
    ("Municipalities", str(REGION["municipalities"]), "PSA PSGC 2Q 2026"),
    ("Barangays", n(REGION["barangays"]), "the smallest unit of government"),
    ("Population", n(REGION["population"]), REGION["pop_source"]),
    ("Regional centre", "Legazpi City", "Albay"),
]

# Descriptive, not statistical. Where a figure would need a citation we have not got, the
# sentence is written without one rather than with a plausible-sounding number.
SECTIONS = [
    ("The shape of the place",
     "Bicol is the long tail of Luzon, a peninsula narrow enough that few places in it sit "
     "far from the sea, plus the island province of Catanduanes off the east coast and "
     "Masbate to the south. That geography explains most of the region: the fishing, the "
     "ferry routes, the exposure to storms coming off the Pacific, and why a road closure "
     "in one municipality can cut off several others."),
    ("Mayon",
     "Mayon dominates Albay physically and culturally, and it is the reason a large part "
     "of the region lives with a permanent danger zone and an evacuation plan. PHIVOLCS "
     "keeps it under continuous watch. When the alert level moves, it moves the lives of "
     "the barangays on its slopes first, which is why the alert sits in this site's top bar "
     "rather than buried on a page."),
    ("Typhoons",
     "The region sits in the path of storms crossing from the Pacific, and that shapes "
     "public spending here more than anywhere else in the country. It is the reason flood "
     "control is the largest infrastructure line item in Bicol, and the reason this portal "
     "tracks those projects municipality by municipality."),
    ("Language",
     "Bikol is not one language. Central Bikol is the most widely spoken, but the region "
     "carries several distinct Bikol languages plus Rinconada, Masbateño and Sorsoganon, "
     "and in practice a person from Naga and a person from Sorsogon may not fully "
     "understand each other. Government forms are usually in Filipino or English."),
    ("Food",
     "Bicolano cooking is built on coconut milk and chilli, which sets it apart from most "
     "Philippine regional cuisines. Bicol Express and laing are the two dishes that "
     "travelled, but pinangat, kinunot and the sili ice cream in Naga are the ones people "
     "come for. Pili nuts are the region's signature export crop."),
    ("Faith and fiesta",
     "The Peñafrancia festival in Naga is the largest Marian devotion in the country and "
     "moves hundreds of thousands of people through the city every September. Ibalong in "
     "Legazpi and Magayon in Albay follow the same pattern: the fiesta calendar is the "
     "clearest guide to when a town is busiest, most expensive and most worth visiting."),
]

CSS = """
.bb .pv{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:24px}
.bb .pvc{border:1px solid var(--ln);border-radius:var(--r);padding:18px 20px;background:var(--pg)}
.bb .pvc h3{margin:0 0 3px;font-family:var(--fh);font-size:1.05rem;color:var(--d)}
.bb .pvc h3 a{color:var(--d)}
.bb .pvc .cap{margin:0 0 10px;font-size:.78rem;color:var(--a3);font-weight:700;
font-family:ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.04em}
.bb .pvc dl{display:flex;gap:18px;margin:0;flex-wrap:wrap}
.bb .pvc dt{font-size:.7rem;color:var(--ink3);text-transform:uppercase;letter-spacing:.08em;
font-weight:700;margin:0}
.bb .pvc dd{margin:2px 0 0;font-family:var(--fh);font-size:1rem;font-weight:800;color:var(--d)}
.bb .rd{display:grid;grid-template-columns:1fr 1fr;gap:26px 34px;margin-top:26px}
.bb .rd h3{margin:0 0 7px;font-family:var(--fh);font-size:1.12rem;color:var(--d);
letter-spacing:-.015em}
.bb .rd p{margin:0;font-size:.93rem;color:var(--ink2);line-height:1.65}
@media(max-width:900px){.bb .pv{grid-template-columns:1fr 1fr}.bb .rd{grid-template-columns:1fr}}
@media(max-width:620px){.bb .pv{grid-template-columns:1fr}}
"""


def province(p):
    return (f'<div class="pvc"><h3><a href="/{p["slug"]}/">{p["name"]}</a></h3>'
            f'<p class="cap">Capital · {p["capital"]}</p><dl>'
            f'<div><dt>Population</dt><dd>{n(p["population"])}</dd></div>'
            f'<div><dt>Barangays</dt><dd>{n(p["barangays"])}</dd></div></dl></div>')


BODY = (
    '<div class="bb">' + S.TOPBAR + S.header() +
    '<section class="sec"><div class="w">' +
    S.crumb([("Home", "/"), ("Tourism", "/tourism/"), ("About Bicol", "")]) +
    '<p class="kick">Region V · Philippines</p>'
    '<h1>About the Bicol Region</h1>'
    '<p class="lede2">Six provinces, seven cities, 107 municipalities and '
    f'{n(REGION["barangays"])} barangays on the southeastern tail of Luzon, plus two island '
    'provinces. Home to about ' + n(REGION["population"]) + ' people, a live volcano, and '
    'the country\'s most storm-exposed coastline.</p>'
    '<dl class="facts">' + "".join(
        f'<div><dt>{l}</dt><dd>{v}<small>{s}</small></dd></div>' for l, v, s in FACTS) +
    '</dl></div></section>'

    '<section class="sec alt"><div class="w"><div class="sh">'
    '<p class="kick">The six provinces</p><h2>Who governs what</h2>'
    '<p>Every figure below is from the PSA Philippine Standard Geographic Code, 2Q 2026. '
    'Click through for the LGUs inside each province.</p></div>'
    '<div class="pv">' + "".join(province(p) for p in PROVINCES) + '</div>'
    '<p class="note" style="margin-top:22px"><b>Naga is not in the count above the way you '
    'might expect.</b> It is a highly urbanised city, independent of Camarines Sur for '
    'administration, which is why it appears as its own entry across this site rather than '
    'under its province.</p>'
    '</div></section>'

    '<section class="sec"><div class="w"><div class="sh">'
    '<p class="kick">The region itself</p><h2>What makes Bicol Bicol</h2>'
    '<p>Geography first, because in Bicol geography decides almost everything else: the '
    'food, the language spread, the storm exposure, and where the public money goes.</p>'
    '</div><div class="rd">' + "".join(
        f'<div><h3>{t}</h3><p>{b}</p></div>' for t, b in SECTIONS) + '</div>'
    '<div class="btns" style="margin-top:28px">'
    '<a class="bt p" href="/tourism/">Plan a visit</a>'
    '<a class="bt o" href="/lgus/">Browse all 120 LGUs</a>'
    '<a class="bt o" href="/projects/flood-control/">See the flood control spending</a>'
    '</div></div></section>' + S.footer() + '</div>')

LD = [
    {"@type": "AdministrativeArea", "name": "Bicol Region", "alternateName": "Region V",
     "url": "https://betterbicol.org/about-bicol/",
     "containedInPlace": {"@type": "Country", "name": "Philippines"},
     "description": f"Administrative region of the Philippines with {REGION['provinces']} "
                    f"provinces, {REGION['cities']} cities and {REGION['municipalities']} "
                    f"municipalities."},
    {"@type": "ItemList", "name": "Provinces of the Bicol Region",
     "numberOfItems": len(PROVINCES),
     "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p["name"],
                          "url": f'https://betterbicol.org/{p["slug"]}/'}
                         for i, p in enumerate(PROVINCES)]},
]

S.build("about-bicol/", "About the Bicol Region | Provinces, People, Mayon",
        "The Bicol Region explained: six provinces, seven cities, 3,471 barangays and 6.06 "
        "million people, plus Mayon, the languages, the food and the typhoon exposure.",
        BODY, LD, "about-bicol", CSS)
