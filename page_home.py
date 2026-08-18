# BetterBicol home page, Elementor Canvas build.
# Output: one compact wpautop-safe HTML string for post_content, plus a standalone preview.
import os, re, json, sys
# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
import sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from data import REGION, PROVINCES, INDEPENDENT, SERVICES, GOVERNMENT, SOURCES
from assets import ICONS
import components as CMP
import hero_art as ART
import nav as NAVM
import chrome as CHROME

OUT = os.path.join(ROOT, "out")
os.makedirs(OUT, exist_ok=True)
LOGO_B64 = open(os.path.join(ROOT, "assets", "mark_b64.txt")).read().strip()
MARK   = '<span class="lgo" role="img" aria-label="BetterBicol"></span>'
MARK_F = '<span class="lgo" role="img" aria-label="BetterBicol"></span>'

def n(v): return f"{v:,}"

CSS = CMP.CSS + ART.CSS + NAVM.CSS + """
.bbz{display:none}
.bb .ix .ixh{display:flex;align-items:flex-start;gap:12px;justify-content:space-between}
.bb .ix h3{margin:0;font-family:var(--fh);font-size:1.08rem;font-weight:800;color:var(--d);letter-spacing:-.015em}
.bb .ix h3 a{color:var(--d)}
.bb .ixm{margin:7px 0 9px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.72rem;font-weight:700;letter-spacing:.05em;color:var(--a3)}
.bb .ix p:last-child{margin:0;font-size:.89rem;color:var(--ink2);line-height:1.55}
.bb .chip{flex:none;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.62rem;
font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:4px 9px;border-radius:99px;
border:1px solid currentColor;white-space:nowrap}
/* Chip colours are ink-on-tint, never white-on-saturated. White on the orange fill measures
   2.55:1 and fails AA, which the component library already recorded from SEC-48. */
.bb .chip.ok{color:#08519c;background:#eff3ff}
.bb .chip.wp{color:var(--a3);background:#fdf0e4}
.bb .chip.pl{color:#08519c;background:#eff3ff}
/* External links get a mark so leaving the site is never a surprise. Drawn with borders
   rather than an SVG so it costs 0 bytes of markup per link across ~20 footer links. */
.bb .ex::after{content:"";display:inline-block;width:7px;height:7px;margin-left:5px;
vertical-align:1px;border-top:1.6px solid currentColor;border-right:1.6px solid currentColor;
transform:rotate(45deg);opacity:.6}
.bb .ft .ex:hover::after{opacity:1}
.bb{--b:#08519c;--b2:#3182bd;--d:#0a3d75;--d2:#08519c;--a:#f0873a;--a2:#f9b884;--a3:#c4611f;
--srf:#08519c;--srf2:#0a3d75;--ink:#10233a;--ink2:#3c5473;--ink3:#6a83a3;--pg:#fff;--pg2:#eff3ff;--ln:#c6dbef;--r:14px;
--fh:'Plus Jakarta Sans',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;
--fb:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;
font-family:var(--fb);color:var(--ink);line-height:1.62;font-size:16.5px;-webkit-font-smoothing:antialiased}
.bb *,.bb *::before,.bb *::after{box-sizing:border-box}
.bb img,.bb svg{max-width:100%;display:block}
.bb a{color:var(--b);text-decoration:none}
.bb a:hover{text-decoration:underline}
.bb h1,.bb h2,.bb h3,.bb h4{font-family:var(--fh);line-height:1.2;margin:0 0 .5em;font-weight:800;letter-spacing:-.022em}
.bb h1{font-size:clamp(2rem,1.15rem+3vw,3.35rem)}
.bb h2{font-size:clamp(1.4rem,1.05rem+1.2vw,2rem)}
.bb h3{font-size:1.06rem;font-weight:700}
.bb p{margin:0 0 1em}
.bb :focus-visible{outline:3px solid var(--a);outline-offset:2px;border-radius:5px}
.bb .w{max-width:1536px;margin:0 auto;padding:0 28px}
.bb .sec{padding:58px 0}
.bb .alt{background:var(--pg2);border-top:1px solid var(--ln);border-bottom:1px solid var(--ln)}
.bb .sh{max-width:64ch;margin-bottom:28px}
.bb .sh p{color:var(--ink2);margin:0}
.bb .kick{font-family:var(--fb);text-transform:uppercase;letter-spacing:.15em;font-size:.72rem;font-weight:700;color:var(--a3);margin:0 0 10px}
.bb .g{display:grid;gap:16px}
.bb .g2{grid-template-columns:repeat(auto-fit,minmax(288px,1fr))}
.bb .g3{grid-template-columns:repeat(auto-fit,minmax(238px,1fr))}.bb .g4{grid-template-columns:repeat(auto-fit,minmax(238px,1fr))}
.bb .c{background:var(--pg);border:1px solid var(--ln);border-radius:var(--r);padding:22px;position:relative;transition:border-color .15s,box-shadow .15s,transform .15s}
.bb .c[data-href]{cursor:pointer}
.bb .c[data-href]:hover{border-color:var(--b2);box-shadow:0 8px 24px -10px rgba(10,50,32,.28);transform:translateY(-2px)}
.bb .c h3{margin:0 0 6px;color:var(--d)}
.bb .c h3 a{color:inherit}
.bb .c p{margin:0;font-size:.9rem;color:var(--ink2)}
.bb .c .m{display:block;margin-top:12px;font-size:.78rem;color:var(--ink3);font-weight:600}
.bb .ic{width:40px;height:40px;border-radius:11px;background:linear-gradient(140deg,#eff3ff,#c6dbef);color:var(--b);display:grid;place-items:center;margin-bottom:13px}
.bb .ic svg{width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:1.75;stroke-linecap:round;stroke-linejoin:round}
.bb .tp{background:var(--srf);color:#9ecae1;font-size:.78rem;padding:8px 0}
.bb .tp .w{display:flex;gap:8px 20px;flex-wrap:wrap;align-items:center;justify-content:space-between}
.bb .tp b{color:#fff;font-weight:700}
.bb .tp a{color:var(--a2);font-weight:600}
.bb .hd{background:rgba(255,255,255,.94);backdrop-filter:saturate(1.6) blur(9px);border-bottom:1px solid var(--ln);position:sticky;top:0;z-index:60}
.bb .hd .w{display:flex;align-items:center;gap:20px;min-height:72px;flex-wrap:wrap}
.bb .br{display:flex;align-items:center;gap:11px}
.bb .br:hover{text-decoration:none}
.bb .lgo{display:block;flex:none;background:url(data:image/png;base64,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) center/contain no-repeat}
.bb .br .lgo{width:46px;height:46px}
.bb .br b{font-family:var(--fh);font-size:1.2rem;font-weight:800;color:var(--d);letter-spacing:-.035em;display:block}
.bb .br b i{font-style:normal;color:var(--a3)}
.bb .br span{font-size:.63rem;font-weight:700;color:var(--ink3);letter-spacing:.13em;text-transform:uppercase}
.bb .hr{position:relative;background:linear-gradient(160deg,#3182bd 0%,#08519c 48%,#06376b 100%);color:#fff;overflow:hidden;padding:76px 0 0;min-height:min(80vh,690px);display:flex;align-items:flex-start}
.bb .hr .w{position:relative;z-index:4;max-width:1536px;width:100%}.bb .hr::before{content:"";position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(95deg,rgba(6,55,107,.72) 0%,rgba(6,55,107,.46) 34%,rgba(6,55,107,0) 60%)}.bb .hr .kick{color:var(--a2)}
.bb .scn{position:absolute;left:0;right:0;bottom:-1px;width:100%;height:auto;z-index:3;display:block;pointer-events:none}
.bb .scn .sn{animation:bbg 11s ease-in-out infinite alternate;transform-origin:1108px 150px}
@keyframes bbg{from{opacity:.68}to{opacity:1}}
@media(prefers-reduced-motion:reduce){.bb .scn .sn{animation:none;opacity:.9}}
.bb .hr h1{color:#fff;margin:0 0 16px;max-width:none;text-shadow:0 2px 18px rgba(6,32,20,.45);font-size:clamp(1.9rem,1rem+2.5vw,3rem);line-height:1.1}
.bb .hr h1 em{font-style:normal;color:var(--a2)}
.bb .hr .ld{font-size:1.13rem;color:#c6dbef;max-width:48ch;margin:0 0 26px}
.bb .btns{display:flex;gap:11px;flex-wrap:wrap;margin-bottom:44px}
.bb .bt{display:inline-block;padding:13px 24px;border-radius:calc(var(--r) - 4px);font-weight:700;font-size:.95rem;border:1.5px solid transparent}
.bb .bt.p{background:var(--a);color:#fff;box-shadow:0 6px 18px -6px rgba(224,122,63,.6)}
.bb .bt.p:hover{background:var(--a3);text-decoration:none}
.bb .bt.s{border-color:rgba(255,255,255,.4);color:#fff}
.bb .bt.s:hover{background:rgba(255,255,255,.12);text-decoration:none}
.bb .st{display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));gap:1px;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.2);border-radius:var(--r);overflow:hidden;position:relative;z-index:3;margin-bottom:180px;max-width:760px}
.bb .st div{background:rgba(8,45,28,.52);backdrop-filter:blur(3px);padding:15px 16px}
.bb .st b{font-family:var(--fh);display:block;font-size:1.5rem;font-weight:800;letter-spacing:-.03em;color:#fff}
.bb .st span{font-size:.71rem;color:#9ecae1;text-transform:uppercase;letter-spacing:.08em;font-weight:700}
.bb .pv{display:flex;align-items:flex-start;gap:14px}
.bb .pv .n{font-family:var(--fh);font-size:.74rem;font-weight:800;color:var(--a3);background:#fdf0e6;border-radius:7px;padding:6px 9px;flex:none;letter-spacing:.04em}
.bb .c dl{margin:14px 0 0;padding-top:13px;border-top:1px solid var(--ln);display:grid;grid-template-columns:auto 1fr;gap:6px 12px;font-size:.84rem;align-items:baseline}
.bb .c dt{color:var(--ink3);font-weight:600;white-space:nowrap}
.bb .c dd{margin:0;font-weight:700;color:var(--d);text-align:right}
.bb .lg{display:grid;grid-template-columns:repeat(auto-fill,minmax(178px,1fr));gap:9px;list-style:none;margin:0;padding:0}
.bb .lg a{display:flex;align-items:center;gap:7px;padding:12px 14px;background:var(--pg);border:1px solid var(--ln);border-radius:10px;font-size:.92rem;font-weight:600;color:var(--ink)}
.bb .lg a:hover{border-color:var(--b2);color:var(--b);text-decoration:none}
.bb .tg{font-size:.61rem;font-weight:800;text-transform:uppercase;letter-spacing:.06em;padding:3px 6px;border-radius:5px;background:#eff3ff;color:var(--b);margin-left:auto;flex:none}
.bb .tg.i{background:#fdf0e6;color:var(--a3)}
.bb .gap{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px;margin-top:26px}
.bb .gp{background:var(--pg);border:1px solid var(--ln);border-left:3px solid var(--a);border-radius:0 var(--r) var(--r) 0;padding:18px 20px}
.bb .gp b{font-family:var(--fh);display:block;color:var(--d);font-size:.99rem;margin-bottom:4px}
.bb .gp span{font-size:.87rem;color:var(--ink2)}
.bb .src{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(268px,1fr));gap:11px}
.bb .src li{background:var(--pg);border:1px solid var(--ln);border-radius:10px;padding:14px 16px;font-size:.87rem}
.bb .src a{font-weight:700;display:block;margin-bottom:2px}
.bb .src span{color:var(--ink3);font-size:.82rem}
.bb .cta{background:linear-gradient(140deg,var(--srf2),var(--srf));color:#fff;border-radius:var(--r);padding:44px;text-align:center}
.bb .cta h2{color:#fff;margin:0 0 12px}
.bb .cta p{color:#c6dbef;max-width:56ch;margin:0 auto 22px}
.bb .ft{background:var(--srf);color:#9ecae1;padding:52px 0 26px;font-size:.9rem}
.bb .ft h4{font-family:var(--fh);color:#fff;font-size:.74rem;text-transform:uppercase;letter-spacing:.12em;margin:0 0 14px}
.bb .ft a{color:#9ecae1}
.bb .ft a:hover{color:#fff}
.bb .ft ul{list-style:none;margin:0;padding:0}
.bb .ft li{margin-bottom:8px}
.bb .fband{display:flex;gap:40px;align-items:flex-start;justify-content:space-between;
flex-wrap:wrap;padding-bottom:30px;margin-bottom:34px;border-bottom:1px solid rgba(255,255,255,.14)}
.bb .fbrand{max-width:620px}
.bb .fbrand p{margin:0;font-size:.9rem;line-height:1.62}
.bb .fmeta{display:flex;flex-direction:column;align-items:flex-end;gap:14px;padding-top:4px}
.bb .fnet{font-weight:700;font-size:.87rem}
.bb .fcols{display:grid;grid-template-columns:repeat(6,1fr);gap:28px 0}
.bb .fcols>div{padding:0 18px;border-left:1px solid rgba(255,255,255,.13);min-width:0}
.bb .fcols>div:first-child{padding-left:0;border-left:0}
.bb .fcols a{font-size:.86rem}
.bb .fbl{display:flex;gap:16px;flex-wrap:wrap;align-items:center}
.bb .fbl i{font-style:normal;color:#6baed6}
.bb .fbl a{color:#9ecae1;font-weight:700}
.bb .fsoc{display:flex;gap:9px}
.bb .fsoc a{display:grid;place-items:center;width:34px;height:34px;border-radius:9px;
background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.14)}
.bb .fsoc a:hover{background:var(--a);border-color:var(--a)}
.bb .fsoc svg{width:17px;height:17px;fill:#c6dbef}
.bb .fsoc a:hover svg{fill:#2e1a1d}
.bb .tpl{display:flex;gap:14px;flex-wrap:wrap;align-items:center}
.bb .fb{display:flex;align-items:center;gap:11px;margin-bottom:14px}
.bb .fb .lgo{width:44px;height:44px}
.bb .fb b{font-family:var(--fh);font-size:1.14rem;font-weight:800;color:#fff;letter-spacing:-.035em}
.bb .fb b i{font-style:normal;color:var(--a2)}
.bb .fbt{border-top:1px solid rgba(255,255,255,.14);margin-top:38px;padding-top:22px;font-size:.81rem;color:#6baed6;display:flex;gap:14px;flex-wrap:wrap;justify-content:space-between}
.bb .dis{background:#fdf7f2;border:1px solid #f0dcc9;border-radius:var(--r);padding:16px 20px;font-size:.87rem;color:var(--ink2);margin-top:24px}
.bb .dis b{color:var(--a3)}
/* Column count steps down 6 to 3 to 2. The nth-child rule that kills the left border has
   to be restated at every step, and later steps must undo the earlier one, because these
   selectors are equal specificity and resolve purely by source order. */
@media(max-width:1180px){.bb .fcols{grid-template-columns:repeat(3,1fr)}
.bb .fcols>div{border-left:1px solid rgba(255,255,255,.13);padding-left:18px}
.bb .fcols>div:nth-child(3n+1){padding-left:0;border-left:0}}
@media(max-width:900px){.bb .fband{gap:26px}
.bb .fmeta{align-items:flex-start;flex-direction:row;flex-wrap:wrap;gap:18px;align-items:center}}
@media(max-width:640px){.bb .fcols{grid-template-columns:1fr 1fr;gap:26px 0}
.bb .fcols>div{border-left:1px solid rgba(255,255,255,.13);padding-left:16px}
.bb .fcols>div:nth-child(odd){padding-left:0;border-left:0}}
@media(max-width:760px){
.bb .hd .w{min-height:auto;padding:12px 20px}
.bb .hr{padding-top:44px}
.bb .st{margin-bottom:120px;max-width:none}
.bb .hr{min-height:0}
.bb .sec{padding:42px 0}
.bb .cta{padding:30px 22px}
.bb .c dl{grid-template-columns:auto 1fr}
}
.wp-block-post-content>*,.entry-content>*{max-width:none!important}
/* Wide-screen column pinning. Must stay LAST in this sheet: these selectors have the   same specificity as the auto-fit rules above, so source order is what decides the   winner. Placed mid-sheet, .bb .src lost to its own earlier definition and the   sources grid kept rendering 5+3.   Card counts here are fixed and known, so pin the columns rather than let auto-fit   guess and leave ragged last rows: 6 provinces 3+3, 12 services 4+4+4,   6 government 3+3, 8 sources 4+4. */@media(min-width:1280px){.bb .g2{grid-template-columns:repeat(3,1fr)}.bb .g3{grid-template-columns:repeat(3,1fr)}.bb .g4{grid-template-columns:repeat(4,1fr)}.bb .src{grid-template-columns:repeat(4,1fr)}}
"""

