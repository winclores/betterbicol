"""/history/ , History of the Bicol Region.

This is the page the Tourism menu has been pointing at since the nav rebuild. It was a dead
link until now, and /about-bicol/ was built by mistake in its place. Both stay: the history
page carries the chronology, about-bicol carries the present-day region, and each links to
the other so neither is orphaned.

Sourcing rule applied strictly, because history is where a portal like this is most tempted
to invent. Every year on this page is a date I could pull from a named source and cite in
the row itself. Where a widely repeated claim could not be confirmed, it is written as a
claim ("commonly dated to", "tradition holds") or left out entirely rather than stated as
fact. Two examples of things deliberately NOT given a year here:

  Ibalong        The epic fragment is real; the composition date is not established, so no
                 date is printed against it.
  Peñafrancia    The devotion's origin year is widely cited as 1710 but I could not confirm
                 it from a source in this session, so the row says the year is disputed
                 rather than printing one.

That restraint is the product. Anyone can publish a Bicol timeline with confident dates.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S

# (year label, title, body, source shown to the reader)
TIMELINE = [
    ("Before 1565", "The Ibalong and the people already here",
     "Bicol was settled long before any Spanish ship arrived. Archaeological evidence points "
     "to middle and late Neolithic life in the peninsula, and the Aeta were here first. The "
     "Ibalong, a fragment of an epic about the hero Baltog and the land of Ibalon, survives "
     "as the region's own account of itself. Its date of composition is not established, and "
     "no serious source gives one, so none is printed here.",
     "Wikipedia, Bicol Region"),
    ("by 1569", "Barangays, not provinces",
     "Before Spanish administration the unit of government was the barangay, each under its "
     "own datu. That unit never went away. It is still the smallest layer of Philippine "
     "government today, and Bicol has 3,471 of them.",
     "Wikipedia, Bicol Region"),
    ("1572", "The river appears in the record",
     "The Bicol River is first mentioned in Spanish documents. The region enters the written "
     "record from the outside, which is worth remembering when reading any colonial-era "
     "figure about it.",
     "Wikipedia, Bicol Region"),
    ("July 1573", "Salcedo lands",
     "Governor-General Guido de Lavezaris orders the first Spanish expedition into southern "
     "Luzon. Juan de Salcedo leads it and lands at the settlement of Naga.",
     "Wikipedia, Naga"),
    ("1575", "Nueva Cáceres is founded",
     "Captain Pedro de Chávez, commanding the garrison Salcedo left behind, founds a "
     "settlement on the garrison grounds and names it after Cáceres in Spain, the home town "
     "of the incumbent Governor-General Sande. Nueva Cáceres became one of the Spanish royal "
     "cities of the East Indies alongside Manila, Cebu and Iloilo, and the third oldest.",
     "Wikipedia, Naga"),
    ("14 August 1595", "The see of Cáceres",
     "A papal bull of Pope Clement VIII establishes the see of Cáceres, making Nueva Cáceres "
     "an ecclesiastical centre as well as an administrative one. The church's reach through "
     "Bicol dates from here.",
     "Wikipedia, Naga"),
    ("1587 and 1724", "Cagsawa church",
     "The original Cagsawa church is built in 1587 and rebuilt in 1724 by Father Francisco "
     "Blanco. It would not survive the next century.",
     "Wikipedia, Cagsawa Ruins"),
    ("1 February 1814", "Mayon buries Cagsawa",
     "Mayon erupts and buries the town of Cagsawa and the area around it under several "
     "hundred million cubic metres of tephra and lahar. An estimated 2,000 people are "
     "killed. Only the belfry and parts of the convent survive, and they are still standing.",
     "Wikipedia, Cagsawa Ruins"),
    ("1818", "Counted for the first time",
     "A Spanish census documents the population of Bicol by province. It is the earliest "
     "population figure for the region in this site's records.",
     "Wikipedia, Bicol Region"),
    ("1919", "Nueva Cáceres becomes Naga",
     "The city is renamed Naga, the name it had before the Spanish arrived and the name it "
     "carries today.",
     "Wikipedia, Naga"),
]

# Things people ask that this page will not answer with a fabricated date.
OPEN = [
    ("When did the Peñafrancia devotion begin?",
     "Commonly given as 1710, and Peñafrancia is now the largest Marian devotion in the "
     "country. We could not confirm the year from a source we would cite, so we are not "
     "printing it as fact. If you have the primary reference, send it."),
    ("When was Ambos Camarines split?",
     "Camarines Norte and Camarines Sur were one province for part of their history. The "
     "dates of the merges and splits are not yet verified here."),
    ("When was Region V legally created?",
     "The regional grouping dates from the reorganisation of Philippine administrative "
     "regions, but the specific instrument and year are not yet confirmed in our records."),
]

CSS = """
.bb .tl{position:relative;margin-top:26px;padding-left:0}
.bb .tl:before{content:"";position:absolute;left:118px;top:8px;bottom:8px;width:2px;
background:var(--ln)}
.bb .tle{display:grid;grid-template-columns:100px 36px 1fr;gap:0 18px;align-items:start;
padding:0 0 30px}
.bb .tly{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.76rem;
font-weight:700;color:var(--a3);text-align:right;padding-top:3px;letter-spacing:-.01em}
.bb .tld{position:relative;height:100%}
.bb .tld:before{content:"";position:absolute;left:11px;top:6px;width:13px;height:13px;
border-radius:50%;background:#fff;border:3px solid var(--b);z-index:2}
.bb .tlb h3{margin:0 0 6px;font-family:var(--fh);font-size:1.08rem;color:var(--d);
letter-spacing:-.015em}
.bb .tlb p{margin:0 0 8px;font-size:.92rem;color:var(--ink2);line-height:1.65}
.bb .tls{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.7rem;
color:var(--ink3);letter-spacing:.03em}
@media(max-width:700px){.bb .tl:before{left:7px}
.bb .tle{grid-template-columns:26px 1fr;gap:0 14px}
.bb .tly{grid-column:1/-1;text-align:left;padding:0 0 6px 40px}
.bb .tld:before{left:0}}
"""


def entry(year, title, body, src):
    return (f'<div class="tle"><div class="tly">{year}</div><div class="tld"></div>'
            f'<div class="tlb"><h3>{title}</h3><p>{body}</p>'
            f'<span class="tls">Source · {src}</span></div></div>')


BODY = (
    '<div class="bb">' + S.TOPBAR + S.header() +
    '<section class="sec"><div class="w">' +
    S.crumb([("Home", "/"), ("Tourism", "/tourism/"), ("History of Bicol", "")]) +
    '<p class="kick">Region V · Philippines</p>'
    '<h1>History of the Bicol Region</h1>'
    '<p class="lede2">A dated chronology, and an honest one. Every year below carries the '
    'source it came from. Where a date is commonly repeated but we could not confirm it, we '
    'say so instead of printing it. Bicol has enough real history that it does not need '
    'invented dates.</p>'
    '<div class="tl">' + "".join(entry(*e) for e in TIMELINE) + '</div>'
    '</div></section>'

    '<section class="sec alt"><div class="w"><div class="sh">'
    '<p class="kick">Not yet verified</p><h2>What this page will not tell you yet</h2>'
    '<p>Three questions people ask about Bicol history that we cannot answer with a date we '
    'would defend. They stay open here rather than getting a plausible-looking number.</p>'
    '</div><div class="g g3">' + "".join(
        f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1rem;'
        f'color:var(--d)">{q}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
        f'line-height:1.6">{a}</p></div>' for q, a in OPEN) + '</div>'
    '<div class="todo" style="margin-top:24px"><b>Know a primary source?</b>'
    'Provincial archives, parish records and the National Historical Commission all hold '
    'material we have not reached. If you can point us at one, the timeline gets longer and '
    'better sourced. <a href="/about/#contribute">How to contribute.</a></div>'
    '</div></section>'

    '<section class="sec"><div class="w"><div class="sh">'
    '<p class="kick">The region now</p><h2>From here to the present</h2>'
    '<p>The chronology above ends where the modern administrative region begins. For Bicol '
    'as it is today, six provinces, seven cities and 3,471 barangays, start here.</p></div>'
    '<div class="btns">'
    '<a class="bt p" href="/about-bicol/">About the Bicol Region</a>'
    '<a class="bt o" href="/tourism/">Things to do</a>'
    '<a class="bt o" href="/lgus/">All 120 LGUs</a>'
    '</div></div></section>' + S.footer() + '</div>')

LD = [
    {"@type": "Article", "headline": "History of the Bicol Region",
     "url": "https://betterbicol.org/history/",
     "about": {"@type": "AdministrativeArea", "name": "Bicol Region"},
     "description": "Sourced chronology of the Bicol Region from pre-colonial settlement "
                    "through the Spanish period, with unverified dates marked as open."},
    {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in OPEN]},
]

S.build("history/", "History of the Bicol Region | A Sourced Timeline",
        "Bicol history with a source on every date: Salcedo in 1573, Nueva Caceres in 1575, "
        "the 1814 Mayon eruption that buried Cagsawa, and the dates we could not confirm.",
        BODY, LD, "history", CSS)
