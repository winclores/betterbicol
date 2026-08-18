"""Menu item 5: Transparency. Seven pages.

  /transparency/                    hub, and the LGU website scorecard
  /transparency/budgets/            what a Bicol LGU budget is made of, and what we lack
  /transparency/procurement/        how LGU buying works and where the postings are
  /transparency/bac/                the Bids and Awards Committee, explained
  /transparency/full-disclosure/    the eleven mandated postings, and the portal that holds them
  /transparency/audit/              COA reports and SALN
  /data-sources/                    every source this site uses, with what we have and have not pulled

The scorecard on the hub is the reason this section exists. Every other transparency page in
the Philippines links you to DILG and stops. This one says which Bicol government websites
actually publish what, names the ones that publish nothing, and prints the date each was
checked so the claim can be falsified.

Two rules held throughout:

  We publish no per-LGU budget figure, because we have not pulled BLGF or DBM data yet. The
  budgets page says so in the first paragraph instead of padding with national averages.

  The scorecard measures findability from the homepage, not legal compliance. That limit is
  stated on the page itself, not buried here.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
import data_transparency as T
import data_projects as P
from data import REGION

CSS = """
.bb .score{width:100%;border-collapse:collapse;margin-top:22px;font-size:.83rem}
.bb .score th{text-align:center;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.58rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--ink3);
padding:0 4px 10px;border-bottom:1px solid var(--ln);vertical-align:bottom;line-height:1.25}
.bb .score th.lgu{text-align:left;width:190px;padding-left:0}
.bb .score th.tot{width:52px}
.bb .score td{padding:11px 4px;border-bottom:1px solid var(--ln);text-align:center;
color:var(--ink2)}
.bb .score td.lgu{text-align:left;padding-left:0;line-height:1.35}
.bb .score td.lgu b{display:block;color:var(--d);font-size:.9rem}
.bb .score td.lgu span{font-size:.72rem;color:var(--ink3)}
.bb .score i{display:inline-block;width:15px;height:15px;border-radius:4px;font-style:normal}
.bb .score i.y{background:#3182bd}
.bb .score i.n{background:#c6dbef}
.bb .score td.tot{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-weight:700;
color:var(--d);font-size:.9rem}
.bb .score tr.z td.tot{color:#b4512a}
.bb .snote{font-size:.85rem;color:var(--ink2);line-height:1.6;margin:0;padding:0 0 16px;
border-bottom:1px solid var(--ln)}
.bb .snote b{color:var(--d)}
.bb .snotes{margin-top:26px}
.bb .snotes .snote:last-child{border-bottom:0;padding-bottom:0}
.bb .fail{border:1px solid #f3d9c2;background:#fff7f0;border-radius:var(--r);padding:18px 20px;
margin-top:14px}
.bb .fail h3{margin:0 0 4px;font-family:var(--fh);font-size:1rem;color:var(--a3)}
.bb .fail .u{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.72rem;
color:var(--ink3);word-break:break-all;margin:0 0 7px}
.bb .fail p{margin:0;font-size:.88rem;color:var(--ink2);line-height:1.6}
.bb .docs{list-style:none;margin:20px 0 0;padding:0;counter-reset:d}
.bb .docs li{counter-increment:d;position:relative;padding:14px 0 14px 44px;
border-top:1px solid var(--ln)}
.bb .docs li:first-child{border-top:0}
.bb .docs li:before{content:counter(d,decimal-leading-zero);position:absolute;left:0;top:15px;
font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.7rem;font-weight:700;
color:var(--b)}
.bb .docs b{display:block;font-family:var(--fh);font-size:.98rem;color:var(--d);margin-bottom:3px}
.bb .docs p{margin:0;font-size:.87rem;color:var(--ink2);line-height:1.55}
.bb .srcl{list-style:none;margin:22px 0 0;padding:0}
.bb .srcl li{border:1px solid var(--ln);border-radius:var(--r);background:var(--pg);
padding:17px 19px;margin-bottom:11px}
.bb .srcl b{display:block;font-family:var(--fh);font-size:1rem;color:var(--d);margin-bottom:3px}
.bb .srcl .u{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.72rem;
margin:0 0 8px;word-break:break-all}
.bb .srcl .u a{color:var(--a3)}
.bb .srcl p{margin:0 0 6px;font-size:.87rem;color:var(--ink2);line-height:1.6}
.bb .srcl .st{margin:0;font-size:.85rem;color:var(--ink2);line-height:1.6;
border-top:1px solid var(--ln);padding-top:8px}
.bb .srcl .st b{display:inline;font-family:var(--fb);font-size:.85rem}
.bb .dsrc{display:block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.7rem;color:var(--ink3);margin-top:14px;letter-spacing:.02em;line-height:1.7}
.bb .dsrc a{display:inline;font-weight:700;color:var(--a3)}
.bb .tw{overflow-x:auto}
@media(max-width:900px){.bb .score{min-width:820px}}
"""

AUD = (f'<p class="dsrc">Checked {T.AUDITED}. Each site\'s homepage was fetched and searched '
       f'for a link to each disclosure. Websites change; if a row is wrong today, '
       f'<a href="/corrections/">tell us</a> and we will recheck it.</p>')


def score_table():
    head = ('<tr><th class="lgu">Government</th>' +
            "".join(f'<th>{lbl}</th>' for _, lbl in T.CHECKS) +
            '<th class="tot">Score</th></tr>')
    rows = []
    for name, level, url, found, last, _note in T.SCORED:
        cells = "".join(f'<td><i class="{"y" if k in found else "n"}"></i></td>'
                        for k, _ in T.CHECKS)
        cls = ' class="z"' if not found else ''
        rows.append(f'<tr{cls}><td class="lgu"><b>{name}</b><span>{level} · last updated '
                    f'{last}</span></td>{cells}'
                    f'<td class="tot">{len(found)}/12</td></tr>')
    return ('<div class="tw"><table class="score"><thead>' + head +
            '</thead><tbody>' + "".join(rows) + '</tbody></table></div>')


def notes_block():
    return ('<div class="snotes">' + "".join(
        f'<p class="snote"><b>{name}.</b> {note}</p>'
        for name, _l, _u, _f, _d, note in T.SCORED) + '</div>')


def unscored_block():
    out = []
    for name, level, url, why in T.UNSCORED:
        u = (f'<p class="u"><a class="ex" href="{url}" target="_blank" '
             f'rel="noopener noreferrer">{url}</a></p>') if url else \
            '<p class="u">no website found</p>'
        out.append(f'<div class="fail"><h3>{name} · {level}</h3>{u}<p>{why}</p></div>')
    return "".join(out)


# ---------------------------------------------------------------- hub

def build_hub():
    scored_zero = sum(1 for r in T.SCORED if not r[3])
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Transparency", "")]) +
        '<p class="kick">Bicol Region · original research</p>'
        '<h1>Which Bicol governments actually publish anything</h1>'
        '<p class="lede2">Every transparency page in the country links you to DILG and stops. '
        'This one checked the websites. Nine local governments scored against twelve mandated '
        'disclosures, five more that could not be scored, and the reasons why are worse than '
        'the scores. One of the rows is a correction to our own earlier mistake.</p>'
        '<dl class="facts">'
        '<div><dt>Scored</dt><dd>9<small>provincial, city and municipal</small></dd></div>'
        f'<div><dt>Best score</dt><dd>7/12<small>Naga City and a municipality</small></dd></div>'
        f'<div><dt>Scored zero</dt><dd>{scored_zero}<small>nothing findable from the homepage</small></dd></div>'
        '<div><dt>Block crawlers</dt><dd>3<small>HTTP 403 to automated requests</small></dd></div>'
        '<div><dt>Broken TLS</dt><dd>2<small>including the national portal</small></dd></div>'
        '</dl>' + AUD + '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">The scorecard</p><h2>Twelve disclosures, nine governments</h2>'
        '<p>A filled square means the disclosure is linked from the front page. This measures '
        'findability, not legal compliance. A government that publishes its budget without '
        'linking it scores zero here, and to a resident looking for it, that is nearly the '
        'same thing.</p></div>' + score_table() + notes_block() + '</div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">Could not be scored</p>'
        '<h2>Five governments, and why the check failed</h2>'
        '<p>These are not blanks in the table. Each one failed in a specific way that is '
        'worth reading, because the failure is the finding.</p></div>' +
        unscored_block() +
        '<div class="flag" style="margin-top:26px;background:#fff7f0;border:1px solid #f3d9c2;'
        'border-radius:var(--r);padding:20px 22px">'
        '<h3 style="margin:0 0 7px;font-family:var(--fh);font-size:1.05rem;color:var(--a3)">'
        'The national portal has the same problem</h3>'
        f'<p style="margin:0;font-size:.9rem;color:var(--ink2);line-height:1.65">'
        f'{T.FDPP["finding"]} We are not reporting this to embarrass anyone. We are reporting '
        'it because a citizen on a public network cannot safely read their own government\'s '
        'financial disclosures, and that is a fixable thing that stays broken while nobody '
        'writes it down. <a href="/transparency/full-disclosure/">The Full Disclosure Policy '
        'page</a> covers what the portal is supposed to hold.</p></div>'
        '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">The rest of this section</p><h2>Where the records live</h2></div>'
        '<div class="g g3">' + "".join(
            f'<div class="c" data-href="{href}">'
            f'<h3 style="margin:0 0 6px;font-family:var(--fh);font-size:1.05rem;color:var(--d)">'
            f'<a href="{href}">{t}</a></h3>'
            f'<p style="margin:0;font-size:.88rem;color:var(--ink2);line-height:1.6">{d}</p></div>'
            for t, href, d in [
                ("Budgets and spending", "/transparency/budgets/",
                 "What a Bicol LGU budget is made of, and the figures we have not collected yet."),
                ("Procurement and bids", "/transparency/procurement/",
                 "How LGU buying works, from the procurement plan to the notice of award."),
                ("Bids and Awards Committee", "/transparency/bac/",
                 "Who sits on a BAC, what they decide, and why the composition matters."),
                ("Full Disclosure postings", "/transparency/full-disclosure/",
                 "The eleven documents every LGU must post, and where they are supposed to go."),
                ("Audit reports and SALN", "/transparency/audit/",
                 "COA annual audit reports and the statements officials are required to file."),
                ("Where the data comes from", "/data-sources/",
                 "Every source this site uses, what we have pulled, and what we have not."),
            ]) + '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "Dataset",
           "name": "Transparency audit of Bicol Region government websites",
           "url": "https://betterbicol.org/transparency/",
           "description": "Homepage audit of provincial and city government websites in the "
                          "Bicol Region against twelve mandated disclosures, checked "
                          f"{T.AUDITED}.",
           "spatialCoverage": {"@type": "AdministrativeArea", "name": "Bicol Region"}}]

    S.build("transparency/",
            "Bicol LGU Transparency Audit | Who Publishes What",
            "We checked every provincial and city government website in Bicol against twelve "
            "mandated disclosures. Three block crawlers, two have broken TLS, and two scored zero.",
            body, ld, "tr-hub", CSS)


# ---------------------------------------------------------------- budgets

def build_budgets():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Transparency", "/transparency/"), ("Budgets", "")]) +
        '<p class="kick">Local government finance</p>'
        '<h1>Budgets and spending</h1>'
        '<p class="lede2">We do not yet publish a budget figure for any Bicol LGU. The data '
        'exists, at BLGF and DBM, and we have not pulled it. Saying that plainly is better '
        'than filling this page with national averages and calling it local.</p>'
        '<div class="todo"><b>What is missing and when it lands</b>'
        'Two datasets would make this page real: the BLGF Statement of Receipts and '
        'Expenditures, which gives actual income and spending per LGU, and the DBM National '
        'Tax Allotment shares, which are the largest revenue line for most LGUs in this '
        'region. Both are public. Neither is in a form you can query, which is why they are '
        'work rather than a link. <a href="/data-sources/">Both are listed on our data '
        'sources page</a> with their current status.</div>' + '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">The one money figure we do have</p>'
        '<h2>National infrastructure spending in Bicol</h2>'
        '<p>DPWH contracts are not the LGU budget. They are national money spent in the '
        'region, and they are the one spending dataset we have pulled in full and verified '
        'row by row.</p></div>'
        '<dl class="facts">'
        f'<div><dt>Contracts</dt><dd>{P.TOTAL["n"]:,}<small>since infrastructure year 2016</small></dd></div>'
        f'<div><dt>Total value</dt><dd>₱{P.TOTAL["budget"]/1e9:,.2f}B<small>contract amounts</small></dd></div>'
        f'<div><dt>Per resident</dt><dd>₱{P.TOTAL["budget"]/REGION["population"]:,.0f}'
        f'<small>across {REGION["population"]:,} people, computed</small></dd></div>'
        f'<div><dt>Unattributed</dt><dd>₱{P.REGIONAL_OFFICE["budget"]/1e9:,.2f}B'
        f'<small>no province on the record</small></dd></div>'
        '</dl>'
        '<div class="btns" style="margin-top:24px">'
        '<a class="bt p" href="/projects/">See the full breakdown</a>'
        '<a class="bt o" href="/projects/flood-control/">Flood control spending</a>'
        '</div></div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">How to read an LGU budget</p>'
        '<h2>Where a Philippine LGU gets its money</h2>'
        '<p>Four lines account for nearly all of it. Knowing which line is which tells you '
        'more about an LGU than the total does.</p></div>'
        '<div class="g g2">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1.02rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in [
                ("National Tax Allotment",
                 "The LGU's share of national internal revenue, formerly the IRA. For most "
                 "municipalities in Bicol this is the majority of the budget, which means "
                 "local revenue effort barely moves the total."),
                ("Local sources",
                 "Real property tax, business tax, fees and charges. The share of the budget "
                 "that comes from here is the single best measure of an LGU's fiscal "
                 "independence."),
                ("Special Education Fund",
                 "A one percent levy on real property, earmarked for education and "
                 "administered by a Local School Board. It is separate from the general fund "
                 "and gets disclosed separately."),
                ("Local Disaster Risk Reduction and Management Fund",
                 "Five percent of estimated revenue, set aside for disaster work. Seventy "
                 "percent is for preparedness and mitigation, thirty percent is a quick "
                 "response fund. In Bicol this is the line to watch."),
            ]) + '</div>'
        '<div class="note"><b>Where these are published.</b> All four appear in the Full '
        'Disclosure Policy postings every LGU is required to make. '
        '<a href="/transparency/full-disclosure/">The eleven required documents</a> lists the '
        'full set and where it is supposed to go.</div>'
        '</div></section>' + S.footer() + '</div>')

    ld = [{"@type": "WebPage", "name": "Bicol LGU budgets and spending",
           "url": "https://betterbicol.org/transparency/budgets/"}]
    S.build("transparency/budgets/",
            "Bicol LGU Budgets and Spending | Better Bicol",
            "Where a Bicol LGU's money comes from, the four lines that account for nearly all "
            "of it, and an honest account of the budget data we have not collected yet.",
            body, ld, "tr-budgets", CSS)


# ---------------------------------------------------------------- procurement

STAGES = [
    ("Annual Procurement Plan", "Before anything is bought, the LGU publishes what it intends "
     "to buy that year. An item that appears in a contract but never appeared in the plan is "
     "worth asking about."),
    ("Invitation to Bid", "The public notice. Posted on PhilGEPS, on the LGU's own website "
     "and at the LGU premises. The posting period is set by law, and a short one narrows the "
     "field of who can respond."),
    ("Pre-bid conference", "Held for larger contracts. Prospective bidders ask questions and "
     "the answers bind the whole procurement."),
    ("Bid opening and evaluation", "Bids are opened publicly by the Bids and Awards "
     "Committee. Observers are entitled to attend, including from civil society."),
    ("Post-qualification", "The lowest calculated bid is checked for whether the bidder can "
     "actually do the work. This is where a bid gets disqualified after already winning on "
     "price."),
    ("Notice of Award", "The formal decision. Published. This is the document that tells you "
     "who won and for how much."),
    ("Contract and Notice to Proceed", "The contract is signed and the clock starts. The "
     "completion date on a DPWH record traces back to this."),
]


def build_procurement():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Transparency", "/transparency/"), ("Procurement", "")]) +
        '<p class="kick">RA 9184 · Government Procurement Reform Act</p>'
        '<h1>Procurement and bids</h1>'
        '<p class="lede2">Every peso a Bicol LGU spends on goods, works or services goes '
        'through the same seven stages, and six of them produce a public document. If you '
        'know which document comes when, you know what to ask for and when it should already '
        'exist.</p></div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">The sequence</p><h2>Seven stages, six public documents</h2>'
        '<p>This is the ordinary competitive bidding route. Alternative methods exist for '
        'small or urgent purchases and they have their own thresholds, but they do not remove '
        'the posting requirement.</p></div>'
        '<ul class="docs">' + "".join(
            f'<li><b>{t}</b><p>{d}</p></li>' for t, d in STAGES) + '</ul>'
        '</div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">Who actually posts</p><h2>Procurement disclosure in Bicol</h2>'
        '<p>Four of the nine governments we scored link procurement documents from their front '
        'page. Camarines Norte and Sorsogon City are the strongest, each with an Invitation to '
        'Bid or BAC bulletin, a Notice of Award and an Annual Procurement Plan.</p></div>'
        '<div class="btns">'
        '<a class="bt p" href="/transparency/">See the full scorecard</a>'
        '<a class="bt o ex" href="https://philgeps.gov.ph/" target="_blank" '
        'rel="noopener noreferrer">PhilGEPS, the national posting site</a>'
        '<a class="bt o" href="/transparency/bac/">How a BAC works</a>'
        '</div>'
        '<div class="note"><b>National contracts are a separate track.</b> DPWH road, bridge '
        'and flood control work in Bicol is procured by the district engineering offices, not '
        'by your city hall. We publish all 17,200 of those contracts with the winning '
        'contractor and value on <a href="/projects/">the Projects pages</a>.</div>'
        '</div></section>' + S.footer() + '</div>')

    ld = [{"@type": "WebPage", "name": "LGU procurement and bids in Bicol",
           "url": "https://betterbicol.org/transparency/procurement/"}]
    S.build("transparency/procurement/",
            "LGU Procurement and Bids in Bicol | RA 9184 Explained",
            "The seven stages every Bicol LGU purchase goes through under RA 9184, which six "
            "produce a public document, and which local governments actually post them.",
            body, ld, "tr-procurement", CSS)


# ---------------------------------------------------------------- BAC

def build_bac():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Transparency", "/transparency/"),
                 ("Bids and Awards Committee", "")]) +
        '<p class="kick">RA 9184 · the committee that decides</p>'
        '<h1>The Bids and Awards Committee</h1>'
        '<p class="lede2">Every LGU has one. It opens the bids, evaluates them, decides who '
        'is qualified and recommends the award. If you want to understand how a contract in '
        'your municipality was decided, this committee is where the decision was made.</p>'
        '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">Composition</p><h2>Who sits on it</h2>'
        '<p>At least five members, all from within the LGU, chaired by someone at least third '
        'in rank. The committee is assisted by a Technical Working Group and a Secretariat, '
        'and observers are entitled to attend.</p></div>'
        '<div class="g g3">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in [
                ("The Chairperson", "At least third in rank in the LGU. Signs the "
                 "recommendation that goes to the head of the procuring entity."),
                ("Regular members", "Include a representative from the legal or "
                 "administrative side and one from the finance side, so that both the "
                 "legality and the funding of a purchase have a voice in the room."),
                ("Provisional members", "Technical and end-user representatives who join for "
                 "a specific procurement, because the people who will use the thing should "
                 "have a say in specifying it."),
                ("Technical Working Group", "Does the detailed evaluation the committee then "
                 "votes on. Most of the real analysis happens here."),
                ("BAC Secretariat", "Keeps the records, handles the posting, and holds the "
                 "documents you would file a request for."),
                ("Observers", "A representative from a professional association or an "
                 "accredited civil society organisation, plus COA. They cannot vote. They can "
                 "watch, and their absence has to be recorded."),
            ]) + '</div></div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">Why it matters locally</p><h2>What to look for</h2></div>'
        '<div class="cols2" style="display:grid;grid-template-columns:1fr 1fr;gap:26px 34px">'
        '<div><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1.02rem;color:var(--d)">'
        'The observer seat</h3>'
        '<p style="margin:0;font-size:.89rem;color:var(--ink2);line-height:1.6">Civil society '
        'observers are entitled to attend bid openings. In practice the seat is often empty, '
        'and an empty seat is not a violation, it is an opportunity nobody took. If you '
        'belong to an accredited organisation in Bicol, this is the most direct form of '
        'procurement oversight available to a resident.</p></div>'
        '<div><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1.02rem;color:var(--d)">'
        'Repeat winners</h3>'
        '<p style="margin:0;font-size:.89rem;color:var(--ink2);line-height:1.6">A firm winning '
        'repeatedly is not evidence of anything on its own. Bicol has 952 DPWH contractors and '
        'twenty of them hold 43 percent of the value, which is concentration, not proof. What '
        'makes it worth checking is the pattern across many awards, which is why we publish '
        '<a href="/projects/contractors/">the full contractor table</a> rather than a top '
        'three.</p></div></div>'
        '<div class="note"><b>Where the BAC records are.</b> The BAC Secretariat holds the '
        'minutes, the abstract of bids and the resolutions. Three of the eight governments we '
        'checked link BAC material from their homepage. '
        '<a href="/transparency/">The scorecard shows which.</a></div>'
        '</div></section>' + S.footer() + '</div>')

    ld = [{"@type": "WebPage", "name": "Bids and Awards Committee in Bicol LGUs",
           "url": "https://betterbicol.org/transparency/bac/"}]
    S.build("transparency/bac/",
            "Bids and Awards Committee | How Bicol LGUs Award Contracts",
            "Who sits on an LGU Bids and Awards Committee, what it decides, the observer seat "
            "most residents do not know they can take, and which Bicol LGUs post its records.",
            body, ld, "tr-bac", CSS)


# ---------------------------------------------------------------- full disclosure

def build_fdp():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Transparency", "/transparency/"),
                 ("Full Disclosure postings", "")]) +
        '<p class="kick">DILG Full Disclosure Policy</p>'
        '<h1>The eleven documents every LGU must post</h1>'
        '<p class="lede2">The Full Disclosure Policy requires every province, city and '
        'municipality to post a fixed set of financial documents, in three places: a '
        'conspicuous place at the LGU, the LGU website, and the DILG portal. This is the list, '
        'and then the thing we found about the portal.</p></div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">The required set</p><h2>What has to be posted</h2>'
        '<p>Some are annual, some quarterly. All are public by default, which means you do '
        'not need a reason to ask for them.</p></div>'
        '<ul class="docs">' + "".join(
            f'<li><b>{t}</b><p>{d}</p></li>' for t, d in T.FDP_DOCS) + '</ul>'
        '</div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">The portal</p><h2>Where they are supposed to go</h2></div>'
        f'<div class="fail"><h3>{T.FDPP["name"]}</h3>'
        f'<p class="u"><a class="ex" href="{T.FDPP["url"]}" target="_blank" '
        f'rel="noopener noreferrer">{T.FDPP["url"]}</a></p>'
        f'<p>{T.FDPP["finding"]}</p></div>'
        '<div class="note"><b>Why we are printing this.</b> A resident checking their '
        'municipality\'s disaster fund utilisation on a public wifi network is sending and '
        'receiving that request in the clear. The fix is a certificate and a redirect in the '
        'right direction, and it stays unfixed partly because nobody writes it down. We '
        'checked it on ' + T.AUDITED + '. If it has been fixed since, '
        '<a href="/corrections/">tell us</a> and we will take this down with a note saying '
        'when.</div>'
        '<div class="btns" style="margin-top:26px">'
        '<a class="bt p" href="/transparency/">Who publishes what in Bicol</a>'
        '<a class="bt o" href="/transparency/budgets/">Budgets and spending</a>'
        '<a class="bt o" href="/data-sources/">All our sources</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "WebPage", "name": "Full Disclosure Policy postings for Bicol LGUs",
           "url": "https://betterbicol.org/transparency/full-disclosure/"}]
    S.build("transparency/full-disclosure/",
            "Full Disclosure Policy | The 11 Documents Bicol LGUs Must Post",
            "The eleven financial documents every Bicol LGU must publish, where they are "
            "supposed to go, and what we found when we checked the national portal that "
            "holds them.",
            body, ld, "tr-fdp", CSS)


# ---------------------------------------------------------------- audit

def build_audit():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Transparency", "/transparency/"),
                 ("Audit and SALN", "")]) +
        '<p class="kick">Commission on Audit · Region V</p>'
        '<h1>Audit reports and SALN</h1>'
        '<p class="lede2">Two record types that answer different questions. The COA annual '
        'audit report asks whether the LGU spent its money properly. The SALN asks what the '
        'official who signed for it is worth. Neither is on a single Bicol government website '
        'we checked.</p></div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">COA annual audit reports</p><h2>What an audit report contains</h2>'
        '<p>COA audits every LGU annually and publishes the report. It is the most detailed '
        'independent account of what a local government did with its money that exists.</p>'
        '</div><div class="g g2">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1.02rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in [
                ("The audit opinion",
                 "Unqualified, qualified, adverse or a disclaimer. The word chosen is the "
                 "headline finding, and a disclaimer means the auditors could not form an "
                 "opinion at all."),
                ("Observations and recommendations",
                 "The substance. Specific transactions questioned, with the amount and the "
                 "management response printed alongside."),
                ("Notices of disallowance",
                 "Spending COA found improper, with the people held liable named. This is the "
                 "part that has consequences."),
                ("Status of prior recommendations",
                 "Whether last year's findings were acted on. A recommendation repeated three "
                 "years running says more than any single year's report."),
            ]) + '</div>'
        '<div class="todo" style="margin-top:24px"><b>Not yet collected</b>'
        'COA publishes Region V reports as PDFs, one per LGU per year. Turning 120 LGUs times '
        'several years of PDFs into something searchable is real work and we have not done it. '
        'It is on the list. In the meantime the reports are public at the COA regional page '
        'linked from <a href="/data-sources/">our data sources</a>.</div>'
        '</div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">SALN</p><h2>Statement of Assets, Liabilities and Net Worth</h2>'
        '<p>Every public official and employee files one annually. It is required by law and '
        'it is a public document, subject to the rules on how it may be requested and '
        'used.</p></div>'
        '<div class="note" style="margin-top:0"><b>We do not publish SALN contents and will '
        'not.</b> Not because they are secret, they are not, but because reproducing an '
        'official\'s declared assets without the filing context invites exactly the kind of '
        'wrong conclusion this site exists to avoid. What we will do is record which '
        'governments make the filing status findable at all. As of ' + T.AUDITED + ', none of '
        'the nine we scored do.</div>'
        '<div class="btns" style="margin-top:26px">'
        '<a class="bt p" href="/transparency/">The scorecard</a>'
        '<a class="bt o" href="/government/salary-grades/">What officials are paid</a>'
        '<a class="bt o" href="/data-sources/">Where the data comes from</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "WebPage", "name": "COA audit reports and SALN for Bicol LGUs",
           "url": "https://betterbicol.org/transparency/audit/"}]
    S.build("transparency/audit/",
            "COA Audit Reports and SALN | Bicol LGU Accountability",
            "What a COA annual audit report contains, what a SALN is, why we publish neither "
            "yet, and which Bicol governments make either findable. As of August 2026, none.",
            body, ld, "tr-audit", CSS)


# ---------------------------------------------------------------- data sources

def build_sources():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Data sources", "")]) +
        '<p class="kick">Provenance</p>'
        '<h1>Where every number on this site comes from</h1>'
        '<p class="lede2">Nine sources. For each one we say what it covers and whether we '
        'have actually pulled it, because "we cite BLGF" and "we have BLGF data" are different '
        'claims and only one of them is true right now.</p></div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">The list</p><h2>Sources, and our status on each</h2></div>'
        '<ul class="srcl">' + "".join(
            f'<li><b>{name}</b>'
            f'<p class="u"><a class="ex" href="{url}" target="_blank" '
            f'rel="noopener noreferrer">{url}</a></p>'
            f'<p>{what}</p><p class="st"><b>Our status:</b> {status}</p></li>'
            for name, url, what, status in T.SOURCES_DETAIL) + '</ul>'
        '</div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">Rules we hold to</p><h2>How we handle numbers</h2></div>'
        '<div class="g g2">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1.02rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in [
                ("A figure carries its source or it does not run",
                 "Every population, count and peso amount on this site traces to a named "
                 "dataset with a date. If we could not source it, the page says the question "
                 "is open rather than printing a plausible number."),
                ("Two counts, both printed",
                 "Where a dataset contradicts itself, we publish both figures and explain the "
                 "gap. The DPWH project count does this twice. Picking the flattering number "
                 "and moving on is how a transparency site becomes untrustworthy."),
                ("Computed is labelled computed",
                 "Percentages and per-resident figures are arithmetic we did, not measurements "
                 "someone took. They are marked so you can redo them."),
                ("We do not fill gaps with plausible content",
                 "There are roughly 31,000 barangay officials in Bicol and we have almost none "
                 "of their names. The barangay pages say so. A fabricated name next to a real "
                 "office is worse than a blank."),
            ]) + '</div>'
        '<div class="note"><b>Found something wrong?</b> That is the point of publishing the '
        'sources. Send it to <a href="/corrections/">corrections</a> with the source you '
        'checked and we will fix it and say when it was fixed.</div>'
        '<div class="btns" style="margin-top:26px">'
        '<a class="bt p" href="/transparency/">The LGU transparency scorecard</a>'
        '<a class="bt o" href="/projects/">DPWH project data</a>'
        '<a class="bt o" href="/about/">About this site</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "WebPage", "name": "Data sources for Better Bicol",
           "url": "https://betterbicol.org/data-sources/"}]
    S.build("data-sources/",
            "Data Sources | Where Better Bicol's Numbers Come From",
            "The nine sources behind every figure on this site, what each covers, whether we "
            "have pulled it yet, and the four rules we hold to when handling numbers.",
            body, ld, "tr-sources", CSS)


build_hub()
build_budgets()
build_procurement()
build_bac()
build_fdp()
build_audit()
build_sources()
print("transparency: 7 pages built")
