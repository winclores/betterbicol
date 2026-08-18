"""One reusable "public money" section for any LGU page.

This is the template, not a Naga page. Call render(name, slug) and it emits the same three
stages for every LGU, filling what exists and naming what does not:

  Stage 1  National infrastructure, from the DPWH API. Present for every LGU, always.
  Stage 2  What the LGU funds itself. Present only where the LGU publishes it.
  Stage 3  Awarded, under construction, finished. Present for nobody in Bicol yet.

The point of the empty states is that they carry the finding. A stage that renders "no LGU in
Bicol publishes this" is more useful to a resident than a stage that quietly disappears, and
it is the only version of this section that can be rolled to all 120 LGUs without turning into
120 pages of filler.

Rounding rule, stated once and applied everywhere: peso totals over a million are shown to
three significant figures with the exact value in the title attribute, because a headline is
for reading and an exact figure is for checking, and the page owes a reader both.
"""
import data_lgu_projects as P

# Class names in here are deliberately odd. Two collisions have already bitten this
# section: the theme defines a global .hide{display:none} (which hid the budget-code and
# reference columns at every width, not just mobile) and the homepage defines .st as the
# hero stat grid (which gave the stage badges display:grid and a 180px bottom margin).
# Both looked correct in the local preview, because the preview page carries only our
# own stylesheet and never sees the theme. Verify new classes against a LIVE page.
CSS = """
.bb .stg{display:flex;flex-wrap:wrap;align-items:baseline;gap:0 12px;margin:34px 0 16px;
padding-bottom:10px;border-bottom:2px solid var(--ln)}
.bb .stg h3{margin:0;font-family:var(--fh);font-size:1.12rem;color:var(--d)}
.bb .stg span{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.64rem;
font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:var(--ink3)}
.bb .stg .sflag{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.58rem;
font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:3px 9px;border-radius:99px;
background:#c6dbef;color:#08519c}
.bb .stg .sflag.no{background:#f6e2d0;color:#8f4a1f}
.bb .ptab{width:100%;border-collapse:collapse;font-size:.88rem;margin-top:4px}
.bb .ptab caption{text-align:left;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.64rem;font-weight:700;letter-spacing:.09em;text-transform:uppercase;
color:var(--ink3);padding-bottom:9px}
.bb .ptab th{text-align:left;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.62rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;
color:var(--ink3);border-bottom:1px solid var(--ln);padding:0 12px 8px 0;vertical-align:bottom}
.bb .ptab td{border-bottom:1px solid var(--ln);padding:11px 12px 11px 0;color:var(--ink2);
vertical-align:top;line-height:1.5}
.bb .ptab td.nm{color:var(--d);font-weight:600}
.bb .ptab td.num,.bb .ptab th.num{text-align:right;padding-right:0;
font-family:ui-monospace,SFMono-Regular,Menlo,monospace;white-space:nowrap}
.bb .ptab td.cd{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.72rem;
color:var(--ink3);white-space:nowrap}
.bb .ptab td.dt{white-space:nowrap}
.bb .ptab tr:last-child td{border-bottom:0}
.bb .cbar{display:grid;grid-template-columns:132px 1fr 62px;gap:0 14px;align-items:center;
padding:7px 0;font-size:.86rem}
.bb .cbar .cn{color:var(--ink2)}
.bb .cbar .cn b{color:var(--d)}
.bb .cbar .tr{height:9px;border-radius:99px;background:#eff3ff;overflow:hidden}
.bb .cbar .tr i{display:block;height:100%;border-radius:99px;background:var(--b2)}
.bb .cbar.me .tr i{background:var(--a)}
.bb .cbar.base .tr i{background:#9ecae1}
.bb .cbar .cv{text-align:right;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.78rem;font-weight:700;color:var(--d)}
.bb .gone{border:1px solid var(--ln);border-left:3px solid var(--a);border-radius:var(--r);
background:var(--pg);padding:20px 22px;margin-top:4px}
.bb .gone b{display:block;font-family:var(--fh);color:var(--d);font-size:1rem;margin-bottom:6px}
.bb .gone p{margin:0 0 10px;font-size:.9rem;color:var(--ink2);line-height:1.65}
.bb .gone p:last-child{margin-bottom:0}
@media(max-width:640px){
.bb .cbar{grid-template-columns:1fr 54px;gap:0 10px}
.bb .cbar .tr{grid-column:1/-1;margin-top:5px}
.bb .ptab .bbhide{display:none}
}
"""


