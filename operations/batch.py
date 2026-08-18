"""Bundle many pages into ONE transfer payload.

Deploying page by page was costing 2-4 chunks each. Seventeen service pages that way is
fifty-odd hand-transcribed blobs, and every one is a chance to flip a character.

These pages are ~95% identical to each other, so gzip over the whole set does far better
than gzip over each page separately. The 17 service pages compress from ~250KB of markup
into a payload a fraction of the size, because the second page mostly references the first.

Output is a JSON array of {title, slug, parent, content}, gzipped and base64'd, so the
browser side is one decode and one create loop instead of seventeen round trips.

Usage:
    python3 operations/batch.py services
"""
import os
import re
import sys
import json
import gzip
import base64
import hashlib

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

OUT = os.path.join(ROOT, "out")
SHIP = os.path.join(ROOT, "out", "ship")
UPLOADS = "/wp-content/uploads/2026/08"
IMG = {"webp": f"{UPLOADS}/mayon-volcano.webp", "png": f"{UPLOADS}/betterbicol-mark-256.png"}
CHUNK = 2000

# name -> list of (page title, wp slug, parent slug or None, built filename)
BATCHES = {
    "services": [("Government services", "services", None, "services")],
}


def _load_service_batch():
    from data import SERVICES
    rows = [("Government services", "services", None, "services")]
    for t, slug, _, _ in SERVICES:
        rows.append((t, slug, "services", f"svc-{slug}"))
    return rows


def _load_government_batch():
    from data import PROVINCES
    rows = [
        ("Government", "government", None, "gov-hub"),
        ("Elected officials", "officials", "government", "gov-officials"),
    ]
    for p in PROVINCES:
        rows.append((p["name"], p["slug"], "officials", f'gov-off-{p["slug"]}'))
    rows += [
        ("Departments and offices", "departments", "government", "gov-departments"),
        ("Ordinances and resolutions", "ordinances", "government", "gov-ordinances"),
        ("Executive issuances", "issuances", "government", "gov-issuances"),
        ("Salary grades", "salary-grades", "government", "gov-salary-grades"),
        ("Barangay directory", "barangays", None, "gov-barangays"),
    ]
    return rows


def _load_projects_batch():
    return [
        ("Projects", "projects", None, "proj-hub"),
        ("Flood control projects", "flood-control", "projects", "proj-flood"),
        ("Contractors", "contractors", "projects", "proj-contractors"),
        ("Roads, bridges and buildings", "infrastructure", "projects", "proj-infra"),
        ("Report a project", "report", "projects", "proj-report"),
    ]


def _load_transparency_batch():
    return [
        ("Transparency", "transparency", None, "tr-hub"),
        ("Budgets and spending", "budgets", "transparency", "tr-budgets"),
        ("Procurement and bids", "procurement", "transparency", "tr-procurement"),
        ("Bids and Awards Committee", "bac", "transparency", "tr-bac"),
        ("Full Disclosure postings", "full-disclosure", "transparency", "tr-fdp"),
        ("Audit reports and SALN", "audit", "transparency", "tr-audit"),
        ("Data sources", "data-sources", None, "tr-sources"),
    ]


def _load_tourism_batch():
    return [
        ("Tourism", "tourism", None, "tour-hub"),
        ("Things to do", "things-to-do", "tourism", "tour-things"),
        ("Festivals and fiestas", "festivals", "tourism", "tour-festivals"),
        ("Bicolano food", "food", "tourism", "tour-food"),
        ("Beaches and islands", "beaches", "tourism", "tour-beaches"),
        ("Mayon and the volcanoes", "mayon", "tourism", "tour-mayon"),
        ("Getting around", "getting-around", "tourism", "tour-transport"),
        ("Where to stay", "where-to-stay", "tourism", "tour-stay"),
    ]


