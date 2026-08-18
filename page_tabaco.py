"""/albay/tabaco/ , the second LGU page.

Written as data plus a shared renderer rather than a second copy of page_legazpi.py. The
next 118 municipalities have to cost minutes, not hours, and the only way that happens is
if adding an LGU means adding a dict.

Sourcing note, and the reason some fields render as "Not sourced" rather than a number:
  47 barangays          PhilAtlas and Wikipedia agree
  140,961 (2020)        PhilAtlas and Wikipedia agree
  117.14 km2            PhilAtlas. Wikipedia says 117.45. Two sources, two numbers, so the
                        figure carries the discrepancy openly instead of picking a winner.
  PSGC code             NOT sourced. Wikipedia shows a 9-digit legacy code; the PSA 10-digit
                        code was not verifiable from either source, so it is left empty.
  2024 population       single source only, marked partial.
  Mayor and vice mayor  single source only, marked partial. Elected officials get the same
                        confidence badges as the Legazpi page, for the same reason: a name
                        published without a check is how a portal like this loses its
                        credibility in one screenshot.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
import section_projects as PR
from data import SERVICES

LGU = {
    "name": "Tabaco",
    "full": "City of Tabaco",
    "province": "Albay",
    "class": "Component city",
    "income_class": "4th income class",
    "district": "1st district of Albay",
    "population": 140961,
    "population_year": "2020 census, PSA",
    "population_2024": 140779,
    "area": "117.14",
    "area_note": "PhilAtlas. Wikipedia gives 117.45, the difference is unresolved.",
    "barangays": 47,
    "psgc": None,
}

BASE = "/albay/tabaco"

OFFICIALS = [
    ("Mayor", "Reynaldo B. Bragais", "partial"),
    ("Vice Mayor", "Baby Glenda O. Bongao", "partial"),
    ("Sangguniang Panlungsod", "10 councillors", "empty"),
    ("Barangay captains", f"{LGU['barangays']} barangays", "empty"),
]

BADGE = {
    "ok": ("Confirmed", "ok", "Two independent sources agree."),
    "partial": ("Single source", "wp", "One source only. Being checked against a second."),
    "empty": ("Not sourced", "pl", "No verified record yet. We will not invent one."),
}

FAQ = [
    ("How many barangays does Tabaco City have?",
     "47 barangays. Both PhilAtlas and Wikipedia agree on the count."),
    ("What is the population of Tabaco City?",
     "140,961 as of the 2020 census by the Philippine Statistics Authority. A 2024 figure of "
     "140,779 appears in one source only and is shown here as unconfirmed."),
    ("Who is the mayor of Tabaco City?",
     "Reynaldo B. Bragais, for the term beginning 30 June 2025, according to one source. We "
     "are checking it against the COMELEC canvass before marking it confirmed."),
    ("Is Tabaco a city or a municipality?",
     "A component city of Albay, 4th income class, in the 1st legislative district."),
]


def n(v):
    return f"{v:,}"


def fact(label, value, sub):
    return f'<div><dt>{label}</dt><dd>{value}<small>{sub}</small></dd></div>'


def official(role, name, conf):
    label, cls, _ = BADGE[conf]
    return (f'<div class="c"><div class="ofh"><h3>{role}</h3>'
            f'<span class="chip {cls}">{label}</span></div><p class="ofn">{name}</p></div>')


CSS = """
.bb .ofh{display:flex;justify-content:space-between;gap:10px;align-items:flex-start}
.bb .ofh h3{margin:0;font-family:var(--fh);font-size:.95rem;color:var(--ink2);font-weight:700}
.bb .ofn{margin:8px 0 0;font-family:var(--fh);font-size:1.12rem;font-weight:800;color:var(--d)}
.bb .conf{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:20px}
.bb .conf div{border:1px solid var(--ln);border-radius:var(--r);padding:14px 16px;background:var(--pg)}
.bb .conf b{display:block;font-size:.85rem;color:var(--d);margin-bottom:4px;font-family:var(--fh)}
.bb .conf p{margin:0;font-size:.81rem;color:var(--ink2);line-height:1.45}
@media(max-width:760px){.bb .conf{grid-template-columns:1fr}}
"""

BODY = (
    '<div class="bb">' + S.TOPBAR + S.header() +
    '<section class="sec"><div class="w">' +
    S.crumb([("Home", "/"), ("Albay", "/albay/"), ("Tabaco City", "")]) +
    '<p class="kick">Albay · Component city</p>'
    f'<h1>{LGU["full"]}</h1>'
    '<p class="lede2">Services, officials and public records for Tabaco City, the port city '
    'on the eastern side of Mayon. Every figure below carries the source it came from, and '
    'anything we could not verify is marked as unverified rather than filled in.</p>'

    '<dl class="facts">' +
    fact("Population", n(LGU["population"]), LGU["population_year"]) +
    fact("Barangays", str(LGU["barangays"]), "PhilAtlas and Wikipedia agree") +
    fact("Land area", LGU["area"] + " km²", "figure disputed, see note") +
    fact("City class", "Component", LGU["income_class"]) +
    fact("PSGC code", "Not sourced", "PSA code not yet verified") +
    '</dl>'

    '<p class="note"><b>Two sources, two land areas.</b> PhilAtlas gives 117.14 km² and '
    'Wikipedia gives 117.45 km². We show the PhilAtlas figure and flag the disagreement '
    'rather than quietly picking one. It will be settled against the PSA record.</p>'
    '</div></section>'

    '<section class="sec alt"><div class="w"><div class="sh">'
    '<p class="kick">Who governs</p><h2>Elected officials</h2>'
    '<p>Each name carries a confidence badge. A single unchecked source is not the same as '
    'a confirmed record, and this page says which is which.</p></div>'
    '<div class="g g4">' + "".join(official(*o) for o in OFFICIALS) + '</div>'
    '<div class="conf">' + "".join(
        f'<div><b>{label}</b><p>{desc}</p></div>'
        for label, _, desc in BADGE.values()) + '</div>'
    '</div></section>'

    '<section class="sec"><div class="w"><div class="sh">'
    '<p class="kick">Services</p><h2>What you can do at the city hall</h2>'
    '<p>The 16 service categories, filtered to Tabaco. Requirements, fees and office hours '
    'are being collected from the city\'s Citizens Charter.</p></div>'
    '<div class="g g4">' + "".join(
        f'<div class="c" data-href="/services/{s}/"><h3 style="margin:0 0 6px;'
        f'font-family:var(--fh);font-size:.98rem;color:var(--d)">'
        f'<a href="/services/{s}/">{t}</a></h3>'
        f'<p style="margin:0;font-size:.85rem;color:var(--ink2);line-height:1.5">{d}</p></div>'
        for t, s, d, _ in SERVICES) + '</div></div></section>'

    + PR.render(LGU["name"], "tabaco", "City of Tabaco", alt=True) +

    '<section class="sec"><div class="w"><div class="sh">'
    '<p class="kick">Questions</p><h2>Tabaco City, answered</h2></div>'
    '<div class="g g2">' + "".join(
        f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1rem;'
        f'color:var(--d)">{q}</h3><p style="margin:0;font-size:.89rem;color:var(--ink2);'
        f'line-height:1.55">{a}</p></div>' for q, a in FAQ) + '</div>'
    '<div class="todo" style="margin-top:24px"><b>Being built</b>'
    f'The {LGU["barangays"]} barangay pages, the budget and procurement records, and the '
    'flood control projects booked in Tabaco. Know this city better than we do? '
    '<a href="/about/#contribute">Add what you know.</a></div>'
    '</div></section>' + S.footer() + '</div>')

LD = [
    {"@type": "City", "name": "Tabaco", "alternateName": "City of Tabaco",
     "url": "https://betterbicol.org/albay/tabaco/",
     "containedInPlace": {"@type": "AdministrativeArea", "name": "Albay"}},
    {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
]

S.build("albay/tabaco/", "Tabaco City Albay | Officials, Services, Barangays",
        "Tabaco City, Albay: 47 barangays, 140,961 residents, elected officials and city "
        "hall services, with the source shown for every figure and gaps marked as unverified.",
        BODY, LD, "tabaco", CSS + PR.CSS)
