"""Menu item 1: Provinces. Builds /lgus/ and the six province pages from one module.

This is the pattern the rest of the site should follow. Seven pages, one file, zero
duplicated markup. Adding Catanduanes did not mean writing a Catanduanes page; it meant
data.py already had the row.

The website audit notes in data.py are the real asset here and they get printed, not
hidden. "Live on HTTP only, HTTPS redirects back to HTTP" is a finding about a government
site that nobody else publishes, and it is exactly the kind of thing that makes this portal
worth reading rather than being a list of names.

LGU links point at /{province}/{lgu}/ whether or not the page exists yet. That is
deliberate: the URL scheme is fixed now, and pages fill in behind it. Unbuilt ones are
visually marked so nobody clicks into a 404 expecting content.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
from data import REGION, PROVINCES, INDEPENDENT

# Was a hardcoded set here, three copies of it across the codebase, all stale. See built.py.
from built import lgu_exists, TOP_LEVEL_LGUS


def n(v):
    return f"{v:,}"


def slugify(name):
    return name.lower().replace(" ", "-").replace("ñ", "n").replace("'", "")


CSS = """
.bb .lgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:16px}
.bb .lg.off{cursor:default;opacity:.62}
.bb .lg.off b{color:var(--ink2)}
.bb .lg.off:hover{border-color:var(--ln);background:var(--pg)}
.bb .lg{display:block;border:1px solid var(--ln);border-radius:10px;padding:11px 13px;
background:var(--pg);min-width:0}
.bb .lg:hover{border-color:var(--b);background:#fff;text-decoration:none}
.bb .lg b{display:block;font-size:.89rem;font-weight:700;color:var(--d);margin-bottom:2px;
overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.bb .lg span{display:block;font-size:.71rem;color:var(--ink3);letter-spacing:.03em;
text-transform:uppercase;font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
.bb .lg.on b{color:var(--b)}
.bb .lg.on span{color:var(--b)}
.bb .site{border:1px solid var(--ln);border-radius:var(--r);padding:18px 20px;
background:var(--pg);margin-top:22px}
.bb .site h3{margin:0 0 6px;font-family:var(--fh);font-size:1rem;color:var(--d)}
.bb .site p{margin:0;font-size:.88rem;color:var(--ink2);line-height:1.6}
.bb .site .u{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.78rem;
color:var(--a3);word-break:break-all}
.bb .pblock{margin-bottom:34px}
.bb .pblock h3{margin:0 0 3px;font-family:var(--fh);font-size:1.15rem;color:var(--d)}
.bb .pblock h3 a{color:var(--d)}
.bb .pmeta{margin:0;font-size:.8rem;color:var(--ink3);font-family:ui-monospace,
SFMono-Regular,Menlo,monospace;letter-spacing:.03em}
@media(max-width:1000px){.bb .lgrid{grid-template-columns:repeat(3,1fr)}}
@media(max-width:720px){.bb .lgrid{grid-template-columns:1fr 1fr}}
@media(max-width:460px){.bb .lgrid{grid-template-columns:1fr}}
"""

KIND = {"component-city": "Component city", "independent-city": "Independent city",
        "muni": "Municipality"}


def lgu_tile(prov_slug, name, kind):
    """A tile per LGU. Only a link if the page it would point at actually exists.

    It used to always emit an anchor, which meant 107 of the 114 tiles were links to 404s. A
    tile for a page we have not built yet is still useful information (the LGU exists, here is
    its classification), so the tile stays and the anchor goes.
    """
    slug = slugify(name)
    live = lgu_exists(prov_slug, slug)
    path = f"/{slug}/" if slug in TOP_LEVEL_LGUS else f"/{prov_slug}/{slug}/"
    kindtag = KIND.get(kind, "Municipality")
    if live:
        return (f'<a class="lg on" href="{path}"><b>{name}</b>'
                f'<span>{kindtag} · live</span></a>')
    return (f'<span class="lg off"><b>{name}</b>'
            f'<span>{kindtag} · page not built</span></span>')


def sort_lgus(lgus):
    """Cities first, then municipalities, each alphabetical. Cities carry more search
    demand and more services, so they should not be buried mid-alphabet."""
    cities = sorted([l for l in lgus if l[1] != "muni"], key=lambda l: l[0])
    munis = sorted([l for l in lgus if l[1] == "muni"], key=lambda l: l[0])
    return cities + munis


def build_province(p):
    lgus = sort_lgus(p["lgus"])
    site = ""
    if p.get("site"):
        site = ('<div class="site"><h3>Official provincial website</h3>'
                f'<p class="u"><a class="ex" href="{p["site"]}" target="_blank" '
                f'rel="noopener noreferrer">{p["site"]}</a></p>'
                f'<p style="margin-top:8px">{p.get("site_note") or ""}</p></div>')

    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Provinces", "/lgus/"), (p["name"], "")]) +
        f'<p class="kick">Bicol Region · Province</p><h1>{p["name"]}</h1>'
        f'<p class="lede2">{p["blurb"]}</p>'
        '<dl class="facts">'
        f'<div><dt>Population</dt><dd>{n(p["population"])}<small>{REGION["pop_source"]}</small></dd></div>'
        f'<div><dt>Capital</dt><dd>{p["capital"]}<small>seat of the provincial government</small></dd></div>'
        f'<div><dt>Cities</dt><dd>{p["n_cities"]}<small>component cities</small></dd></div>'
        f'<div><dt>Municipalities</dt><dd>{p["n_munis"]}<small>PSA PSGC 2Q 2026</small></dd></div>'
        f'<div><dt>Barangays</dt><dd>{n(p["barangays"])}<small>smallest unit of government</small></dd></div>'
        f'<div><dt>PSGC code</dt><dd>{p["psgc"]}<small>PSA standard code</small></dd></div>'
        '</dl>' + site + '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        f'<p class="kick">Local government units</p>'
        f'<h2>The {len(lgus)} LGUs of {p["name"]}</h2>'
        '<p>Cities first, then municipalities. Pages marked live are built; the rest use the '
        'same URL scheme and fill in as we get to them.</p></div>'
        '<div class="lgrid">' + "".join(lgu_tile(p["slug"], l[0], l[1]) for l in lgus) +
        '</div></div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        f'<p class="kick">Records</p><h2>What we publish for {p["name"]}</h2>'
        '<p>Each of these is a live section of the site, filtered to this province as the '
        'data lands.</p></div><div class="btns">'
        '<a class="bt p" href="/government/officials/">Elected officials</a>'
        '<a class="bt o" href="/transparency/budgets/">Budgets and spending</a>'
        '<a class="bt o" href="/projects/flood-control/">Flood control projects</a>'
        '<a class="bt o" href="/lgus/">All 120 LGUs</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [
        {"@type": "AdministrativeArea", "name": p["name"],
         "url": f'https://betterbicol.org/{p["slug"]}/',
         "containedInPlace": {"@type": "AdministrativeArea", "name": "Bicol Region"}},
        {"@type": "ItemList", "name": f'LGUs of {p["name"]}', "numberOfItems": len(lgus),
         "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "name": l[0],
              "url": f'https://betterbicol.org/{p["slug"]}/{slugify(l[0])}/'}
             for i, l in enumerate(lgus)]},
    ]

    title = f'{p["name"]} Province | {p["n_cities"] + p["n_munis"]} LGUs, Officials, Budgets'
    if len(title) > 65:
        title = f'{p["name"]} Province Philippines | LGUs, Officials, Budgets'
    desc = (f'{p["name"]}: {n(p["population"])} residents across {p["n_cities"]} cities and '
            f'{p["n_munis"]} municipalities, {n(p["barangays"])} barangays. Officials, budgets '
            f'and services for every LGU, each figure traced to its source.')
    S.build(f'{p["slug"]}/', title, desc[:164], body, ld, f'prov-{p["slug"]}', CSS)


def build_index():
    blocks = []
    for p in PROVINCES:
        lgus = sort_lgus(p["lgus"])
        blocks.append(
            f'<div class="pblock"><h3><a href="/{p["slug"]}/">{p["name"]}</a></h3>'
            f'<p class="pmeta">{p["n_cities"]} cities · {p["n_munis"]} municipalities · '
            f'{n(p["barangays"])} barangays · {n(p["population"])} residents</p>'
            '<div class="lgrid">' +
            "".join(lgu_tile(p["slug"], l[0], l[1]) for l in lgus) + '</div></div>')

    ind = INDEPENDENT[0]
    blocks.append(
        '<div class="pblock"><h3>Independent city</h3>'
        '<p class="pmeta">not under provincial supervision</p>'
        f'<div class="lgrid"><a class="lg" href="/{ind["slug"]}/"><b>{ind["name"]}</b>'
        f'<span>Independent city</span></a></div></div>')

    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("All LGUs", "")]) +
        '<p class="kick">Region V · Philippines</p>'
        '<h1>All 120 local government units of Bicol</h1>'
        '<p class="lede2">Six provinces, seven cities and 107 municipalities, the complete '
        'set as recorded by the Philippine Statistics Authority. Every one has a page or a '
        'reserved URL waiting for one.</p>'
        '<dl class="facts">'
        f'<div><dt>Provinces</dt><dd>{REGION["provinces"]}<small>Albay to Sorsogon</small></dd></div>'
        f'<div><dt>Cities</dt><dd>{REGION["cities"]}<small>one independent</small></dd></div>'
        f'<div><dt>Municipalities</dt><dd>{REGION["municipalities"]}<small>PSA PSGC 2Q 2026</small></dd></div>'
        f'<div><dt>Barangays</dt><dd>{n(REGION["barangays"])}<small>the next layer down</small></dd></div>'
        f'<div><dt>Population</dt><dd>{n(REGION["population"])}<small>{REGION["pop_source"]}</small></dd></div>'
        '</dl></div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">By province</p><h2>Every LGU in the region</h2>'
        '<p>Cities appear first inside each province because they carry more services and '
        'more search demand than their position in the alphabet suggests.</p></div>' +
        "".join(blocks) + '</div></section>'

        '<section class="sec"><div class="w">'
        '<div class="note"><b>Why 120 and not 114.</b> The seven cities and 107 '
        'municipalities come to 114. The six provinces are themselves local government '
        'units with their own governors, budgets and Sanggunian, which is what brings the '
        'total to 120.</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "ItemList", "name": "Local government units of the Bicol Region",
           "numberOfItems": REGION["cities"] + REGION["municipalities"],
           "itemListElement": [
               {"@type": "ListItem", "position": i + 1, "name": p["name"],
                "url": f'https://betterbicol.org/{p["slug"]}/'}
               for i, p in enumerate(PROVINCES)]}]

    S.build("lgus/", "All 120 LGUs of the Bicol Region | Cities and Municipalities",
            "Every local government unit in Bicol: 6 provinces, 7 cities and 107 "
            "municipalities, with officials, budgets and services for each, sourced to PSA "
            "and DILG records.",
            body, ld, "lgus", CSS)


build_index()
for prov in PROVINCES:
    build_province(prov)
