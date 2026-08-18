# Navigation. Seven top-level items, all with dropdowns, plus a search link.
#
# No JavaScript anywhere: the panels toggle on :hover and :focus-within with display, not
# opacity transitions, because the LiteSpeed stack restarts CSS entrance transitions and
# they can end up never completing (gotchas #1 and #3).
# Mobile collapses the whole bar into a <details> disclosure, still no script.
#
# Structure notes, 2026-08-16:
#   Government was split out of Transparency. Officials, departments and ordinances are
#   "who governs and what they passed"; budgets, bids and audits are "where the money went".
#   Conflating them buried the ordinance pages under a money-shaped label.
#
#   Citizens Charter and Downloadable forms sit in the Services panel footer. Both are
#   mandated by RA 11032, every LGU has to publish them, and nobody aggregates them at
#   regional level. Highest transactional intent on the whole site.
#
#   Barangay directory lives under Government. 3,471 barangays is the largest entity set
#   we can cover and no other Bicol property indexes it as a set.
#
#   Discover is the non-civic doorway: businesses, statistics, map, things to do, festivals,
#   food, getting around. Aklan proved the tourism pull, azifind proved the query shape.
#
#   Business directory lives under Discover for now, Win's call. Worth revisiting: it is
#   the only revenue product on the site and the only item in this menu someone arrives
#   intending to transact with, and a second click costs both clickthrough and the
#   internal link equity a top-level item would carry. Promoting it is one line here.
#
# Restructure, 2026-08-17 (Win approved, tourism promoted on his call):
#   Discover is gone. It never described anything, it was a drawer holding tourism and
#   business together under a label nobody searches. Split into Tourism and Business,
#   both of which are real query sets.
#
#   Cities folded into the Provinces panel as a second column. Two top-level items were
#   pointing at overlapping sets of the same 120 LGUs.
#
#   About moved to the utility strip. Footer-intent items were holding a nav slot.
#
#   Projects added, top-level, matching bettergov.ph. Flood control is the largest public
#   money story in the region: 866 projects, 49.61 billion pesos. BetterGov's own page
#   filters only to province and DEO, so it cannot answer "what was built in Tabaco and
#   who built it". Our per-LGU tree can, and that is the whole reason to have the section.
#
#   Order is deliberate: who governs, what they built, where the money went.
#   Net top-level count is unchanged at seven plus search.
import os
import sys
# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from data import PROVINCES, SERVICES

GOVERNMENT = [
    ("Elected officials", "/government/officials/"),
    ("Departments and offices", "/government/departments/"),
    ("Ordinances and resolutions", "/government/ordinances/"),
    ("Executive issuances", "/government/issuances/"),
    ("Barangay directory", "/barangays/"),
    ("Salary grades", "/government/salary-grades/"),
]

PROJECTS = [
    ("Flood control projects", "/projects/flood-control/"),
    ("By province", "/projects/flood-control/#province"),
    ("By city and municipality", "/projects/flood-control/#lgu"),
    ("Contractors", "/projects/contractors/"),
    ("Roads, bridges and buildings", "/projects/infrastructure/"),
    ("Report a project", "/projects/report/"),
]

TRANSPARENCY = [
    ("Budgets and spending", "/transparency/budgets/"),
    ("Procurement and bids", "/transparency/procurement/"),
    ("Bids and Awards Committee", "/transparency/bac/"),
    ("Full Disclosure postings", "/transparency/full-disclosure/"),
    ("Audit reports and SALN", "/transparency/audit/"),
    ("Where the data comes from", "/data-sources/"),
]

TOURISM = [
    ("Things to do", "/tourism/things-to-do/"),
    ("Festivals and fiestas", "/tourism/festivals/"),
    ("Bicolano food", "/tourism/food/"),
    ("Beaches and islands", "/tourism/beaches/"),
    ("Mayon and the volcanoes", "/tourism/mayon/"),
    ("Getting around", "/tourism/getting-around/"),
    ("Where to stay", "/tourism/where-to-stay/"),
    ("History of Bicol", "/history/"),
]

