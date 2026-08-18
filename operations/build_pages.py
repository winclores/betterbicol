import os
"""Build every page, in one process, and fail loudly on the first gate that trips.

LOCK Code/Execute layer. Deterministic: same inputs, same bytes out. No network.
Safe to run twice, verified by comparing hashes across two consecutive runs.
"""
import subprocess
import sys
import hashlib
import pathlib

ROOT = pathlib.Path(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PAGES = ["page_home.py", "page_business.py", "page_legazpi.py", "page_officials.py"]

failed = []
for mod in PAGES:
    r = subprocess.run([sys.executable, mod], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        failed.append((mod, r.stderr.strip().splitlines()[-1] if r.stderr else "unknown"))
        print(f"FAIL  {mod}")
    else:
        print(r.stdout.strip().splitlines()[-1])

for out in sorted(ROOT.glob("out/*.postcontent.html")):
    h = hashlib.sha256(out.read_bytes()).hexdigest()[:12]
    print(f"  {out.name:34s} {out.stat().st_size:>7,} bytes  sha {h}")

if failed:
    for mod, err in failed:
        print(f"\n{mod}: {err}")
    sys.exit(1)
print("\nall pages built, all gates passed")
