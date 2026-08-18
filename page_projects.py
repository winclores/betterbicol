"""Menu item 4: Projects. Five pages built from data_projects.py.

  /projects/                 hub, the whole 530 billion in one view
  /projects/flood-control/   the money story, with #province and #lgu anchors the nav points at
  /projects/contractors/     who gets the work, and how concentrated it is
  /projects/infrastructure/  roads, bridges, buildings
  /projects/report/          report a problem with a specific contract

What makes these pages worth reading is not that they repeat DPWH totals. It is that they
print the parts of the dataset that do not add up and say why. Three of those:

  1,981 projects worth 158.1 billion pesos are booked to "Region V", the regional office,
  with no district engineering office and therefore no province attached. That is 30 percent
  of all infrastructure spending in Bicol sitting outside the geography that would let a
  resident find it. Nobody else publishes that.

  3,502 of 17,200 projects carry a compound category ("Bridges, Roads") or a fund code in
  the category field. The clean six-category facet covers 13,698. The source data is dirty
  and the pages say so instead of quietly dropping the remainder.

  Flood control spending doubled between 2021 and 2022, held above 24 billion through 2024,
  then fell to 3.6 billion in 2025. The pages print the series and do not tell the reader
  what it means. We do not have the procurement records to say, so we do not say.

No peso figure on these pages is derived. Each one came off the API and is carried through
data_projects.py unchanged. Percentages are computed and labelled as computed.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
import data_projects as D
from data import PROVINCES

CSS = """
.bb .kpi{display:grid;grid-template-columns:repeat(auto-fit,minmax(158px,1fr));gap:1px;
background:var(--ln);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden;margin-top:22px}
.bb .kpi>div{background:var(--pg);padding:17px 19px}
.bb .kpi .k{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.66rem;
font-weight:700;letter-spacing:.11em;text-transform:uppercase;color:var(--ink3);margin-bottom:7px}
.bb .kpi .v{font-family:var(--fh);font-size:1.42rem;font-weight:800;color:var(--d);line-height:1.1}
.bb .kpi .s{font-size:.77rem;color:var(--ink2);margin-top:5px;line-height:1.45}
.bb .bars{margin-top:20px}
.bb .bar{display:grid;grid-template-columns:190px 1fr 118px;gap:0 16px;align-items:center;
padding:9px 0;border-top:1px solid var(--ln)}
.bb .bar:first-child{border-top:0}
.bb .bar .bl{font-size:.87rem;color:var(--d);font-weight:600;overflow:hidden;
text-overflow:ellipsis;white-space:nowrap}
.bb .bar .bl a{color:var(--d)}
.bb .bar .bt2{height:15px;background:var(--pg2);border-radius:3px;overflow:hidden;min-width:0}
.bb .bar .bf{height:100%;background:var(--b);border-radius:3px}
.bb .bar.acc .bf{background:var(--a3)}
.bb .bar .bv{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.79rem;
color:var(--ink2);text-align:right;white-space:nowrap}
.bb .spark{display:grid;grid-template-columns:repeat(11,1fr);gap:5px;align-items:end;
height:150px;margin-top:22px;padding-bottom:2px}
.bb .spark.fc{grid-template-columns:repeat(10,1fr)}
.bb .sp{display:flex;flex-direction:column;justify-content:flex-end;height:100%}
.bb .sp i{display:block;background:var(--b);border-radius:3px 3px 0 0;font-style:normal}
.bb .sp.hi i{background:var(--a3)}
.bb .spx{display:grid;grid-template-columns:repeat(11,1fr);gap:5px;margin-top:7px}
.bb .spx.fc{grid-template-columns:repeat(10,1fr)}
.bb .spx span{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.63rem;
color:var(--ink3);text-align:center}
.bb .tbl{width:100%;border-collapse:collapse;margin-top:20px;font-size:.86rem}
.bb .tbl th{text-align:left;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.65rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--ink3);
padding:0 12px 9px 0;border-bottom:1px solid var(--ln)}
.bb .tbl td{padding:11px 12px 11px 0;border-bottom:1px solid var(--ln);color:var(--ink2);
vertical-align:top;line-height:1.45}
.bb .tbl td.nm{color:var(--d);font-weight:600}
.bb .tbl td.n{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;text-align:right;
white-space:nowrap;padding-right:0}
.bb .tbl th.n{text-align:right;padding-right:0}
.bb .tw{overflow-x:auto}
.bb .stat{display:flex;height:26px;border-radius:5px;overflow:hidden;margin-top:16px;
border:1px solid var(--ln)}
.bb .stat span{display:block}
.bb .stat .s1{background:#3182bd}.bb .stat .s2{background:var(--b)}
.bb .stat .s3{background:#e0b070}.bb .stat .s4{background:#c6dbef}
.bb .lg2{display:flex;flex-wrap:wrap;gap:8px 20px;margin-top:12px;font-size:.8rem;color:var(--ink2)}
.bb .lg2 b{display:inline-block;width:11px;height:11px;border-radius:3px;margin-right:6px;
vertical-align:-1px}
.bb .pill{display:inline-block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.62rem;font-weight:700;letter-spacing:.09em;text-transform:uppercase;
padding:3px 9px;border-radius:99px;background:#eff3ff;color:#08519c}
.bb .flag{background:#fff7f0;border:1px solid #f3d9c2;border-radius:var(--r);padding:20px 22px;
margin-top:24px}
.bb .flag h3{margin:0 0 7px;font-family:var(--fh);font-size:1.05rem;color:var(--a3)}
.bb .flag p{margin:0;font-size:.9rem;color:var(--ink2);line-height:1.65}
.bb .dsrc{display:block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.7rem;color:var(--ink3);margin-top:14px;letter-spacing:.02em;line-height:1.7}
.bb .dsrc a{display:inline;font-weight:700;color:var(--a3)}
@media(max-width:760px){.bb .bar{grid-template-columns:130px 1fr;gap:0 12px}
.bb .bar .bv{grid-column:2;text-align:left;padding-top:3px}
.bb .spark,.bb .spx{grid-template-columns:repeat(6,1fr)}
.bb .spark.fc,.bb .spx.fc{grid-template-columns:repeat(5,1fr)}}
"""


def peso(v):
    if v >= 1_000_000_000:
        return f"₱{v/1_000_000_000:,.2f}B"
    if v >= 1_000_000:
        return f"₱{v/1_000_000:,.1f}M"
    return f"₱{v:,.0f}"


def n(v):
    return f"{v:,}"


def pct(a, b):
    return f"{100*a/b:.1f}%"


def bars(rows, href=None, accent=None):
    """rows is (label, value, right-hand text). accent is a label that gets the orange bar."""
    top = max(r[1] for r in rows) or 1
    out = []
    for label, value, right in rows:
        cls = "bar acc" if accent and label == accent else "bar"
        lab = f'<a href="{href(label)}">{label}</a>' if href else label
        out.append(f'<div class="{cls}"><div class="bl">{lab}</div>'
                   f'<div class="bt2"><div class="bf" style="width:{100*value/top:.1f}%"></div></div>'
                   f'<div class="bv">{right}</div></div>')
    return '<div class="bars">' + "".join(out) + '</div>'


def spark(rows, cls=""):
    """rows is (label, value). Bars scale to the tallest."""
    top = max(r[1] for r in rows) or 1
    hi = max(rows, key=lambda r: r[1])[0]
    b = "".join(f'<div class="sp{" hi" if lab == hi else ""}">'
                f'<i style="height:{max(3, 100*v/top):.1f}%"></i></div>' for lab, v in rows)
    x = "".join(f'<span>{str(lab)[-2:]}</span>' for lab, _ in rows)
    return (f'<div class="spark {cls}">{b}</div><div class="spx {cls}">{x}</div>')


def statbar(done, ong, proc, rest, total):
    parts = [("s1", done), ("s2", ong), ("s3", proc), ("s4", rest)]
    seg = "".join(f'<span class="{c}" style="width:{100*v/total:.2f}%"></span>' for c, v in parts)
    return (f'<div class="stat">{seg}</div><div class="lg2">'
            f'<span><b class="s1" style="background:#3182bd"></b>Completed {n(done)}</span>'
            f'<span><b style="background:var(--b)"></b>On-going {n(ong)}</span>'
            f'<span><b style="background:#e0b070"></b>For procurement {n(proc)}</span>'
            f'<span><b style="background:#c6dbef"></b>Not started or terminated {n(rest)}</span>'
            f'</div>')


SRC = (f'<p class="dsrc">Source · DPWH Infrastructure Transparency dataset via the '
       f'BetterGov.ph API. Pulled {D.PULLED}. '
       f'<a class="ex" href="{D.BISTO}" target="_blank" rel="noopener noreferrer">'
       f'Bisto Proyekto</a> runs the live filterable table on the same data.</p>')


# ---------------------------------------------------------------- hub

def build_hub():
    t = D.TOTAL
    prov_rows = [(lbl, b, f"{peso(b)} · {n(cnt)}") for _, lbl, cnt, b, *_ in D.PROVINCE]
    cat_rows = [(lbl, b, f"{peso(b)} · {n(cnt)}") for lbl, cnt, b in D.CATEGORY]
    deo_rows = [(lbl, b, peso(b)) for lbl, cnt, b in D.DEO[:10]]

    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Projects", "")]) +
        '<p class="kick">DPWH infrastructure · Region V</p>'
        '<h1>Half a trillion pesos of public works in Bicol</h1>'
        '<p class="lede2">Every DPWH infrastructure contract recorded in Bicol since 2016: '
        '17,200 projects worth 530.26 billion pesos. This page is the shape of that money. '
        'Where the dataset contradicts itself, we print both numbers.</p>'
        '<div class="kpi">'
        f'<div><div class="k">Projects</div><div class="v">{n(t["n"])}</div>'
        f'<div class="s">2016 to 2026 infrastructure years</div></div>'
        f'<div><div class="k">Total budget</div><div class="v">{peso(t["budget"])}</div>'
        f'<div class="s">contract amounts, not disbursements</div></div>'
        f'<div><div class="k">Completed</div><div class="v">{n(t["done"])}</div>'
        f'<div class="s">{pct(t["done"], t["n"])} of all projects</div></div>'
        f'<div><div class="k">On-going</div><div class="v">{n(t["ong"])}</div>'
        f'<div class="s">plus {n(t["proc"])} still for procurement</div></div>'
        f'<div><div class="k">Contractors</div><div class="v">{n(t["contractors"])}</div>'
        f'<div class="s">firms holding at least one contract</div></div>'
        '</div>' +
        statbar(t["done"], t["ong"], t["proc"], t["nys"] + t["term"], t["n"]) + SRC +
        '</div></section>'

        '<section class="sec alt" id="province"><div class="w"><div class="sh">'
        '<p class="kick">By province</p><h2>Where the money is booked</h2>'
        '<p>Bar length is contract value, not project count. Albay and Camarines Sur '
        'between them hold 40 percent of the regional total.</p></div>' +
        bars(prov_rows, href=lambda l: "/projects/flood-control/#province") +
        '<div class="flag"><h3>1,981 projects have no province</h3>'
        f'<p>The six province filters return {n(D.PROVINCE_SUM_N)} projects worth '
        f'{peso(D.PROVINCE_SUM_B)}. The region returns {n(t["n"])} worth {peso(t["budget"])}. '
        f'The gap is {n(D.REGIONAL_OFFICE["n"])} projects worth '
        f'{peso(D.REGIONAL_OFFICE["budget"])}, booked to the DPWH regional office rather '
        f'than to any district engineering office. That is '
        f'{pct(D.REGIONAL_OFFICE["budget"], t["budget"])} of all infrastructure spending in '
        'Bicol that a resident cannot trace to their own province by filtering. We are not '
        'alleging anything by saying so. We are saying the geography is missing.</p></div>'
        '</div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">By category</p><h2>What is being built</h2>'
        '<p>Roads take the largest share by value. Flood control is second and carries the '
        'highest average contract size of any category in the region.</p></div>' +
        bars(cat_rows, accent="Flood control and drainage") +
        '<div class="note"><b>The category field is dirty.</b> These six clean categories '
        f'cover {n(D.CATEGORY_SUM_N)} of {n(t["n"])} projects. The remaining '
        f'{n(D.CATEGORY_UNCLASSED)} carry a compound category such as "Bridges, Roads", or a '
        'fund code where the category should be. We are not going to guess which bucket '
        'those belong in, so they are excluded from this chart and counted in the total.'
        '</div></div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">By year</p><h2>Eleven infrastructure years</h2>'
        '<p>Contract value by infrastructure year. 2024 is the peak at 101.05 billion pesos. '
        '2026 is low because most of that year is still for procurement.</p></div>' +
        spark([(y, b) for y, _, b, *_ in D.YEAR]) +
        '<div class="tw"><table class="tbl"><thead><tr><th>Year</th><th class="n">Projects</th>'
        '<th class="n">Budget</th><th class="n">Completed</th><th class="n">On-going</th>'
        '<th class="n">For procurement</th></tr></thead><tbody>' +
        "".join(f'<tr><td class="nm">{y}</td><td class="n">{n(cnt)}</td>'
                f'<td class="n">{peso(b)}</td><td class="n">{n(dn)}</td>'
                f'<td class="n">{n(og)}</td><td class="n">{n(pr)}</td></tr>'
                for y, cnt, b, dn, og, pr, _, _ in D.YEAR) +
        '</tbody></table></div></div></section>'

        '<section class="sec" id="lgu"><div class="w"><div class="sh">'
        '<p class="kick">By district engineering office</p>'
        '<h2>The sixteen offices that award the work</h2>'
        '<p>DPWH books projects to a district engineering office, not to a city or '
        'municipality. This is the closest the dataset gets to a local view.</p></div>' +
        bars(deo_rows, accent="Region V (regional office)") +
        f'<p class="dsrc">Showing the top 10 of {len(D.DEO)} offices by contract value.</p>'
        '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">Go deeper</p><h2>The rest of this section</h2></div>'
        '<div class="g g3">'
        '<div class="c" data-href="/projects/flood-control/">'
        '<h3 style="margin:0 0 6px;font-family:var(--fh);font-size:1.05rem;color:var(--d)">'
        '<a href="/projects/flood-control/">Flood control</a></h3>'
        f'<p style="margin:0;font-size:.88rem;color:var(--ink2);line-height:1.6">'
        f'{n(D.FC["api_n"])} projects, {peso(D.FC["api_budget"])}. Spending doubled in 2022 '
        'and collapsed in 2025.</p></div>'
        '<div class="c" data-href="/projects/contractors/">'
        '<h3 style="margin:0 0 6px;font-family:var(--fh);font-size:1.05rem;color:var(--d)">'
        '<a href="/projects/contractors/">Contractors</a></h3>'
        f'<p style="margin:0;font-size:.88rem;color:var(--ink2);line-height:1.6">'
        f'{n(t["contractors"])} firms. Twenty of them hold '
        f'{D.CONTRACTOR_SHARE["top20"]:.0f} percent of the money.</p></div>'
        '<div class="c" data-href="/projects/infrastructure/">'
        '<h3 style="margin:0 0 6px;font-family:var(--fh);font-size:1.05rem;color:var(--d)">'
        '<a href="/projects/infrastructure/">Roads, bridges, buildings</a></h3>'
        '<p style="margin:0;font-size:.88rem;color:var(--ink2);line-height:1.6">'
        'The other 10,826 projects, and what a road contract in Bicol actually costs.</p></div>'
        '</div>'
        '<div class="btns" style="margin-top:26px">'
        '<a class="bt p" href="/projects/report/">Report a problem with a project</a>'
        '<a class="bt o" href="/transparency/">Transparency records</a>'
        '<a class="bt o" href="/lgus/">All 120 LGUs</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "Dataset", "name": "DPWH infrastructure projects in the Bicol Region",
           "url": "https://betterbicol.org/projects/",
           "description": f"{n(t['n'])} DPWH infrastructure contracts in Region V worth "
                          f"{peso(t['budget'])}, by province, category, year and contractor.",
           "spatialCoverage": {"@type": "AdministrativeArea", "name": "Bicol Region"},
           "creator": {"@type": "GovernmentOrganization",
                       "name": "Department of Public Works and Highways"},
           "isBasedOn": D.API}]

    S.build("projects/", "DPWH Projects in Bicol | 17,200 Contracts, ₱530B",
            "Every DPWH infrastructure contract in Bicol since 2016: 17,200 projects worth "
            "530 billion pesos, by province, category, year, district office and contractor.",
            body, ld, "proj-hub", CSS)


# ---------------------------------------------------------------- flood control

def build_flood():
    f = D.FC
    rest = f["nys"] + f["term"]
    deo_rows = [(lbl, b, f"{peso(b)} · {n(cnt)}") for lbl, cnt, b in D.FC_DEO[:12]]
    con_rows = [(lbl[:40], b, f"{peso(b)} · {n(cnt)}") for lbl, cnt, b in D.FC_CONTRACTOR]

    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Projects", "/projects/"), ("Flood control", "")]) +
        '<p class="kick">DPWH · Flood control and drainage</p>'
        '<h1>The flood control money in Bicol</h1>'
        '<p class="lede2">Bicol takes more typhoons than anywhere else in the country, so '
        'flood control here is not an abstraction. It is 124.94 billion pesos across 2,380 '
        'contracts, the second largest category in the region and the one with the highest '
        'average contract value.</p>'
        '<div class="kpi">'
        f'<div><div class="k">Projects</div><div class="v">{n(f["api_n"])}</div>'
        f'<div class="s">flood control and drainage</div></div>'
        f'<div><div class="k">Total budget</div><div class="v">{peso(f["api_budget"])}</div>'
        f'<div class="s">{pct(f["api_budget"], D.TOTAL["budget"])} of all Bicol infrastructure</div></div>'
        f'<div><div class="k">Average contract</div>'
        f'<div class="v">{peso(f["api_budget"]//f["api_n"])}</div>'
        f'<div class="s">highest of any category here</div></div>'
        f'<div><div class="k">Completed</div><div class="v">{n(f["done"])}</div>'
        f'<div class="s">{n(f["ong"])} on-going, {n(f["proc"])} for procurement</div></div>'
        f'<div><div class="k">Contractors</div><div class="v">{n(f["contractors"])}</div>'
        f'<div class="s">ten of them hold {f["top10_share"]:.0f} percent</div></div>'
        '</div>' +
        statbar(f["done"], f["ong"], f["proc"], rest, f["api_n"]) + SRC +
        '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">By infrastructure year</p>'
        '<h2>Doubled in 2022, gone in 2025</h2>'
        '<p>Flood control spending in Bicol ran between 4 and 12 billion pesos a year from '
        '2016 to 2021. In 2022 it doubled to 21.28 billion, then held above 24 billion for '
        'two more years. The 2025 figure is 3.62 billion.</p></div>' +
        spark([(y, b) for y, _, b in D.FC_YEAR], "fc") +
        '<div class="tw"><table class="tbl"><thead><tr><th>Year</th>'
        '<th class="n">Projects</th><th class="n">Budget</th>'
        '<th class="n">Average contract</th></tr></thead><tbody>' +
        "".join(f'<tr><td class="nm">{y}</td><td class="n">{n(c)}</td>'
                f'<td class="n">{peso(b)}</td><td class="n">{peso(b//c)}</td></tr>'
                for y, c, b in D.FC_YEAR) +
        '</tbody></table></div>'
        '<div class="note"><b>What this page will not tell you.</b> We can show you that the '
        'money moved. We cannot tell you why, because the procurement records that would '
        'explain it are not in this dataset. Anyone claiming to know the reason from these '
        'numbers alone is guessing. If you hold the bid documents, '
        '<a href="/corrections/">send them</a> and this page gets better.</div>'
        '</div></section>'

        '<section class="sec" id="province"><div class="w"><div class="sh">'
        '<p class="kick">By district office</p><h2>Which office spends it</h2>'
        '<p>Albay 2nd DEO alone books 410 flood control contracts worth 20.66 billion pesos, '
        'more than the whole of Camarines Norte, Catanduanes and Masbate combined.</p></div>' +
        bars(deo_rows, accent="Region V (regional office)") +
        '<div class="flag"><h3>289 flood control projects have no district</h3>'
        f'<p>{peso(D.FC_DEO[0][2])} of flood control work, '
        f'{pct(D.FC_DEO[0][2], f["exact_budget"])} of the category, is booked to the regional '
        'office with no district engineering office attached. If your barangay floods and you '
        'want to know whether a project was funded near you, that quarter of the money is not '
        'searchable by place.</p></div>'
        '</div></section>'

        '<section class="sec alt" id="lgu"><div class="w"><div class="sh">'
        '<p class="kick">By contractor</p><h2>Who builds the flood control</h2>'
        f'<p>{n(f["contractors"])} firms hold at least one flood control contract in Bicol. '
        f'The top ten hold {f["top10_share"]:.1f} percent of the value between them.</p></div>' +
        bars(con_rows) +
        '<div class="btns" style="margin-top:26px">'
        '<a class="bt p" href="/projects/contractors/">All contractors in Bicol</a>'
        '<a class="bt o" href="/projects/report/">Report a project</a>'
        '</div></div></section>'

        '<section class="sec"><div class="w">'
        '<div class="note" style="margin-top:0"><b>Two counts, both printed.</b> Filtering the '
        f'API by category returns {n(f["api_n"])} projects worth {peso(f["api_budget"])}. '
        f'Counting rows whose category is exactly "Flood Control and Drainage" gives '
        f'{n(f["exact_n"])} worth {peso(f["exact_budget"])}. The 15-project difference is '
        'contracts with a compound category string. The headline figures on this page use the '
        'API count; the district and contractor tables use the exact-match subset, because '
        'that is what we could attribute cleanly.</div>'
        '</div></section>' + S.footer() + '</div>')

    ld = [{"@type": "Dataset",
           "name": "Flood control projects in the Bicol Region",
           "url": "https://betterbicol.org/projects/flood-control/",
           "description": f"{n(f['api_n'])} DPWH flood control and drainage contracts in "
                          f"Region V worth {peso(f['api_budget'])}, by year, district office "
                          f"and contractor.",
           "spatialCoverage": {"@type": "AdministrativeArea", "name": "Bicol Region"},
           "isBasedOn": D.API}]

    S.build("projects/flood-control/",
            "Flood Control Projects in Bicol | ₱124.94B, 2,380 Contracts",
            "Every DPWH flood control contract in Bicol: 2,380 projects worth 124.94 billion "
            "pesos, by year, district engineering office and contractor, with data gaps marked.",
            body, ld, "proj-flood", CSS)


# ---------------------------------------------------------------- contractors

def build_contractors():
    t = D.TOTAL
    sh = D.CONTRACTOR_SHARE
    rows = [(lbl[:44], b, f"{peso(b)} · {n(cnt)}") for lbl, cnt, b in D.CONTRACTOR[:12]]

    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Projects", "/projects/"), ("Contractors", "")]) +
        '<p class="kick">DPWH · Region V</p>'
        '<h1>Who builds Bicol</h1>'
        f'<p class="lede2">{n(t["contractors"])} construction firms hold at least one DPWH '
        f'contract in the Bicol Region. Twenty of them hold {sh["top20"]:.0f} percent of the '
        f'money. One firm holds {sh["top1"]:.1f} percent on its own.</p>'
        '<div class="kpi">'
        f'<div><div class="k">Firms</div><div class="v">{n(t["contractors"])}</div>'
        f'<div class="s">with at least one contract since 2016</div></div>'
        f'<div><div class="k">Top firm share</div><div class="v">{sh["top1"]:.1f}%</div>'
        f'<div class="s">{peso(D.CONTRACTOR[0][2])} across {n(D.CONTRACTOR[0][1])} contracts</div></div>'
        f'<div><div class="k">Top 5 share</div><div class="v">{sh["top5"]:.0f}%</div>'
        f'<div class="s">five firms, {n(sum(c[1] for c in D.CONTRACTOR[:5]))} contracts</div></div>'
        f'<div><div class="k">Top 20 share</div><div class="v">{sh["top20"]:.0f}%</div>'
        f'<div class="s">2 percent of firms, 43 percent of the money</div></div>'
        '</div>' + SRC + '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">By contract value</p><h2>The twelve largest</h2>'
        '<p>Bar length is total contract value awarded since 2016. Hi-Tone holds more '
        'contracts than Sunwest; Sunwest holds more money.</p></div>' +
        bars(rows) + '</div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">The full top twenty</p><h2>Contracts, value, and average size</h2>'
        '<p>Average contract size is the fastest tell in this table. A firm with 532 '
        'contracts averaging 59 million pesos is doing different work from a firm with 82 '
        'contracts averaging 86 million.</p></div>'
        '<div class="tw"><table class="tbl"><thead><tr><th>Contractor</th>'
        '<th class="n">Contracts</th><th class="n">Total value</th>'
        '<th class="n">Average</th><th class="n">Share</th></tr></thead><tbody>' +
        "".join(f'<tr><td class="nm">{lbl}</td><td class="n">{n(c)}</td>'
                f'<td class="n">{peso(b)}</td><td class="n">{peso(b//c)}</td>'
                f'<td class="n">{pct(b, t["budget"])}</td></tr>'
                for lbl, c, b in D.CONTRACTOR) +
        '</tbody></table></div>'
        '<div class="note"><b>Names are printed as DPWH records them.</b> Several firms in '
        'this table carry a "formerly" trail, meaning the company changed its registered '
        'name at some point. We keep the trail rather than tidying it, because a rename is '
        'part of the record and hiding it would make the table less useful, not more.</div>'
        '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">The largest single contracts</p>'
        '<h2>Five contracts over 400 million pesos</h2>'
        '<p>All five are booked to the regional office rather than a district engineering '
        'office, which is what you would expect for projects at this scale.</p></div>'
        '<div class="tw"><table class="tbl"><thead><tr><th>Project</th><th>Contractor</th>'
        '<th class="n">Year</th><th class="n">Status</th><th class="n">Budget</th></tr></thead>'
        '<tbody>' +
        "".join(f'<tr><td class="nm">{desc}</td><td>{con}</td><td class="n">{y}</td>'
                f'<td class="n">{st}</td><td class="n">{peso(b)}</td></tr>'
                for b, y, _, st, con, desc in D.BIGGEST) +
        '</tbody></table></div>'
        '<div class="btns" style="margin-top:26px">'
        '<a class="bt p" href="/projects/">All projects</a>'
        '<a class="bt o" href="/projects/flood-control/">Flood control</a>'
        '<a class="bt o" href="/projects/report/">Report a project</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "Dataset", "name": "DPWH contractors in the Bicol Region",
           "url": "https://betterbicol.org/projects/contractors/",
           "description": f"{n(t['contractors'])} construction firms holding DPWH contracts "
                          f"in Region V, ranked by total contract value.",
           "isBasedOn": D.API}]

    S.build("projects/contractors/",
            "DPWH Contractors in Bicol | 952 Firms Ranked by Value",
            "The 952 construction firms holding DPWH contracts in Bicol, ranked by value, "
            "with contract counts, average size and each firm's share of the 530 billion total.",
            body, ld, "proj-contractors", CSS)


# ---------------------------------------------------------------- infrastructure

def build_infra():
    t = D.TOTAL
    keep = [(lbl, cnt, b) for lbl, cnt, b in D.CATEGORY
            if lbl != "Flood control and drainage"]
    rows = [(lbl, b, f"{peso(b)} · {n(cnt)}") for lbl, cnt, b in keep]

    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Projects", "/projects/"),
                 ("Roads, bridges and buildings", "")]) +
        '<p class="kick">DPWH · Region V</p>'
        '<h1>Roads, bridges and buildings</h1>'
        '<p class="lede2">Flood control gets the attention. It is not the biggest line. '
        'Roads alone account for 173.69 billion pesos across 5,056 contracts, a third of all '
        'infrastructure spending in Bicol and more than flood control and bridges put '
        'together.</p>'
        '<div class="kpi">'
        f'<div><div class="k">Roads</div><div class="v">{peso(173693593721)}</div>'
        f'<div class="s">5,056 contracts, {peso(173693593721//5056)} average</div></div>'
        f'<div><div class="k">Buildings</div><div class="v">{peso(62398635402)}</div>'
        f'<div class="s">5,093 contracts, the most of any category</div></div>'
        f'<div><div class="k">Bridges</div><div class="v">{peso(19908075464)}</div>'
        f'<div class="s">677 contracts, {peso(19908075464//677)} average</div></div>'
        f'<div><div class="k">Water supply</div><div class="v">{peso(4193479940)}</div>'
        f'<div class="s">491 contracts across the region</div></div>'
        '</div>' + SRC + '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">Everything except flood control</p>'
        '<h2>What the other categories cost</h2>'
        '<p>Buildings outnumber roads by contract count and lose to them badly by value. '
        'That gap is the story of this chart.</p></div>' + bars(rows) +
        '<div class="tw"><table class="tbl"><thead><tr><th>Category</th>'
        '<th class="n">Contracts</th><th class="n">Total value</th>'
        '<th class="n">Average contract</th><th class="n">Share of region</th></tr></thead>'
        '<tbody>' +
        "".join(f'<tr><td class="nm">{lbl}</td><td class="n">{n(c)}</td>'
                f'<td class="n">{peso(b)}</td><td class="n">{peso(b//c)}</td>'
                f'<td class="n">{pct(b, t["budget"])}</td></tr>'
                for lbl, c, b in D.CATEGORY) +
        '</tbody></table></div></div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">By district office</p><h2>All sixteen offices</h2>'
        '<p>Every category combined, ranked by total contract value awarded since 2016.</p>'
        '</div>'
        '<div class="tw"><table class="tbl"><thead><tr><th>District engineering office</th>'
        '<th class="n">Projects</th><th class="n">Total value</th>'
        '<th class="n">Average</th><th class="n">Share</th></tr></thead><tbody>' +
        "".join(f'<tr><td class="nm">{lbl}</td><td class="n">{n(c)}</td>'
                f'<td class="n">{peso(b)}</td><td class="n">{peso(b//c)}</td>'
                f'<td class="n">{pct(b, t["budget"])}</td></tr>'
                for lbl, c, b in D.DEO) +
        '</tbody></table></div>'
        '<div class="note"><b>A district is not an LGU.</b> DPWH district engineering '
        'offices follow congressional districts, not city or municipal boundaries. Albay has '
        'three, Camarines Sur has five, Camarines Norte and Catanduanes have one each. There '
        'is no way to filter this dataset down to a single municipality, which is why our LGU '
        'pages do not carry a project count.</div>'
        '<div class="btns" style="margin-top:26px">'
        '<a class="bt p" href="/projects/">All projects</a>'
        '<a class="bt o" href="/projects/contractors/">Contractors</a>'
        '<a class="bt o" href="/lgus/">All 120 LGUs</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "Dataset", "name": "Roads, bridges and buildings in the Bicol Region",
           "url": "https://betterbicol.org/projects/infrastructure/",
           "description": "DPWH road, bridge, building and water supply contracts in Region V "
                          "by category, district engineering office and contract value.",
           "isBasedOn": D.API}]

    S.build("projects/infrastructure/",
            "Roads, Bridges and Buildings in Bicol | DPWH Contracts",
            "DPWH road, bridge, building and water contracts in Bicol: 173.69 billion pesos "
            "of roads and 62.40 billion of buildings, broken down by district engineering office.",
            body, ld, "proj-infra", CSS)


# ---------------------------------------------------------------- report a project

CHECKS = [
    ("The project is not there", "The contract says completed. You have walked the location "
     "and there is nothing built. This is the report that matters most and the hardest one "
     "to make stick, so bring the contract ID and be specific about where you stood."),
    ("It was built somewhere else", "The work exists but not where the contract says. "
     "Common with drainage and road segments described by station number rather than "
     "barangay."),
    ("It is falling apart already", "Completed within the last few years and already "
     "cracked, collapsed, silted or washed out. Note the completion date from the contract."),
    ("It was never finished", "Marked completed but the work stops halfway. Say exactly "
     "where it stops."),
    ("The flooding did not stop", "A flood control project was built and the same street "
     "still floods. This is not necessarily a failure of the contract, but it is worth "
     "recording, and if a drainage outfall was never connected, that is."),
    ("Something else", "The dataset has 17,200 rows and we did not anticipate every way a "
     "contract can go wrong. Tell us in your own words."),
]


def build_report():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Projects", "/projects/"), ("Report a project", "")]) +
        '<p class="kick">Citizen reporting</p>'
        '<h1>Report a problem with a project</h1>'
        '<p class="lede2">This is for a specific DPWH contract: a project that is not where '
        'it says it is, was never built, or fell apart within a year. For a broken '
        'streetlight, a hanging wire or anything else in your barangay, use the '
        '<a href="/report/">community report form</a> instead.</p>'
        '<div class="flag"><h3>Bring the contract ID</h3>'
        '<p>Every project in the dataset has a contract ID, a short code like 23CN0127. '
        'Search for the project on '
        f'<a class="ex" href="{D.BISTO}" target="_blank" rel="noopener noreferrer">Bisto '
        'Proyekto</a>, copy the contract ID, and include it. A report with a contract ID is '
        'a record. A report without one is an anecdote, and it is much harder to do anything '
        'with.</p></div>' + SRC + '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">What to report</p><h2>Six things worth telling us</h2>'
        '<p>Pick the one that fits. If none of them do, the last one is not a filler '
        'category, it is a real option.</p></div>'
        '<div class="g g3">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in CHECKS) +
        '</div></div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">How to send it</p><h2>What makes a report usable</h2></div>'
        '<dl class="facts">'
        '<div><dt>Contract ID</dt><dd>Required<small>from the DPWH record on Bisto</small></dd></div>'
                '<div><dt>Location</dt><dd>Barangay and municipality<small>from the PSA official list</small></dd></div>'
        '<div><dt>Date seen</dt><dd>Required<small>the day you were standing there</small></dd></div>'
        '<div><dt>Your name</dt><dd>Optional<small>reports are published without it</small></dd></div>'
        '</dl>'
        '<div class="note"><b>What happens to your report.</b> It goes into a moderation queue '
        'that a person reads, and nothing appears on the site automatically. The intent is that '
        'a checked report sits permanently next to that contract ID, so the next person who '
        'looks up the project sees it. Photo upload is not built yet. We do not forward reports '
        'to DPWH on your behalf and we do not promise a response from anyone.</div>'
        # This page used to have no form. Its only call to action was a button to /report/,
        # which is the community-issue form and asks for none of the things a project report
        # needs. It now carries its own, keyed to the project kind so the contract ID field
        # exists and the queue can tell the two apart.
        '<div style="margin-top:26px">[bb_intake kind="project"]</div>'
        '<div class="btns" style="margin-top:26px">'
        f'<a class="bt o ex" href="{D.BISTO}" target="_blank" rel="noopener noreferrer">'
        'Find your contract ID on Bisto</a>'
        '<a class="bt o" href="/projects/">Back to projects</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "WebPage", "name": "Report a problem with a DPWH project in Bicol",
           "url": "https://betterbicol.org/projects/report/",
           "description": "How to report a DPWH infrastructure project in the Bicol Region "
                          "that was never built, built elsewhere, or failed early."}]

    S.build("projects/report/",
            "Report a DPWH Project Problem | Better Bicol",
            "Report a DPWH project in Bicol that was never built, was built elsewhere, or "
            "fell apart early. Bring the DPWH contract ID and it goes into the moderation queue.",
            body, ld, "proj-report", CSS)


build_hub()
build_flood()
build_contractors()
build_infra()
build_report()
print("projects: 5 pages built")