BUSINESS = [
    ("Browse the directory", "/business/"),
    ("Add your business", "/business/add/"),
    ("Business permits", "/services/business-permits-licences/"),
    ("Bicol in numbers", "/statistics/"),
    ("Map of the region", "/map/"),
]

ABOUT = [
    ("About the portal", "/about/"),
    ("How to contribute", "/about/#contribute"),
    ("Corrections and takedowns", "/corrections/"),
    ("Accessibility", "/accessibility/"),
    ("Contact", "/contact/"),
]

CITIES = [
    ("Legazpi City", "/albay/legazpi/"), ("Ligao City", "/albay/ligao/"),
    ("Tabaco City", "/albay/tabaco/"), ("Iriga City", "/camarines-sur/iriga/"),
    ("Naga City", "/naga/"), ("Masbate City", "/masbate/masbate-city/"),
    ("Sorsogon City", "/sorsogon/sorsogon-city/"),
]

# The BetterGov.ph sibling projects, as Aklan carries them. Verified live 2026-08-17
# against about.bettergov.ph and the Aklan footer itself.
NETWORK = [
    ("BetterGov.ph", "https://bettergov.ph/"),
    ("Transparency Portal", "https://transparency.bettergov.ph/"),
    ("Open Data Portal", "https://data.bettergov.ph/"),
    ("SALN Tracker", "https://saln.bettergov.ph/"),
    ("PhilGEPS Browser", "https://philgeps.bettergov.ph/"),
    ("Budget Analysis", "https://2026-budget.bettergov.ph/"),
    ("Data Visualisations", "https://visualizations.bettergov.ph/"),
    ("Emergency Hotlines", "https://hotlines.bettergov.ph/"),
    ("LGU Network directory", "https://lgu.bettergov.ph/"),
]

# Government and reference sites we point out to, not ours. Aklan calls this Resources.
RESOURCES = [
    ("Region 5 DILG", "https://region5.dilg.gov.ph/"),
    ("Freedom of Information", "https://www.foi.gov.ph/"),
    ("Philippine Statistics Authority", "https://psa.gov.ph/classification/psgc"),
    ("Commission on Audit", "https://www.coa.gov.ph/"),
    ("Sumbong sa Pangulo", "https://sumbongsapangulo.ph/"),
]

SERVICE_NAV = [(t, f'/services/{s}/') for t, s, _, _ in SERVICES]

CARET = ('<svg class="cv" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6" '
         'fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
         'stroke-linejoin="round"/></svg>')

MAG = ('<svg class="mg" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" '
       'fill="none" stroke="currentColor" stroke-width="2.2"/><path d="m16.5 16.5 4 4" '
       'fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>')


# ---------------------------------------------------------------------------
# Mega panels, adapted from Win's SiteAndSearch NAV-01 component
# ---------------------------------------------------------------------------
# What is borrowed from NAV-01: the panel spans the full page width instead of
# hanging off the menu item, the contents are partitioned into labelled columns
# rather than one long list, and a side rail carries the CTA or the headline
# number for that section.
#
# What is NOT borrowed: NAV-01 drives visibility from JavaScript (.open plus a
# data-content switch). Ours cannot. LiteSpeed restarts CSS entrance transitions
# on this stack and they can end up never completing, which is why this nav has
# been script-free from the start. Same layout, :hover and :focus-within only.
#
# Positioning note: the full-bleed panel is absolute against .hd, not against the
# li, so .has.wd deliberately drops position:relative. Put it back and every panel
# snaps to the width of its menu item.

def _mega(kicker, blurb, groups, rail=None):
    """groups is a list of (column heading, [(label, href), ...]).

    rail is an optional (tag, headline, sub, href) card, or a list of them.
    """
    cols = "".join(
        '<div class="mgc"><h5>' + head + '</h5><ul>' +
        "".join(f'<li><a href="{h}">{t}</a></li>' for t, h in items) +
        '</ul></div>'
        for head, items in groups)
    rails = ""
    if rail:
        cards = rail if isinstance(rail, list) else [rail]
        rails = '<div class="mgr">' + "".join(
            f'<a class="mgcard" href="{href}"><span class="tg2">{tag}</span>'
            f'<b>{head}</b><span>{sub}</span></a>'
            for tag, head, sub, href in cards) + '</div>'
    return ('<div class="dd wd"><div class="mgi">'
            f'<div class="mgh"><span>{kicker}</span><p>{blurb}</p></div>'
            '<div class="mgrow">' + cols + rails + '</div>'
            '</div></div>')


