"""The HTML sitemap at /sitemap/.

Started as a throwaway structure preview. Win kept it, correctly: an HTML sitemap is the
only page that links to every section at once, which makes it the cheapest internal-link
asset on a site this deep. It also happens to be the clearest way to review the IA.

It builds from nav.py, so it can never drift from the real menu. Change a menu item and
this page changes with it.
"""
import os
import sys
# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from data import PROVINCES
import nav as N
import shell as S

COUNTS = {
    "/projects/flood-control/": "866 projects · ₱49.61B",
    "/barangays/": "3,471 barangays",
    "/lgus/": "120 LGUs",
    "/business/": "revenue product",
}


def tree(title, href, items, note=""):
    li = "".join(
        f'<li><a href="{h}">{t}</a>' +
        (f'<span class="cnt">{COUNTS[h]}</span>' if h in COUNTS else '') + '</li>'
        for t, h in items)
    n = f'<p class="tn">{note}</p>' if note else ''
    return (f'<div class="tc"><h3><a href="{href}">{title}</a>'
            f'<span class="hrf">{href}</span></h3>{n}<ul>{li}</ul></div>')


prov = [(p["name"], f'/{p["slug"]}/') for p in PROVINCES]

BODY = (
    '<div class="bb">' + S.TOPBAR + S.header() +
    '<section class="sec"><div class="w">'
    '<p class="kk">Every page on this site</p>'
    '<h1>Sitemap</h1>'
    '<p class="lede">Seven sections covering the six provinces, seven cities and 107 '
    'municipalities of the Bicol Region. If you cannot find something through the menu, '
    'it is listed here. Sections still being built are marked.</p>'
    '<div class="dirg">' +
    tree("Provinces", "/lgus/", prov + [("All 120 LGUs", "/lgus/"),
                                        ("Barangay directory", "/barangays/")],
         "Cities sit in the second column of this panel. Two menu items were pointing at "
         "overlapping cuts of the same 120 LGUs.") +
    tree("Cities", "/lgus/", N.CITIES) +
    tree("Services", "/services/", N.SERVICE_NAV + [("Citizens Charter", "/citizens-charter/"),
                                                    ("Downloadable forms", "/forms/")],
         "Twelve LGU services, four national ones. The national four are here because "
         "people search them locally and nobody publishes the Bicol branch details.") +
    tree("Government", "/government/", N.GOVERNMENT) +
    tree("Projects", "/projects/", N.PROJECTS,
         "New. BetterGov filters flood control to province and DEO only, so it cannot "
         "answer what was built in Tabaco and who built it. Our LGU tree can.") +
    tree("Transparency", "/transparency/", N.TRANSPARENCY) +
    tree("Tourism", "/tourism/", N.TOURISM,
         "Pulled out of the old Discover drawer. Aklan proved the pull.") +
    tree("Business", "/business/", N.BUSINESS,
         "Promoted from a sub-item. The only thing on this site someone arrives intending "
         "to transact with.") +
    tree("About", "/about/", N.ABOUT,
         "Moved to the utility strip at the very top of the page, not the main nav.") +
    tree("BetterGov Network", "https://bettergov.ph/", N.NETWORK,
         "Footer column, copied from Aklan. This is what makes the sibling sites read as "
         "one project instead of seven unrelated volunteer builds.") +
    tree("Resources", "#", N.RESOURCES, "Footer column. Outbound, official sources.") +
    '</div></div></section>' + S.footer() + '</div>')

CSS = """
.bb .dirg{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:30px}
.bb .tc{border:1px solid var(--ln);border-radius:var(--r);padding:20px 22px;background:var(--pg)}
.bb .tc h3{font-family:var(--fh);font-size:1.06rem;margin:0 0 4px;color:var(--d);
display:flex;align-items:baseline;gap:9px;flex-wrap:wrap}
.bb .tc h3 a{color:var(--d)}
.bb .hrf{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.72rem;
font-weight:400;color:var(--a3);letter-spacing:-.01em}
.bb .tn{font-size:.83rem;color:var(--ink2);margin:6px 0 12px;line-height:1.5;
border-left:2px solid var(--a2);padding-left:10px}
.bb .tc ul{list-style:none;margin:10px 0 0;padding:0}
.bb .tc li{padding:6px 0;border-top:1px solid var(--ln);font-size:.9rem;
display:flex;justify-content:space-between;gap:10px;align-items:center}
.bb .tc li:first-child{border-top:0}
.bb .tc a{color:var(--ink);font-weight:600}
.bb .cnt{font-size:.72rem;font-weight:700;color:var(--a3);background:#fdf0e4;
border-radius:99px;padding:3px 9px;white-space:nowrap}
.bb .kk{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.72rem;
font-weight:700;letter-spacing:.13em;text-transform:uppercase;color:var(--a3);margin:0 0 8px}
.bb .lede{font-size:1.02rem;color:var(--ink2);max-width:720px;line-height:1.6}
@media(max-width:1080px){.bb .dirg{grid-template-columns:1fr 1fr}}
@media(max-width:680px){.bb .dirg{grid-template-columns:1fr}}
"""

S.build("sitemap/", "Sitemap | BetterBicol Region V Government Directory",
        "Every page on betterbicol.org in one list: six Bicol provinces, seven cities, 16 "
        "government services, elected officials, flood control projects and budget records.",
        BODY, [{"@type": "WebPage", "name": "Sitemap",
                "url": "https://betterbicol.org/sitemap/",
                "description": "Full page index for betterbicol.org."}], "sitemap", CSS)
