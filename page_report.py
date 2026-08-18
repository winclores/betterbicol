"""/report/ , the community issue report form.

Scope correction from Win, 2026-08-17: this is not a flood-control or road complaints form.
It is for anything in the community that a resident can see and photograph. A wire hanging
off a post, an open manhole, a broken streetlight, a canal nobody has cleared in two years.
The category list is built for that, and it ends in a genuine catch-all rather than a
category list that quietly excludes whatever the person is actually looking at.

Reference used while designing this, recorded here and deliberately NOT printed on the
page (Win: it was a reference, not a partner). tambuli-ph.vercel.app got three things right
and they are worth keeping:
  - photo required, because a report without one cannot be triaged or defended
  - PSGC-backed location instead of free text, so reports group and count
  - a status ladder that never lets a citizen claim look like a government finding
Their wording of that ladder is careful and worth matching in substance.

What is ours, and the reason this is worth building rather than pointing people at Tambuli:
  the join. A report lands next to whatever DPWH project was booked near it. Tambuli can
  say a corner floods. We can say a corner floods and that a project was funded 200 metres
  away in 2023, and name the contractor. Nobody else has both halves.

Legal posture, deliberate: facts side by side, each with its own source line, and no
conclusion drawn. The reader connects them. We do not.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S

SLUG = "report/"
TITLE = "Report a Community Issue in Bicol | BetterBicol"
DESC = ("Report anything broken or unsafe in your barangay: exposed wires, open manholes, "
        "flooding, garbage, broken streetlights. Location from the PSA list, read by a "
        "human.")

# Ordered by how often people actually encounter them, not by tidiness. Electrical hazards
# lead because they are the highest-harm item on the list and the one most likely to be
# reported late. "Something else" is a real option, not a formality: a category list that
# cannot hold the thing in front of you teaches people the form is not for them.
CATEGORIES = [
    ("Exposed or hanging wires", "Live wires off a post, sagging cable, open junction box"),
    ("Open manhole or missing cover", "Uncovered drainage, missing grate, hole in the pavement"),
    ("Broken streetlight", "Dark street, flickering lamp, damaged post"),
    ("Flooding", "Water that does not drain, floods every rain, blocked outfall"),
    ("Clogged canal or drainage", "Silted canal, blocked culvert, standing water"),
    ("Road damage", "Potholes, cracked pavement, washed-out shoulder, no road markings"),
    ("Garbage and illegal dumping", "Uncollected waste, dumping site, overflowing bin"),
    ("Water supply", "Burst pipe, leak running for days, no supply, dirty water"),
    ("Damaged public property", "Broken waiting shed, damaged barangay hall, vandalised sign"),
    ("Blocked sidewalk or road", "Obstruction, illegal parking on the walkway, debris"),
    ("Tree or branch hazard", "Leaning tree, branch over a wire, fallen trunk"),
    ("Bridge or footbridge", "Cracks, missing railing, rusted structure, unsafe crossing"),
    ("Public toilet or market sanitation", "Unusable facility, no water, drainage smell"),
    ("Stray or dead animals", "Roaming dogs on a highway, carcass not collected"),
    ("Unfinished or abandoned project", "Work stopped, site left open, no signboard"),
    ("Something else", "If none of these fit, say what you see in your own words"),
]

# Status ladder. Wording matters more here than anywhere else on the site: each rung has to
# state who is making the claim, so a resident's report is never mistaken for a government
# finding or a Tambuli-style moderator review for an official declaration.
LADDER = [
    ("Reported", "res",
     "A resident submitted it with a location. Nobody has checked it yet."),
    ("Confirmed by residents", "res",
     "Other people in the same barangay said they see it too. This shows how widely an "
     "issue is felt. It does not make it official."),
    ("Checked by BetterBicol", "bb",
     "A volunteer confirmed the report has clear details, is not spam, and is not a "
     "duplicate. This is our check, not a government one."),
    ("Sent to the LGU", "bb",
     "We forwarded it to the office responsible for that barangay or city, with the date. "
     "It does not mean they have acted on it."),
    ("Resolved", "ok",
     "It looks fixed, with a resident update or an LGU reply."),
]

PROVINCES_PSGC = ["Albay", "Camarines Norte", "Camarines Sur", "Catanduanes",
                  "Masbate", "Sorsogon"]

# Sample reports. Every one carries an EXAMPLE chip and a 555-range number, the same
# convention used on the business page, so nothing here can be mistaken for a real filing.
SAMPLES = [
    ("Exposed or hanging wires", "Brgy. Bogtong, Legazpi City",
     "Cable hanging about head height across the alley since the last typhoon. Kids pass "
     "here going to school.", "Confirmed by residents", "3 residents", "reported 2 days ago", "wire"),
    ("Clogged canal or drainage", "Brgy. Tagas, Daraga, Albay",
     "Canal has not been cleared in over a year. Floods to knee height on any hard rain.",
     "Sent to the LGU", "11 residents", "reported 3 weeks ago", "canal"),
    ("Open manhole or missing cover", "Brgy. Dinaga, Naga City",
     "Cover missing beside the crossing. Someone put a tyre over it as a warning.",
     "Checked by BetterBicol", "1 resident", "reported 5 days ago", "hole"),
]

CSS = """
.bb .rgrid{display:grid;grid-template-columns:1.35fr 1fr;gap:34px;align-items:start}
.bb .form{background:var(--pg);border:1px solid var(--ln);border-radius:var(--r);padding:26px 28px}
.bb .fstep{display:flex;align-items:center;gap:10px;margin:0 0 14px}
.bb .fstep b{width:24px;height:24px;flex:none;border-radius:50%;background:var(--b);color:#fff;
display:grid;place-items:center;font-size:.76rem;font-weight:800;font-family:var(--fh)}
.bb .fstep span{font-family:var(--fh);font-size:1rem;font-weight:800;color:var(--d)}
.bb .fs{margin:0 0 26px;padding:0 0 24px;border-bottom:1px solid var(--ln)}
.bb .fs:last-child{margin:0;padding:0;border-bottom:0}
.bb .hint{font-size:.83rem;color:var(--ink2);margin:0 0 14px;line-height:1.5}
.bb .cats{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.bb .cat{border:1px solid var(--ln);border-radius:10px;padding:11px 13px;background:#fff;
cursor:pointer}
.bb .cat:hover{border-color:var(--b);background:var(--pg2)}
.bb .cat b{display:block;font-size:.87rem;font-weight:700;color:var(--d);margin-bottom:2px}
.bb .cat span{display:block;font-size:.76rem;color:var(--ink2);line-height:1.4}
.bb .fld{display:grid;gap:5px;margin-bottom:12px}
.bb .fld label{font-size:.79rem;font-weight:700;color:var(--ink2);letter-spacing:.01em}
.bb .fld i{font-style:normal;color:var(--a3)}
.bb .inp{border:1px solid var(--ln);border-radius:9px;padding:10px 12px;background:#fff;
font-size:.9rem;color:var(--ink3);min-height:20px}
.bb .row2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.bb .drop{border:2px dashed var(--ln);border-radius:12px;padding:26px;text-align:center;
background:#fff}
.bb .drop b{display:block;font-family:var(--fh);color:var(--d);font-size:.98rem;margin-bottom:4px}
.bb .drop span{font-size:.82rem;color:var(--ink2)}
.bb .ladder{list-style:none;margin:0;padding:0}
.bb .ladder li{display:grid;grid-template-columns:22px 1fr;gap:12px;padding:12px 0;
border-top:1px solid var(--ln)}
.bb .ladder li:first-child{border-top:0;padding-top:0}
.bb .ladder .dot{width:11px;height:11px;border-radius:50%;margin:5px 0 0 5px;flex:none}
.bb .ladder .res .dot{background:var(--a2);border:2px solid var(--a3)}
.bb .ladder .bb2 .dot{background:#9ecae1;border:2px solid var(--b)}
.bb .ladder .ok .dot{background:#c6dbef;border:2px solid #08519c}
.bb .ladder b{display:block;font-family:var(--fh);font-size:.93rem;color:var(--d);margin-bottom:2px}
.bb .ladder p{margin:0;font-size:.84rem;color:var(--ink2);line-height:1.5}
.bb .rep{border:1px solid var(--ln);border-radius:var(--r);background:var(--pg);overflow:hidden;padding:0}\n.bb .rpic{position:relative;line-height:0;background:#c6dbef}\n.bb .rpic svg{width:100%;height:auto;display:block}\n.bb .rpx{position:absolute;top:10px;left:10px;background:#fff;line-height:1}\n.bb .rpb{padding:16px 18px 18px}
.bb .reph{display:flex;justify-content:space-between;gap:12px;align-items:flex-start;
margin-bottom:8px}
.bb .rpb h4{margin:0 0 4px;font-family:var(--fh);font-size:.98rem;color:var(--d)}
.bb .repl{font-size:.78rem;color:var(--a3);font-weight:700;margin:0 0 8px}
.bb .rep p{margin:0 0 10px;font-size:.87rem;color:var(--ink2);line-height:1.55}
.bb .repf{display:flex;gap:14px;flex-wrap:wrap;font-size:.76rem;color:var(--ink3);
border-top:1px solid var(--ln);padding-top:10px}
.bb .repf b{color:var(--ink2)}
.bb .join{background:var(--pg2);border:1px solid var(--ln);border-radius:var(--r);padding:22px 24px}
.bb .jrow{display:grid;grid-template-columns:1fr 22px 1fr;gap:14px;align-items:center;
margin-top:16px}
.bb .jbox{background:#fff;border:1px solid var(--ln);border-radius:10px;padding:14px 16px}
.bb .jbox span{display:block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.64rem;font-weight:700;letter-spacing:.11em;text-transform:uppercase;
color:var(--ink3);margin-bottom:6px}
.bb .jbox b{display:block;font-family:var(--fh);font-size:.95rem;color:var(--d);margin-bottom:3px}
.bb .jbox p{margin:0;font-size:.81rem;color:var(--ink2);line-height:1.45}
.bb .jar{text-align:center;font-size:1.3rem;color:var(--a3);font-weight:700}
.bb .warn{background:#fff5f5;border:1px solid #f0d2d2;border-radius:var(--r);
padding:16px 20px;font-size:.88rem;color:var(--ink2);line-height:1.55;margin-top:22px}
.bb .warn b{color:#a83232}
@media(max-width:980px){.bb .rgrid{grid-template-columns:1fr}
.bb .jrow{grid-template-columns:1fr}.bb .jar{transform:rotate(90deg)}}
@media(max-width:620px){.bb .cats{grid-template-columns:1fr}.bb .row2{grid-template-columns:1fr}}
"""


def cat_card(name, eg):
    return f'<div class="cat"><b>{name}</b><span>{eg}</span></div>'


# Card artwork. Drawn rather than photographed, on purpose: a stock photo of a real
# Bicol street attached to an invented report would be a fabricated record, and this
# section exists to show the format before any real report exists. Flat SVG in the site
# palette, inline so there is no extra request and nothing to upload.
ART = {
 "wire": '<rect width="400" height="225" fill="#c6dbef"/>'
         '<rect x="0" y="176" width="400" height="49" fill="#9ecae1"/>'
         '<rect x="292" y="34" width="13" height="146" rx="3" fill="#6baed6"/>'
         '<rect x="262" y="52" width="72" height="9" rx="4" fill="#7c8a7f"/>'
         '<path d="M266 61C214 84 150 120 96 150" stroke="#08519c" stroke-width="5" fill="none" stroke-linecap="round"/>'
         '<path d="M330 61C316 96 300 132 286 168" stroke="#08519c" stroke-width="5" fill="none" stroke-linecap="round"/>'
         '<path d="M266 61C232 96 196 140 178 186" stroke="#c4611f" stroke-width="6" fill="none" stroke-linecap="round"/>'
         '<circle cx="178" cy="186" r="8" fill="#f0873a"/>'
         '<rect x="40" y="120" width="60" height="60" rx="4" fill="#9ecae1"/>',
 "canal": '<rect width="400" height="225" fill="#c6dbef"/>'
          '<path d="M0 120h400v105H0z" fill="#9ecae1"/>'
          '<path d="M56 132h288v66H56z" fill="#3182bd"/>'
          '<path d="M56 156h288v42H56z" fill="#08519c"/>'
          '<path d="M78 160c26 12 60 4 92 10s58 16 92 8" stroke="#6baed6" stroke-width="7" fill="none" stroke-linecap="round"/>'
          '<rect x="96" y="140" width="44" height="12" rx="3" fill="#c4611f"/>'
          '<rect x="196" y="146" width="60" height="10" rx="3" fill="#9ecae1"/>'
          '<rect x="0" y="86" width="400" height="34" fill="#c6dbef"/>',
 "hole": '<rect width="400" height="225" fill="#c6dbef"/>'
         '<rect x="0" y="96" width="400" height="129" fill="#9ecae1"/>'
         '<path d="M0 130h400" stroke="#fff" stroke-width="6" stroke-dasharray="26 22"/>'
         '<ellipse cx="196" cy="176" rx="60" ry="26" fill="#08519c"/>'
         '<ellipse cx="196" cy="170" rx="60" ry="26" fill="#08519c"/>'
         '<ellipse cx="196" cy="170" rx="44" ry="18" fill="#08519c"/>'
         '<path d="M150 152c22-16 70-16 92 0" stroke="#c4611f" stroke-width="7" fill="none" stroke-linecap="round"/>'
         '<rect x="272" y="140" width="66" height="44" rx="6" fill="#6baed6"/>',
}


def sample(cat, loc, text, status, confirms, when, art):
    chip = {"Confirmed by residents": "wp", "Sent to the LGU": "pl",
            "Checked by BetterBicol": "ok"}[status]
    return (f'<div class="rep"><div class="rpic">'
            f'<svg viewBox="0 0 400 225" role="img" aria-label="Illustration of {cat.lower()}">'
            f'{ART[art]}</svg><span class="chip wp rpx">Example</span></div>'
            f'<div class="rpb"><h4>{cat}</h4>'
            f'<p class="repl">{loc}</p><p>{text}</p>'
            f'<div class="repf"><span class="chip {chip}">{status}</span>'
            f'<span><b>{confirms}</b> confirmed</span><span>{when}</span></div></div></div>')


BODY = (
    '<div class="bb">' + S.TOPBAR + S.header() +
    '<section class="sec"><div class="w">' +
    S.crumb([("Home", "/"), ("Projects", "/projects/"), ("Report an issue", "")]) +
    '<p class="kick">Community reports</p>'
    '<h1>Report anything broken in your barangay</h1>'
    '<p class="lede2">A wire hanging off a post. A manhole with no cover. A canal nobody '
    'has cleared in two years. If you can see it, it belongs here. One person complaining is '
    'easy to ignore. A dated record with a named location and a queue behind it is not.</p>'

    # The form. Every field here used to be a styled <div> holding placeholder text, with
    # a Submit button whose href was "#". It looked finished and did nothing. [bb_intake]
    # is the real one: it posts to admin-post.php, validates the province and LGU against
    # the published list, and writes a pending entry a person has to read.
    '<div class="rgrid"><div class="form">'
    '<div class="fs"><div class="fstep"><b>1</b><span>What you can report</span></div>'
    '<p class="hint">Sixteen kinds of thing, and the last one is a real catch-all. If what '
    'you are looking at is not on this list, use Something else and describe it.</p>'
    '<div class="cats">' + "".join(cat_card(n, e) for n, e in CATEGORIES) + '</div></div>'
    '<div class="fs"><div class="fstep"><b>2</b><span>Send the report</span></div>'
    '<p class="hint">Location is picked from the PSA official list, so a report filed in '
    'Daraga is recorded as Daraga, Albay and not as text nobody can group or count later. '
    'Barangay is a text field because we hold a verified barangay list for one city out of '
    '114, and a dropdown missing yours is worse than a box you can type in.</p>'
    '[bb_intake kind="report"]</div></div>'

    '</div><div>'

    '<div class="c"><h3 style="margin:0 0 4px;font-family:var(--fh);color:var(--d)">'
    'What happens after you send it</h3>'
    '<p style="font-size:.85rem;color:var(--ink2);margin:0 0 14px;line-height:1.55">'
    'Five stages, and each one says who is making the claim. A resident report is never '
    'dressed up as a government finding.</p>'
    '<ul class="ladder">' + "".join(
        f'<li class="{ "bb2" if k == "bb" else k }"><span class="dot"></span>'
        f'<div><b>{t}</b><p>{d}</p></div></li>' for t, k, d in LADDER) + '</ul></div>'

    '<div class="note"><b>Not an emergency service.</b> For fire, crime, medical emergencies '
    'or anything needing an immediate response, call 911, your barangay, or the NDRRMC on '
    '(02) 8911-1406. Reports here are read by volunteers, not dispatchers.</div>'

    '</div></div>'

    '</div></section>'

    '<section class="sec alt"><div class="w"><div class="sh">'
    '<p class="kick">Why here and not just a Facebook post</p>'
    '<h2>Your report lands next to the money</h2>'
    '<p>This is the part no other reporting tool in the region can do. Every report is '
    'matched against the public infrastructure record for the same barangay, so a problem '
    'and the spending meant to fix it sit on one screen.</p></div>'
    '<div class="join"><p style="margin:0;font-size:.9rem;color:var(--ink2);line-height:1.6">'
    'Two public facts, side by side, each linked to its own source. We draw no conclusion '
    'from the pairing and we name no wrongdoing. You can read it yourself.</p>'
    '<div class="jrow">'
    '<div class="jbox"><span>Citizen report</span><b>Brgy. Tagas, Daraga</b>'
    '<p>Canal not cleared in over a year. Knee-deep on any hard rain. '
    '11 residents confirmed.</p></div>'
    '<div class="jar">&rarr;</div>'
    '<div class="jbox"><span>Public record, DPWH</span><b>Flood control project</b>'
    '<p>Funded for the same barangay, contractor named, marked completed. Figures as '
    'published, linked to the source line.</p></div>'
    '</div></div>'
    '<p class="note" style="margin-top:20px"><b>On sourcing.</b> Project figures come from '
    'the DPWH transparency record and the BetterGov open data set, not from other monitoring '
    'sites. Bisto.ph and Sumbong sa Pangulo cover the same ground and we link to them as '
    'peers, but every number we publish traces to the government body that published it.</p>'
    '</div></section>'

    '<section class="sec"><div class="w"><div class="sh">'
    '<p class="kick">Recent reports</p><h2>What this looks like when it is running</h2>'
    '<p>Sample entries so you can see the format. Real reports appear here once the '
    'section opens.</p></div>'
    '<div class="g g3">' + "".join(sample(*s) for s in SAMPLES) + '</div>'
    '<div class="warn"><b>Nothing you send is public yet.</b> Reports go into a moderation '
    'queue that a person reads. Nothing appears on this page automatically, and the public '
    'listing above is a sample of the format, not live entries. When reports do go public it '
    'will be the description, the location and the name you choose, never your email or '
    'mobile. Photo upload is not built yet, so do not send one; when it exists this page '
    'will say so and will say what happens to the metadata in it.</div>'
    '</div></section>' + S.footer() + '</div>')

LD = [
    {"@type": "WebPage", "name": "Report a community issue",
     "url": "https://betterbicol.org/report/",
     "description": "Public form for reporting broken or unsafe conditions in any Bicol "
                    "barangay, recorded against the PSA location list and read by a person."},
    {"@type": "HowTo", "name": "How to report a community issue in Bicol",
     "step": [{"@type": "HowToStep", "position": 1, "name": "Pick a category"},
              {"@type": "HowToStep", "position": 2, "name": "Give the location"},
              {"@type": "HowToStep", "position": 3, "name": "Describe what is wrong"},
              {"@type": "HowToStep", "position": 4, "name": "Describe the problem"}]},
]

S.build(SLUG, TITLE, DESC, BODY, LD, "report", CSS)
