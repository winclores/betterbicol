"""The stylesheet for every elected-officials page, in one place.

It was declared inside page_officials.py, which builds exactly one page, /albay/legazpi/officials/.
The moment a second LGU got an officials page that file stopped being the right home for it:
importing page_officials.py to reach the CSS would have rebuilt Legazpi as a side effect, and
copying the CSS would have produced two stylesheets that drift.

So it lives here and both pages import it. The confidence-key classes (.k-confirmed,
.k-partial, .k-empty) are the load-bearing part: they are how a sourced name is told apart
from an unsourced one on the page, and they must look identical across every LGU or the
distinction stops meaning anything.
"""

CSS = """
.bb .hrl{min-height:0;padding:34px 0 64px}
.bb .hrl h1{max-width:none;font-size:clamp(2rem,1.2rem+2.4vw,3.1rem);line-height:1.08}
.bb .hrl .ld{max-width:62ch}
.bb .wall{border:1px solid var(--ln);border-left:3px solid var(--a);border-radius:0 var(--r) var(--r) 0;background:var(--pg);padding:22px 26px}
.bb .wall b{font-family:var(--fh);color:var(--d);font-size:1.02rem;display:block;margin-bottom:6px}
.bb .wall p{margin:0 0 10px;color:var(--ink2);font-size:.94rem}
.bb .keys{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;margin:14px 0 0!important;font-size:.85rem}
.bb .k{display:inline-block;font-size:.66rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:4px 10px;border-radius:99px;border:1px solid currentColor;white-space:nowrap}
.bb .k-confirmed{color:var(--b)}
.bb .k-partial{color:var(--a3)}
.bb .k-empty{color:var(--ink3)}
.bb .keys .k{margin-left:8px}
.bb .keys .k:first-child{margin-left:0}
.bb .off{background:var(--pg);border:1px solid var(--ln);border-radius:var(--r);padding:22px 24px}
.bb .off .post{margin:12px 0 2px;font-size:.72rem;font-weight:700;letter-spacing:.11em;text-transform:uppercase;color:var(--ink3)}
.bb .off h3{margin:0 0 4px;color:var(--d);font-size:1.25rem}
.bb .off.sm h3{font-size:1.05rem;margin-top:12px}
.bb .off .party{margin:0 0 10px;font-size:.85rem;color:var(--b);font-weight:600}
.bb .off .bio{margin:0;font-size:.9rem;color:var(--ink2)}
.bb .btbl{border:1px solid var(--ln);border-radius:var(--r);overflow:hidden;background:var(--pg)}
.bb .btr{display:grid;grid-template-columns:56px 1fr 150px 130px;gap:14px;align-items:center;padding:11px 18px;border-bottom:1px solid var(--ln);font-size:.9rem}
.bb .btr:last-child{border-bottom:0}
.bb .bth{background:var(--pg2);font-size:.68rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--ink3)}
.bb .bno{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--ink3)}
.bb .bnm{font-weight:600;color:var(--ink)}
.bb .bcd{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.8rem;color:var(--ink3)}
.bb .prov2{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.bb .prov2 li{background:var(--pg);border:1px solid var(--ln);border-radius:11px;padding:14px 18px;display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline}
.bb .prov2 a{font-weight:700;font-size:.94rem}
.bb .prov2 span{color:var(--ink2);font-size:.87rem}
@media(max-width:720px){
.bb .btr{grid-template-columns:40px 1fr;gap:4px 10px}
.bb .bcd{grid-column:2}
.bb .btr .k{grid-column:2;justify-self:start}
.bb .bth{display:none}
}
"""