def build():
    prov = [(p["name"], f'/{p["slug"]}/') for p in PROVINCES]

    # Services partitioned by what the citizen is actually trying to do, not
    # alphabetically. The last column is the four national services, kept visibly
    # separate because the office that handles them is not the LGU.
    svc = {t: f'/services/{s}/' for t, s, _, _ in SERVICES}
    def S(*names):
        return [(n, svc[n]) for n in names]

    items = [
        ('Provinces', '/lgus/', _mega(
            'Provinces and cities', 'All 120 local government units of Region V, '
            'six provinces, seven cities and 107 municipalities.',
            [("Provinces", prov), ("Cities", CITIES[:4]), ("\u00a0", CITIES[4:])],
            ("Full index", "All 120 LGUs", "Every province, city and municipality", "/lgus/"))),

        ('Services', '/services/', _mega(
            'Government services', 'Sixteen categories. What you need, where to go, '
            'and what to bring.',
            [("Documents and permits", S("Certificates and Vital Records",
                                        "Business Permits and Licences",
                                        "Taxes and Payments",
                                        "Housing and Land Use")),
             ("Health and welfare", S("Health and Wellness",
                                      "Social Services and Assistance",
                                      "Education and Scholarships",
                                      "Public Safety and Disaster")),
             ("Land, work and environment", S("Infrastructure and Public Works",
                                              "Agriculture and Fisheries",
                                              "Environment and Natural Resources",
                                              "Garbage and Waste Collection")),
             ("National offices in Bicol", S("Employment and Jobs",
                                             "Contributions and Benefits",
                                             "Passport, Travel and NBI",
                                             "Transport and Driving"))],
            [("Mandated by RA 11032", "Citizens Charter",
              "Every LGU has to publish one. Nobody collects them.", "/citizens-charter/"),
             ("Downloads", "Forms", "Fill it in before you queue", "/forms/")])),

        ('Government', '/government/', _mega(
            'Who governs Bicol', 'Elected officials, the offices they run, and '
            'everything they have passed.',
            [("Who governs", GOVERNMENT[:2] + [GOVERNMENT[5]]),
             ("What they passed", GOVERNMENT[2:4]),
             ("Down to the barangay", [GOVERNMENT[4]])],
            ("Largest entity set", "3,471 barangays",
             "No other Bicol site indexes them", "/barangays/"))),

        ('Projects', '/projects/', _mega(
            'Where the money went', 'Flood control and infrastructure, per province '
            'and per municipality, with the contractor named on each.',
            [("Flood control", PROJECTS[:3]),
             ("Who built it", [PROJECTS[3]] + [PROJECTS[4]]),
             ("Add what you see", [PROJECTS[5]])],
            ("Public since Aug 2025", "866 projects",
             "\u20b149.61 billion across Bicol", "/projects/flood-control/"))),

        ('Transparency', '/transparency/', _mega(
            'Follow the peso', 'Budgets, bids and audit findings for every LGU, '
            'each figure linked to the record it came from.',
            [("Money in", TRANSPARENCY[:1] + [("Full Disclosure postings",
                                               "/transparency/full-disclosure/")]),
             ("Money out", TRANSPARENCY[1:3]),
             ("Checks", [TRANSPARENCY[4], TRANSPARENCY[5]])],
            ("Every figure sourced", "Where the data comes from",
             "PSA, DILG, BLGF, COA, DBM", "/data-sources/"))),

        ('Tourism', '/tourism/', _mega(
            'Visiting Bicol', 'Mayon, the festivals, the food, and how to actually '
            'get around once you land.',
            [("What to see", TOURISM[:2] + [TOURISM[4]]),
             ("What to eat", [TOURISM[2]]),
             ("Getting there and around", [TOURISM[3], TOURISM[5], TOURISM[6]])],
            ("Background", "History of Bicol",
             "How the region came to be", "/history/"))),

        ('Business', '/business/', _mega(
            'Bicol business', 'The regional directory, plus the permits and numbers '
            'you need before you open.',
            [("Directory", BUSINESS[:2]),
             ("Before you open", [BUSINESS[2]]),
             ("Know the market", BUSINESS[3:])],
            ("Free while we build", "Add your business",
             "No charge, no card, no catch", "/business/add/"))),
    ]
    lis = "".join(
        f'<li class="has wd"><a href="{h}">{t}{CARET}</a>{p}</li>' if p else
        f'<li><a href="{h}">{t}</a></li>'
        for t, h, p in items)
    lis += (f'<li class="sr"><a href="/search/" aria-label="Search betterbicol.org">'
            f'{MAG}<span>Search</span></a></li>')
    return (f'<nav class="nv" aria-label="Main">'
            f'<details class="nvd"><summary aria-label="Menu"><svg class="bg" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>Menu</summary>'
            f'<ul>{lis}</ul></details></nav>')