SCENE = (
 '<svg class="scn" viewBox="0 0 1440 460" preserveAspectRatio="xMidYMax meet" aria-hidden="true">'
 '<defs>'
 '<radialGradient id="bsun" cx=".4" cy=".36" r=".66">'
 '<stop offset="0" stop-color="#ffe6c4"/><stop offset=".5" stop-color="#f9b884"/>'
 '<stop offset="1" stop-color="#f0873a" stop-opacity="0"/></radialGradient>'
 '<linearGradient id="bmay" x1=".15" y1="0" x2=".9" y2=".95">'
 '<stop offset="0" stop-color="#6baed6"/><stop offset=".45" stop-color="#3182bd"/>'
 '<stop offset="1" stop-color="#08519c"/></linearGradient>'
 '</defs>'
 '<path d="M0 460v-58q146-34 282-12t242 22 240-28 252-8 240 34 184 10v40Z" fill="#08519c" opacity=".92"/>'
 '<path d="M0 460v-30q164-30 310-8t252 14 232-22 256-6 228 26 162 8v18Z" fill="#fff"/>'
 '</svg>')

def card_service(t, s, d, i):
    return (f'<div class="c" data-href="/services/{s}/"><div class="ic">'
            f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg></div>'
            f'<h3><a href="/services/{s}/">{t}</a></h3><p>{d}</p></div>')