def peso(v, exact=None):
    """Headline peso figure to three significant figures, exact value in the tooltip."""
    if v is None:
        return "not published"
    t = f'{v:,.2f}'.rstrip('0').rstrip('.') if exact else f'{round(v):,}'
    if v >= 1_000_000_000:
        s = f'₱{v / 1_000_000_000:.2f}B'
    elif v >= 1_000_000:
        s = f'₱{v / 1_000_000:.1f}M'
    else:
        s = f'₱{round(v):,}'
    return f'<span title="₱{t} exactly">{s}</span>'


def peso_m(v):
    """Always millions, for use down a column.

    Mixing ₱1.11B against ₱944.1M in one column makes the reader do unit conversion to
    compare two adjacent rows, which is the one job a table is supposed to do for them.
    """
    return f'<span title="₱{round(v):,} exactly">₱{v / 1_000_000:,.1f}M</span>'


def n(v):
    return f"{v:,}"


def _tile(label, value, sub=""):
    return (f'<div><dt>{label}</dt><dd>{value}</dd>'
            + (f'<small>{sub}</small>' if sub else '') + '</div>')


def _stage(num, title, tag, live):
    badge = ('<span class="sflag">published</span>' if live
             else '<span class="sflag no">nothing published</span>')
    return (f'<div class="stg"><h3>Stage {num}. {title}</h3>'
            f'<span>{tag}</span>{badge}</div>')


def _dpwh_block(name, d):
    st = d["status"]
    tiles = (
        _tile("Projects", n(d["n"]), f'search term "{d["term"]}"') +
        _tile("Contract value", peso(d["budget"]), "sum of all contract amounts") +
        _tile("Finished", n(st["done"]), f'{st["ong"]} still under construction') +
        _tile("Contractors", n(d["ncontr"]), "distinct names on the contracts")
    )
    if st["proc"]:
        tiles += _tile("Out for procurement", n(st["proc"]), "no contract amount yet")
    if d["progress"] is not None:
        tiles += _tile("Mean progress", f'{d["progress"]}%',
                       "across the projects marked on-going")
    if st["term"]:
        tiles += _tile("Terminated", n(st["term"]), "contract ended before completion")

    cats = "".join(
        f'<tr><td class="nm">{c}</td><td class="num">{n(cn)}</td>'
        f'<td class="num">{peso_m(cb)}</td></tr>'
        for c, cn, cb in d["cats"])
    clean_n = sum(cn for _, cn, _ in d["cats"])

    floor = ""
    if d["floor"]:
        fn, fb = d["floor"]
        floor = (f' A looser search finds {fn} more projects worth {peso(fb)} that name '
                 f'{name} barangays without writing the word "city", so the count above is '
                 f'a floor rather than a total.')

    return (
        f'<dl class="facts">{tiles}</dl>'
        f'<p class="dsrc">Pulled {P.PULLED} from the '
        f'<a class="ex" href="{P.API}" target="_blank" rel="noopener noreferrer">DPWH '
        f'projects API</a> behind <a class="ex" href="{P.BISTO}" target="_blank" '
        f'rel="noopener noreferrer">bisto.ph</a>, a BetterGov.ph and TAPAT initiative under '
        f'a Memorandum of Cooperation with DPWH. The API records location as province and '
        f'district engineering office only, with no city field, so this is a full-text match '
        f'on the project description.{floor}</p>'
        f'<table class="ptab"><caption>By category, {name}</caption>'
        f'<thead><tr><th>Category</th><th class="num">Projects</th>'
        f'<th class="num">Contract value</th></tr></thead><tbody>{cats}</tbody></table>'
        f'<p class="dsrc">{n(clean_n)} of {n(d["n"])} projects carry one of the clean '
        f'category strings. The other {n(d["dirty"])} hold a fund code such as "GAA 2025 '
        f'SSP" or two categories in one field. That is dirt in the source data and we count '
        f'it as unclassified rather than guess.</p>')


