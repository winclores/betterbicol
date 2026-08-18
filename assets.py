LOGO = '''<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="BetterBicol">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#12556f"/><stop offset="100%" stop-color="#072a3a"/>
    </linearGradient>
    <linearGradient id="cone" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f2a76b"/><stop offset="55%" stop-color="#e07a3f"/><stop offset="100%" stop-color="#a8492010"/>
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="14" fill="url(#sky)"/>
  <circle cx="45" cy="20" r="7" fill="#f2a76b" opacity=".85"/>
  <path d="M32 15c-.9 0-1.5.6-1.9 1.6L14 47.5c-.5 1 .2 2 1.3 2h33.4c1.1 0 1.8-1 1.3-2L33.9 16.6C33.5 15.6 32.9 15 32 15Z" fill="url(#cone)"/>
  <path d="M28.6 21.7h6.8l1.7 3.2h-10.2Z" fill="#072a3a" opacity=".22"/>
  <path d="M32 16.4c-1.6 2.6-3 5.6-4.4 9 1.6 1.2 3 1.8 4.4 1.8s2.8-.6 4.4-1.8c-1.4-3.4-2.8-6.4-4.4-9Z" fill="#fff" opacity=".28"/>
  <path d="M14.6 49.5h34.8" stroke="#f7f9fa" stroke-width="2.4" stroke-linecap="round" opacity=".55"/>
</svg>'''

MARK = '''<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">
  <rect width="64" height="64" rx="14" fill="#072a3a"/>
  <circle cx="45" cy="20" r="7" fill="#f2a76b" opacity=".85"/>
  <path d="M32 15c-.9 0-1.5.6-1.9 1.6L14 47.5c-.5 1 .2 2 1.3 2h33.4c1.1 0 1.8-1 1.3-2L33.9 16.6C33.5 15.6 32.9 15 32 15Z" fill="#e07a3f"/>
  <path d="M32 16.4c-1.6 2.6-3 5.6-4.4 9 1.6 1.2 3 1.8 4.4 1.8s2.8-.6 4.4-1.8c-1.4-3.4-2.8-6.4-4.4-9Z" fill="#fff" opacity=".3"/>
  <path d="M14.6 49.5h34.8" stroke="#f7f9fa" stroke-width="2.4" stroke-linecap="round" opacity=".55"/>
</svg>'''

ICONS = {
 "heart":'<path d="M12 21s-7-4.5-9.3-8.5C1 9.6 2.6 6 6 6c2 0 3.2 1.1 4 2.2C10.8 7.1 12 6 14 6c3.4 0 5 3.6 3.3 6.5C19 16.5 12 21 12 21Z"/>',
 "cap":'<path d="M12 3 2 8l10 5 10-5-10-5Z"/><path d="M6 11v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5"/>',
 "building":'<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M9 8h2M13 8h2M9 12h2M13 12h2M10 21v-4h4v4"/>',
 "users":'<circle cx="9" cy="8" r="3.2"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16.5 6.4a3.2 3.2 0 0 1 0 6.2M17.5 14.4A6.5 6.5 0 0 1 21.5 20"/>',
 "wheat":'<path d="M12 22V9"/><path d="M12 9c0-3 2-5 4.5-5.5C16 6 14.5 8.5 12 9Z"/><path d="M12 9C12 6 10 4 7.5 3.5 8 6 9.5 8.5 12 9Z"/><path d="M12 15c0-3 2-5 4.5-5.5C16 12 14.5 14.5 12 15Z"/><path d="M12 15c0-3-2-5-4.5-5.5C8 12 9.5 14.5 12 15Z"/>',
 "wrench":'<path d="M14.5 3.5a5 5 0 0 0-6.2 6.4L3 15.2V21h5.8l5.3-5.3a5 5 0 0 0 6.4-6.2l-3 3-2.9-.7-.7-2.9 3-3Z"/>',
 "trash":'<path d="M3 6h18M8 6V4h8v2M6 6l1 15h10l1-15"/><path d="M10 11v6M14 11v6"/>',
 "tree":'<path d="M12 2 5 12h4l-4 6h14l-4-6h4L12 2Z"/><path d="M12 18v4"/>',
 "shield":'<path d="M12 2 4 5.5V11c0 5.2 3.4 9.2 8 11 4.6-1.8 8-5.8 8-11V5.5L12 2Z"/><path d="m9 12 2 2 4-4"/>',
 "doc":'<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><path d="M14 2v6h6"/><path d="M9 13h6M9 17h6"/>',
 "coin":'<circle cx="12" cy="12" r="9"/><path d="M14.8 9.3a3 3 0 0 0-2.8-1.6c-1.6 0-2.6.9-2.6 2s.9 1.7 2.6 2 2.8.9 2.8 2.1-1.1 2.1-2.8 2.1a3 3 0 0 1-2.8-1.7"/><path d="M12 6v12"/>',
 "home":'<path d="M3 10.5 12 3l9 7.5"/><path d="M5.5 9.5V21h13V9.5"/><path d="M10 21v-6h4v6"/>',
 # Four added 2026-08-17 for the national-service categories. Same 24x24 grid, same
 # stroke-only construction, so they inherit the existing svg rules with no CSS change.
 "brief":'<rect x="2.5" y="7" width="19" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"/><path d="M2.5 12.5h19"/>',
 "card":'<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M2.5 10h19"/><path d="M6 14.5h4M14 14.5h4"/>',
 "plane":'<path d="M10.5 20.5 12 15l7.5-2.2a2 2 0 0 0-.6-3.9L14 9.4 12.6 3.7a1.4 1.4 0 0 0-2.6-.2L7.6 8.6 3.4 8a1.3 1.3 0 0 0-1 2.2l3.2 3.1-1.1 4.4 4-2 2 4.8Z"/>',
 "car":'<path d="M3 16.5h18v-4l-2-1-1.8-3.6A2 2 0 0 0 15.4 7H8.6a2 2 0 0 0-1.8 1.1L5 11.5l-2 1Z"/><path d="M5 16.5V19h2.5v-2.5M16.5 16.5V19H19v-2.5"/>',
}