def card_prov(p):
    ct = p["n_cities"]; c_lbl = "no cities" if ct == 0 else (f'{ct} city' if ct == 1 else f'{ct} cities')
    return (f'<div class="c" data-href="/{p["slug"]}/"><div class="pv">'
            f'<span class="n">{p["code"]}</span><div>'
            f'<h3><a href="/{p["slug"]}/">{p["name"]}</a></h3>'
            f'<p>{p["blurb"]}</p></div></div>'
            f'<dl><dt>Capital</dt><dd>{p["capital"]}</dd>'
            f'<dt>Population</dt><dd>{n(p["population"])}</dd>'
            f'<dt>LGUs</dt><dd>{c_lbl}, {p["n_munis"]} municipalities</dd>'
            f'<dt>Barangays</dt><dd>{n(p["barangays"])}</dd></dl></div>')

def card_gov(t, s, d):
    return (f'<div class="c" data-href="/{s}/"><h3><a href="/{s}/">{t}</a></h3><p>{d}</p></div>')

cities = []
for p in PROVINCES:
    for name, kind, site, note in p["lgus"]:
        if kind == "component-city":
            cities.append((name, f'/{p["slug"]}/{name.lower().replace(" ","-")}/', "City"))
cities.append(("Naga", "/naga/", "Independent"))

