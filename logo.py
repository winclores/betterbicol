import os, subprocess, sys
# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
import sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
OUT = os.path.join(ROOT, "out", "assets")
os.makedirs(OUT, exist_ok=True)

# Mayon Volcano mark.
# The signature is the concave slope: the flank steepens toward the crater and flares at the base.
# Straight-sided triangles read as "generic mountain", so both flanks are quadratic curves whose
# control points sit inboard of the straight-line midpoint.
CONE = ('<path d="M32 11.4c-1.4 0-2.3 1-3 2.9'          # crater shoulder, left
        'Q25.6 25 13.6 47.2c-.7 1.3 0 2.4 1.5 2.4h33.8'  # left flank, concave
        'c1.5 0 2.2-1.1 1.5-2.4Q38.4 25 35 14.3'         # right flank, concave
        'c-.7-1.9-1.6-2.9-3-2.9Z" fill="{f}"/>')

CAP = ('<path d="M32 12.6c-.7 0-1.1.5-1.5 1.7l-1.9 5.6'
       'c1.1.6 2.3.9 3.4.9s2.3-.3 3.4-.9l-1.9-5.6'
       'c-.4-1.2-.8-1.7-1.5-1.7Z" fill="#fff" opacity=".36"/>')

RIDGE = ('<path d="M19.4 42.8q4.3-2.4 8.5 0t8.5 0 8.5 0" stroke="#5a2408" stroke-width="1.4" '
         'fill="none" opacity=".18" stroke-linecap="round"/>')

BASE = '<path d="M14.6 49.5h34.8" stroke="#eff3ff" stroke-width="2.6" stroke-linecap="round" opacity=".62"/>'
SUN  = '<circle cx="46.2" cy="19.6" r="6.2" fill="#f6b47c" opacity=".92"/>'

GRADS = ('<defs>'
 '<linearGradient id="bbSky" x1="0" y1="0" x2="0" y2="1">'
 '<stop offset="0" stop-color="#08519c"/><stop offset="1" stop-color="#08519c"/></linearGradient>'
 '<linearGradient id="bbCone" x1=".15" y1="0" x2=".9" y2="1">'
 '<stop offset="0" stop-color="#f8bd88"/><stop offset=".48" stop-color="#e07a3f"/>'
 '<stop offset="1" stop-color="#a94d1a"/></linearGradient>'
 '</defs>')

SCENE = SUN + CONE.format(f="url(#bbCone)") + CAP + RIDGE + BASE
PLATE = '<rect width="64" height="64" rx="15" fill="url(#bbSky)"/>'

LOGO_FULL = (
 '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 246 64" role="img" aria-label="BetterBicol">'
 + GRADS + PLATE + SCENE +
 '<text x="78" y="31" font-family="Plus Jakarta Sans,Inter,Segoe UI,sans-serif" font-size="22" '
 'font-weight="800" fill="#08519c" letter-spacing="-1">Better<tspan fill="#c2622c">Bicol</tspan></text>'
 '<text x="79" y="46.5" font-family="Inter,Segoe UI,sans-serif" font-size="8.2" font-weight="600" '
 'fill="#3182bd" letter-spacing="2.4">REGION V · PHILIPPINES</text>'
 '</svg>')

MARK   = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="BetterBicol">' + GRADS + PLATE + SCENE + '</svg>'
MARK_T = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="BetterBicol">'
          + GRADS + SUN + CONE.format(f="url(#bbCone)") + CAP + RIDGE
          + BASE.replace('#eff3ff', '#08519c') + '</svg>')

open(f"{OUT}/betterbicol-logo.svg","w").write(LOGO_FULL)
open(f"{OUT}/betterbicol-mark.svg","w").write(MARK)
open(f"{OUT}/betterbicol-mark-transparent.svg","w").write(MARK_T)

try:
    import cairosvg
except ImportError:
    subprocess.run([sys.executable,"-m","pip","install","-q","cairosvg","--break-system-packages"],check=False)
    import cairosvg

for s in (512,192,180,32):
    cairosvg.svg2png(bytestring=MARK.encode(), write_to=f"{OUT}/icon-{s}.png",
                     output_width=s, output_height=s, background_color=None)
cairosvg.svg2png(bytestring=LOGO_FULL.encode(), write_to=f"{OUT}/betterbicol-logo.png",
                 output_width=738, output_height=192, background_color=None)
cairosvg.svg2png(bytestring=MARK.encode(), write_to=f"{OUT}/preview-mark-256.png",
                 output_width=256, output_height=256, background_color=None)
print(sorted(os.listdir(OUT)))
