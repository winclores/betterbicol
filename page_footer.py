"""The footer and utility pages. Ten of them, all previously 404.

  /contact/            how to reach us, and what we will and will not do with a message
  /corrections/        the correction policy, which is the load-bearing one
  /search/             a working search form, not a placeholder
  /statistics/         the region in numbers, everything verified in one place
  /map/                a geographic index, and an honest note about why it is not a map yet
  /citizens-charter/   what RA 11032 requires and what we have collected
  /forms/              downloadable forms, and why we do not host copies
  /business/add/       how a business gets listed
  /accessibility/      what we have done and what is still wrong
  /privacy/            what we collect, which is very little

Two of these matter more than the others.

/corrections/ is the page that makes every other number on this site checkable. A site that
publishes a transparency scorecard and has no correction route is asking for trust it has
not earned. The policy is: we say what changed and when, we do not silently edit.

/accessibility/ names our own failures rather than claiming conformance. Claiming WCAG AA
without an audit is exactly the sort of unverified assertion this site refuses everywhere
else, so the page lists the specific things we know are not right yet.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
import data_projects as P
import data_transparency as T
from data import REGION, PROVINCES, SERVICES

CSS = """
.bb .sform{display:flex;gap:10px;margin-top:22px;max-width:620px}
.bb .sform input[type=search]{flex:1;min-width:0;font-family:var(--fb);font-size:1rem;
padding:14px 17px;border:1px solid var(--ln);border-radius:var(--r);background:var(--pg);
color:var(--d)}
.bb .sform input[type=search]:focus{outline:2px solid var(--b);outline-offset:1px;
border-color:var(--b);background:#fff}
.bb .sform button{font-family:var(--fh);font-size:.95rem;font-weight:700;padding:14px 26px;
border:0;border-radius:var(--r);background:var(--b);color:#fff;cursor:pointer}
.bb .sform button:hover{background:var(--d)}
.bb .sug{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.bb .sug a{font-size:.83rem;padding:7px 14px;border:1px solid var(--ln);border-radius:99px;
background:var(--pg);color:var(--ink2)}
.bb .sug a:hover{border-color:var(--b);color:var(--b);text-decoration:none}
.bb .num{display:grid;grid-template-columns:repeat(auto-fit,minmax(168px,1fr));gap:1px;
background:var(--ln);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden;
margin-top:22px}
.bb .num>div{background:var(--pg);padding:18px 20px}
.bb .num .k{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.65rem;
font-weight:700;letter-spacing:.11em;text-transform:uppercase;color:var(--ink3);margin-bottom:7px}
.bb .num .v{font-family:var(--fh);font-size:1.5rem;font-weight:800;color:var(--d);line-height:1}
.bb .num .s{font-size:.76rem;color:var(--ink2);margin-top:6px;line-height:1.45}
.bb .geo{margin-top:22px}
.bb .gb{border-top:1px solid var(--ln);padding:18px 0}
.bb .gb:first-child{border-top:0;padding-top:0}
.bb .gb h3{margin:0 0 3px;font-family:var(--fh);font-size:1.08rem;color:var(--d)}
.bb .gb h3 a{color:var(--d)}
.bb .gb .m{margin:0 0 10px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.72rem;color:var(--ink3);letter-spacing:.03em}
.bb .gb .lst{display:flex;flex-wrap:wrap;gap:6px}
.bb .gb .lst a{font-size:.8rem;padding:5px 11px;border:1px solid var(--ln);border-radius:7px;
background:var(--pg);color:var(--ink2)}
.bb .gb .lst a:hover{border-color:var(--b);color:var(--b);text-decoration:none}
.bb .gb .lst span{font-size:.8rem;padding:5px 11px;border:1px dashed var(--ln);
border-radius:7px;color:var(--ink3)}
.bb .steps{list-style:none;margin:20px 0 0;padding:0;counter-reset:s}
.bb .steps li{counter-increment:s;position:relative;padding:16px 0 16px 46px;
border-top:1px solid var(--ln)}
.bb .steps li:first-child{border-top:0}
.bb .steps li:before{content:counter(s);position:absolute;left:0;top:16px;width:26px;
height:26px;border-radius:50%;background:var(--b);color:#fff;font-family:var(--fh);
font-size:.82rem;font-weight:700;display:flex;align-items:center;justify-content:center}
.bb .steps b{display:block;font-family:var(--fh);font-size:1rem;color:var(--d);margin-bottom:4px}
.bb .steps p{margin:0;font-size:.88rem;color:var(--ink2);line-height:1.6}
.bb .known{list-style:none;margin:20px 0 0;padding:0}
.bb .known li{border-left:3px solid var(--a3);background:var(--pg);border-radius:0 9px 9px 0;
padding:14px 17px;margin-bottom:10px}
.bb .known b{display:block;font-family:var(--fh);font-size:.98rem;color:var(--d);margin-bottom:3px}
.bb .known p{margin:0;font-size:.87rem;color:var(--ink2);line-height:1.6}
.bb .dsrc{display:block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.7rem;color:var(--ink3);margin-top:14px;letter-spacing:.02em;line-height:1.7}
.bb .dsrc a{display:inline;font-weight:700;color:var(--a3)}
@media(max-width:560px){.bb .sform{flex-direction:column}}
"""


def n(v):
    return f"{v:,}"


def simple(slug, filename, kicker, h1, lede, sections, title, meta, ld_name, crumbs=None):
    """A standard two-or-three section utility page."""
    body = ('<div class="bb">' + S.TOPBAR + S.header() +
            '<section class="sec"><div class="w">' +
            S.crumb(crumbs or [("Home", "/"), (h1, "")]) +
            f'<p class="kick">{kicker}</p><h1>{h1}</h1>'
            f'<p class="lede2">{lede}</p>' + sections + '</div></section>' +
            S.footer() + '</div>')
    ld = [{"@type": "WebPage", "name": ld_name,
           "url": f"https://betterbicol.org/{slug}"}]
    S.build(slug, title, meta, body, ld, filename, CSS)


# ---------------------------------------------------------------- contact

def build_contact():
    sections = (
        '<div class="g g2" style="margin-top:24px">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1.05rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.89rem;color:var(--ink2);'
            f'line-height:1.65">{d}</p></div>' for t, d in [
                ("A wrong number on a page",
                 "This is the most useful message you can send us and it goes to "
                 "<a href=\"/corrections/\">corrections</a>. Include the page and the source "
                 "you checked against. We publish what changed and when."),
                ("Data we should have",
                 "If you hold an LGU budget, a Citizens Charter, a set of bid documents or a "
                 "barangay official list, that is the thing this site most needs. Send it and "
                 "it gets published with attribution, or without if you prefer."),
                ("A problem in your barangay",
                 "That is not a message to us, it is a report. Use the "
                 "<a href=\"/report/\">community report form</a>, which records the location "
                 "against the PSA official list and the date you sent it."),
                ("Something about a DPWH project",
                 "Use <a href=\"/projects/report/\">report a project</a> and bring the "
                 "contract ID. Without the ID we cannot attach your report to anything."),
            ]) + '</div>'

        '<div class="note" style="margin-top:26px"><b>What we are not.</b> We are not a '
        'government agency and we cannot process a permit, chase a claim, fix a road or '
        'forward your complaint to an office on your behalf. Anyone telling you otherwise is '
        'wrong. What we can do is publish the record so it does not disappear.</div>'

        # This page named four routes and then offered no way to take any of them. It had no
        # form, no email address and no phone number: a contact page you could not contact.
        '<div class="sh" style="margin-top:34px"><p class="kick">None of the above</p>'
        '<h2>Send us a message</h2><p>For anything that is not a correction, a community '
        'report or a project report. It reaches the same moderation queue and a person '
        'reads it.</p></div>'
        '<div>[bb_intake kind="contact"]</div>'
        # A real address, published at Win's instruction 18 August 2026. It is a personal
        # inbox rather than a betterbicol.org alias, so it will get harvested by scrapers the
        # way any published mailto does. Swapping it for contact@betterbicol.org forwarding to
        # the same inbox would read as more official and keep the personal address off the
        # lists, and that is a DNS change, not a code change.
        '<div class="todo" style="margin-top:26px"><b>Email</b>'
        '<a href="mailto:winclores@gmail.com" style="font-family:ui-monospace,SFMono-Regular,'
        'Menlo,monospace;font-size:.95rem;font-weight:700">winclores@gmail.com</a>'
        '<p style="margin:10px 0 0">Use this for anything the forms do not fit, or if a form '
        'fails and you want a human to know. We have not committed to a response time yet, so '
        'we are not going to pretend to one. A correction sent here is still a correction and '
        'still gets published with what changed and when.</p></div>')

    simple("contact/", "ft-contact", "Get in touch", "Contact",
           "Four kinds of message reach us, and each has a better route than a general "
           "contact form. Pick the one that fits and it gets handled faster.",
           sections, "Contact Better Bicol | Corrections, Data and Reports",
           "Four ways to reach Better Bicol: report a wrong figure, send us data we are "
           "missing, report a community problem, or flag a DPWH project. Each has its own "
           "route.", "Contact Better Bicol")


# ---------------------------------------------------------------- corrections

def build_corrections():
    sections = (
        '<ul class="steps">' + "".join(
            f'<li><b>{t}</b><p>{d}</p></li>' for t, d in [
                ("Tell us the page and the figure",
                 "A URL and the specific number or claim. \"Something on the transparency "
                 "page is wrong\" is hard to act on. \"The Legazpi row says 1/12 and the site "
                 "has a budget section\" is a correction we can check in two minutes."),
                ("Tell us what you checked",
                 "The source you looked at, and when. If a government website added a "
                 "transparency section last week, our scorecard row is stale and we want to "
                 "know, but we need to be able to see it too."),
                ("We verify it ourselves",
                 "We do not take a correction on trust any more than we took the original "
                 "figure on trust. If we cannot reproduce your finding we come back and say "
                 "so rather than quietly ignoring it."),
                ("We fix it and we date it",
                 "The page changes and the change is recorded. We do not silently edit. A "
                 "transparency site that edits its own record without saying so has no "
                 "standing to score anyone else."),
            ]) + '</ul>'

        '<div class="note" style="margin-top:26px"><b>The scorecard is the most likely thing '
        'to go stale.</b> The '
        f'<a href="/transparency/">LGU website audit</a> was run on {T.AUDITED} and websites '
        'change. Every row on it carries the check date for exactly this reason. If your LGU '
        'has published something since, send the link and we will recheck the whole row, not '
        'just the one cell.</div>'

        '<div class="g g2" style="margin-top:26px">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1.02rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in [
                ("Things we will correct fast",
                 "A wrong figure, a broken link, a misattributed source, an LGU listed in the "
                 "wrong province, an alert level that has changed."),
                ("Things we will discuss first",
                 "A disagreement about interpretation rather than fact. We print two "
                 "conflicting counts in several places on purpose, and a request to print "
                 "only the flattering one is not a correction."),
                ("Things we will not do",
                 "Remove a sourced, accurate figure because it is unflattering. Take down the "
                 "record of a government website that does not publish its budget. Both of "
                 "those are the point of the site."),
                ("What happens to your name",
                 "Nothing, unless you ask. Corrections are published as changes to the page, "
                 "not as credits, unless you want to be credited."),
            ]) + '</div>'

        # This page explained the correction process in detail and gave you no way to start
        # one. Every "tell us" link across the site pointed here and then dead-ended.
        '<div class="sh" style="margin-top:38px"><p class="kick">Send one</p>'
        '<h2>Tell us what we got wrong</h2><p>A source we can check moves a correction to the '
        'front of the queue. A link beats a claim, and both beat neither.</p></div>'
        '<div>[bb_intake kind="correction"]</div>')

    simple("corrections/", "ft-corrections", "How we handle being wrong", "Corrections",
           "Every number on this site carries a source so it can be checked, which is only "
           "meaningful if there is a route to tell us when it is wrong. This is that route, "
           "and the policy behind it.",
           sections, "Corrections Policy | Better Bicol",
           "How to report a wrong figure on Better Bicol, what we correct quickly, what we "
           "discuss first, and the one thing we will not do: quietly delete an accurate record.", "Corrections policy")


# ---------------------------------------------------------------- search

def build_search():
    chips = [("Legazpi", "/albay/legazpi/"), ("Flood control", "/projects/flood-control/"),
             ("Business permits", "/services/business-permits-licences/"),
             ("Elected officials", "/government/officials/"),
             ("Transparency scorecard", "/transparency/"),
             ("Mayon alert level", "/tourism/mayon/"),
             ("Contractors", "/projects/contractors/"),
             ("All 120 LGUs", "/lgus/"), ("Barangays", "/barangays/"),
             ("Data sources", "/data-sources/")]
    sections = (
        '<form class="sform" action="/" method="get" role="search">'
        '<label for="bbq" style="position:absolute;left:-9999px">Search Better Bicol</label>'
        '<input type="search" id="bbq" name="s" placeholder="Search LGUs, services, projects, officials" '
        'autocomplete="off"><button type="submit">Search</button></form>'
        '<div class="sug">' + "".join(f'<a href="{h}">{t}</a>' for t, h in chips) + '</div>'

        '<div class="note" style="margin-top:30px"><b>Looking for a specific LGU?</b> '
        f'All {REGION["cities"] + REGION["municipalities"]} of them have a reserved URL in the '
        'form <span style="font-family:ui-monospace,monospace">/province/lgu/</span>. '
        '<a href="/lgus/">The LGU index</a> lists every one, with the built pages marked. '
        '<a href="/sitemap/">The sitemap</a> is the fastest way to see the whole site at '
        'once.</div>'

        '<div class="todo" style="margin-top:18px"><b>Search is basic right now</b>'
        'This runs on WordPress site search, which matches text on published pages. It will '
        'not yet search inside the project dataset, the barangay list or the LGU records, '
        'because those are rendered rather than indexed as data. Making them searchable is '
        'the next real improvement to this page.</div>')

    simple("search/", "ft-search", "Find something", "Search Better Bicol",
           "Search across every page on the site: LGUs, services, projects, officials and "
           "records. The shortcuts below cover the things people look for most.",
           sections, "Search Better Bicol | LGUs, Services, Projects, Officials",
           "Search across Better Bicol for LGUs, government services, DPWH projects, elected "
           "officials and transparency records across the six provinces of Region V.",
           "Search Better Bicol")


# ---------------------------------------------------------------- statistics

def build_statistics():
    sections = (
        '<div class="num">'
        f'<div><div class="k">Population</div><div class="v">{n(REGION["population"])}</div>'
        f'<div class="s">{REGION["pop_source"]}</div></div>'
        f'<div><div class="k">Provinces</div><div class="v">{REGION["provinces"]}</div>'
        f'<div class="s">Albay to Sorsogon</div></div>'
        f'<div><div class="k">Cities</div><div class="v">{REGION["cities"]}</div>'
        f'<div class="s">one independent, Naga</div></div>'
        f'<div><div class="k">Municipalities</div><div class="v">{REGION["municipalities"]}</div>'
        f'<div class="s">PSA PSGC 2Q 2026</div></div>'
        f'<div><div class="k">Barangays</div><div class="v">{n(REGION["barangays"])}</div>'
        f'<div class="s">the smallest unit of government</div></div>'
        f'<div><div class="k">Services tracked</div><div class="v">{len(SERVICES)}</div>'
        f'<div class="s">categories, 12 LGU and 4 national</div></div>'
        '</div>'
        '<p class="dsrc">Source · Philippine Statistics Authority, PSGC 2Q 2026 and the 2024 '
        'Census of Population. <a href="/data-sources/">All sources.</a></p>'

        '<div class="sh" style="margin-top:44px"><p class="kick">Infrastructure</p>'
        '<h2>DPWH contracts in Bicol</h2>'
        '<p>Every figure here was pulled from the BetterGov DPWH API and verified row by row. '
        'Nothing on this page is estimated.</p></div>'
        '<div class="num">'
        f'<div><div class="k">Contracts</div><div class="v">{n(P.TOTAL["n"])}</div>'
        f'<div class="s">infrastructure years 2016 to 2026</div></div>'
        f'<div><div class="k">Total value</div><div class="v">₱{P.TOTAL["budget"]/1e9:,.2f}B</div>'
        f'<div class="s">contract amounts, not disbursements</div></div>'
        f'<div><div class="k">Completed</div><div class="v">{n(P.TOTAL["done"])}</div>'
        f'<div class="s">{100*P.TOTAL["done"]/P.TOTAL["n"]:.1f}% of contracts, computed</div></div>'
        f'<div><div class="k">Contractors</div><div class="v">{n(P.TOTAL["contractors"])}</div>'
        f'<div class="s">top 20 hold {P.CONTRACTOR_SHARE["top20"]:.0f}%</div></div>'
        f'<div><div class="k">Flood control</div>'
        f'<div class="v">₱{P.FC["api_budget"]/1e9:,.2f}B</div>'
        f'<div class="s">{n(P.FC["api_n"])} contracts</div></div>'
        f'<div><div class="k">Unattributed</div>'
        f'<div class="v">₱{P.REGIONAL_OFFICE["budget"]/1e9:,.2f}B</div>'
        f'<div class="s">no province on the record</div></div>'
        '</div>'
        f'<p class="dsrc">Source · DPWH via the BetterGov.ph API. Pulled {P.PULLED}. '
        '<a href="/projects/">The full breakdown.</a></p>'

        '<div class="sh" style="margin-top:44px"><p class="kick">Transparency</p>'
        '<h2>What Bicol governments publish</h2>'
        '<p>Original research. Every provincial and city government website in the region, '
        'checked against twelve mandated disclosures, with our own error corrected.</p></div>'
        '<div class="num">'
        '<div><div class="k">Scored</div><div class="v">9</div>'
        '<div class="s">provincial, city and municipal</div></div>'
        '<div><div class="k">Best score</div><div class="v">7/12</div>'
        '<div class="s">Naga City and Milagros</div></div>'
        '<div><div class="k">Scored zero</div><div class="v">2</div>'
        '<div class="s">nothing findable from the homepage</div></div>'
        '<div><div class="k">Block crawlers</div><div class="v">3</div>'
        '<div class="s">HTTP 403 to automated requests</div></div>'
        '<div><div class="k">Broken TLS</div><div class="v">2</div>'
        '<div class="s">one is the national portal</div></div>'
        '</div>'
        f'<p class="dsrc">Checked {T.AUDITED}. '
        '<a href="/transparency/">The full scorecard.</a></p>'

        '<div class="note" style="margin-top:32px"><b>What is not on this page.</b> There is '
        'no LGU budget figure here, because we have not pulled BLGF or DBM data yet. There is '
        'no barangay official count, because we have almost none of the roughly 31,000 names. '
        'Both gaps are recorded on <a href="/data-sources/">data sources</a> rather than '
        'papered over with a national average.</div>')

    simple("statistics/", "ft-statistics", "The region in numbers", "Bicol statistics",
           "Every verified figure on this site, in one place, each with its source and the "
           "date it was pulled. If a number is not here, it is because we do not have it "
           "yet, and that is listed too.",
           sections, "Bicol Region Statistics | Population, LGUs, Infrastructure",
           "Every verified figure for the Bicol Region in one place: 6,064,426 residents, 120 "
           "LGUs, 3,471 barangays and 530 billion pesos of DPWH contracts, each with a source.",
           "Bicol Region statistics")


# ---------------------------------------------------------------- map

def slugify(name):
    return name.lower().replace(" ", "-").replace("ñ", "n").replace("'", "")


# See built.py. This was the second stale copy of the same set.
from built import lgu_exists


def build_map():
    blocks = []
    for p in PROVINCES:
        lgus = sorted([l for l in p["lgus"] if l[1] != "muni"], key=lambda l: l[0]) + \
               sorted([l for l in p["lgus"] if l[1] == "muni"], key=lambda l: l[0])
        # This page already got it right: a span, not a link, for anything unbuilt. The bug
        # was the stale BUILT set it consulted, which is now built.py.
        items = "".join(
            (f'<a href="/{p["slug"]}/{slugify(l[0])}/">{l[0]}</a>'
             if lgu_exists(p["slug"], slugify(l[0]))
             else f'<span>{l[0]}</span>') for l in lgus)
        blocks.append(
            f'<div class="gb"><h3><a href="/{p["slug"]}/">{p["name"]}</a></h3>'
            f'<p class="m">PSGC {p["psgc"]} · {p["n_cities"]} cities · {p["n_munis"]} '
            f'municipalities · {n(p["barangays"])} barangays · {n(p["population"])} residents</p>'
            f'<div class="lst">{items}</div></div>')

    sections = (
        '<div class="todo" style="margin-top:22px"><b>This is not a map yet, and we are not '
        'going to pretend otherwise</b>'
        'A real map of Bicol needs administrative boundary geodata for 120 LGUs and 3,471 '
        'barangays, correctly matched to PSGC codes. That data exists, at PSA and in the '
        '<a class="ex" href="https://data.bettergov.ph/" target="_blank" '
        'rel="noopener noreferrer">BetterGov open data</a> collection, and we have not loaded '
        'it. Until we do, this page is the geographic index: every LGU in the region, grouped '
        'by province, in the order a map would put them. Built pages are links; the rest hold '
        'their reserved URL.</div>'
        '<div class="geo">' + "".join(blocks) + '</div>'
        '<div class="note"><b>Why 120 and not 114.</b> Seven cities and 107 municipalities '
        'make 114. The six provinces are themselves local government units with their own '
        'governors, budgets and Sanggunian, which brings the total to 120.</div>')

    simple("map/", "ft-map", "Geographic index", "Map of the Bicol Region",
           "Every local government unit in Region V, grouped by province and ordered as a map "
           "would order them. Cities first, then municipalities, with PSGC codes so any row "
           "can be matched against PSA records.",
           sections, "Map of Bicol | Every LGU by Province with PSGC Codes",
           "A geographic index of all 120 Bicol local government units by province, with PSGC "
           "codes, barangay counts and population, plus why this is not an interactive map yet.",
           "Map of the Bicol Region")


# ---------------------------------------------------------------- citizens charter

def build_charter():
    sections = (
        '<div class="g g2" style="margin-top:24px">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1.02rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in [
                ("What it must contain",
                 "For every service the office provides: the exact requirements, the fees, "
                 "the processing time, the person accountable, and the procedure for filing a "
                 "complaint. Not a summary. The actual list."),
                ("Where it must be posted",
                 "At the office itself, in a place the public can see, and on the LGU website. "
                 "Both, not either."),
                ("The 3-7-20 rule",
                 "Simple transactions in three working days, complex ones in seven, highly "
                 "technical ones in twenty. If your transaction has run past that, the "
                 "charter is the document that says so."),
                ("Why it matters to you specifically",
                 "It converts \"come back tomorrow with another document\" from a "
                 "conversation into a checkable claim. If the requirement is not in the "
                 "charter, it is not a requirement."),
            ]) + '</div>'

        '<div class="todo" style="margin-top:26px"><b>We have collected almost none of them</b>'
        f'There are {REGION["cities"] + REGION["municipalities"]} LGUs in Bicol and each one '
        'has its own charter with its own fees and timelines. Our '
        f'<a href="/services/">{len(SERVICES)} service pages</a> carry the standard '
        'requirement set and say plainly that yours may differ. Collecting all 114 charters is '
        'the single highest-value data task left on this site, because it turns every service '
        'page from general guidance into a specific answer.</div>'

        '<div class="note"><b>Have your LGU\'s charter?</b> A photo of the posted board is '
        'enough to start. Send it through <a href="/contact/">contact</a> and it gets '
        'published against that LGU with the date it was captured. Three of the eight '
        'governments we scored link a Citizens Charter from their homepage; '
        '<a href="/transparency/">the scorecard shows which</a>.</div>')

    simple("citizens-charter/", "ft-charter", "RA 11032 · Ease of Doing Business",
           "Citizens Charter",
           "Every Philippine government office is required by law to publish exactly what it "
           "needs from you, what it will charge, and how long it will take. That document is "
           "the Citizens Charter, and it is the most useful thing most people have never "
           "read.",
           sections, "Citizens Charter | What Your Bicol LGU Must Publish",
           "What RA 11032 requires every Bicol LGU to publish about its services: exact "
           "requirements, fees, processing times and the 3-7-20 day rule for transactions.",
           "Citizens Charter in Bicol LGUs")


# ---------------------------------------------------------------- forms

def build_forms():
    sections = (
        '<div class="note" style="margin-top:22px"><b>We do not host copies of government '
        'forms, deliberately.</b> A downloaded PDF of a barangay clearance form goes out of '
        'date the moment the office revises it, and someone arriving with last year\'s form '
        'has wasted a trip. Worse, a form hosted on a third-party site is exactly what a '
        'phishing attempt looks like. We link to the issuing office instead.</div>'

        '<div class="g g2" style="margin-top:24px">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1.02rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in [
                ("Civil registry documents",
                 "Birth, marriage and death certificates come from the Local Civil Registry "
                 "Office, and PSA-authenticated copies come from PSA. Which one you need "
                 "depends on who is asking. <a href=\"/services/certificates-vital-records/\">"
                 "Certificates and vital records</a>."),
                ("Business permits",
                 "Application forms are issued by your LGU's Business Permits and Licensing "
                 "Office and they vary. <a href=\"/services/business-permits-licences/\">"
                 "Business permits and licences</a>."),
                ("Social welfare IDs",
                 "Senior citizen, PWD and solo parent IDs are processed by the City or "
                 "Municipal Social Welfare and Development Office. "
                 "<a href=\"/services/social-services/\">Social services</a>."),
                ("National agency forms",
                 "SSS, PhilHealth, Pag-IBIG, DFA and LTO publish their own current forms on "
                 "their own sites. Those are the ones to use, and they are not your city "
                 "hall. <a href=\"/services/\">All services</a>."),
            ]) + '</div>'

        '<div class="todo" style="margin-top:26px"><b>What we will build instead</b>'
        'Not a form repository. A per-LGU page that says which office issues which form, '
        'where that office is, and what the current requirement list is according to that '
        'LGU\'s own <a href="/citizens-charter/">Citizens Charter</a>. That is more useful '
        'than a folder of PDFs and it does not go stale silently, because the charter carries '
        'its own date.</div>')

    simple("forms/", "ft-forms", "Government forms", "Forms",
           "The short answer: get the form from the office that issues it. The longer answer "
           "is why hosting copies here would make things worse rather than better.",
           sections, "Government Forms in Bicol | Where to Get Them",
           "Where to get government forms in Bicol, which office issues each one, and why we "
           "link to the issuing office instead of hosting copies that quietly go out of date.",
           "Government forms in Bicol")


# ---------------------------------------------------------------- add a business

def build_add_business():
    """The submission page.

    Rewritten 17 Aug 2026 after researching what can actually be verified, which changed the
    page rather than just decorating it.

    Every official Philippine registry that could confirm a business is built for verifying a
    NAME you already have, not for enumerating businesses in a place. FDA's portal matches
    establishment names only: searching "Daraga" returns nothing at all, while searching
    "Legazpi" returns a pharmacy that is actually in Guinobatan. DTI's business name search
    states outright that it is exact-name only and that random searches are not allowed. The
    mayor's permit registers, which would answer the question, are public records that none of
    the 114 LGUs publish online.

    So the directory cannot be filled by import. Not as a policy choice, as a fact about the
    sources. It fills by submission, and each submission is checked by name against whichever
    registry governs that trade. That makes this page the intake for the whole directory, which
    is why it now carries a real form instead of a sentence pointing at the contact page.
    """
    sections = (
        '<ul class="steps">' + "".join(
            f'<li><b>{t}</b><p>{d}</p></li>' for t, d in [
                ("Be registered",
                 "The directory is built from businesses with a current mayor's permit, plus "
                 "DTI or SEC registration. That is the whole basis of it. A directory anyone "
                 "can add themselves to is a listing site, and there are enough of those."),
                ("Fill in the form below",
                 "Registered business name, the LGU that issued the permit, the barangay, one "
                 "contact number, and what you actually do. Six fields that matter and three "
                 "that are optional. It takes about two minutes."),
                ("We check the record, by name",
                 "Which record depends on the trade. A pharmacy is checked against the FDA "
                 "licence register, LPG against the Department of Energy, everything else "
                 "against the permit record of the LGU you named. Nothing is published before "
                 "that check happens."),
                ("Listing is free and stays free",
                 "There is no paid placement and no featured tier. If we ever change that, "
                 "the change gets announced on this page before it happens, not after."),
            ]) + '</ul>'

        '<div class="note" style="margin-top:26px"><b>What a listing gets you.</b> A page '
        'that says your business is registered in your city, with your contact details, on a '
        'site that publishes its sources. No reviews, no ratings, no ranking. The value is '
        'that it is verified, not that it is promoted.</div>'

        # ---------------------------------------------------------------- the form
        '<section class="sec alt" id="form" style="margin-top:44px"><div class="w">'
        '<div class="sh"><p class="kick">Submit</p><h2>Add your business</h2>'
        '<p>Nothing here is published when you press submit. It goes into a queue, gets '
        'checked, and then either appears or does not. If the check fails we do not publish '
        'it, and if we cannot reach the LGU we say so on the listing rather than guessing.</p>'
        '</div>'
        '[bb_submit]'
        '</div></section>'

        # ---------------------------------------------------------------- how we verify
        '<div class="sh" style="margin-top:44px"><p class="kick">How the check works</p>'
        '<h2>Which register backs which category</h2>'
        '<p>Some trades are licensed nationally, and where they are, that licence is stronger '
        'evidence than a mayor\'s permit and anyone can check it themselves. These are the '
        'registers we use, and they are all public.</p></div>'

        '<div class="facts" style="margin-top:20px">'
        '<div><dt>Pharmacies, clinics, labs</dt><dd>FDA</dd>'
        '<small>The FDA Verification Portal lists every licensed drug outlet with its licence '
        'number, owner, address, issue and expiry dates, and whether the licence is currently '
        'active. Confirmed working 17 August 2026.</small></div>'
        '<div><dt>LPG dealers</dt><dd>DOE</dd>'
        '<small>The Department of Energy publishes LPG players holding a valid Standards '
        'Compliance Certificate. The list is published as periodic PDFs rather than a live '
        'lookup, so a check here is against the most recent file.</small></div>'
        '<div><dt>Business name, any trade</dt><dd>DTI</dd>'
        '<small>DTI\'s Business Name Registration System confirms a registered sole '
        'proprietorship name. It is exact-name only by design, and it says so: random '
        'searches are not permitted.</small></div>'
        '<div><dt>Everything else</dt><dd>The LGU</dd>'
        '<small>The mayor\'s permit register of the city or municipality that issued it. '
        'Public records, but not one of the 114 LGUs in Bicol publishes theirs online, so '
        'this check is made by asking.</small></div>'
        '</div>'

        '<div class="note" style="margin-top:26px"><b>Why we cannot just import a list.</b> '
        'Every register above answers "is this named business real", and none of them answers '
        '"which hardware stores are in Guinobatan". Searching the FDA portal for Daraga '
        'returns no records at all, because it matches establishment names and not addresses. '
        'That is the honest reason this directory starts near empty and fills one entry at a '
        'time, and it is also why an entry here means something that a scraped listing does '
        'not.</div>'

        '<div class="todo" style="margin-top:18px"><b>Corrections are welcome too</b>'
        'If a listing on this site is wrong, out of date, or belongs to a business that has '
        'closed, use the same form and say so in the description. A directory that will not '
        'take corrections is just an old directory. See the '
        '<a href="/business/">directory</a> and the '
        '<a href="/data-sources/">sources page</a>.</div>')

    simple("business/add/", "ft-addbiz", "Business directory", "Add your business",
           "The Bicol business directory is built from registered businesses only, checked "
           "against the register that governs the trade. That makes it slower to grow and "
           "worth more when it gets there.",
           sections, "Add Your Business | Bicol Business Directory",
           "Submit a registered Bicol business to the directory. The form, what we need, and "
           "exactly which public register we check each category against before publishing.",
           "Add your business to the Bicol directory",
           [("Home", "/"), ("Business", "/business/"), ("Add your business", "")])


# ---------------------------------------------------------------- accessibility

def build_accessibility():
    sections = (
        '<div class="note" style="margin-top:22px"><b>We are not claiming WCAG conformance.</b> '
        'No independent audit has been done on this site. Claiming AA without one would be '
        'exactly the sort of unverified assertion we refuse to accept from anyone else, so '
        'instead this page lists what we have built for and what we know is still wrong.</div>'

        '<div class="sh" style="margin-top:36px"><p class="kick">Built in</p>'
        '<h2>What this site does</h2></div>'
        '<div class="g g2">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1.02rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in [
                ("Works without JavaScript",
                 "Every page renders its full content on load. Nothing is hidden behind a "
                 "scroll animation or a script that has to run first. If JavaScript fails, "
                 "you still get the whole page."),
                ("Real text, not images of text",
                 "Every figure, table and label on this site is selectable, searchable and "
                 "readable by a screen reader. There are no numbers baked into pictures."),
                ("Contrast checked on body text",
                 "Body and label colours were checked against a 4.5:1 ratio. White text on "
                 "our orange accent measured 2.55:1 and failed, so it is not used; the accent "
                 "carries dark text on a light tint instead."),
                ("Semantic structure",
                 "One h1 per page, headings in order, lists marked as lists, tables with real "
                 "header cells, and breadcrumbs in a labelled nav element."),
                ("Keyboard reachable",
                 "Navigation, the search form and every link work from the keyboard. The "
                 "search field has a visible focus outline."),
                ("Readable at small sizes",
                 "Layouts collapse to a single column rather than requiring horizontal "
                 "scrolling, with the exception noted below."),
            ]) + '</div>'

        '<div class="sh" style="margin-top:44px"><p class="kick">Known problems</p>'
        '<h2>What is still wrong</h2>'
        '<p>Naming these is more useful than a conformance badge.</p></div>'
        '<ul class="known">' + "".join(
            f'<li><b>{t}</b><p>{d}</p></li>' for t, d in [
                ("The transparency scorecard scrolls sideways on a phone",
                 "Twelve columns of data cannot honestly collapse to one column, so on narrow "
                 "screens the table scrolls horizontally. The per-government notes below the "
                 "table carry the same information in prose, which is the accessible path, "
                 "but the table itself is not good on a small screen."),
                ("Chart squares are colour-coded",
                 "The scorecard uses filled and empty squares, which works without colour "
                 "vision, but the status bars on the project pages distinguish segments by "
                 "colour with a text legend beside them rather than by pattern."),
                ("No skip-to-content link",
                 "A keyboard user tabs through the full navigation on every page. This is a "
                 "straightforward fix and it is not done yet."),
                ("Bar charts are not described",
                 "The bars on the project pages carry their value as adjacent text, so the "
                 "data is available, but the visual comparison itself has no text equivalent."),
                ("No independent audit",
                 "Everything above is our own assessment. If you use assistive technology and "
                 "something here does not work, that finding is worth more than our review of "
                 "ourselves. <a href=\"/contact/\">Tell us</a>."),
            ]) + '</ul>')

    simple("accessibility/", "ft-accessibility", "Accessibility statement",
           "Accessibility",
           "This page names our own failures rather than claiming a standard we have not been "
           "audited against. Here is what the site does well and the five things we know are "
           "still wrong.",
           sections, "Accessibility Statement | Better Bicol",
           "What Better Bicol does for accessibility, and the five specific things we know "
           "are still wrong. We do not claim WCAG conformance without an independent audit.",
           "Accessibility statement")


# ---------------------------------------------------------------- privacy

def build_privacy():
    sections = (
        '<div class="g g2" style="margin-top:24px">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1.02rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in [
                ("No account, ever",
                 "You cannot register on this site and there is nothing to log into. Every "
                 "page is public and reading one requires nothing from you."),
                ("No advertising, no trackers",
                 "There are no advertising networks, no analytics pixels and no social "
                 "tracking scripts embedded in these pages. Nobody is paying us to follow you "
                 "around."),
                ("Reports are public by design",
                 "A community report or a project report is meant to go on the public record "
                 "with its photo and date. Your name is optional and reports are published "
                 "without it by default. Do not put personal details in the description."),
                ("Photos carry metadata",
                 "A photo from a phone can contain GPS coordinates and a timestamp. For a "
                 "report about a location that is usually the point. If it is not, strip the "
                 "metadata before you send it."),
                ("Server logs exist",
                 "Like any website, the server records requests: IP address, time, page and "
                 "browser. This is ordinary web server operation, used for keeping the site "
                 "running and nothing else."),
                ("Outbound links leave here",
                 "We link to government sites, PHIVOLCS, PSA, DPWH and others. Once you "
                 "follow one you are on their site under their policy, and several of the "
                 "government sites we link to do not have working HTTPS, which "
                 "<a href=\"/transparency/full-disclosure/\">we have written about</a>."),
            ]) + '</div>'

        '<div class="note" style="margin-top:26px"><b>Personal data in public records.</b> '
        'This site republishes public government records: officials, contracts, contractors, '
        'budgets. Those name real people and companies because the records do, and they are '
        'public because the law makes them public. We do not publish SALN contents, we do not '
        'compile personal profiles, and we do not merge datasets to build a picture of an '
        'individual. <a href="/data-sources/">Every source is listed.</a></div>'

        '<div class="todo" style="margin-top:18px"><b>Data Privacy Act</b>'
        'The Philippine Data Privacy Act of 2012 gives you rights over personal data held '
        'about you, including access and correction. If you believe something on this site '
        'contains your personal data inappropriately, <a href="/contact/">tell us</a> and we '
        'will look at it against the source record rather than just removing it or just '
        'refusing.</div>')

    simple("privacy/", "ft-privacy", "Privacy", "Privacy",
           "A short page, because we collect very little. No accounts, no advertising, no "
           "tracking scripts. The parts worth reading are about the reports you send us and "
           "the public records we republish.",
           sections, "Privacy Policy | Better Bicol Collects Almost Nothing",
           "Better Bicol has no accounts, no advertising and no tracking scripts. What we "
           "collect, how reports are published, and how we handle public records naming people.", "Privacy at Better Bicol")


build_contact()
build_corrections()
build_search()
build_statistics()
build_map()
build_charter()
build_forms()
build_add_business()
build_accessibility()
build_privacy()
print("footer: 10 pages built")