GAPS = [
 ("Masbate City and Sorsogon City", "Neither city has a website. Not stale, not broken. There is nothing to visit."),
 ("Albay province", "The provincial site is live but has posted nothing since January 2023."),
 ("Catanduanes province", "No news posted since December 2018, and no transparency section."),
 ("Tabaco City", "The city site runs on HTTP only. HTTPS redirects back to HTTP, so there is no working encryption."),
 ("Masbate province", "The provincial site sits on a web vendor's subdomain, not a government domain."),
 ("Naga City", "The exception. Publishes budgets, financial reports, procurement, ordinances and a People's Budget Portal."),
]

FAQ = [
 ("Is BetterBicol an official government website?",
  "No. BetterBicol is an independent, volunteer-run portal. It republishes information that Philippine government agencies already release publicly, and links every figure back to its original source. It is not affiliated with any local government unit."),
 ("Where does the data come from?",
  "From the Philippine Statistics Authority, the DILG Full Disclosure Policy Portal, the Bureau of Local Government Finance, the Department of Budget and Management, the Commission on Audit and the DTI Competitiveness Index, plus each LGU's own published records."),
 ("Which local governments does it cover?",
  "All 120 local government units in Region V: 6 provinces, 7 cities and 107 municipalities, across 3,471 barangays."),
 ("Can I help build it?",
  "Yes. BetterBicol is open source and part of the BetterGov.ph community. Contributors can add data for their own town, verify figures, or take on a section of the region."),
]

