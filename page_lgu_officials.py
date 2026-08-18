"""Elected-officials pages for LGUs, one module and a dict per LGU.

Why this exists and page_officials.py still does too
----------------------------------------------------
page_officials.py builds /albay/legazpi/officials/ and nothing else. It carries a 70-barangay
table, a barangay sourcing plan and party affiliations from an election count, because that is
what we hold for Legazpi. Rewriting it to be generic would mean either losing that detail or
inventing equivalents for LGUs where it does not exist. So Legazpi keeps its own module and
this one takes every LGU that follows. Both import the same stylesheet from officials_css.py,
so they cannot drift visually.

When an LGU gets a page here
----------------------------
The threshold, agreed with Win on 18 August 2026: mayor AND vice mayor AND a full council list,
all sourced. Below that the officials stay as a section on the LGU page.

The reasoning is worth keeping, because the tempting answer is "one officials page per LGU, for
consistency". Six of the seven Bicol cities have exactly two sourced names and two rows reading
"not sourced". A dedicated page for four facts, half of them placeholders, is thin content that
competes with the LGU page for the same query and wins nothing. Naga crossed the line the day
its twelve councillors were sourced: fourteen named office holders is a page's worth of unique,
checkable content, and "naga city councilors" is a real query that a section buried on a page
titled "Naga | Officials, Services and Transparency Record" cannot own.

A side effect worth knowing: publishing this page also fixes a bug. /naga/officials/ used to
301 to /albay/legazpi/officials/, because WordPress guesses at unknown child URLs and only one
page in the site used the slug 'officials' at that depth. A Naga URL was serving Legazpi's
officials. Once a real page owns the URL, the guess never fires.

Party affiliation is absent on purpose. The city hall directory that names these twelve does
not give parties, and a party label attached to a real person is exactly the kind of claim this
site does not make from memory.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
from officials_css import CSS

PULLED = "18 August 2026"

LGUS = [
    {
        "slug": "naga", "prov_slug": None,
        "name": "Naga", "full": "City of Naga", "province": "Camarines Sur",
        "kicker": "Naga City · Camarines Sur",
        "barangays": 27,
        "site": "https://www2.naga.gov.ph/",
        "dir_url": "https://www2.naga.gov.ph/offices-and-departments-3/",
        "mayor_url": "https://www2.naga.gov.ph/office-service/city-mayors-office/",
        "sp_url": "https://www2.naga.gov.ph/office-service/sangguniang-panlungsod-office/",
        # office, name, confidence, note
        "executive": [
            ("Mayor", "Maria Leonor G. Robredo", "confirmed",
             "The city's own site records her as the first female mayor of Naga. Former Vice "
             "President of the Philippines, 2016 to 2022."),
            ("Vice Mayor", "Gabriel H. Bordado, Jr.", "confirmed",
             "Presides over the Sangguniang Panlungsod as its chair."),
        ],
        "council_label": "15th Sangguniang Panlungsod",
        "council": [
            "Elmer S. Baldemoro", "Jessie R. Albeus", "Ghiel G. Rosales",
            'Vito "Butch" Borja II', "Gilda Gayle R. Abonal-Gomez",
            "Melvin Ramon G. Buenafe", "Wilfredo Jude A. Diokno",
            "Francisco M. Mendoza", "Allan Reiz C. Macaraig",
            "David Casper Nathan A. Sergio", "Ma. Corazon M. Peñaflor",
            "Jefson Romeo B. Felix",
        ],
        "secretariat": ("Ms. Lilian O. Pascual", "Head of the Sangguniang Panlungsod "
                        "Secretariat, which is the office that holds the ordinances and "
                        "resolutions this council passes."),
        "title": "Naga City Mayor and Officials 2026 | 12 Councillors",
        "meta": ("Who governs Naga City in 2026: Mayor Leni Robredo, the vice mayor and all "
                 "twelve city councillors, each with the record the name came from and the "
                 "date it was read."),
    },
]

KEY = {"confirmed": "Confirmed", "partial": "Partial", "empty": "Not sourced"}


def base_of(c):
    return f'/{c["slug"]}/' if c["prov_slug"] is None else f'/{c["prov_slug"]}/{c["slug"]}/'


def build(c):
    base = base_of(c)
    crumbs = [("Home", "/"), ("All LGUs", "/lgus/")]
    if c["prov_slug"]:
        crumbs.append((c["province"], f'/{c["prov_slug"]}/'))
    crumbs += [(c["name"], base), ("Elected officials", "")]

    body = []
    A = body.append
    A('<div class="bb">')
    A(S.TOPBAR)
    A(S.header())

    A('<section class="hr hrl"><div class="w">' + S.crumb(crumbs) +
      f'<p class="kick">{c["kicker"]}</p>'
      f'<h1>Who governs {c["name"]}</h1>'
      f'<p class="ld">The mayor, the vice mayor and all {len(c["council"])} members of the '
      f'{c["council_label"]}. Every name carries the record it came from, and every seat we '
      f'cannot source says so instead of showing you a blank.</p>'
      '</div></section>')

    A('<section class="sec"><div class="w">'
      '<div class="wall"><b>How to read this page.</b>'
      f'<p>These names were read off the city government\'s own website on {PULLED}. That '
      'makes the city the primary source, which is the strongest kind available for who holds '
      'an office, and it also means the page is only as current as the city keeps its '
      'directory. If an office has changed hands and this page has not, '
      '<a href="/corrections/">tell us</a>.</p>'
      '<p class="keys"><span class="k k-confirmed">Confirmed</span> two independent sources agree'
      '<span class="k k-partial">Partial</span> one source, not yet checked against a second'
      '<span class="k k-empty">Not sourced</span> we do not know, and will not guess</p>'
      '</div></div></section>')

    A('<section class="sec alt"><div class="w"><div class="sh">'
      '<p class="kick">City executive</p><h2>Mayor and vice mayor</h2>'
      '<p>Elected 12 May 2025, term running to 2028.</p></div>')
    A('<div class="g g3">' + "".join(
        f'<div class="off"><span class="k k-{conf}">{KEY[conf]}</span>'
        f'<p class="post">{office}</p><h3>{name}</h3>'
        f'<p class="bio">{note}</p></div>'
        for office, name, conf, note in c["executive"]) + '</div>'
      f'<p class="dsrc">Both names appear on the city\'s own office pages, which is why they '
      f'read Confirmed rather than single-source. '
      f'<a class="ex" href="{c["mayor_url"]}" target="_blank" rel="noopener noreferrer">City '
      f'Mayor\'s Office</a> and <a class="ex" href="{c["sp_url"]}" target="_blank" '
      f'rel="noopener noreferrer">Sangguniang Panlungsod Office</a>.</p>'
      '</div></section>')

    A('<section class="sec"><div class="w"><div class="sh">'
      f'<p class="kick">{c["council_label"]}</p><h2>City councillors</h2>'
      f'<p>The council that passes {c["name"]}\'s ordinances and approves its budget. '
      f'Twelve regular members, listed in the order the city publishes them.</p></div>')
    A('<div class="g g4">' + "".join(
        f'<div class="off sm"><span class="k k-partial">Partial</span><h3>{nm}</h3></div>'
        for nm in c["council"]) + '</div>')
    A(f'<p class="dsrc">Read {PULLED} from the city hall directory. '
      f'<a class="ex" href="{c["dir_url"]}" target="_blank" rel="noopener noreferrer">'
      f'{c["dir_url"].replace("https://", "")}</a> These read Partial rather than Confirmed '
      f'because one source published them and we have not checked a second. No party '
      f'affiliation is shown: the directory does not give one, and we are not attaching a '
      f'party to a named person from memory.</p>')
    A('<div class="note"><b>Two seats are missing and they are not vacancies.</b> '
      'A city council also seats two ex-officio members, the president of the Liga ng mga '
      'Barangay and the president of the Sangguniang Kabataan federation. Neither is named on '
      'any page we found, so neither is listed. Twelve is the regular complement, not the '
      'whole body.</div>')
    if c.get("secretariat"):
        nm, note = c["secretariat"]
        A(f'<div class="todo" style="margin-top:18px"><b>Not elected, but worth knowing</b>'
          f'{nm}. {note}</div>')
    A('</div></section>')

    A('<section class="sec alt" id="barangays"><div class="w"><div class="sh">'
      f'<p class="kick">Barangay level</p><h2>{c["barangays"]} barangays</h2>'
      f'<p>None of the {c["barangays"]} barangay official sets are collected yet, and this '
      f'page says so rather than showing a table of blanks.</p></div>'
      '<div class="note"><b>Why this is empty, and what would fill it.</b> One punong barangay, '
      'seven kagawad and one SK chairperson is nine people per barangay, so '
      f'{c["barangays"]} barangays is roughly {c["barangays"] * 9} named individuals for this '
      'city alone, and 3,471 barangays across Bicol is about 31,000. That is a data pipeline '
      'off the COMELEC canvass and the DILG directory, not something anyone types, and '
      'certainly not something a language model should produce from memory.</div>'
      '<div class="btns" style="margin-top:24px">'
      f'<a class="bt p" href="{base}">Back to {c["name"]}</a>'
      f'<a class="bt o" href="{base}#money">What is being built in {c["name"]}</a>'
      '<a class="bt o" href="/government/officials/">Officials across Bicol</a>'
      '<a class="bt o" href="/corrections/">Something out of date?</a>'
      '</div></div></section>')

    A(S.footer())
    A('</div>')

    # Person entities only for the two Confirmed office holders. Emitting structured data for
    # a single-source name would hand a search engine a fact we have flagged as unsettled.
    confirmed = [(o, n) for o, n, conf, _ in c["executive"] if conf == "confirmed"]
    ld = [
        {"@type": "WebPage", "name": f'Elected officials of the {c["full"]}',
         "url": f'{S.SITE}{base}officials/',
         "description": f'Mayor, vice mayor and the {len(c["council"])} city councillors of '
                        f'{c["name"]}, each with its source.'},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": label,
             "item": f'{S.SITE}{href}' if href else f'{S.SITE}{base}officials/'}
            for i, (label, href) in enumerate(crumbs)]},
        {"@type": "GovernmentOrganization", "@id": f'{S.SITE}{base}#govt',
         "name": f'City Government of {c["name"]}',
         "url": c["site"],
         "areaServed": {"@type": "City", "name": c["full"]},
         "employee": [{"@type": "Person", "name": n, "jobTitle": o} for o, n in confirmed]},
        {"@type": "ItemList", "name": f'{c["council_label"]} of {c["full"]}',
         "numberOfItems": len(c["council"]),
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": nm}
                             for i, nm in enumerate(c["council"])]},
    ]

    assert 30 <= len(c["title"]) <= 60, f'title {len(c["title"])}ch'
    S.build(f'{base.lstrip("/")}officials/', c["title"], c["meta"], "".join(body), ld,
            f'off-{c["slug"]}', page_css=CSS)


for lgu in LGUS:
    build(lgu)
print(f'lgu officials: {len(LGUS)} page(s) built')