def _concentration(name, slug, d):
    rows = "".join(
        f'<div class="cbar{" me" if s == slug else ""}"><div class="cn">'
        f'{"<b>" + label + "</b>" if s == slug else label}</div>'
        f'<div class="tr"><i style="width:{min(share * 2.6, 100):.0f}%"></i></div>'
        f'<div class="cv">{share}%</div></div>'
        for label, s, share, _ in P.CONCENTRATION)
    rows += (f'<div class="cbar base"><div class="cn">Region V, all 17,200</div>'
             f'<div class="tr"><i style="width:{P.REGION_TOP1_SHARE * 2.6:.0f}%"></i></div>'
             f'<div class="cv">{P.REGION_TOP1_SHARE}%</div></div>')
    nm, cn, cv, share = d["top1"]
    return (
        f'<div class="gone"><b>One contractor holds {share}% of it</b>'
        f'<p>{nm} holds {cn} of the {n(d["n"])} contracts in {name}, worth {peso(cv)}. '
        f'The five largest names together hold {d["top5"]}%.</p>'
        f'<p>Concentration is not evidence that anything improper happened, and this page '
        f'does not suggest it is. Bicol has a small pool of firms with the bonding capacity '
        f'for national road work, and a specialist winning repeatedly is an ordinary '
        f'outcome. It is still a number worth knowing, so here it is against its peers, '
        f'largest single contractor share in each of the seven Bicol cities.</p></div>'
        f'<div style="margin-top:18px">{rows}</div>'
        f'<p class="dsrc">Shares are of each city\'s own contract value, not of the region. '
        f'Names are matched as DPWH records them, so a joint venture counts as its own name '
        f'and a firm appearing both alone and in a joint venture is undercounted here. '
        f'<a href="/projects/contractors/">The regional contractor view.</a></p>')


def _aip_block(a):
    rows = "".join(
        f'<tr><td class="nm">{t}</td><td class="cd bbhide">{code}</td>'
        f'<td>{office}</td><td class="num">{peso(b)}</td>'
        f'<td class="num">{fb if fb else "–"}</td></tr>'
        for t, code, office, b, fb in a["rows"])
    return (
        f'<dl class="facts">'
        + _tile("Programs proposed", n(a["programs"]), f'fiscal year {a["fy"]}')
        + _tile("Proposed total", peso(a["total"]), "not approved spending")
        + _tile("Offices submitted", f'{a["offices_submitted"]} of {a["offices_total"]}',
                "the rest have filed nothing")
        + _tile("Public comments", n(sum(r[4] for r in a["rows"])),
                "left by residents on the rows below")
        + '</dl>'
        f'<div class="note" style="margin-top:20px"><b>Proposed, not spent.</b> These are '
        f'budget proposals for {a["fy"]}. The portal\'s own terms say the figures change '
        f'through the Local Finance Committee and Sangguniang Panlungsod, and that '
        f'audit-grade numbers come from the City Budget Office. Read them as intent.</div>'
        f'<table class="ptab" style="margin-top:24px">'
        f'<caption>Annual Investment Program {a["fy"]}, {a["read"]} of {a["programs"]} '
        f'rows</caption><thead><tr><th>Program</th><th class="bbhide">Budget code</th>'
        f'<th>Implementing office</th><th class="num">Proposed</th>'
        f'<th class="num">Comments</th></tr></thead><tbody>{rows}</tbody></table>'
        f'<p class="dsrc">The registry lists {a["programs"]} programs. The {a["read"]} above '
        f'total {peso(a["read_total"])}, so {peso(a["unread_total"])} sits in the two rows we '
        f'could not read: the second page of the registry renders only in a browser, and the '
        f'portal\'s own API answers "missing access token", so we did not go around it. '
        f'Read the full registry at <a class="ex" href="{a["url"]}" target="_blank" '
        f'rel="noopener noreferrer">{a["url"].replace("https://", "")}</a>. Built by '
        f'{a["built_by"]}. {a["licence"]}</p>')


def _bids_block(b):
    rows = "".join(
        f'<tr><td class="nm"><a class="ex" href="https://www2.naga.gov.ph/{path}" '
        f'target="_blank" rel="noopener noreferrer">{t}</a></td>'
        f'<td class="cd bbhide">{crn if crn else "–"}</td><td class="dt">{date}</td>'
        f'<td class="num">{peso(abc, exact=True)}</td></tr>'
        for t, abc, date, crn, path, _ in b["rows"])
    infra = [r for r in b["rows"] if r[5] == "infrastructure"]
    return (
        f'<table class="ptab"><caption>Bid notices carrying an approved budget</caption>'
        f'<thead><tr><th>Notice</th><th class="bbhide">Reference</th><th>Posted</th>'
        f'<th class="num">Approved budget</th></tr></thead><tbody>{rows}</tbody></table>'
        f'<p class="dsrc">{b["listed"]} notices are posted on the city\'s bid page and '
        f'{b["with_abc"]} of them publish an approved budget for the contract. The other '
        f'five give no peso figure, so they are counted and not tabled. '
        f'{len(infra)} of the five are construction work, totalling '
        f'{peso(sum(r[1] for r in infra), exact=True)}. Source: '
        f'<a class="ex" href="{b["url"]}" target="_blank" rel="noopener noreferrer">'
        f'{b["url"].replace("https://", "")}</a>, read {P.PULLED}.</p>')