body = []
A = body.append

A('<div class="bb">')

# Top bar and header come from chrome.py, not from copies kept here. This page used to
# inline them, which is how the homepage ended up on a stale footer while the other four
# pages had the new one.
A(CHROME.TOPBAR)
A(CHROME.header())

# hero
A('<section class="hr"><div class="w">'
  '<p class="kick">Bicol Region · Region V</p>'
  '<h1>Every Bicol government,<br><em>in one place</em>.</h1>'
  '<p class="ld">Budgets, officials, ordinances and public services for all 120 local government '
  'units in Bicol. Gathered from official records, linked back to the source, and free to use.</p>'
  + CMP.BTN_PAIR + '</div>' + ART.ART + SCENE + '</section>')

# SEC-29 stat band, standalone section per the component note (~4.4:1, not an under-hero slot)
A('<section class="sec"><div class="w"><div class="sh">'
  '<p class="kick">Region V at a glance</p><h2>What Bicol actually is</h2>'
  '<p>Every figure here is drawn as the thing it counts, so the picture cannot overclaim.</p></div>'
  + CMP.SEC29 + '</div></section>')

# provinces
A('<section class="sec alt" id="provinces"><div class="w"><div class="sh">'
  '<p class="kick">Start here</p><h2>The six provinces of Bicol</h2>'
  '<p>Every city and municipality sits under its province, the way the Local Government Code '
  'organises them. Pick a province to see its towns.</p></div>'
  '<div class="g g2">' + "".join(card_prov(p) for p in PROVINCES) + '</div>'
  '<div class="dis"><b>One exception.</b> Naga is an independent component city. It is not under '
  'the supervision of Camarines Sur and its residents do not vote for provincial officials, so it is '
  'listed on its own rather than under the province. Camarines Sur\'s capital is Pili, not Naga, '
  'moved there by Republic Act 1336 in 1955.</div></div></section>')

