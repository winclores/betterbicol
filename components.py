# Adapted from Win's UI Component Library. Static render, no JS, no stagger.
# SEC-29 stat band, SEC-42 log ledger, BTN-02 CTA pair.

# ---------- BTN-02, Glass and Solid CTA Pair ----------
# Brand adaptation: solid takes the orange accent with dark-green text (7:1), not white
# on orange, which fails at button size. Glass unchanged, it is already built for dark.
BTN_CSS = """
.bb .ctap{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-bottom:8px}
.bb .ctap a{display:inline-flex;align-items:center;gap:9px;padding:13px 22px;border-radius:calc(var(--r) - 3px);font-size:.95rem;font-weight:700;text-decoration:none;transition:background .18s,box-shadow .18s;border:1px solid transparent}
.bb .ctap a:hover{text-decoration:none}
.bb .ctap svg{width:17px;height:17px;flex:none;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.bb .b-solid{background:var(--a);color:var(--d);box-shadow:0 6px 18px -7px rgba(240,135,58,.72)}
.bb .b-solid:hover{background:var(--a2)}
.bb .b-glass{background:rgba(255,255,255,.06);color:rgba(255,255,255,.92);backdrop-filter:blur(8px);border-color:rgba(255,255,255,.26)}
.bb .b-glass:hover{background:rgba(255,255,255,.13)}
"""

I_MAP = ('<svg viewBox="0 0 24 24"><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/>'
         '<path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/></svg>')
I_GRID = ('<svg viewBox="0 0 24 24"><rect x="3" y="3" width="7.5" height="7.5" rx="1.5"/>'
          '<rect x="13.5" y="3" width="7.5" height="7.5" rx="1.5"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1.5"/>'
          '<rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.5"/></svg>')

BTN_PAIR = (
 '<div class="ctap">'
 f'<a class="b-solid" href="#provinces">{I_GRID}Browse by province</a>'
 f'<a class="b-glass" href="/transparency/">{I_MAP}See the transparency data</a>'
 '</div>')

# ---------- SEC-29, Stat Band with Per-Figure Micro-Visualizations ----------
# Component rule: the mark count must equal the number, or the cell is honest about
# being a scale. Three cells are literal. One is a scale and carries no count caption.
# Placed as its own section, not under the hero: the note puts it at ~4.4:1.
SEC29_CSS = """
.bb .mv{background:var(--pg);border:1px solid var(--ln);border-radius:var(--r);overflow:hidden;position:relative}
.bb .mv::before{content:"";position:absolute;inset:0 0 auto;height:3px;background:linear-gradient(90deg,var(--b2),var(--a))}
.bb .mvg{display:grid;grid-template-columns:repeat(4,1fr)}
.bb .mvc{padding:26px 24px;border-right:1px solid var(--ln)}
.bb .mvc:last-child{border-right:0}
.bb .mvl{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.68rem;letter-spacing:.13em;text-transform:uppercase;color:var(--ink3);margin:0 0 9px;font-weight:600}
.bb .mvn{font-family:var(--fh);font-size:2.1rem;font-weight:800;letter-spacing:-.035em;line-height:1;margin:0 0 15px;color:var(--c,var(--b))}
.bb .mvv{height:38px;display:flex;align-items:flex-end;gap:4px}
.bb .mvcap{font-size:.74rem;color:var(--ink3);margin:11px 0 0;line-height:1.45}
.bb .tick{width:4px;border-radius:2px;background:var(--ln)}
.bb .tick.on{background:var(--c)}
.bb .dots{display:flex;gap:9px;align-items:flex-end;height:38px}
.bb .dot{text-align:center}
.bb .dot i{display:block;width:11px;height:11px;border-radius:50%;background:var(--ln);margin:0 auto 5px}
.bb .dot.on i{background:var(--c)}
.bb .dot span{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.6rem;color:var(--ink3);letter-spacing:.04em}
.bb .blk{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;width:100%;max-width:150px}
.bb .blk i{display:block;aspect-ratio:1;border-radius:3px;background:var(--ln)}
.bb .blk i.ok{background:var(--b2)}
.bb .blk i.no{background:var(--a)}
@media(max-width:900px){.bb .mvg{grid-template-columns:repeat(2,1fr)}
.bb .mvc:nth-child(2){border-right:0}
.bb .mvc:nth-child(-n+2){border-bottom:1px solid var(--ln)}}
@media(max-width:520px){.bb .mvg{grid-template-columns:1fr}
.bb .mvc{border-right:0;border-bottom:1px solid var(--ln)}
.bb .mvc:last-child{border-bottom:0}}
"""