CSS = ''':root{
  --p900:#072a3a; --p800:#0a394c; --p700:#0d4257; --p600:#12556f; --p500:#1b6d8c;
  --a600:#c2622c; --a500:#e07a3f; --a400:#f2a76b;
  --ink:#0f232c; --ink2:#40606e; --ink3:#6a8794;
  --bg:#ffffff; --bg2:#f4f7f8; --line:#dce6ea;
  --ok:#0f7a5a; --warn:#a8631a; --bad:#a83232;
  --wrap:1160px; --r:12px;
  --sans:"Inter",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:var(--sans);color:var(--ink);background:var(--bg);line-height:1.6;font-size:16.5px;-webkit-font-smoothing:antialiased}
img,svg{max-width:100%}
a{color:var(--p600);text-decoration:none}
a:hover{text-decoration:underline}
h1,h2,h3,h4{line-height:1.22;margin:0 0 .5em;font-weight:700;letter-spacing:-.018em}
h1{font-size:clamp(1.95rem,1.2rem+2.6vw,3.1rem)}
h2{font-size:clamp(1.35rem,1.05rem+1.05vw,1.85rem)}
h3{font-size:1.09rem}
p{margin:0 0 1em}
.wrap{max-width:var(--wrap);margin-inline:auto;padding-inline:20px}
.skip{position:absolute;left:-9999px;top:0;background:#fff;color:var(--p700);padding:12px 18px;z-index:100;border-radius:0 0 8px 0}
.skip:focus{left:0}
:focus-visible{outline:3px solid var(--a500);outline-offset:2px;border-radius:4px}

/* header */
.top{background:var(--p900);color:#cfe2e9;font-size:.79rem;padding:7px 0}
.top .wrap{display:flex;gap:14px;flex-wrap:wrap;align-items:center;justify-content:space-between}
.top a{color:#9fd3e6}
.hdr{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:0;z-index:50}
.hdr .wrap{display:flex;align-items:center;gap:22px;min-height:70px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:11px;font-weight:800;font-size:1.16rem;color:var(--p900);letter-spacing:-.03em}
.brand:hover{text-decoration:none}
.brand svg{width:36px;height:36px;flex:none;border-radius:9px}
.brand .sub{display:block;font-size:.63rem;font-weight:600;color:var(--ink3);letter-spacing:.1em;text-transform:uppercase;margin-top:1px}
nav.main{margin-left:auto}
nav.main ul{display:flex;gap:5px;list-style:none;margin:0;padding:0;flex-wrap:wrap}
nav.main a{display:block;padding:8px 13px;border-radius:8px;color:var(--ink2);font-weight:600;font-size:.9rem}
nav.main a:hover{background:var(--bg2);color:var(--p700);text-decoration:none}
nav.main a[aria-current]{background:var(--p600);color:#fff}

/* hero */
.hero{background:linear-gradient(150deg,var(--p600) 0%,var(--p800) 55%,var(--p900) 100%);color:#fff;padding:62px 0 66px;position:relative;overflow:hidden}
.hero::after{content:"";position:absolute;right:-90px;bottom:-130px;width:440px;height:440px;border-radius:50%;background:radial-gradient(circle,rgba(224,122,63,.28),transparent 66%)}
.hero .wrap{position:relative;z-index:1}
.eyebrow{text-transform:uppercase;letter-spacing:.15em;font-size:.72rem;font-weight:700;color:var(--a400);margin:0 0 12px}
.hero h1{margin:0 0 14px;color:#fff}
.hero .lede{font-size:1.11rem;max-width:60ch;color:#d3e6ee;margin:0}
.crumbs{font-size:.83rem;color:#a9cbd8;margin:0 0 18px}
.crumbs a{color:#cfe6ef}
.crumbs span{opacity:.5;padding:0 7px}

/* stat strip */
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(132px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:var(--r);overflow:hidden;margin:30px 0 0}
.stats div{background:#fff;padding:16px 18px}
.stats b{display:block;font-size:1.42rem;color:var(--p700);letter-spacing:-.03em}
.stats span{font-size:.76rem;color:var(--ink3);text-transform:uppercase;letter-spacing:.07em;font-weight:600}
.hero .stats{background:rgba(255,255,255,.14);border-color:rgba(255,255,255,.18)}
.hero .stats div{background:rgba(255,255,255,.07);backdrop-filter:blur(2px)}
.hero .stats b{color:#fff}
.hero .stats span{color:#b4d4e0}

section{padding:52px 0}
section.alt{background:var(--bg2);border-block:1px solid var(--line)}
.shead{max-width:66ch;margin-bottom:26px}
.shead p{color:var(--ink2);margin:0}

.grid{display:grid;gap:16px}
.g2{grid-template-columns:repeat(auto-fit,minmax(290px,1fr))}
.g3{grid-template-columns:repeat(auto-fit,minmax(255px,1fr))}
.g4{grid-template-columns:repeat(auto-fit,minmax(196px,1fr))}

.card{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:20px;display:block;color:inherit;transition:border-color .14s,box-shadow .14s,transform .14s}
a.card:hover{border-color:var(--p500);box-shadow:0 6px 20px -8px rgba(7,42,58,.26);text-decoration:none;transform:translateY(-1px)}
.card h3{margin:0 0 6px;color:var(--p700)}
.card p{margin:0;font-size:.9rem;color:var(--ink2)}
.card .meta{font-size:.77rem;color:var(--ink3);margin-top:9px;display:block}
.ico{width:38px;height:38px;border-radius:10px;background:var(--bg2);color:var(--p600);display:grid;place-items:center;margin-bottom:12px}
.ico svg{width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}

/* lgu list */
.lgus{display:grid;grid-template-columns:repeat(auto-fill,minmax(184px,1fr));gap:9px;list-style:none;padding:0;margin:0}
.lgus a{display:flex;align-items:center;gap:8px;padding:11px 13px;background:#fff;border:1px solid var(--line);border-radius:9px;font-size:.92rem;font-weight:600;color:var(--ink)}
.lgus a:hover{border-color:var(--p500);color:var(--p700);text-decoration:none}
.tag{font-size:.63rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;padding:2px 6px;border-radius:4px;background:var(--bg2);color:var(--ink3);margin-left:auto;flex:none}
.tag.city{background:#e3eff3;color:var(--p600)}
.tag.icc{background:#fdf0e4;color:var(--a600)}

.note{border-left:3px solid var(--a500);background:#fdf7f2;padding:14px 18px;border-radius:0 8px 8px 0;margin:22px 0;font-size:.93rem}
.note strong{color:var(--a600)}
.status{display:inline-flex;align-items:center;gap:6px;font-size:.82rem;font-weight:600;padding:4px 10px;border-radius:20px;background:var(--bg2);color:var(--ink2)}
.status::before{content:"";width:7px;height:7px;border-radius:50%;background:currentColor}
.status.ok{color:var(--ok);background:#e8f5f0}
.status.warn{color:var(--warn);background:#fdf3e6}
.status.bad{color:var(--bad);background:#fbebeb}

table{width:100%;border-collapse:collapse;font-size:.9rem;margin:0 0 1em}
th,td{text-align:left;padding:11px 13px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:.74rem;text-transform:uppercase;letter-spacing:.07em;color:var(--ink3);background:var(--bg2)}
tr:last-child td{border-bottom:0}

.src{font-size:.83rem;color:var(--ink3);border-top:1px solid var(--line);padding-top:16px;margin-top:30px}

/* footer */
footer{background:var(--p900);color:#b6d2dc;padding:48px 0 26px;font-size:.9rem;margin-top:0}
footer h4{color:#fff;font-size:.76rem;text-transform:uppercase;letter-spacing:.1em;margin:0 0 13px}
footer a{color:#b6d2dc}
footer a:hover{color:#fff}
footer ul{list-style:none;margin:0;padding:0}
footer li{margin-bottom:7px}
.fgrid{display:grid;grid-template-columns:1.5fr repeat(auto-fit,minmax(150px,1fr));gap:34px}
.fbrand{display:flex;align-items:center;gap:11px;font-weight:800;font-size:1.1rem;color:#fff;margin-bottom:12px}
.fbrand svg{width:34px;height:34px;border-radius:9px}
.fbot{border-top:1px solid rgba(255,255,255,.13);margin-top:34px;padding-top:20px;font-size:.81rem;color:#8fb4c1;display:flex;gap:16px;flex-wrap:wrap;justify-content:space-between}

@media(max-width:720px){
  .hdr .wrap{min-height:auto;padding-block:12px}
  nav.main{margin-left:0;width:100%}
  nav.main ul{gap:2px}
  nav.main a{padding:7px 10px;font-size:.85rem}
  .hero{padding:40px 0 44px}
  section{padding:38px 0}
}
@media print{.hdr,footer,.top{display:none}body{font-size:11pt}}
'''