def render(name, slug, full=None, alt=False):
    """The section. name is the short LGU name, slug keys both data tables.

    alt controls the striping only. The caller owns the page's alternation, because a
    section that decides its own background will eventually sit next to one that made the
    same decision and the seam shows.
    """
    d = P.dpwh(slug)
    if not d:
        return ""
    loc = P.local(slug)
    who = full or name
    out = [
        f'<section class="sec{" alt" if alt else ""}" id="money"><div class="w"><div class="sh">'
        '<p class="kick">Public money</p>'
        f'<h2>What is being built in {name}, and who is building it</h2>'
        '<p>Two streams of public money build things in every Philippine city. The national '
        'government builds roads, bridges and flood control through DPWH, and the city '
        'builds its own programs out of its own budget. The first is published as data. The '
        'second usually is not, so this section shows both and marks the difference.</p>'
        '</div>',
        _stage(1, "National infrastructure", "DPWH, every LGU in the country", True),
        _dpwh_block(name, d),
        _concentration(name, slug, d),
    ]

    if loc and loc.get("aip"):
        out.append(_stage(2, f"What {name} funds itself",
                          "the city's own budget", True))
        out.append(_aip_block(loc["aip"]))
        if loc.get("bids"):
            out.append('<div style="margin-top:30px"></div>')
            out.append(_bids_block(loc["bids"]))
        if loc.get("budget_pdfs"):
            out.append(
                f'<p class="dsrc">Approved city budgets are posted separately as PDFs, '
                f'{loc["budget_pdfs"]} <a class="ex" href="{loc["budget_pdfs_url"]}" '
                f'target="_blank" rel="noopener noreferrer">The budget archive.</a></p>')
    else:
        out.append(_stage(2, f"What {name} funds itself", "the city's own budget", False))
        out.append(
            f'<div class="gone"><b>{who} publishes no project-level budget data</b>'
            f'<p>We could not find a machine-readable list of the programs and projects '
            f'{name} funds from its own budget, at any stage. That is the ordinary state of '
            f'affairs in Bicol, not a mark against this LGU in particular. One city in the '
            f'region publishes it, and the software it uses is free.</p>'
            f'<p>Naga City runs the People\'s Budget Portal, built by WeSolve Foundation '
            f'and Stride Technologies with support from BetterGov.PH. It is licensed '
            f'AGPL-3.0 and its makers state it is meant as a foundation any LGU can adopt. '
            f'<a href="/naga/#money">See what it produces.</a></p>'
            f'<p>If {name} publishes this somewhere we missed, '
            f'<a href="/corrections/">tell us</a> and it goes up with attribution.</p>'
            f'</div>')

    out.append(_stage(3, "Awarded, under construction, finished",
                      "the city's own projects", False))
    out.append(
        '<div class="gone"><b>Nobody in Bicol publishes this stage</b>'
        '<p>For city-funded work there is no register anywhere in the region of what was '
        'awarded, to whom, for how much, and whether it was finished. Proposals get '
        'published. Bid invitations get published. What happened next does not.</p>'
        '<p>The gap matters because it is the only stage a resident can check with their own '
        'eyes. A road either exists or it does not. Until an LGU publishes awards and '
        'completion, the national projects in Stage 1 are the only public works in '
        f'{name} anyone outside city hall can follow from money to concrete.</p></div>')

    out.append(
        '<div class="btns" style="margin-top:30px">'
        '<a class="bt p" href="/projects/">All 17,200 Region V projects</a>'
        '<a class="bt o" href="/projects/flood-control/">Flood control</a>'
        '<a class="bt o" href="/projects/contractors/">Who gets the contracts</a>'
        '<a class="bt o" href="/projects/report/">Report a project</a>'
        '</div></div></section>')
    return "".join(out)