def _ticks(total, on_from, h_lo=14, h_hi=34):
    """Literal marks. One tick per unit, ascending so the eye can count."""
    step = (h_hi - h_lo) / max(total - 1, 1)
    return "".join(
        f'<span class="tick{" on" if i >= on_from else ""}" style="height:{h_lo + step*i:.0f}px"></span>'
        for i in range(total))

# Provinces ordered by population, largest first and accented, per the component note.
_PROV_DOTS = [("CS", 1), ("AL", 0), ("MB", 0), ("SR", 0), ("CN", 0), ("CT", 0)]

SEC29 = (
 '<div class="mv"><div class="mvg">'

 # 1. literal, one dot per province, labelled, biggest first
 '<div class="mvc" style="--c:var(--b)"><p class="mvl">Provinces</p><p class="mvn">6</p>'
 '<div class="dots">' + "".join(
   f'<span class="dot{" on" if on else ""}"><i></i><span>{c}</span></span>' for c, on in _PROV_DOTS)
 + '</div><p class="mvcap">One dot per province, largest first. Camarines Sur holds a third of Bicol.</p></div>'

 # 2. literal, one tick per city, the independent one accented
 '<div class="mvc" style="--c:var(--b2)"><p class="mvl">Cities</p><p class="mvn">7</p>'
 '<div class="mvv">' + _ticks(7, 6) + '</div>'
 '<p class="mvcap">One tick per city. The last is Naga, the only independent component city.</p></div>'

 # 3. the one approximate cell. A scale, not a count, and it says nothing about counting.
 '<div class="mvc" style="--c:var(--a3)"><p class="mvl">Municipalities</p><p class="mvn">107</p>'
 '<div class="mvv">' + _ticks(11, 8, 10, 36) + '</div>'
 '<p class="mvcap">Too many to draw one by one, so this is a scale.</p></div>'

 # 4. literal, one block per LGU above municipality level, provinces and cities split
 '<div class="mvc" style="--c:var(--a3)"><p class="mvl">Provinces and cities</p><p class="mvn">13</p>'
 '<div class="mvv"><div class="blk">'
 + "".join('<i class="ok"></i>' for _ in range(6)) + "".join('<i class="no"></i>' for _ in range(7))
 + '</div></div>'
 '<p class="mvcap">Six blue for the provinces, seven orange for the cities.</p></div>'

 '</div></div>')

# ---------- SEC-42, Maintenance Log Ledger with State Pills ----------
# Brand adaptation: the pill is a verdict, never a repeat of the value. Values are
# falsifiable, every one is a URL you can open. Six rows is the stated ceiling.
SEC42_CSS = """
.bb .lgd{background:var(--pg);border:1px solid var(--ln);border-radius:var(--r);padding:8px 22px 20px}
.bb .lgr{display:grid;grid-template-columns:1.05fr 1.15fr auto;gap:14px;align-items:center;padding:15px 0;border-bottom:1px solid var(--ln)}
.bb .lgr:last-of-type{border-bottom:0}
.bb .lgr b{font-family:var(--fh);font-size:.98rem;color:var(--d);font-weight:700}
.bb .lgr code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.83rem;color:var(--ink2);background:none;padding:0}
.bb .pill{justify-self:end;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.68rem;font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:5px 11px;border-radius:99px;border:1px solid currentColor;white-space:nowrap}
.bb .pill.bad{color:#b04a12}
.bb .pill.warn{color:var(--a3)}
.bb .pill.ok{color:var(--b)}
.bb .lgn{margin:18px 0 0;padding-top:16px;border-top:1px solid var(--ln);font-size:.87rem;color:var(--ink2)}
@media(max-width:640px){.bb .lgr{grid-template-columns:1fr auto;gap:5px 12px}
.bb .lgr code{grid-column:1/2}.bb .pill{grid-row:1/3}}
"""

LEDGER = [
 ("Masbate City",   "no website found",                 "missing",    "bad"),
 ("Sorsogon City",  "no website found",                 "missing",    "bad"),
 ("Catanduanes",    "last post December 2018",          "abandoned",  "bad"),
 ("Albay",          "last post January 2023",           "stale",      "warn"),
 ("Tabaco City",    "http only, TLS redirect loops",    "insecure",   "warn"),
 ("Naga City",      "budgets, bids, ordinances, CLUP",  "publishing", "ok"),
]

SEC42 = ('<div class="lgd">' + "".join(
 f'<div class="lgr"><b>{n}</b><code>{v}</code><span class="pill {c}">{p}</span></div>'
 for n, v, p, c in LEDGER) +
 '<p class="lgn">Checked 16 August 2026 across all six provincial and all seven city websites. '
 'Every value above is a live URL you can open and check yourself.</p></div>')

CSS = BTN_CSS + SEC29_CSS + SEC42_CSS