def _load_footer_batch():
    return [
        ("Contact", "contact", None, "ft-contact"),
        ("Corrections", "corrections", None, "ft-corrections"),
        ("Search", "search", None, "ft-search"),
        ("Statistics", "statistics", None, "ft-statistics"),
        ("Map", "map", None, "ft-map"),
        ("Citizens Charter", "citizens-charter", None, "ft-charter"),
        ("Forms", "forms", None, "ft-forms"),
        ("Add your business", "add", "business", "ft-addbiz"),
        ("Accessibility", "accessibility", None, "ft-accessibility"),
        ("Privacy", "privacy", None, "ft-privacy"),
    ]


def _load_trfix_batch():
    return [("Transparency", "transparency", None, "tr-hub")]


def _load_cities_batch():
    return [
        ("Naga", "naga", None, "city-naga"),
        ("Sorsogon City", "sorsogon-city", "sorsogon", "city-sorsogon-city"),
        ("Ligao", "ligao", "albay", "city-ligao"),
        ("Iriga", "iriga", "camarines-sur", "city-iriga"),
        ("Masbate City", "masbate-city", "masbate", "city-masbate-city"),
    ]


def _load_citymoney_batch():
    """All seven city pages, updated in place with the public-money section.

    Every row here is an UPDATE, not a create. The browser side resolves each slug to the
    page id that already exists and POSTs to it, so a run must never produce a duplicate.
    Legazpi and Tabaco still live in their own modules, which is why their build filenames
    do not follow the city-<slug> pattern the other five use.
    """
    return [
        ("Naga", "naga", None, "city-naga"),
        ("Legazpi", "legazpi", "albay", "legazpi"),
        ("Tabaco", "tabaco", "albay", "tabaco"),
        ("Ligao", "ligao", "albay", "city-ligao"),
        ("Iriga", "iriga", "camarines-sur", "city-iriga"),
        ("Masbate City", "masbate-city", "masbate", "city-masbate-city"),
        ("Sorsogon City", "sorsogon-city", "sorsogon", "city-sorsogon-city"),
    ]


def _load_intake_batch():
    """The four pages that had nowhere to put what they asked for.

    Two of these carry the slug 'report': /report/ at the top level and /projects/report/
    under the projects hub. The browser side resolves by parent, not by slug alone, or it
    would overwrite one with the other.
    """
    return [
        ("Report an issue", "report", None, "report"),
        ("Report a project", "report", "projects", "proj-report"),
        ("Contact", "contact", None, "ft-contact"),
        ("Corrections", "corrections", None, "ft-corrections"),
    ]


def _load_officials_batch():
    """The Naga officials page, plus the two pages that had to change around it.

    off-naga is a CREATE at /naga/officials/. Everything else here is an UPDATE.

    city-naga shrinks: its inline council list moved to the new page, so the section keeps a
    summary and a link instead of publishing fourteen names twice.

    legazpi changes for two reasons that have nothing to do with Naga. Its LGU page never
    linked to its own officials page, and its section heading was word-for-word that page's H1.

    legazpi-officials is deliberately NOT here. Its stylesheet moved to officials_css.py in
    this pass, so it was rebuilt and hashed against live first: 27,722 bytes and
    db7afb9b6f33f7e3 on both sides, so the extraction was byte-neutral and the page does not
    need to travel. Shipping an identical page would be pure transfer risk for no change.
    """
    return [
        ("Elected officials", "officials", "naga", "off-naga"),
        ("Naga", "naga", None, "city-naga"),
        ("Legazpi", "legazpi", "albay", "legazpi"),
    ]


def _load_directory_batch():
    """The 18 category pages plus the hub.

    The hub keeps slug 'business' because /business/ is already the live menu target, so this
    is a slug takeover on that one and a fresh create on the other 18. Parent is 'business'
    for every category, which nests them at /business/<cat>/ and matches what the pages
    already link to internally.
    """
    import sys
    sys.path.insert(0, ROOT)
    import data_business as B
    rows = [("Bicol business directory", "business", None, "dir-hub")]
    for slug, name, why, req, storm in B.CATEGORIES:
        rows.append((name, slug, "business", f"dir-{slug}"))
    return rows


