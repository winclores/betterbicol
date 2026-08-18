"""Build every page, strip the shared stylesheet, emit transfer-ready payloads.

The bottleneck in this project has never been writing pages. It is getting bytes from here
into WordPress: they travel through tool calls, hand-transcribed, and two of six chunks
arrived corrupted on the last two deploys. Cutting bytes is the whole game.

Where the bytes go
------------------
    full page with inline CSS      ~60,000  ->  19,000 b64  ->  6 chunks
    body only, CSS served sitewide ~20,000  ->   6,000 b64  ->  2 chunks

The shared sheet moves to the bb-shared-css mu-plugin, which reads it out of page 9. After
that every page is body markup plus its own small page_css, and a deploy is two chunks.

Every payload carries its own SHA-256, and every chunk carries one too, so a flipped
character fails loudly at the chunk instead of silently corrupting a live page.

Run:
    python3 operations/pipeline.py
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
os.makedirs(SHIP, exist_ok=True)

UPLOADS = "/wp-content/uploads/2026/08"
IMG = {"webp": f"{UPLOADS}/mayon-volcano.webp", "png": f"{UPLOADS}/betterbicol-mark-256.png"}

# slug -> (build module, page title for WP, the postcontent filename)
# Home is deliberately absent. It is the CSS source page and is deployed by hand, because
# overwriting it wrong takes the whole site's styling down with it.
PAGES = [
    ("report",            "page_report",      "report"),
    ("albay/tabaco",      "page_tabaco",      "tabaco"),
    ("about-bicol",       "page_about_bicol", "about-bicol"),
    ("history",           "page_history",     "history"),
    ("lgus",              "page_provinces",   "lgus"),
    ("albay",             "page_provinces",   "prov-albay"),
    ("camarines-norte",   "page_provinces",   "prov-camarines-norte"),
    ("camarines-sur",     "page_provinces",   "prov-camarines-sur"),
    ("catanduanes",       "page_provinces",   "prov-catanduanes"),
    ("masbate",           "page_provinces",   "prov-masbate"),
    ("sorsogon",          "page_provinces",   "prov-sorsogon"),
    ("sitemap",           "preview_sitemap",  "sitemap"),
    ("business",          "page_business",    "business"),
    ("albay/legazpi",     "page_legazpi",     "legazpi"),
    ("albay/legazpi/officials", "page_officials", "legazpi-officials"),
]

CHUNK = 3000


def externalise(html):
    """Swap inlined base64 images for their uploaded URLs, then run the deploy gates."""
    html = re.sub(r"data:image/([a-z+]+);base64,[A-Za-z0-9+/=]+",
                  lambda m: IMG[m.group(1)], html)
    assert "base64," not in html, "an image did not get externalised"
    assert "\n\n" not in html, "double newline present, wpautop will inject <p>"
    assert html.count("<h1") == 1, f"expected one H1, found {html.count('<h1')}"
    assert not re.search(r"(</div>|</footer>)\s*<script", html), \
        "trailing script at top level, wpautop will wrap it in a <p>"
    for m in re.finditer(r"<a\b[^>]*>(.{0,400}?)</a>", html, re.S):
        assert not re.search(r"<(div|section|ul|ol|p|h[1-6]|table|header|footer)\b", m.group(1)), \
            f"block element inside an anchor: {m.group(0)[:110]}"
    return html


def split_css(html):
    """Return (shared_css, remainder) where remainder is the page minus its <style> block.

    The style block holds FONTS + shared CSS + EXTRA_CSS + page_css concatenated. Only the
    shared part moves to the mu-plugin; a page's own page_css has to travel with the page or
    it would leak onto every other page. So the remainder keeps a slim <style> carrying just
    the page-specific rules, and the shared bulk is dropped.
    """
    m = re.search(r"<style>(.*?)</style>", html, re.S)
    assert m, "no <style> block found"
    sheet = m.group(1)
    body = html[m.end():]
    return sheet, body


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


def main():
    import page_home as HOME  # noqa: F401  (imported for its side effect: builds home)
    import shell as S

    shared = None
    manifest = []

    for slug, module, filename in PAGES:
        __import__(module)
        raw = open(f"{OUT}/{filename}.postcontent.html").read()
        page = externalise(raw)
        sheet, body = split_css(page)

        # Everything up to and including the shared sheet is identical across pages. Find it
        # once, then every later page's page_css is whatever trails it.
        if shared is None:
            home = externalise(open(f"{OUT}/home.postcontent.html").read())
            shared, _ = split_css(home)
            # Home has no EXTRA_CSS or page_css, so its whole sheet is the shared part.
            open(f"{SHIP}/shared.css", "w").write(shared)

        assert sheet.startswith(shared), \
            f"{slug}: sheet does not start with the shared block, ordering changed in shell.py"
        page_css = sheet[len(shared):]

        # Chrome swap. The top bar, header and footer are identical on every page and run
        # about 14KB together. They move to the mu-plugin as shortcodes, which shrinks the
        # payload and, more usefully, means a menu change no longer requires redeploying
        # every page: edit page 9 and every page picks the new nav up on next request.
        body, n_top = re.subn(r'<div class="tp">.*?</header>', '[bb_top]', body, flags=re.S)
        body, n_ft = re.subn(r'<footer class="ft">.*?</footer>', '[bb_foot]', body, flags=re.S)
        assert n_top == 1, f"{slug}: expected one header block, found {n_top}"
        assert n_ft == 1, f"{slug}: expected one footer block, found {n_ft}"
        # A shortcode alone between block tags is fine; on its own line wpautop wraps it in
        # a <p>. Our markup is already newline-free, this asserts it stays that way.
        assert "\n[bb_" not in body and "[bb_top]\n" not in body, "shortcode on its own line"

        payload = (f"<style>{page_css}</style>{body}") if page_css.strip() else body
        b64 = base64.b64encode(gzip.compress(payload.encode(), 9)).decode()
        chunks = [b64[i:i + CHUNK] for i in range(0, len(b64), CHUNK)]

        for i, c in enumerate(chunks):
            open(f"{SHIP}/{filename}.{i}.txt", "w").write(c)

        manifest.append({
            "slug": slug,
            "file": filename,
            "full_bytes": len(page),
            "payload_bytes": len(payload),
            "saved_pct": round(100 * (1 - len(payload) / len(page))),
            "payload_sha": sha(payload)[:16],
            "chunks": [{"i": i, "len": len(c), "sha": sha(c)[:12]} for i, c in enumerate(chunks)],
        })

    open(f"{SHIP}/manifest.json", "w").write(json.dumps(manifest, indent=1))

    print(f"shared sheet   {len(shared):>7,} bytes   sha {sha(shared)[:16]}   -> mu-plugin\n")
    print(f"{'slug':28} {'was':>8} {'now':>8} {'saved':>6} {'chunks':>7}")
    for m in manifest:
        print(f"{m['slug']:28} {m['full_bytes']:>8,} {m['payload_bytes']:>8,} "
              f"{m['saved_pct']:>5}% {len(m['chunks']):>7}")
    tot_was = sum(m["full_bytes"] for m in manifest)
    tot_now = sum(m["payload_bytes"] for m in manifest)
    print(f"\n{'total':28} {tot_was:>8,} {tot_now:>8,} "
          f"{round(100 * (1 - tot_now / tot_was)):>5}%")


if __name__ == "__main__":
    main()
