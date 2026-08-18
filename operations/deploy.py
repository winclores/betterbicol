import os
# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
import sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
"""Turn the local build into the exact bytes that live in WordPress post_content.

Run order:
    python3 page_home.py     # writes out/home.postcontent.html and out/home.preview.html
    python3 deploy.py        # writes out/home.deploy.html and deploy_gz.txt

The only transform is swapping the inlined base64 images for their uploaded URLs.
Everything else is byte-for-byte what page_home.py emitted.

Two rules that cost us a desync once, so they are written down here:

  1. CSS background refs use ROOT-RELATIVE paths. Absolute URLs work, but they pin the
     markup to one hostname, which breaks the moment the page is copied to staging or the
     domain changes. Live has always been relative; the local build briefly was not, and
     the two files drifted by exactly 46 bytes (2 refs x len("https://betterbicol.org")).

  2. The JSON-LD logo stays ABSOLUTE. schema.org will not accept a relative URL there.
     That one lives as a literal in page_home.py, not in the map below.

After running, out/home.deploy.html should hash identically to page 9's content.raw.
If it does not, something was hand-patched on live and never folded back into the source.
Fold it back rather than overwriting, or the fix gets silently reverted on the next push.
"""
import re
import gzip
import base64
import hashlib

SRC = os.path.join(ROOT, "out", "home.postcontent.html")
OUT = os.path.join(ROOT, "out", "home.deploy.html")
GZ = os.path.join(ROOT, "deploy_gz.txt")

UPLOADS = "/wp-content/uploads/2026/08"
MAP = {
    "webp": f"{UPLOADS}/mayon-volcano.webp",
    "png": f"{UPLOADS}/betterbicol-mark-256.png",
}

s = open(SRC).read()
s = re.sub(r"data:image/([a-z+]+);base64,[A-Za-z0-9+/=]+", lambda m: MAP[m.group(1)], s)

# Gates. These are the wpautop and Elementor Canvas rules from the win-web-design
# gotcha list. Failing any of them means the page renders wrong once WordPress
# filters it, so fail here rather than after a deploy.
assert "base64," not in s, "an image did not get externalised"
assert "\n\n" not in s, "double newline present, wpautop will inject <p>"
assert s.count("<h1") == 1, f"expected exactly one H1, found {s.count('<h1')}"
for m in re.finditer(r"<a\b[^>]*>(.{0,400}?)</a>", s, re.S):
    assert not re.search(
        r"<(div|section|ul|ol|p|h[1-6]|table|header|footer)\b", m.group(1)
    ), f"block element inside an anchor: {m.group(0)[:120]}"

# newline="" so Python never rewrites line endings. The hash has to match what the
# REST API returns, and that comparison is byte-exact.
open(OUT, "w", newline="").write(s)

b64 = base64.b64encode(gzip.compress(s.encode(), 9)).decode()
open(GZ, "w").write(b64)

print(f"deploy   {len(s):,} bytes  sha {hashlib.sha256(s.encode()).hexdigest()[:16]}")
print(f"gz b64   {len(b64):,} chars")
print("uploads ", sorted(set(re.findall(r"[^\"'( ]*wp-content/uploads/[^\"') ]*", s))))
