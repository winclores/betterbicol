"""Menu item 2: Services. /services/ plus the 16 category pages, from one module.

Each category page answers the four things a person actually needs before they leave the
house: what the service is, what to bring, which office handles it, and how long it takes.
Where we do not yet have the per-LGU detail, the page says so rather than padding.

The national four (employment, contributions, passport, transport) get a different frame
from the twelve LGU ones, because the office is not the city hall and sending someone to
the wrong building is the most expensive mistake this site could make.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
from data import SERVICES, PROVINCES

NATIONAL = {"employment-jobs", "contributions-benefits", "passport-travel-nbi",
            "transport-driving"}

# What to bring, per category. Written from the standard Philippine LGU requirement set.
# Anything that varies by LGU is flagged rather than stated as universal.
BRING = {
    "certificates-vital-records": ["Valid government ID", "Completed request form",
                                   "Details of the record: full name, date, place",
                                   "Authorisation letter and ID if requesting for someone else"],
    "business-permits-licences": ["Barangay clearance", "DTI or SEC registration",
                                  "Lease contract or proof of ownership",
                                  "Previous year's permit for renewals"],
    "taxes-payments": ["Tax declaration number or previous receipt",
                       "Valid ID", "Previous official receipt for real property tax"],
    "health-wellness": ["Valid ID", "PhilHealth number if you have one",
                        "Barangay health record or referral where required"],
    "social-services": ["Valid ID", "Barangay certificate of indigency where applicable",
                        "Birth certificate for senior, PWD or solo parent IDs",
                        "Medical certificate for PWD applications"],
    "education-scholarships": ["Report card or transcript", "Certificate of enrolment",
                               "Barangay certificate of residency", "Income proof"],
    "infrastructure-public-works": ["Lot title or tax declaration", "Building plans",
                                    "Barangay clearance", "Locational clearance"],
    "agriculture-fisheries": ["Valid ID", "Proof of farming or fishing activity",
                              "Fisherfolk or farmer registration number"],
    "public-safety-disaster": ["Valid ID for clearance requests",
                               "Building plans for fire safety inspection"],
    "environment": ["Site plan or location map", "Lot documents",
                    "Barangay endorsement for tree cutting"],
    "garbage-waste": ["Barangay certification for special waste collection",
                      "Business permit for commercial waste arrangements"],
    "housing-land-use": ["Lot title or tax declaration", "Site development plan",
                         "Barangay clearance"],
}

OFFICE = {
    "certificates-vital-records": "Local Civil Registry Office, city or municipal hall",
    "business-permits-licences": "Business Permits and Licensing Office",
    "taxes-payments": "City or Municipal Treasurer's Office",
    "health-wellness": "City or Municipal Health Office and barangay health stations",
    "social-services": "City or Municipal Social Welfare and Development Office",
    "education-scholarships": "Scholarship or Education Office, often under the Mayor",
    "infrastructure-public-works": "City or Municipal Engineering Office",
    "agriculture-fisheries": "City or Municipal Agriculture Office",
    "public-safety-disaster": "DRRM Office and the Bureau of Fire Protection station",
    "environment": "Environment and Natural Resources Office (ENRO)",
    "garbage-waste": "General Services Office or ENRO, varies by LGU",
    "housing-land-use": "Zoning Office or Planning and Development Office",
    "employment-jobs": "PESO at the city or municipal hall, plus DOLE and TESDA regional offices",
    "contributions-benefits": "SSS, PhilHealth and Pag-IBIG branches, not the city hall",
    "passport-travel-nbi": "DFA Consular Office and NBI clearance centres, not the city hall",
    "transport-driving": "LTO district offices and LTFRB Region V, not the city hall",
}

CSS = """
.bb .sgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:20px}
.bb .sc{border:1px solid var(--ln);border-radius:var(--r);padding:18px 20px;background:var(--pg);
display:block;min-width:0}
.bb .sc{cursor:pointer}
.bb .sc:hover{border-color:var(--b);background:#fff}
.bb .sc h3 a{color:var(--d)}
.bb .sc h3{margin:0 0 6px;font-family:var(--fh);font-size:1rem;color:var(--d);line-height:1.3}
.bb .sc p{margin:0;font-size:.84rem;color:var(--ink2);line-height:1.5}
.bb .sc .nat{display:inline-block;margin-top:9px;font-family:ui-monospace,SFMono-Regular,
Menlo,monospace;font-size:.62rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;
color:#08519c;background:#eff3ff;border-radius:99px;padding:3px 9px}
.bb .cols2{display:grid;grid-template-columns:1fr 1fr;gap:26px 34px;margin-top:22px}
.bb .brg{list-style:none;margin:12px 0 0;padding:0}
.bb .brg li{padding:9px 0 9px 26px;border-top:1px solid var(--ln);font-size:.9rem;
color:var(--ink2);position:relative;line-height:1.5}
.bb .brg li:first-child{border-top:0}
.bb .brg li:before{content:"";position:absolute;left:2px;top:16px;width:9px;height:9px;
border-radius:2px;border:2px solid var(--b)}
.bb .ofc{background:var(--pg2);border:1px solid var(--ln);border-radius:var(--r);padding:18px 20px}
.bb .ofc b{display:block;font-family:var(--fh);color:var(--d);font-size:.95rem;margin-bottom:5px}
.bb .ofc p{margin:0;font-size:.89rem;color:var(--ink2);line-height:1.6}
@media(max-width:1000px){.bb .sgrid{grid-template-columns:repeat(2,1fr)}}
@media(max-width:760px){.bb .cols2{grid-template-columns:1fr}}
@media(max-width:520px){.bb .sgrid{grid-template-columns:1fr}}
"""


def card(t, slug, d, _icon):
    """div + data-href, anchor only around the heading text.

    An <a> wrapping <h3> and <p> trips the wpautop gate in shell.py, which is correct:
    WordPress shreds that markup. The whole card stays clickable via the shared script."""
    nat = '<span class="nat">National office</span>' if slug in NATIONAL else ''
    return (f'<div class="sc" data-href="/services/{slug}/">'
            f'<h3><a href="/services/{slug}/">{t}</a></h3><p>{d}</p>{nat}</div>')


def build_index():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Services", "")]) +
        '<p class="kick">Government services</p>'
        '<h1>Sixteen things you can get done, and where</h1>'
        '<p class="lede2">Twelve of these are handled by your city or municipal hall. Four '
        'are national services with offices in Bicol, and sending you to the wrong building '
        'is the most expensive mistake this site could make, so those are marked.</p>'
        '<div class="sgrid">' + "".join(card(*s) for s in SERVICES) + '</div>'
        '<div class="note" style="margin-top:26px"><b>Requirements vary by LGU.</b> RA 11032 '
        'requires every LGU to publish a Citizens Charter listing the exact requirements, '
        'fees and processing times. We list the standard set and are collecting the '
        'per-LGU charters. <a href="/citizens-charter/">Citizens Charter</a> · '
        '<a href="/forms/">Downloadable forms</a></div>'
        '</div></section>' + S.footer() + '</div>')
    ld = [{"@type": "ItemList", "name": "Government services in the Bicol Region",
           "numberOfItems": len(SERVICES),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t,
                                "url": f"https://betterbicol.org/services/{s}/"}
                               for i, (t, s, _, _) in enumerate(SERVICES)]}]
    S.build("services/", "Government Services in Bicol | 16 Categories, 120 LGUs",
            "Certificates, business permits, taxes, health, housing and 11 more categories "
            "for every LGU in the Bicol Region, with requirements and the office that "
            "handles each.",
            body, ld, "services", CSS)


def build_service(t, slug, desc, _icon):
    national = slug in NATIONAL
    bring = BRING.get(slug)
    office = OFFICE[slug]

    bring_html = ''
    if bring:
        bring_html = ('<div><h3 style="margin:0;font-family:var(--fh);font-size:1.05rem;'
                      'color:var(--d)">What to bring</h3>'
                      '<p style="margin:6px 0 0;font-size:.86rem;color:var(--ink3)">'
                      'The standard set. Your LGU may ask for more.</p>'
                      '<ul class="brg">' +
                      "".join(f'<li>{b}</li>' for b in bring) + '</ul></div>')
    else:
        bring_html = ('<div class="todo"><b>Requirements not yet collected</b>'
                      'This is a national service and the requirements are set by the '
                      'agency, not the LGU. We are collecting them from the agency itself '
                      'rather than repeating what other sites say.</div>')

    lgu_note = (
        '<div class="note"><b>This is not handled by your city hall.</b> '
        f'{office}. Going to the municipal hall for this will cost you a trip.</div>'
        if national else
        '<div class="note"><b>Every LGU runs this slightly differently.</b> The fee, the '
        'processing time and the exact form vary. RA 11032 requires each LGU to publish '
        'its Citizens Charter with those specifics, and we are collecting all 120.</div>')

    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Services", "/services/"), (t, "")]) +
        f'<p class="kick">{"National service · offices in Bicol" if national else "LGU service"}</p>'
        f'<h1>{t}</h1>'
        f'<p class="lede2">{desc}</p>'
        '<div class="cols2">' + bring_html +
        f'<div class="ofc"><b>Which office</b><p>{office}</p>'
        '<p style="margin-top:12px"><b style="font-size:.86rem">Processing time</b><br>'
        'Set by each office and published in its Citizens Charter. We do not guess at it.</p>'
        '</div></div>' + lgu_note + '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">By location</p><h2>Find this service near you</h2>'
        '<p>Pick your province, then your city or municipality. LGU pages carry the local '
        'office, contact number and any charter we have collected.</p></div>'
        '<div class="g g3">' + "".join(
            f'<div class="c" data-href="/{p["slug"]}/"><h3 style="margin:0 0 5px;'
            f'font-family:var(--fh);font-size:1.02rem;color:var(--d)">'
            f'<a href="/{p["slug"]}/">{p["name"]}</a></h3>'
            f'<p style="margin:0;font-size:.85rem;color:var(--ink2)">'
            f'{p["n_cities"] + p["n_munis"]} LGUs</p></div>' for p in PROVINCES) +
        '</div></div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">Related</p><h2>Other services</h2></div>'
        '<div class="sgrid">' + "".join(
            card(*s) for s in SERVICES if s[1] != slug and
            ((s[1] in NATIONAL) == national))[:100000] + '</div>'
        '</div></section>' + S.footer() + '</div>')

    ld = [{"@type": "GovernmentService", "name": t, "description": desc,
           "url": f"https://betterbicol.org/services/{slug}/",
           "areaServed": {"@type": "AdministrativeArea", "name": "Bicol Region"},
           "provider": {"@type": "GovernmentOrganization",
                        "name": office}}]

    title = f"{t} in Bicol | Requirements and Office"
    if len(title) < 30:
        title = f"{t} in the Bicol Region | Requirements and Office"
    title = title[:65]
    d = (f"{desc} Which office handles it, what to bring, and how it differs across the "
         f"120 LGUs of the Bicol Region.")
    if len(d) < 140:
        d = d + " Sourced from LGU Citizens Charters where published."
    S.build(f"services/{slug}/", title, d[:164], body, ld, f"svc-{slug}", CSS)


build_index()
for s in SERVICES:
    build_service(*s)