CSS = """
.bb .nv{margin-left:auto}
.bb .nv ul{display:flex;gap:1px;list-style:none;margin:0;padding:0;flex-wrap:wrap}
.bb .nv li{position:relative}
.bb .nv>details>ul>li>a{display:flex;align-items:center;gap:4px;padding:10px 10px;border-radius:10px;color:var(--ink2);font-weight:600;font-size:.87rem;white-space:nowrap}
.bb .nv>details>ul>li>a:hover{background:var(--pg2);color:var(--b);text-decoration:none}
.bb .nv .cv{width:13px;height:13px;opacity:.55;flex:none}
.bb .nv .mg{width:16px;height:16px;flex:none}
.bb .nv .sr>a{color:var(--a3)}
.bb .nv .sr span{display:none}
.bb .nv .has:hover>a,.bb .nv .has:focus-within>a{background:var(--pg2);color:var(--b)}
.bb .nv .dd{display:none;position:absolute;top:calc(100% + 4px);left:0;z-index:70;
background:var(--pg);border:1px solid var(--ln);border-radius:var(--r);
box-shadow:0 18px 40px -16px rgba(8,45,28,.42);padding:9px;min-width:252px}
.bb .nv .dd::before{content:"";position:absolute;top:-6px;left:0;right:0;height:6px}
.bb .nv .has:hover>.dd,.bb .nv .has:focus-within>.dd{display:block}
.bb .nv .dd ul{display:block;flex-wrap:nowrap}
.bb .nv .dd a{display:block;padding:9px 12px;border-radius:8px;font-size:.88rem;font-weight:600;color:var(--ink);white-space:nowrap}
.bb .nv .dd a:hover{background:var(--pg2);color:var(--b);text-decoration:none}
/* ---- Mega panel, full page width. NAV-01 layout, no JavaScript. ---- */
/* The panel is absolute against .hd, so the li must NOT be a containing block. */
.bb .nv li.has.wd{position:static}
.bb .nv .dd.wd{left:0;right:0;top:100%;border-left:0;border-right:0;border-radius:0;
padding:0;min-width:0;box-shadow:0 26px 46px -22px rgba(8,45,28,.4);
border-top:1px solid var(--ln)}
/* Hover bridge. The panel is positioned against .hd, not against the li, so it opens
   at the bottom edge of the whole header while the li ends 16px higher. Moving the
   pointer down from the menu item crossed that dead zone, li:hover dropped, and the
   panel closed before you could reach it. This invisible strip spans the gap so the
   pointer never leaves the li. Measured on live at 16px; 20px gives margin. */
.bb .nv .dd.wd::before{top:-20px;height:20px}
.bb .nv .mgi{max-width:1536px;margin:0 auto;padding:26px 28px 30px}
.bb .nv .mgh{display:flex;align-items:baseline;gap:16px;flex-wrap:wrap;
padding-bottom:16px;margin-bottom:20px;border-bottom:1px solid var(--ln)}
.bb .nv .mgh>span{font-family:var(--fh);font-size:.95rem;font-weight:800;color:var(--d);
letter-spacing:-.01em;white-space:nowrap;position:relative;padding-left:13px}
.bb .nv .mgh>span::before{content:"";position:absolute;left:0;top:3px;bottom:3px;width:4px;
border-radius:3px;background:var(--a)}
.bb .nv .mgh p{margin:0;font-size:.86rem;color:var(--ink2);max-width:640px;line-height:1.5}
.bb .nv .mgrow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr)) 276px;gap:0 30px;
align-items:start}
.bb .nv .mgc{min-width:0}
.bb .nv .mgc h5{margin:0 0 10px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.66rem;font-weight:700;letter-spacing:.13em;text-transform:uppercase;
color:var(--ink3);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bb .nv .mgc ul{display:block;margin:0;padding:0;list-style:none}
.bb .nv .dd.wd a{white-space:normal;padding:8px 10px;font-size:.9rem;line-height:1.35;
border-radius:9px}
.bb .nv .mgr{display:flex;flex-direction:column;gap:10px;border-left:1px solid var(--ln);
padding-left:26px}
.bb .nv .dd.wd .mgcard{display:block;background:var(--pg2);border:1px solid var(--ln);
border-radius:12px;padding:15px 17px}
.bb .nv .dd.wd .mgcard:hover{background:#fff;border-color:var(--a2);box-shadow:0 8px 20px -12px rgba(8,45,28,.28)}
.bb .nv .mgcard .tg2{display:block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.62rem;font-weight:700;letter-spacing:.11em;text-transform:uppercase;
color:var(--a3);margin-bottom:6px}
.bb .nv .mgcard b{display:block;font-family:var(--fh);font-size:1.02rem;font-weight:800;
color:var(--d);margin-bottom:3px;letter-spacing:-.015em}
.bb .nv .mgcard>span:last-child{display:block;font-size:.79rem;color:var(--ink2);line-height:1.4}
/* Panels with fewer than four columns should not stretch to fill five tracks. */
.bb .nv .mgrow:has(.mgc:nth-child(3):last-of-type){grid-template-columns:repeat(3,minmax(0,220px)) 1fr 276px}
.bb .nv .nvd{display:block}
.bb .nv .nvd::details-content{content-visibility:visible;block-size:auto;overflow:visible}
.bb .nv .nvd>ul{display:flex}
.bb .nv .nvd>summary{display:none}
@media(max-width:1240px){
.bb .nv{margin-left:auto;width:auto}
.bb .nv .nvd>summary{display:inline-flex;align-items:center;gap:9px;cursor:pointer;list-style:none;
padding:10px 16px;border:1px solid var(--ln);border-radius:10px;font-weight:700;font-size:.9rem;color:var(--b)}
.bb .nv .nvd>summary::-webkit-details-marker{display:none}
.bb .nv .nvd>summary .bg{width:20px;height:20px;flex:none}
.bb .nv .nvd[open]>summary{background:var(--pg2)}
.bb .nv .nvd[open]>ul{display:block;position:absolute;right:20px;left:20px;top:calc(100% + 8px);
background:var(--pg);border:1px solid var(--ln);border-radius:var(--r);padding:10px;
box-shadow:0 22px 50px -18px rgba(8,45,28,.5);max-height:72vh;overflow:auto;z-index:80}
.bb .nv .nvd:not([open])>ul{display:none}
.bb .nv .nvd:not([open])::details-content{content-visibility:hidden;block-size:0}
.bb .nv .nvd[open]::details-content{content-visibility:visible;block-size:auto}
.bb .nv .dd,.bb .nv .has:hover>.dd{display:block;position:static;border:0;box-shadow:none;
padding:0 0 8px 10px;min-width:0;background:none}
.bb .nv .nvd[open]>ul>li>a{padding:9px 10px;font-size:.95rem;color:var(--d);font-weight:800}
.bb .nv .dd a{padding:7px 10px;font-size:.88rem;font-weight:600}
.bb .nv .dd ul li{border-left:1px solid var(--ln)}
.bb .nv .ddf{margin-top:4px;padding-top:5px;margin-left:10px;display:block}
.bb .nv .dd.c2 ul{grid-template-columns:1fr;min-width:0}
.bb .nv .dd.sp .spg{grid-template-columns:1fr;min-width:0}
.bb .nv .cv{display:none}
.bb .nv .sr span{display:inline}
.bb .hd .w{position:relative}
}
"""