# cities
A('<section class="sec" id="cities"><div class="w"><div class="sh">'
  '<p class="kick">Cities</p><h2>Bicol\'s seven cities</h2>'
  '<p>Six component cities and one independent component city.</p></div>'
  '<ul class="lg">' + "".join(
    f'<li><a href="{u}">{nm}<span class="tg{" i" if k=="Independent" else ""}">{k}</span></a></li>'
    for nm, u, k in cities) + '</ul></div></section>')

# services
A('<section class="sec alt" id="services"><div class="w"><div class="sh">'
  '<p class="kick">Public services</p><h2>What you came here to do</h2>'
  '<p>Requirements, fees and steps for the services local governments actually provide, '
  'written in plain language.</p></div>'
  '<div class="g g4">' + "".join(card_service(*s) for s in SERVICES) + '</div></div></section>')

# government
A('<section class="sec"><div class="w"><div class="sh">'
  '<p class="kick">Government</p><h2>Who governs, and how the money moves</h2>'
  '<p>Officials, departments, budgets, procurement and ordinances, per LGU, '
  'traced to the record that published them.</p></div>'
  '<div class="g g3">' + "".join(card_gov(*g) for g in GOVERNMENT) + '</div></div></section>')

# Section index. Every area of the site with an honest status chip against it.
# Marking what is not built yet is deliberate. A portal that links to seven empty sections
# reads as abandoned; one that says "in progress" against three of them reads as a project
# with a roadmap. The status strings are the only place this is tracked, so they have to be
# updated as pages land, not left to rot.
SECTIONS = [
    ("Flood control projects", "/projects/flood-control/", "866 projects · ₱49.61B",
     "Every project in the region, per province and per municipality, contractor named.", "wip"),
    ("Legazpi City", "/albay/legazpi/", "70 barangays",
     "Services, officials, budget and barangay index for the regional capital.", "wip"),
    ("Elected officials", "/albay/legazpi/officials/", "Mayor to barangay",
     "Who holds office right now, with a confidence badge on every name.", "wip"),
    ("Business directory", "/business/", "Free while we build",
     "Bicol businesses by category and municipality. No charge to list.", "wip"),
    ("Tourism", "/tourism/", "Mayon, festivals, food",
     "What to see, what to eat, and how to get around once you land.", "soon"),
    ("Sitemap", "/sitemap/", "Everything at once",
     "Every section and planned page on one screen.", "wip"),
]