BATCH_BUILDERS = {"directory": _load_directory_batch,
                  "officials": _load_officials_batch,
                  "intake": _load_intake_batch,
                  "citymoney": _load_citymoney_batch,
                  "cities": _load_cities_batch,
                  "trfix": _load_trfix_batch,
                  "footer": _load_footer_batch,
                  "tourism": _load_tourism_batch,
                  "services": _load_service_batch,
                  "government": _load_government_batch,
                  "projects": _load_projects_batch,
                  "transparency": _load_transparency_batch}


def externalise(html):
    html = re.sub(r"data:image/([a-z+]+);base64,[A-Za-z0-9+/=]+",
                  lambda m: IMG[m.group(1)], html)
    assert "base64," not in html
    assert "\n\n" not in html
    assert html.count("<h1") == 1
    assert not re.search(r"(</div>|</footer>)\s*<script", html)
    for m in re.finditer(r"<a\b[^>]*>(.{0,400}?)</a>", html, re.S):
        assert not re.search(r"<(div|section|ul|ol|p|h[1-6]|table|header|footer)\b",
                             m.group(1)), f"anchor wraps block: {m.group(0)[:100]}"
    return html


def strip(html, shared):
    """Drop the shared stylesheet and swap the chrome for shortcodes."""
    m = re.search(r"<style>(.*?)</style>", html, re.S)
    sheet, body = m.group(1), html[m.end():]
    assert sheet.startswith(shared), "shared sheet prefix changed"
    page_css = sheet[len(shared):]
    body, a = re.subn(r'<div class="tp">.*?</header>', '[bb_top]', body, flags=re.S)
    body, b = re.subn(r'<footer class="ft">.*?</footer>', '[bb_foot]', body, flags=re.S)
    assert a == 1 and b == 1, "chrome markers not found exactly once"
    return (f"<style>{page_css}</style>{body}") if page_css.strip() else body


def main(name):
    rows = BATCH_BUILDERS[name]()
    home = externalise(open(f"{OUT}/home.postcontent.html").read())
    shared = re.search(r"<style>(.*?)</style>", home, re.S).group(1)

    pages = []
    raw_total = 0
    for title, slug, parent, filename in rows:
        html = externalise(open(f"{OUT}/{filename}.postcontent.html").read())
        raw_total += len(html)
        pages.append({"title": title, "slug": slug, "parent": parent,
                      "content": strip(html, shared)})

    payload = json.dumps(pages, separators=(",", ":"))
    b64 = base64.b64encode(gzip.compress(payload.encode(), 9)).decode()
    chunks = [b64[i:i + CHUNK] for i in range(0, len(b64), CHUNK)]
    for i, c in enumerate(chunks):
        open(f"{SHIP}/batch-{name}.{i}.txt", "w").write(c)

    sha = hashlib.sha256(payload.encode()).hexdigest()[:16]
    meta = {"name": name, "pages": len(pages), "payload_bytes": len(payload),
            "payload_sha": sha,
            "chunks": [{"i": i, "len": len(c),
                        "sha": hashlib.sha256(c.encode()).hexdigest()[:12]}
                       for i, c in enumerate(chunks)]}
    open(f"{SHIP}/batch-{name}.json", "w").write(json.dumps(meta, indent=1))

    print(f"{name}: {len(pages)} pages")
    print(f"  full markup     {raw_total:>9,} bytes")
    print(f"  batch payload   {len(payload):>9,} bytes")
    print(f"  gz + base64     {len(b64):>9,} chars -> {len(chunks)} chunks")
    print(f"  payload sha     {sha}")
    for c in meta["chunks"]:
        print(f"    {c['i']}  {c['len']:>5}  {c['sha']}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "services")
