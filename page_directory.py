"""The business directory: one hub rebuild plus eighteen category pages.

Architecture decided with Win, 17 August 2026: WordPress custom post type and taxonomies for
the data, our own markup for every visible byte. The plugin owns the query, these pages own
the design, and they meet at a shortcode, exactly the way [bb_top] and [bb_foot] already work.

That choice is why these pages carry [bb_listings] instead of a hardcoded list. Before the
plugin is activated the shortcode renders as literal text, which looks broken, so every page
here is built with the shortcode present but the page is only deployed after the plugin is
live. Order matters and it is the one sequencing constraint in this module.

Why eighteen static category pages rather than letting the taxonomy archive handle it:

  A taxonomy archive gives you a URL for every term whether or not anything is in it. That is
  2,052 potential LGU-by-category permutations, nearly all empty, which is textbook thin
  content and would earn a sitewide quality problem rather than traffic. A built page exists
  because someone decided it should, and it carries an explanation of the category that a
  generated archive never would.

  The explanation is also the ranking asset. "Hardware store in Daraga" is winnable because
  the page says something true about buying GI sheets after a typhoon in Albay. An empty
  archive listing three shops is not winnable by anyone.

Hub ordering is the differentiated call: storm-demand categories first, steady categories
second, with the reason printed. No other Philippine directory orders itself by cyclone
recovery sequence, and in this region that ordering is simply correct.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
import data_business as B
from data import REGION, PROVINCES

CSS = """
.bb .catg{display:grid;grid-template-columns:repeat(auto-fill,minmax(288px,1fr));gap:12px;
margin-top:20px}
.bb .cat{border:1px solid var(--ln);border-radius:var(--r);background:var(--pg);padding:18px 20px;
min-width:0;display:block}
.bb .cat:hover{border-color:var(--b);background:#fff}
.bb .cat .ch{display:flex;flex-wrap:wrap;align-items:baseline;gap:5px 9px;margin-bottom:7px}
.bb .cat h3{margin:0;font-family:var(--fh);font-size:1.02rem;color:var(--d);line-height:1.3}
.bb .cat h3 a{color:var(--d)}
.bb .cat .n{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.62rem;
font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:3px 8px;border-radius:99px;
background:var(--pg2);color:var(--b)}
.bb .cat .st{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.57rem;
font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:3px 8px;border-radius:99px;
background:#f6e2d0;color:#8f4a1f}
.bb .cat p{margin:0;font-size:.86rem;color:var(--ink2);line-height:1.55}
.bb .reqs{list-style:none;margin:20px 0 0;padding:0;counter-reset:r}
.bb .reqs li{counter-increment:r;position:relative;padding:14px 0 14px 42px;
border-top:1px solid var(--ln)}
.bb .reqs li:first-child{border-top:0}
.bb .reqs li:before{content:counter(r);position:absolute;left:0;top:15px;width:24px;height:24px;
border-radius:50%;background:var(--b);color:#fff;font-family:var(--fh);font-size:.76rem;
font-weight:700;display:flex;align-items:center;justify-content:center}
.bb .reqs b{display:block;font-family:var(--fh);font-size:.98rem;color:var(--d);margin-bottom:3px}
.bb .reqs p{margin:0;font-size:.87rem;color:var(--ink2);line-height:1.55}
.bb .excl{list-style:none;margin:20px 0 0;padding:0}
.bb .excl li{border-left:3px solid var(--a3);background:var(--pg);border-radius:0 9px 9px 0;
padding:14px 17px;margin-bottom:10px}
.bb .excl b{display:block;font-family:var(--fh);font-size:.98rem;color:var(--d);margin-bottom:3px}
.bb .excl p{margin:0;font-size:.87rem;color:var(--ink2);line-height:1.6}
.bb .lguq{display:flex;flex-wrap:wrap;gap:7px;margin-top:18px}
.bb .lguq a{font-size:.82rem;padding:6px 13px;border:1px solid var(--ln);border-radius:8px;
background:var(--pg);color:var(--ink2)}
.bb .lguq a:hover{border-color:var(--b);color:var(--b);text-decoration:none}
.bb .dsrc{display:block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.7rem;color:var(--ink3);margin-top:14px;letter-spacing:.02em;line-height:1.7}
.bb .dsrc a{display:inline;font-weight:700;color:var(--a3)}
"""


def cat_card(slug, name, why, _must, storm):
    tag = '<span class="st">Storm demand</span>' if storm else ''
    return (f'<div class="cat" data-href="/business/{slug}/">'
            f'<div class="ch"><h3><a href="/business/{slug}/">{name}</a></h3>'
            f'<span class="n">[bb_count cat="{slug}"] listed</span>{tag}</div>'
            f'<p>{why.split(". ")[0]}.</p></div>')


CITIES = [("Legazpi", "/albay/legazpi/"), ("Naga", "/naga/"), ("Tabaco", "/albay/tabaco/"),
          ("Ligao", "/albay/ligao/"), ("Iriga", "/camarines-sur/iriga/"),
          ("Sorsogon City", "/sorsogon/sorsogon-city/"),
          ("Masbate City", "/masbate/masbate-city/")]


# ---------------------------------------------------------------- hub

def build_hub():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Business directory", "")]) +
        '<p class="kick">Bicol Region · verified listings only</p>'
        '<h1>The Bicol business directory</h1>'
        '<p class="lede2">Eighteen categories, chosen because they are what people here '
        'actually search for, and every listing checked against the permit record held by the '
        'LGU that issued it. That makes this directory slow to fill and worth something when '
        'it does.</p>'
        '<div class="note" style="margin-top:22px"><b>Ordered by storm demand, not '
        'alphabetically.</b> Bicol takes more tropical cyclones than any other region in the '
        'Philippines, and that changes what gets searched and when. For roughly three weeks '
        'after a typhoon the queries are roofing, hardware, hollow blocks, generators, water '
        'and LPG. Those categories are first on this page for that reason. The steady '
        'categories below them are not less important, they are just searched every week '
        'instead of in bursts.</div>'
        '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">Storm demand · first eight</p>'
        '<h2>What Bicol searches for after a typhoon</h2>'
        '<p>Rebuild categories, in roughly the order the searches arrive. A hardware store '
        'that is open and stocked is the single most useful listing on this site in the week '
        'after a storm.</p></div>'
        '<div class="catg">' + "".join(cat_card(*c) for c in B.STORM_FIRST) + '</div>'
        '</div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">Steady demand · the other ten</p>'
        '<h2>Searched every week of the year</h2>'
        '<p>Pharmacies, clinics, vets, feeds, internet, printing, remittance. Lower drama, '
        'higher total volume, and for several of these the opening hours are the most valuable '
        'thing a listing can carry.</p></div>'
        '<div class="catg">' + "".join(cat_card(*c) for c in B.STEADY) + '</div>'
        '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">Browse by place</p><h2>Start from your city</h2>'
        '<p>Seven cities and 107 municipalities. City pages carry local government contacts '
        'now; business listings appear against a place as they are verified.</p></div>'
        '<div class="lguq">' + "".join(f'<a href="{h}">{t}</a>' for t, h in CITIES) + '</div>'
        '<div class="btns" style="margin-top:22px">'
        f'<a class="bt p" href="/lgus/">All {REGION["cities"] + REGION["municipalities"]} LGUs</a>'
        '<a class="bt o" href="/map/">Geographic index</a>'
        '</div></div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">Getting listed</p><h2>What a submission needs</h2>'
        '<p>Five things. Listing is free, there is no paid position, and we check the permit '
        'before publishing.</p></div>'
        '<ul class="reqs">' + "".join(
            f'<li><b>{t}</b><p>{d}</p></li>' for t, d in B.REQUIRED) + '</ul>'
        '<div class="btns" style="margin-top:24px">'
        '<a class="bt p" href="/business/add/">Add your business</a>'
        '<a class="bt o" href="/corrections/">Fix a listing</a>'
        '</div></div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">What we will not list</p>'
        '<h2>Four deliberate exclusions</h2>'
        '<p>A directory that says what it refuses to carry is easier to trust than one that '
        'quietly carries everything.</p></div>'
        '<ul class="excl">' + "".join(
            f'<li><b>{t}</b><p>{d}</p></li>' for t, d in B.EXCLUDED) + '</ul>'
        '<p class="dsrc">Verification means a mayor\'s permit checked against the issuing '
        'LGU\'s record, with the date of that check printed on the listing. An entry awaiting '
        'verification says so on its face rather than being held back silently. '
        '<a href="/data-sources/">How we handle data.</a></p>'
        '</div></section>' + S.footer() + '</div>')

    ld = [{"@type": "CollectionPage", "name": "Bicol business directory",
           "url": "https://betterbicol.org/business/",
           "description": "Verified business listings across the Bicol Region in 18 categories, "
                          "each checked against the issuing LGU's permit record.",
           "about": {"@type": "AdministrativeArea", "name": "Bicol Region"}},
          {"@type": "ItemList", "name": "Business categories in Bicol",
           "numberOfItems": len(B.CATEGORIES),
           "itemListElement": [
               {"@type": "ListItem", "position": i + 1, "name": nm,
                "url": f"https://betterbicol.org/business/{sl}/"}
               for i, (sl, nm, _w, _m, _s) in enumerate(B.CATEGORIES)]}]

    S.build("business/", "Bicol Business Directory | 18 Categories, Permit Verified",
            "Verified Bicol business listings in 18 categories, ordered by post-typhoon "
            "demand. Every entry checked against the permit record of the LGU that issued it.",
            body, ld, "dir-hub", CSS)


# ---------------------------------------------------------------- category pages

def build_category(slug, name, why, must, storm):
    others = [c for c in B.CATEGORIES if c[0] != slug]
    related = (B.STORM_FIRST if storm else B.STEADY)
    related = [c for c in related if c[0] != slug][:6]

    storm_block = (
        '<div class="note" style="margin-top:22px"><b>This one spikes after a storm.</b> '
        'Demand in this category is not steady through the year. It concentrates into the two '
        'or three weeks following a tropical cyclone, when a shop being open and stocked '
        'matters more than its price. Listings note delivery and hours for that reason.</div>'
        if storm else
        '<div class="note" style="margin-top:22px"><b>Steady all year.</b> This category is '
        'searched every week rather than in bursts, which makes opening hours the most useful '
        'field a listing here can carry.</div>')

    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Business directory", "/business/"), (name, "")]) +
        f'<p class="kick">Bicol Region · '
        f'[bb_count cat="{slug}"] verified</p>'
        f'<h1>{name} in Bicol</h1>'
        f'<p class="lede2">{why}</p>' + storm_block +
        f'<div class="todo" style="margin-top:18px"><b>What a listing here must carry</b>'
        f'{must} Every entry also carries the LGU that issued its permit and the date we '
        f'checked it. <a href="/business/add/">Add a business in this category.</a></div>'
        '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        f'<p class="kick">Listings</p><h2>{name} across the region</h2>'
        '<p>Sorted alphabetically. The badge on each card is the verification state, not a '
        'quality rating; we do not rank or rate businesses.</p></div>'
        f'[bb_listings cat="{slug}" limit="80"]'
        '</div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">By city</p><h2>Narrow it down</h2>'
        '<p>Most searches in this category are municipal, not regional. City pages first, then '
        'the full LGU index.</p></div>'
        '<div class="lguq">' + "".join(f'<a href="{h}">{t}</a>' for t, h in CITIES) + '</div>'
        '<div class="btns" style="margin-top:22px">'
        f'<a class="bt p" href="/lgus/">All {REGION["cities"] + REGION["municipalities"]} LGUs</a>'
        '<a class="bt o" href="/business/">All 18 categories</a>'
        '</div></div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        f'<p class="kick">Related</p><h2>Often searched together</h2></div>'
        '<div class="catg">' + "".join(cat_card(*c) for c in related) + '</div>'
        '</div></section>' + S.footer() + '</div>')

    ld = [{"@type": "CollectionPage", "name": f"{name} in the Bicol Region",
           "url": f"https://betterbicol.org/business/{slug}/",
           "description": why[:300],
           "about": {"@type": "AdministrativeArea", "name": "Bicol Region"}}]

    title = f"{name} in Bicol | Verified Listings"
    if len(title) > 65:
        title = f"{name} in Bicol"
    if len(title) < 30:
        title = f"{name} in the Bicol Region | Verified"

    desc = (f"{name} across the Bicol Region, every listing checked against the permit record "
            f"of the LGU that issued it. {'Demand spikes after every typhoon.' if storm else 'Searched year round.'}")
    if len(desc) < 140:
        desc += " Free to list, no paid placement."
    S.build(f"business/{slug}/", title, desc[:164], body, ld, f"dir-{slug}", CSS)


build_hub()
for c in B.CATEGORIES:
    build_category(*c)
print(f"directory: {len(B.CATEGORIES) + 1} pages built")