CHIP = {"live": ("Live", "ok"), "wip": ("Building", "wp"), "soon": ("Planned", "pl")}

A('<section class="sec" id="sections"><div class="w"><div class="sh">'
  '<p class="kick">What is here</p><h2>The sections, and where each one stands</h2>'
  '<p>This portal is being built in the open. Rather than hide the half-finished parts, '
  'here is every section with an honest status against it.</p></div>'
  '<div class="g g3">' + "".join(
    f'<div class="c ix" data-href="{h}"><div class="ixh">'
    f'<h3><a href="{h}">{t}</a></h3>'
    f'<span class="chip {CHIP[st][1]}">{CHIP[st][0]}</span></div>'
    f'<p class="ixm">{meta}</p><p>{d}</p></div>'
    for t, h, meta, d, st in SECTIONS) + '</div></div></section>')

# sources
A('<section class="sec alt" id="sources"><div class="w"><div class="sh">'
  '<p class="kick">Provenance</p><h2>Where every number comes from</h2>'
  '<p>Nothing on this site is estimated and presented as fact. If a figure is here, '
  'it is because a government body published it, and the link goes back to them.</p></div>'
  '<ul class="src">' + "".join(
    f'<li><a href="{u}" rel="noopener nofollow">{t}</a><span>{d}</span></li>'
    for t, u, d in SOURCES) + '</ul></div></section>')

# cta
A('<section class="sec"><div class="w"><div class="cta">'
  '<h2>Know your town better than we do?</h2>'
  '<p>BetterBicol is open source and built by volunteers. Add your municipality, correct a figure, '
  'or take on a whole province. Bicolanos know Bicol best.</p>'
  '<a class="bt p" href="/about/">How to contribute</a></div></div></section>')

# footer, single definition in chrome.py
A(CHROME.footer())

A('</div>')

