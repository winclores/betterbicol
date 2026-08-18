"""The five remaining Bicol cities, from one module.

  /camarines-sur/naga/          independent component city, and the best LGU site in Bicol
  /sorsogon/sorsogon-city/      third best disclosure record, and it blocks search engines
  /albay/ligao/                 blocks automated access
  /camarines-sur/iriga/         blocks automated access
  /masbate/masbate-city/        blocks automated access

This finishes the seven cities. page_legazpi.py and page_tabaco.py were each written as their
own module, which was the right call for the first two and the wrong pattern for the next
118. This is the replacement: a dict per LGU and one renderer.

Every field carries a confidence badge and the badges are not decoration. "Single source"
means exactly one source said it and we have not checked a second, and it is printed that
way rather than rounded up to a fact. Two fields are deliberately withheld:

  Iriga land area     Wikipedia gives 28.45 km2. That is implausibly small for a city of 36
                      barangays and 115,306 people, and we could not confirm it against a
                      second source, so the field says so instead of printing a number we
                      do not believe.
  Masbate City area   not stated in the source we checked. Left empty.

The website row on each page carries the finding from our own transparency audit, including
the two we got wrong first time. Masbate City and Sorsogon City were recorded as having no
website at all on 17 August 2026; both have one, and each page says so.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
import section_projects as PR
import built as B
from data import SERVICES

AUDITED = "17 August 2026"

CITIES = [
    {
        "slug": "naga", "prov_slug": None, "name": "Naga",
        "full": "City of Naga", "province": "Camarines Sur",
        "class": "Independent component city",
        "class_note": "Not under provincial supervision. Its residents do not vote for "
                      "Camarines Sur provincial officials.",
        "income": "1st city income class", "income_src": "ok",
        "district": "3rd district of Camarines Sur",
        "population": 210545, "pop_year": "2024 census",
        "barangays": 27, "area": "84.48", "psgc": "0501724000",
        "conf": {"psgc": "ok", "area": "partial", "pop": "ok", "brgy": "ok"},
        # Mayor and Vice Mayor moved from "partial" to "ok" on 18 August 2026: the city's
        # own site names both, which is a second independent source agreeing with the first.
        # https://www2.naga.gov.ph/office-service/city-mayors-office/ and
        # https://www2.naga.gov.ph/office-service/sangguniang-panlungsod-office/
        "officials": [("Mayor", "Maria Leonor G. Robredo", "ok"),
                      ("Vice Mayor", "Gabriel H. Bordado, Jr.", "ok"),
                      ("Sangguniang Panlungsod", "12 councillors, on their own page", "partial"),
                      ("Barangay captains", "27 barangays, none collected", "empty")],
        # The 15th Sangguniang Panlungsod, as the city publishes it on
        # https://www2.naga.gov.ph/offices-and-departments-3/ , read 18 August 2026.
        # Twelve regular members. The two ex-officio seats, the Liga ng mga Barangay
        # president and the Sangguniang Kabataan federation president, are not named on
        # any page we found, so they are not invented here.
        "council": ["Elmer S. Baldemoro", "Jessie R. Albeus", "Ghiel G. Rosales",
                    'Vito "Butch" Borja II', "Gilda Gayle R. Abonal-Gomez",
                    "Melvin Ramon G. Buenafe", "Wilfredo Jude A. Diokno",
                    "Francisco M. Mendoza", "Allan Reiz C. Macaraig",
                    "David Casper Nathan A. Sergio", "Ma. Corazon M. Peñaflor",
                    "Jefson Romeo B. Felix"],
        "council_src": "https://www2.naga.gov.ph/offices-and-departments-3/",
        "council_label": "15th Sangguniang Panlungsod",
        "site": "https://www2.naga.gov.ph/",
        "site_score": "7/12",
        "site_note": "The best LGU website in Bicol and it is not close. Publishes a Full "
                     "Disclosure Policy section, annual budget, bids and projects, a Citizens "
                     "Charter, ordinances back to 2026, executive orders archived to 2004, "
                     "and a separate People's Budget Portal. The one structural problem is "
                     "that the content sits on the www2 subdomain while naga.gov.ph is the "
                     "canonical name, which splits citations and search authority across two "
                     "hostnames for no benefit.",
        "blurb": "The commercial and educational centre of Camarines Sur, and the only "
                 "independent city in Bicol. Home of the Peñafrancia devotion, the largest "
                 "Marian gathering in the Philippines.",
    },
    {
        "slug": "sorsogon-city", "prov_slug": "sorsogon", "name": "Sorsogon City",
        "full": "City of Sorsogon", "province": "Sorsogon",
        "class": "Component city", "class_note": "The provincial capital of Sorsogon.",
        "income": None, "income_src": "empty",
        "district": None,
        "population": 187670, "pop_year": "2024 census",
        "barangays": 64, "area": "312.92", "psgc": None,
        "conf": {"psgc": "empty", "area": "partial", "pop": "ok", "brgy": "ok"},
        "officials": [("Mayor", "Ester Hamor", "partial"),
                      ("Vice Mayor", "Eric Dioneda", "partial"),
                      ("Sangguniang Panlungsod", "councillors not yet listed", "empty"),
                      ("Barangay captains", "64 barangays, none collected", "empty")],
        "site": "https://sorsogoncity.gov.ph/",
        "site_score": "6/12",
        "site_note": "The third strongest disclosure record in the region, and almost nobody "
                     "can find it. The site carries a Full Disclosure Policy section, a BAC "
                     "bulletin board, an Annual Procurement Plan, a Citizens Charter and "
                     "executive orders. It also serves \"noindex, nofollow\" to search "
                     "engines, which tells Google not to list any of it. We initially "
                     "recorded this city as having no website at all for exactly that "
                     "reason, and the correction is on our audit page. A government that "
                     "does the work and then hides it from search gets no credit from the "
                     "residents it was for.",
        "blurb": "The capital of Sorsogon and the last city before the Matnog crossing to "
                 "Samar. Sixty-four barangays, the most of any city in the region.",
    },
    {
        "slug": "ligao", "prov_slug": "albay", "name": "Ligao",
        "full": "City of Ligao", "province": "Albay",
        "class": "Component city", "class_note": None,
        "income": "4th city income class", "income_src": "partial",
        "district": "3rd district of Albay",
        "population": 119779, "pop_year": "2024 census",
        "barangays": 55, "area": "246.75", "psgc": "050508000",
        "conf": {"psgc": "partial", "area": "partial", "pop": "ok", "brgy": "ok"},
        "officials": [("Mayor", "Fernando Vallejo Gonzalez", "partial"),
                      ("Vice Mayor", "Jaypee David", "partial"),
                      ("Sangguniang Panlungsod", "councillors not yet listed", "empty"),
                      ("Barangay captains", "55 barangays, none collected", "empty")],
        "site": "https://ligaocity.albay.gov.ph/",
        "site_score": None,
        "site_note": "Returns HTTP 403 to automated requests, so we could not audit its "
                     "disclosures. The site is live in an ordinary browser. It is also "
                     "hosted under the albay.gov.ph provincial domain rather than its own, "
                     "which means the city's web presence depends on the province keeping "
                     "that domain running, and the province's own site has not been updated "
                     "since January 2023.",
        "blurb": "An agricultural city in western Albay with 55 barangays, the second most "
                 "of any city in the region.",
    },
    {
        "slug": "iriga", "prov_slug": "camarines-sur", "name": "Iriga",
        "full": "City of Iriga", "province": "Camarines Sur",
        "class": "Component city", "class_note": None,
        "income": None, "income_src": "empty",
        "district": None,
        "population": 115306, "pop_year": "2024 census",
        "barangays": 36, "area": None, "psgc": None,
        "conf": {"psgc": "empty", "area": "empty", "pop": "ok", "brgy": "ok"},
        "area_why": "Our source gives 28.45 km squared. For a city of 36 barangays and "
                    "115,306 residents that figure looks wrong, and we could not confirm it "
                    "against a second source. We would rather leave it blank than publish a "
                    "number we do not believe.",
        "officials": [("Mayor", "Rex C. Oliva", "partial"),
                      ("Vice Mayor", "not yet sourced", "empty"),
                      ("Sangguniang Panlungsod", "councillors not yet listed", "empty"),
                      ("Barangay captains", "36 barangays, none collected", "empty")],
        "site": "https://iriga.gov.ph/",
        "site_score": None,
        "site_note": "Returns HTTP 403 to automated requests, so we could not audit its "
                     "disclosures. The site is live in an ordinary browser. Blocking "
                     "automated access also blocks the crawlers and tools that would index "
                     "whatever the city does publish, which makes the disclosure harder to "
                     "find rather than more secure.",
        "blurb": "A city at the foot of Mount Iriga in the Rinconada area of Camarines Sur, "
                 "and the centre of the Rinconada Bikol language.",
    },
    {
        "slug": "masbate-city", "prov_slug": "masbate", "name": "Masbate City",
        "full": "City of Masbate", "province": "Masbate",
        "class": "Component city", "class_note": "The provincial capital of Masbate.",
        "income": "1st class", "income_src": "partial",
        "district": None,
        "population": 104011, "pop_year": "2024 census",
        "barangays": 30, "area": None, "psgc": None,
        "conf": {"psgc": "empty", "area": "empty", "pop": "ok", "brgy": "ok"},
        "area_why": "Not stated in the source we checked. The same source gives 300 square "
                    "kilometres of municipal waters, which is a different measurement and "
                    "not a substitute for land area.",
        "officials": [("Mayor", "not yet sourced", "empty"),
                      ("Vice Mayor", "not yet sourced", "empty"),
                      ("Sangguniang Panlungsod", "councillors not yet listed", "empty"),
                      ("Barangay captains", "30 barangays, none collected", "empty")],
        "site": "https://cityofmasbate.gov.ph/",
        "site_score": None,
        "site_note": "Returns HTTP 403 to automated requests, so we could not audit its "
                     "disclosures. On 17 August 2026 we first recorded this city as having "
                     "no website at all, because searching for one returned nothing "
                     "official. The site exists; our method was the problem, and the "
                     "correction is logged on our audit page rather than quietly applied.",
        "blurb": "The capital of the island province of Masbate, reached by sea and by air. "
                 "Cattle country, and host of the Rodeo Masbateño.",
    },
]

BADGE = {
    "ok": ("Confirmed", "ok"),
    "partial": ("Single source", "wp"),
    "empty": ("Not sourced", "pl"),
}

CSS = """
.bb .cfacts{display:grid;grid-template-columns:repeat(auto-fit,minmax(178px,1fr));gap:1px;
background:var(--ln);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden;margin-top:22px}
.bb .cfacts>div{background:var(--pg);padding:17px 19px}
.bb .cfacts dt{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.65rem;
font-weight:700;letter-spacing:.11em;text-transform:uppercase;color:var(--ink3);margin-bottom:7px}
.bb .cfacts dd{margin:0;font-family:var(--fh);font-size:1.32rem;font-weight:800;color:var(--d);
line-height:1.1}
.bb .cfacts dd.na{font-size:.95rem;font-weight:700;color:var(--ink3)}
.bb .bdg{display:inline-block;margin-top:8px;font-family:ui-monospace,SFMono-Regular,Menlo,
monospace;font-size:.58rem;font-weight:700;letter-spacing:.09em;text-transform:uppercase;
padding:3px 8px;border-radius:99px}
.bb .bdg.ok{background:#c6dbef;color:#08519c}
.bb .bdg.wp{background:#eff3ff;color:#08519c}
.bb .bdg.pl{background:#f3ece4;color:#7d6a55}
.bb .offr{border-top:1px solid var(--ln);padding:15px 0;display:grid;
grid-template-columns:220px 1fr auto;gap:0 18px;align-items:baseline}
.bb .offr:first-child{border-top:0}
.bb .offr .role{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.68rem;
font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:var(--ink3)}
.bb .offr .nm{font-family:var(--fh);font-size:1.02rem;color:var(--d)}
.bb .offr .nm.none{font-family:var(--fb);font-size:.9rem;color:var(--ink3);font-style:italic}
.bb .wsite{border:1px solid var(--ln);border-radius:var(--r);background:var(--pg);
padding:20px 22px;margin-top:22px}
.bb .wsite .wh{display:flex;flex-wrap:wrap;align-items:baseline;gap:0 12px;margin-bottom:6px}
.bb .wsite h3{margin:0;font-family:var(--fh);font-size:1.08rem;color:var(--d)}
.bb .wsite .sc{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.63rem;
font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:3px 10px;border-radius:99px;
background:#c6dbef;color:#08519c}
.bb .wsite .sc.no{background:#f6e2d0;color:#8f4a1f}
.bb .wsite .u{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.74rem;
margin:0 0 10px;word-break:break-all}
.bb .wsite .u a{color:var(--a3)}
.bb .wsite p{margin:0;font-size:.9rem;color:var(--ink2);line-height:1.65}
.bb .dsrc{display:block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.7rem;color:var(--ink3);margin-top:14px;letter-spacing:.02em;line-height:1.7}
.bb .dsrc a{display:inline;font-weight:700;color:var(--a3)}
@media(max-width:640px){.bb .offr{grid-template-columns:1fr;gap:4px}}
"""


def n(v):
    return f"{v:,}"


def fact(label, value, conf, sub=""):
    lab, cls = BADGE[conf]
    na = "" if value else " class=\"na\""
    val = value if value else "Not sourced"
    return (f'<div><dt>{label}</dt><dd{na}>{val}</dd>'
            f'<span class="bdg {cls}">{lab}</span></div>')


def council_block(c):
    """The council list where the LGU publishes one, the ask where it does not.

    Three branches, and the first one is the point. Once an LGU has its own officials page the
    full council list moves there and this section keeps only a pointer, because publishing
    fourteen names on both pages would have the LGU page competing with its own child for
    "[city] councilors" and neither would win.
    """
    if B.officials_exist(c["prov_slug"], c["slug"]):
        path = B.officials_path(c["prov_slug"], c["slug"])
        return ('<div class="todo" style="margin-top:24px">'
                f'<b>All {len(c["council"])} councillors, on their own page</b>'
                f'The full {c["council_label"]}, the source each name came from and the '
                f'barangay picture, are on the {c["name"]} officials page rather than repeated '
                f'here. <a href="{path}">Who governs {c["name"]}.</a></div>'
                '<div class="btns" style="margin-top:18px">'
                f'<a class="bt p" href="{path}">Mayor, vice mayor and {len(c["council"])} '
                f'councillors</a>'
                '<a class="bt o" href="/government/officials/">Officials across Bicol</a>'
                '</div>')
    if not c.get("council"):
        return ('<div class="todo" style="margin-top:24px"><b>Have the council list?</b>'
                f'The Sangguniang Panlungsod of {c["name"]} is a public body and its '
                'membership is a public fact, and we still do not have it. If you can point '
                'us at the official list, <a href="/contact/">send it</a> and it goes up '
                'with attribution.</div>')
    names = "".join(f'<li>{nm}</li>' for nm in c["council"])
    return (
        '<div style="margin-top:30px"><div class="stg">'
        f'<h3>Sangguniang Panlungsod of {c["name"]}</h3>'
        f'<span>{len(c["council"])} regular members</span>'
        '<span class="sflag">published</span></div>'
        f'<ol class="cnl">{names}</ol>'
        f'<p class="dsrc">As the city publishes it, read {PULLED}. '
        f'<a class="ex" href="{c["council_src"]}" target="_blank" rel="noopener '
        f'noreferrer">The city hall directory.</a> The two ex-officio seats, the Liga ng mga '
        f'Barangay president and the Sangguniang Kabataan federation president, are not named '
        f'on any page we found, so they are not listed. The city publishes no photographs of '
        f'its officials, so this page carries none. '
        f'<a href="/corrections/">Something out of date?</a></p></div>')


# The grid background is the PAGE colour, not the line colour, and each cell draws its own
# 1px ring. The usual trick, colouring the container and letting a 1px gap show through, left
# the last row's unfilled cells rendering as one solid blue block whenever the member count
# was not a multiple of the responsive column count. Twelve names in a five-column grid is
# exactly that case.
COUNCIL_CSS = """
.bb .cnl{margin:0;padding:0;list-style:none;counter-reset:cn;
display:grid;grid-template-columns:repeat(auto-fit,minmax(258px,1fr));gap:1px;
background:var(--pg);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden}
.bb .cnl li{counter-increment:cn;box-shadow:0 0 0 1px var(--ln);padding:13px 17px;font-size:.93rem;
color:var(--d);display:flex;gap:11px;align-items:baseline}
.bb .cnl li::before{content:counter(cn);font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.68rem;font-weight:700;color:var(--ink3);min-width:15px}
"""

PULLED = "18 August 2026"


def build(c):
    # Naga is an independent city, not under provincial supervision, so it gets a
    # top-level URL rather than sitting under a province it does not answer to.
    base = f'/{c["prov_slug"]}/{c["slug"]}/' if c["prov_slug"] else f'/{c["slug"]}/'
    site_badge = (f'<span class="sc">{c["site_score"]} on our audit</span>'
                  if c["site_score"] else '<span class="sc no">Could not audit</span>')

    area_note = ''
    if not c["area"] and c.get("area_why"):
        area_note = (f'<div class="note" style="margin-top:20px"><b>Why the land area is '
                     f'blank.</b> {c["area_why"]}</div>')

    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("All LGUs", "/lgus/"),
                 (c["province"], f'/{c["prov_slug"]}/'), (c["name"], "")]
                if c["prov_slug"] else
                [("Home", "/"), ("All LGUs", "/lgus/"), (c["name"], "")]) +
        f'<p class="kick">{c["province"]} · {c["class"]}</p>'
        f'<h1>{c["full"]}</h1>'
        f'<p class="lede2">{c["blurb"]}</p>'
        '<dl class="cfacts">' +
        fact("Population", n(c["population"]), c["conf"]["pop"]) +
        fact("Barangays", str(c["barangays"]), c["conf"]["brgy"]) +
        fact("Land area", f'{c["area"]} km²' if c["area"] else None, c["conf"]["area"]) +
        fact("PSGC code", c["psgc"], c["conf"]["psgc"]) +
        fact("Income class", c["income"], c["income_src"]) +
        fact("District", c["district"], "partial" if c["district"] else "empty") +
        '</dl>' + area_note +
        (f'<div class="note" style="margin-top:20px"><b>{c["class"]}.</b> '
         f'{c["class_note"]}</div>' if c.get("class_note") else '') +
        f'<p class="dsrc">Population figure is the {c["pop_year"]}. Badges mean what they '
        f'say: <b>Confirmed</b> is two independent sources agreeing, <b>Single source</b> is '
        f'one source not yet checked against a second, <b>Not sourced</b> is a field we will '
        f'leave empty rather than fill. <a href="/data-sources/">Our sources.</a></p>'
        '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">The official website</p><h2>What this city publishes</h2>'
        f'<p>Checked {AUDITED} as part of our '
        '<a href="/transparency/">regional transparency audit</a>.</p></div>'
        f'<div class="wsite"><div class="wh"><h3>{c["name"]} official site</h3>{site_badge}</div>'
        f'<p class="u"><a class="ex" href="{c["site"]}" target="_blank" '
        f'rel="noopener noreferrer">{c["site"]}</a></p>'
        f'<p>{c["site_note"]}</p></div>'
        '<div class="btns" style="margin-top:24px">'
        '<a class="bt p" href="/transparency/">The full scorecard</a>'
        '<a class="bt o" href="#money">What is being built here</a>'
        '<a class="bt o" href="/corrections/">Something wrong here?</a>'
        '</div></div></section>'

        + PR.render(c["name"], c["slug"], c["full"], alt=False) +

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">Elected officials</p>'
        f'<h2>Who holds office in {c["name"]}</h2>'
        '<p>Names carry the same badges as the figures above. We publish an unchecked name '
        'as unchecked, or not at all. A wrong name against a real office is the fastest way '
        'for a site like this to lose its standing.</p></div>'
        '<div>' + "".join(
            f'<div class="offr"><div class="role">{role}</div>'
            f'<div class="nm{" none" if conf == "empty" else ""}">{name}</div>'
            f'<div><span class="bdg {BADGE[conf][1]}">{BADGE[conf][0]}</span></div></div>'
            for role, name, conf in c["officials"]) + '</div>'
        + council_block(c) +
        '</div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">Services</p>'
        f'<h2>Getting something done in {c["name"]}</h2>'
        '<p>Twelve of these are handled by the city hall and four are national services with '
        'offices in Bicol. Requirements vary by LGU, which is what the Citizens Charter is '
        'for.</p></div><div class="btns">' + "".join(
            f'<a class="bt o" href="/services/{s}/">{t}</a>'
            for t, s, _, _ in SERVICES[:6]) +
        '</div><div class="btns" style="margin-top:10px">'
        '<a class="bt p" href="/services/">All 16 service categories</a>'
        '<a class="bt o" href="/citizens-charter/">What a Citizens Charter must contain</a>' +
        (f'<a class="bt o" href="/{c["prov_slug"]}/">Back to {c["province"]}</a>'
         if c["prov_slug"] else
         '<a class="bt o" href="/lgus/">All 120 LGUs</a>') +
        '</div></div></section>' + S.footer() + '</div>')

    ld = [
        {"@type": "City", "name": c["full"],
         "url": f'https://betterbicol.org{base}',
         "containedInPlace": {"@type": "AdministrativeArea",
                              "name": c["province"] if c["prov_slug"] else "Bicol Region"}},
        {"@type": "GovernmentOrganization", "name": f'City Government of {c["name"]}',
         "url": c["site"],
         "areaServed": {"@type": "City", "name": c["full"]}},
    ]

    title = f'{c["name"]} | Officials, Services and Transparency Record'
    if len(title) > 65:
        title = f'{c["name"]} | Officials, Services, Transparency'
    desc = (f'{c["name"]}, {c["province"]}: {n(c["population"])} residents across '
            f'{c["barangays"]} barangays, with elected officials, city services and what its '
            f'official website actually publishes.')
    S.build(base.lstrip("/"), title, desc[:164], body, ld, f'city-{c["slug"]}',
            CSS + COUNCIL_CSS + PR.CSS)


for city in CITIES:
    build(city)
print(f"cities: {len(CITIES)} pages built")
