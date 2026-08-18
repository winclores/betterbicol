"""Shared page scaffold for every BetterBicol page.

page_home.py built its shell inline, which was fine for one page and stops being fine at
three. Everything that has to be identical across the site lives here: the design tokens,
the top bar, the header, the footer, and the build step that compacts the markup, runs the
wpautop gates, and writes both the post_content and the standalone preview.

A page module now only supplies its own body and its own JSON-LD.
"""
import os
import re
import json
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from data import PROVINCES
import components as CMP
import hero_art as ART
import nav as NAVM
import chrome as CHROME
import page_home as HOME  # reuse the token sheet rather than keeping two copies of it

OUT = os.path.join(ROOT, "out")
os.makedirs(OUT, exist_ok=True)

SITE = "https://betterbicol.org"
MARK = '<span class="lgo" role="img" aria-label="BetterBicol"></span>'

FONTS = ("@import url('https://fonts.googleapis.com/css2?"
         "family=Inter:wght@400;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap');")

CSS = HOME.CSS

# Chrome (top bar, header, footer) lives in chrome.py so page_home.py and this module
# cannot hold two different copies of it. They did, once, and the homepage shipped a
# stale footer inside the new grid.
TOPBAR = CHROME.TOPBAR
SOCIAL = CHROME.SOCIAL
header = CHROME.header
footer = CHROME.footer


def crumb(items):
    """items is a list of (label, href). The last entry renders as plain text."""
    out = []
    for i, (label, href) in enumerate(items):
        last = i == len(items) - 1
        out.append(f'<span>{label}</span>' if last else
                   f'<a href="{href}">{label}</a><i>/</i>')
    return '<nav class="crumb" aria-label="Breadcrumb">' + "".join(out) + '</nav>'


SCRIPT = ("document.querySelectorAll('.bb .c[data-href]').forEach(function(c){"
          "c.addEventListener('click',function(e){"
          "if(e.target.closest('a'))return;location.href=c.getAttribute('data-href')})})")

EXTRA_CSS = """
.bb .crumb{display:flex;flex-wrap:wrap;align-items:center;gap:7px;font-size:.83rem;color:var(--ink3);margin-bottom:14px}
.bb .crumb a{color:#9ecae1}
.bb .crumb i{font-style:normal;opacity:.5}
.bb .crumb span{color:#eff3ff;font-weight:600}
.bb .sec .crumb a{color:var(--b)}
.bb .sec .crumb span{color:var(--ink2)}
.bb .facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:1px;background:var(--ln);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden}
.bb .facts>div{background:var(--pg);padding:16px 18px}
.bb .facts dt{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.68rem;font-weight:700;letter-spacing:.11em;text-transform:uppercase;color:var(--ink3);margin-bottom:6px}
.bb .facts dd{margin:0;font-family:var(--fh);font-size:1.25rem;font-weight:800;color:var(--d)}
.bb .facts small{display:block;font-family:var(--fb);font-size:.78rem;font-weight:500;color:var(--ink2);margin-top:4px;letter-spacing:0;text-transform:none}
.bb .todo{border:1px dashed var(--ln);border-radius:var(--r);padding:22px 24px;background:var(--pg);color:var(--ink2);font-size:.92rem}
.bb .todo b{display:block;font-family:var(--fh);color:var(--d);margin-bottom:5px;font-size:1rem}
.bb .note{background:#fff7f0;border:1px solid #f3d9c2;border-radius:var(--r);padding:16px 20px;font-size:.9rem;color:var(--ink2);margin-top:26px}
.bb .note b{color:var(--a3)}
"""


def build(slug, title, description, body_html, ld_graph, filename, page_css=""):
    """slug is the path after the domain, e.g. 'business/' or 'albay/legazpi/'."""
    url = f"{SITE}/{slug}"
    ld = {"@context": "https://schema.org", "@graph": ld_graph}

    # page_css is passed, never accumulated onto the module, so building two pages in
    # one process cannot leak one page's rules into the other.
    # Scripts wrapped in .bbz, see the note in page_home.py: a bare top-level <script>
    # gets a wpautop <p> around it and that paragraph's margin shows as white space.
    page = ('<style>' + FONTS + CSS + EXTRA_CSS + page_css + '</style>' + body_html +
            '<div class="bbz">'
            '<script type="application/ld+json">' +
            json.dumps(ld, separators=(",", ":")) + '</script>'
            '<script>' + SCRIPT + '</script></div>')

    compact = re.sub(r'\n+', '', page)
    compact = re.sub(r'>\s{2,}<', '><', compact)
    compact = re.sub(r'\s{2,}', ' ', compact)

    assert '\n\n' not in compact, "double newline present, wpautop will inject <p>"
    assert compact.count('<h1') == 1, f"must be exactly one H1, found {compact.count('<h1')}"
    assert len(SCRIPT) < 1000, "script over 1000 chars, base64 it"
    assert not re.search(r'(</div>|</footer>)\s*<script', compact), \
        "trailing script at top level, wpautop will wrap it in a <p> and the margin shows"
    for m in re.finditer(r'<a\b[^>]*>(.{0,400}?)</a>', compact, re.S):
        assert not re.search(r'<(div|section|ul|ol|p|h[1-6]|table|header|footer)\b', m.group(1)), \
            f"anchor wraps a block element: {m.group(0)[:110]}"

    open(f"{OUT}/{filename}.postcontent.html", "w").write(compact)
    open(f"{OUT}/{filename}.preview.html", "w").write(
        '<!doctype html><html lang="en-PH"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{title}</title>'
        f'<meta name="description" content="{description}">'
        f'<link rel="canonical" href="{url}">'
        '</head><body style="margin:0">' + compact + '</body></html>')

    print(f"{filename:22s} {len(compact):>7,} bytes   title {len(title)}ch   meta {len(description)}ch")
    assert 30 <= len(title) <= 65, f"title {len(title)}ch, want 30-60"
    assert 140 <= len(description) <= 165, f"meta {len(description)}ch, want 150-158"

    # SEO manifest.
    #
    # Added after finding that 81 of 82 live pages had no meta description at all. Every
    # description was gated right here at build time and then written only into the standalone
    # preview file, which nothing reads. post_content cannot carry a <head>, so the gated
    # description had nowhere to go and quietly went nowhere. The gate passed, the tag never
    # shipped, and the build output looked correct the whole time.
    #
    # This appends slug -> title/description to a manifest so the whole set can be pushed into
    # the WIN SEO fields in one REST pass. Keyed by slug, not page ID: IDs are assigned at
    # deploy time, slugs are decided here.
    man_path = f"{OUT}/seo-manifest.json"
    try:
        manifest = json.load(open(man_path))
    except Exception:
        manifest = {}
    manifest[slug.strip("/")] = {"title": title, "meta": description, "file": filename}
    json.dump(manifest, open(man_path, "w"), indent=1, ensure_ascii=False)

    return compact