SCRIPT = ("document.querySelectorAll('.bb .c[data-href]').forEach(function(c){"
          "c.addEventListener('click',function(e){"
          "if(e.target.closest('a'))return;location.href=c.getAttribute('data-href')})})")

FONTS = ("@import url('https://fonts.googleapis.com/css2?"
         "family=Inter:wght@400;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap');")

LD = {"@context":"https://schema.org","@graph":[
 {"@type":"Organization","@id":"https://betterbicol.org/#org","name":"BetterBicol",
  "url":"https://betterbicol.org/","logo":"https://betterbicol.org/wp-content/uploads/2026/08/betterbicol-mark-256.png",
  "description":"An independent volunteer portal publishing government data for the 120 local government units of the Bicol Region, Philippines.",
  "areaServed":{"@type":"AdministrativeArea","name":"Bicol Region","alternateName":"Region V","addressCountry":"PH"}},
 {"@type":"WebSite","@id":"https://betterbicol.org/#site","url":"https://betterbicol.org/",
  "name":"BetterBicol","publisher":{"@id":"https://betterbicol.org/#org"},"inLanguage":"en-PH"},
 {"@type":"ItemList","name":"Provinces of the Bicol Region","numberOfItems":6,
  "itemListElement":[{"@type":"ListItem","position":i+1,"name":p["name"],
   "url":f'https://betterbicol.org/{p["slug"]}/'} for i,p in enumerate(PROVINCES)]},
 {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,
   "acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]}

# The trailing scripts are wrapped in a div, and that is not cosmetic. A bare <script> at
# the top level of post_content gets wrapped by wpautop in a <p>, and that paragraph's
# bottom margin rendered as a 14px white strip under the footer on live. Inside a block
# element wpautop leaves it alone. Scripts in a display:none container still execute.
page = ('<style>' + FONTS + CSS + '</style>' + "".join(body) + '<div class="bbz">'
        '<script type="application/ld+json">' + json.dumps(LD, separators=(",",":")) + '</script>'
        '<script>' + SCRIPT + '</script></div>')

# wpautop safety: collapse all newlines and runs of whitespace between tags.
compact = re.sub(r'\n+', '', page)
compact = re.sub(r'>\s{2,}<', '><', compact)
compact = re.sub(r'\s{2,}', ' ', compact)

assert '\n\n' not in compact, "double newline present, wpautop will inject <p>"
assert compact.count('<h1') == 1, "must be exactly one H1"
assert len(SCRIPT) < 1000, "script over 1000 chars, base64 it"
# Cost us a visible 14px white strip under the footer once. wpautop wraps a bare trailing
# script in a <p> and the paragraph margin renders.
assert not re.search(r'(</div>|</footer>)\s*<script', compact), \
    "trailing script sits at top level, wrap it in <div class=\"bbz\"> or wpautop adds a <p>"
for m in re.finditer(r'<a\b[^>]*>(.{0,400}?)</a>', compact, re.S):
    assert not re.search(r'<(div|section|ul|ol|p|h[1-6]|table|header|footer)\b', m.group(1)), \
        "anchor wraps a block element, wpautop will shred it"

open(f"{OUT}/home.postcontent.html","w").write(compact)
open(f"{OUT}/home.preview.html","w").write(
 '<!doctype html><html lang="en-PH"><head><meta charset="utf-8">'
 '<meta name="viewport" content="width=device-width,initial-scale=1">'
 '<title>Bicol Region LGU Directory | Budgets, Officials, Services</title>'
 '<meta name="description" content="Budgets, officials, ordinances and public services for all 120 '
 'local government units of the Bicol Region, each figure linked back to the PSA or DILG record.">'
 '<link rel="canonical" href="https://betterbicol.org/">'
 '</head><body style="margin:0">' + compact + '</body></html>')

print("post_content bytes:", len(compact))
print("gates: 1 H1 ok / no block-in-anchor ok / no double newline ok / script", len(SCRIPT), "chars ok")
print("cities:", len(cities), "| provinces:", len(PROVINCES), "| services:", len(SERVICES))
