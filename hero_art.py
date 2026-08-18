import os
# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
import sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
# Hero image slot.
#
# Why the earlier passes had seams: I painted a flat-colour wave and a flat-colour fade on
# top of a hero that is a *gradient*. At any given x the green behind is slightly different,
# so both overlays showed up as rectangular patches with hard vertical edges.
#
# Fix: no painted overlay. The image masks itself, so the hero gradient shows through
# untouched and there is nothing left to mismatch.
#
# The artwork is shown whole (contain, not cropped). The wave eats only its left edge, and
# a short top ramp keeps the sky from ending on a hard horizontal line.

IMG_URL = "data:image/webp;base64," + open(os.path.join(ROOT, "assets", "hero_b64.txt")).read().strip()

# Layer 1: wave-edged shape with a left-to-right black-to-white ramp. Black hides, white
# shows, so the artwork dissolves along the curve. The curve sits near the left edge now,
# so the composition stays intact instead of being cropped into.
_WAVE = (
 "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 1000' preserveAspectRatio='none'>"
 "<defs><linearGradient id='g' x1='0.14' y1='0' x2='0.52' y2='0'>"
 "<stop offset='0' stop-color='%23000000'/><stop offset='0.30' stop-color='%23484848'/>"
 "<stop offset='0.66' stop-color='%23bcbcbc'/>"
 "<stop offset='1' stop-color='%23ffffff'/></linearGradient></defs>"
 "<path d='M134 0C82 110 180 202 110 320 46 430 158 512 88 632 26 744 148 830 112 1000"
 "L400 1000L400 0Z' fill='url(%23g)'/></svg>")
WAVE = f'url("data:image/svg+xml,{_WAVE}")'

# Layer 2: short top ramp so the sky fades in rather than starting on a hard edge.
TOPFADE = "linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,.55) 7%,#000 17%)"

CSS = """
.bb .art{position:absolute;right:0;bottom:0;top:0;width:min(70%,1030px);z-index:1;pointer-events:none;
background-image:url(HERO_IMG);background-size:contain;background-position:right bottom;background-repeat:no-repeat;
-webkit-mask-image:WAVEURL,TOPFADEG;mask-image:WAVEURL,TOPFADEG;
-webkit-mask-size:100% 100%,100% 100%;mask-size:100% 100%,100% 100%;
-webkit-mask-repeat:no-repeat,no-repeat;mask-repeat:no-repeat,no-repeat;
-webkit-mask-composite:source-in;mask-composite:intersect}
/* bottom softening only, in the hero gradient's own end colour so it cannot band */
.bb .art::after{content:"";position:absolute;inset:auto 0 0 0;height:26%;
background:linear-gradient(0deg,#06376b 0%,rgba(6,55,107,.42) 46%,rgba(6,55,107,0) 100%)}
@media(max-width:1080px){
.bb .art{width:100%;opacity:.32;background-position:center bottom;
-webkit-mask-image:linear-gradient(180deg,rgba(0,0,0,.15),#000 55%);mask-image:linear-gradient(180deg,rgba(0,0,0,.15),#000 55%);
-webkit-mask-size:auto;mask-size:auto;-webkit-mask-composite:source-over;mask-composite:add}
.bb .art::after{height:58%}
}
@media(max-width:620px){.bb .art{opacity:.22}}
""".replace("HERO_IMG", IMG_URL).replace("WAVEURL", WAVE).replace("TOPFADEG", TOPFADE)

ART = '<div class="art" role="img" aria-label="Mayon Volcano rising behind a municipal hall"></div>'
