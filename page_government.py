"""Menu item 3: Government. The officials tree, departments, ordinances, issuances,
barangays and salary grades.

The officials restructure, on Win's correction 2026-08-17: /government/officials/ was
pointing at nothing while a Legazpi-specific page sat at /albay/legazpi/officials/. That
had the tree upside down. Officials is a regional entry point that narrows:

    /government/officials/                 six provinces, governors
      /government/officials/albay/         the province, then its 18 LGUs
        /albay/legazpi/officials/          mayor, vice mayor, councillors
          70 barangay captains             the layer nobody else indexes

No invented names anywhere. Where we do not hold a verified record the page says so, and
the salary grade page deliberately prints no peso figures because I could not verify the
current tranche from a source worth citing. A wrong salary figure next to a named official
is the single most damaging thing this site could publish.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
from data import REGION, PROVINCES, INDEPENDENT


def n(v):
    return f"{v:,}"


def slugify(name):
    return name.lower().replace(" ", "-").replace("ñ", "n").replace("'", "")


# See built.py. This was the third stale copy.
from built import officials_exist

# The four elected layers, with the seats each carries. Structural facts about Philippine
# local government, not claims about any individual.
LAYERS = [
    ("Province", "Governor, Vice Governor, and the Sangguniang Panlalawigan",
     "Six provinces. The governor runs the province; the board members are elected by "
     "district.", "6 provinces"),
    ("City or municipality", "Mayor, Vice Mayor, and the Sanggunian",
     "114 cities and municipalities. The vice mayor presides over the council but only "
     "votes to break a tie.", "114 LGUs"),
    ("Barangay", "Punong Barangay and seven Kagawad",
     "3,471 barangays. This is the layer people actually deal with, and the layer no other "
     "Bicol site indexes as a set.", "3,471 barangays"),
    ("Youth council", "SK Chairperson and seven SK Kagawad",
     "One Sangguniang Kabataan per barangay, with its own budget share.", "3,471 councils"),
]

CSS = """
.bb .tree{display:grid;gap:0;margin-top:22px;border:1px solid var(--ln);border-radius:var(--r);
overflow:hidden}
.bb .tl2{display:grid;grid-template-columns:180px 1fr 150px;gap:22px;padding:18px 22px;
background:var(--pg);border-top:1px solid var(--ln);align-items:start}
.bb .tl2:first-child{border-top:0}
.bb .tl2 b{font-family:var(--fh);font-size:1rem;color:var(--d)}
.bb .tl2 .seats{font-size:.88rem;color:var(--ink);font-weight:600;margin:0 0 5px}
.bb .tl2 p{margin:0;font-size:.85rem;color:var(--ink2);line-height:1.55}
.bb .tl2 .cnt2{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.72rem;
font-weight:700;color:var(--a3);text-align:right}
.bb .ogrid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:20px}
.bb .oc{border:1px solid var(--ln);border-radius:var(--r);padding:18px 20px;background:var(--pg)}
.bb .oc h3{margin:0 0 4px;font-family:var(--fh);font-size:1.05rem;color:var(--d)}
.bb .oc h3 a{color:var(--d)}
.bb .oc p{margin:0;font-size:.85rem;color:var(--ink2);line-height:1.5}
.bb .oc .st2{display:inline-block;margin-top:10px;font-family:ui-monospace,SFMono-Regular,
Menlo,monospace;font-size:.62rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;
padding:3px 9px;border-radius:99px}
.bb .st2.no{color:#08519c;background:#eff3ff}
.bb .st2.yes{color:#08519c;background:#eff3ff}
@media(max-width:900px){.bb .ogrid{grid-template-columns:1fr 1fr}
.bb .tl2{grid-template-columns:1fr;gap:8px}.bb .tl2 .cnt2{text-align:left}}
@media(max-width:560px){.bb .ogrid{grid-template-columns:1fr}}
"""


def page(slug, title, desc, kicker, h1, lede, sections, filename, ld=None, crumbs=None):
    body = ('<div class="bb">' + S.TOPBAR + S.header() +
            '<section class="sec"><div class="w">' +
            S.crumb(crumbs or [("Home", "/"), ("Government", "/government/"), (h1, "")]) +
            f'<p class="kick">{kicker}</p><h1>{h1}</h1>'
            f'<p class="lede2">{lede}</p></div></section>' +
            sections + S.footer() + '</div>')
    S.build(slug, title, desc, body, ld or [{"@type": "WebPage", "name": h1}], filename, CSS)


# ---------------------------------------------------------------- government hub
gov_cards = [
    ("Elected officials", "/government/officials/",
     "Governors, mayors and barangay captains, province by province down to the barangay."),
    ("Departments and offices", "/government/departments/",
     "Which office does what, in every city and municipal hall."),
    ("Ordinances and resolutions", "/government/ordinances/",
     "What each Sanggunian has passed, and when it took effect."),
    ("Executive issuances", "/government/issuances/",
     "Executive orders and memoranda from governors and mayors."),
    ("Barangay directory", "/barangays/",
     f"All {n(REGION['barangays'])} barangays, the layer nobody else indexes."),
    ("Salary grades", "/government/salary-grades/",
     "What each position is paid, and how the grade is set."),
]

page("government/", "Government of the Bicol Region | Officials and Offices",
     "Who governs the Bicol Region: elected officials from governor to barangay captain, "
     "the departments in every hall, ordinances passed and executive issuances.",
     "Region V · Philippines", "Who governs Bicol",
     "Four elected layers, 120 local government units and 3,471 barangays. This section "
     "covers who holds office, which office handles what, and what they have passed.",
     '<section class="sec alt"><div class="w"><div class="ogrid">' + "".join(
         f'<div class="oc" data-href="{h}"><h3><a href="{h}">{t}</a></h3><p>{d}</p></div>'
         for t, h, d in gov_cards) + '</div></div></section>',
     "gov-hub", crumbs=[("Home", "/"), ("Government", "")])

# ---------------------------------------------------------------- officials tree
prov_cards = "".join(
    f'<div class="oc" data-href="/government/officials/{p["slug"]}/">'
    f'<h3><a href="/government/officials/{p["slug"]}/">{p["name"]}</a></h3>'
    f'<p>{p["n_cities"] + p["n_munis"]} LGUs · {n(p["barangays"])} barangays · '
    f'capital {p["capital"]}</p>'
    f'<span class="st2 no">Being collected</span></div>' for p in PROVINCES)

page("government/officials/",
     "Elected Officials of Bicol | Governors to Barangay Captains",
     "Every elected official in Bicol, from the six governors through 114 mayors to 3,471 "
     "barangay captains, with a confidence badge on every name and no invented records.",
     "Elected officials", "Who holds office in Bicol",
     "Start with a province, narrow to a city or municipality, then to a barangay. Every "
     "name carries a badge saying how well sourced it is, and where we hold no verified "
     "record the page says so instead of guessing.",
     '<section class="sec alt"><div class="w"><div class="sh">'
     '<p class="kick">How local government stacks</p><h2>Four elected layers</h2>'
     '<p>Each layer is elected separately and holds its own budget. Understanding the stack '
     'is what makes the rest of this section readable.</p></div>'
     '<div class="tree">' + "".join(
         f'<div class="tl2"><b>{lvl}</b><div><p class="seats">{seats}</p><p>{d}</p></div>'
         f'<span class="cnt2">{cnt}</span></div>' for lvl, seats, d, cnt in LAYERS) +
     '</div></div></section>'
     '<section class="sec"><div class="w"><div class="sh">'
     '<p class="kick">By province</p><h2>Start here</h2>'
     '<p>Provincial officials, then every city and municipality inside.</p></div>'
     '<div class="ogrid">' + prov_cards +
     f'<div class="oc" data-href="/{INDEPENDENT[0]["slug"]}/">'
     f'<h3><a href="/{INDEPENDENT[0]["slug"]}/">{INDEPENDENT[0]["name"]}</a></h3>'
     '<p>Independent city. Its residents do not vote for provincial officials.</p>'
     '<span class="st2 no">Being collected</span></div>'
     '</div>'
     '<div class="note" style="margin-top:24px"><b>We will not publish a name we have not '
     'checked.</b> Roughly 31,000 barangay officials serve in Bicol. Filling that in with '
     'plausible-looking names would be the fastest way to destroy the credibility of every '
     'other figure on this site. Names arrive from the COMELEC canvass, the DILG directory '
     'and barangay hall boards, and each one is badged by how well it is sourced.</div>'
     '</div></section>',
     "gov-officials",
     ld=[{"@type": "ItemList", "name": "Elected officials by province",
          "numberOfItems": len(PROVINCES),
          "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "name": p["name"],
               "url": f'https://betterbicol.org/government/officials/{p["slug"]}/'}
              for i, p in enumerate(PROVINCES)]}],
     crumbs=[("Home", "/"), ("Government", "/government/"), ("Elected officials", "")])

# ---------------------------------------------------------------- per province
for p in PROVINCES:
    lgus = sorted([l for l in p["lgus"] if l[1] != "muni"], key=lambda l: l[0]) + \
           sorted([l for l in p["lgus"] if l[1] == "muni"], key=lambda l: l[0])
    # Only link an LGU whose officials page exists. The card still appears either way, because
    # "we have not sourced this mayor yet" is information, but it stops being a link to a 404
    # and stops carrying data-href, which the card script would otherwise turn into a click.
    def officials_tile(l):
        slug = slugify(l[0])
        live = officials_exist(p["slug"], slug)
        kind = "Component city" if l[1] != "muni" else "Municipality"
        if live:
            path = f'/{p["slug"]}/{slug}/officials/'
            return (f'<div class="oc" data-href="{path}">'
                    f'<h3><a href="{path}">{l[0]}</a></h3><p>{kind}</p>'
                    f'<span class="st2 yes">Mayor sourced</span></div>')
        return (f'<div class="oc"><h3>{l[0]}</h3><p>{kind}</p>'
                f'<span class="st2 no">Being collected</span></div>')

    tiles = "".join(officials_tile(l) for l in lgus)

    page(f'government/officials/{p["slug"]}/',
         f'{p["name"]} Elected Officials | Governor, Mayors, Barangays',
         (f'Elected officials of {p["name"]}: the governor and provincial board, plus the '
          f'mayors and councillors of all {p["n_cities"] + p["n_munis"]} LGUs and the '
          f'{n(p["barangays"])} barangay councils below them.')[:164],
         f'{p["name"]} · Elected officials', f'Officials of {p["name"]}',
         f'The provincial government, then each of the {p["n_cities"] + p["n_munis"]} cities '
         f'and municipalities inside it. {n(p["barangays"])} barangay councils sit below '
         f'those.',
         '<section class="sec alt"><div class="w"><div class="sh">'
         '<p class="kick">Provincial government</p><h2>Governor and board</h2>'
         '<p>Seated at ' + p["capital"] + '.</p></div>'
         '<div class="todo"><b>Not sourced yet</b>'
         'The governor, vice governor and Sangguniang Panlalawigan for this province are '
         'being collected from the COMELEC canvass. We publish the name when we can point '
         'at the record it came from.</div></div></section>'
         '<section class="sec"><div class="w"><div class="sh">'
         f'<p class="kick">Cities and municipalities</p>'
         f'<h2>{len(lgus)} LGUs in {p["name"]}</h2>'
         '<p>Cities first. Each links to that LGU\'s officials page.</p></div>'
         '<div class="ogrid">' + tiles + '</div></div></section>',
         f'gov-off-{p["slug"]}',
         crumbs=[("Home", "/"), ("Government", "/government/"),
                 ("Elected officials", "/government/officials/"), (p["name"], "")])

# ---------------------------------------------------------------- other government pages
page("government/departments/", "LGU Departments and Offices in Bicol | Who Does What",
     "Which office in a city or municipal hall handles what: civil registry, treasury, "
     "engineering, health, social welfare and the rest, across the 120 LGUs of Bicol.",
     "Departments", "Which office does what",
     "Every city and municipal hall runs the same core set of offices, with names that vary "
     "slightly. Knowing which one handles your errand saves the walk between buildings.",
     '<section class="sec alt"><div class="w"><div class="sh">'
     '<p class="kick">The core offices</p><h2>Standard across every LGU</h2>'
     '<p>Mandated or near-universal offices, with the errands each one owns.</p></div>'
     '<div class="ogrid">' + "".join(
         f'<div class="oc"><h3>{t}</h3><p>{d}</p></div>' for t, d in [
             ("Local Civil Registry", "Birth, death and marriage records, CENOMAR requests, "
              "corrections of entries."),
             ("Treasurer's Office", "Real property tax, business tax, fees and the official "
              "receipts for all of it."),
             ("Assessor's Office", "Tax declarations, property valuation and reassessment."),
             ("Business Permits and Licensing", "Mayor's permit, new applications, renewals "
              "and closures."),
             ("Engineering Office", "Building and occupancy permits, road and drainage "
              "works."),
             ("Planning and Development", "Zoning, locational clearance and the "
              "comprehensive land use plan."),
             ("Health Office", "Check-ups, vaccines, maternal care and the barangay health "
              "stations."),
             ("Social Welfare (MSWDO)", "Senior, PWD and solo parent IDs, AICS assistance, "
              "burial support."),
             ("Agriculture Office", "Seed and fertiliser support, veterinary services, "
              "fisherfolk registration."),
             ("DRRM Office", "Evacuation planning, hazard maps and the response during a "
              "typhoon or eruption."),
             ("ENRO", "Environmental clearance, tree cutting permits, coastal and watershed "
              "work."),
             ("General Services", "Garbage collection, public buildings and the motor pool."),
         ]) + '</div>'
     '<div class="todo" style="margin-top:24px"><b>Per-LGU directories being collected</b>'
     'Office names, room numbers and direct contact numbers differ in every hall. We are '
     'collecting them from each LGU\'s Citizens Charter and posting them on the LGU pages.'
     '</div></div></section>', "gov-departments")

page("government/ordinances/", "Bicol Ordinances and Resolutions | Sanggunian Records",
     "Local ordinances and resolutions passed by the Sanggunian of each province, city and "
     "municipality in Bicol, with the date each took effect and a link to the record.",
     "Legislation", "What the Sanggunian has passed",
     "An ordinance is local law and carries penalties. A resolution is an expression of "
     "position and generally does not. Both are public records, and almost none of them "
     "are searchable anywhere today.",
     '<section class="sec alt"><div class="w"><div class="sh">'
     '<p class="kick">The difference</p><h2>Ordinance or resolution</h2></div>'
     '<div class="ogrid">' + "".join(
         f'<div class="oc"><h3>{t}</h3><p>{d}</p></div>' for t, d in [
             ("Ordinance", "Local law. Binding, carries penalties, needs three readings and "
              "the local chief executive's approval."),
             ("Resolution", "A statement of position or an authorisation. Generally not "
              "penal and often needs only one reading."),
             ("Executive order", "Issued by the governor or mayor, not the council. Covered "
              "under executive issuances."),
         ]) + '</div>'
     '<div class="todo" style="margin-top:24px"><b>This is the biggest gap in Philippine '
     'local transparency</b>'
     'Most LGUs publish ordinances as scanned PDFs on Facebook, or not at all. There is no '
     'regional index. Building one is slow work and we are starting with the LGUs that '
     'already publish, then asking the rest. <a href="/about/#contribute">Help with your '
     'town.</a></div></div></section>', "gov-ordinances")

page("government/issuances/", "Executive Issuances in Bicol | Orders and Memoranda",
     "Executive orders, memoranda and circulars issued by Bicol governors and mayors, the "
     "instruments behind emergency suspensions, reorganisations and local policy.",
     "Executive issuances", "Orders from governors and mayors",
     "An executive issuance comes from the local chief executive, not the council. It is "
     "how a typhoon suspension, a curfew or an office reorganisation actually happens.",
     '<section class="sec alt"><div class="w"><div class="sh">'
     '<p class="kick">Types</p><h2>What gets issued</h2></div>'
     '<div class="ogrid">' + "".join(
         f'<div class="oc"><h3>{t}</h3><p>{d}</p></div>' for t, d in [
             ("Executive Order", "Creates bodies, reorganises offices, declares local "
              "policy within existing law."),
             ("Memorandum Circular", "Instructions to LGU offices and personnel."),
             ("Administrative Order", "Internal administration and discipline."),
             ("Proclamation", "Declares an event, a state of calamity or a special "
              "non-working day."),
         ]) + '</div>'
     '<div class="todo" style="margin-top:24px"><b>Collection in progress</b>'
     'Issuances are the least archived of all local records and often exist only as a '
     'Facebook post. We are indexing what is published and noting what is not.'
     '</div></div></section>', "gov-issuances")

page("barangays/", "Barangay Directory Bicol | All 3,471 Barangays",
     "Every barangay in Bicol by province, city and municipality: 3,471 in total, with "
     "officials, contacts and the PSA geographic code for each as we collect them.",
     "The smallest unit of government", "All 3,471 barangays",
     "The barangay is where most people actually meet their government: clearances, "
     "disputes, health stations, evacuation. It is also the layer no other Bicol site "
     "indexes as a complete set, which is exactly why we are doing it.",
     '<section class="sec alt"><div class="w"><div class="sh">'
     '<p class="kick">By province</p><h2>Where the 3,471 sit</h2>'
     '<p>Counts are from the PSA Philippine Standard Geographic Code, 2Q 2026.</p></div>'
     '<div class="ogrid">' + "".join(
         f'<div class="oc" data-href="/{p["slug"]}/"><h3><a href="/{p["slug"]}/">'
         f'{p["name"]}</a></h3><p>{n(p["barangays"])} barangays across '
         f'{p["n_cities"] + p["n_munis"]} LGUs</p></div>' for p in PROVINCES) + '</div>'
     '<div class="note" style="margin-top:24px"><b>Legazpi is the first complete one.</b> '
     'All 70 of its barangays are confirmed against the PSA list with their codes. '
     '<a href="/albay/legazpi/officials/">See the Legazpi barangay index.</a></div>'
     '</div></section>'
     '<section class="sec"><div class="w"><div class="sh">'
     '<p class="kick">What sits in a barangay</p><h2>Why this layer matters</h2></div>'
     '<div class="ogrid">' + "".join(
         f'<div class="oc"><h3>{t}</h3><p>{d}</p></div>' for t, d in [
             ("Barangay clearance", "Required before a business permit, and for most "
              "employment and police clearance applications."),
             ("Certificate of indigency", "Unlocks AICS financial assistance, free medical "
              "services and scholarship eligibility."),
             ("Katarungang Pambarangay", "Most civil disputes must go through barangay "
              "conciliation before a court will hear them."),
             ("Barangay health station", "First contact for immunisation, prenatal care and "
              "basic medicine."),
             ("Evacuation and DRRM", "The barangay runs the first response in a typhoon or "
              "an eruption alert."),
             ("Barangay budget", "Each one holds its own share of the National Tax "
              "Allotment and passes its own budget."),
         ]) + '</div></div></section>', "gov-barangays",
     ld=[{"@type": "ItemList", "name": "Barangays by province",
          "numberOfItems": len(PROVINCES),
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p["name"],
                               "url": f'https://betterbicol.org/{p["slug"]}/'}
                              for i, p in enumerate(PROVINCES)]}],
     crumbs=[("Home", "/"), ("Government", "/government/"), ("Barangay directory", "")])

page("government/salary-grades/", "LGU Salary Grades Philippines | How Local Pay Is Set",
     "How salary grades work in Philippine local government: who sets them, why one mayor "
     "earns more than another, and where the official schedule is published.",
     "Compensation", "What local officials are paid",
     "Local government pay is not one national number. It depends on the LGU's income "
     "class, which is why a mayor in a first-class city and a mayor in a fifth-class "
     "municipality are on different grades entirely.",
     '<section class="sec alt"><div class="w"><div class="sh">'
     '<p class="kick">How it works</p><h2>Three things set the number</h2></div>'
     '<div class="ogrid">' + "".join(
         f'<div class="oc"><h3>{t}</h3><p>{d}</p></div>' for t, d in [
             ("Salary Grade 1 to 33", "The national scale. Position determines the grade; "
              "the grade determines the range."),
             ("LGU income class", "First class down to sixth. A higher income class means a "
              "higher permitted grade for the same title."),
             ("Step increment", "Eight steps within each grade, moving with years of "
              "service."),
             ("The DBM circular", "The Department of Budget and Management publishes the "
              "schedule and the Local Budget Circular that binds LGUs to it."),
             ("The personnel cap", "The Local Government Code caps total personnel spending "
              "as a share of the LGU budget, which limits pay in practice."),
             ("Elected vs appointed", "Elected officials sit on set grades. Department "
              "heads are appointed and graded separately."),
         ]) + '</div>'
     '<div class="note" style="margin-top:24px"><b>Why there are no peso figures on this '
     'page yet.</b> The schedule moves with each tranche of the Salary Standardization Law, '
     'and a stale or wrong figure printed next to a named official is the most damaging '
     'thing this site could publish. We are sourcing the current tranche directly from the '
     'DBM circular and will publish it with the circular number attached.</div>'
     '</div></section>', "gov-salary-grades")
