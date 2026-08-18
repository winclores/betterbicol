"""Menu item 6: Tourism. Eight pages, one of which (/history/) is already live.

  /tourism/                     hub
  /tourism/things-to-do/        the places, with the caveat each one carries
  /tourism/festivals/           six festivals, including the one that was cancelled
  /tourism/food/                what Bicolano cooking actually is
  /tourism/beaches/             coast and islands
  /tourism/mayon/               the volcanoes, and the live alert levels
  /tourism/getting-around/      airports, buses, boats, and weather as the timetable
  /tourism/where-to-stay/       what we do not have, and what to use instead

A civic portal has no business writing another "top ten hidden gems in Bicol". What it can
do that a travel blog will not:

  Print the current PHIVOLCS alert level with the date it was set and a link to the live
  bulletin. Mayon sits at Alert Level 2 as of 5 August 2026, down from Level 3 which had
  held since 6 January. Bulusan is at Level 1. A tourism page that omits this is not being
  upbeat, it is being unsafe.

  Say that the Magayon Festival was cancelled for 2026 and that the province redirected
  20 million pesos to assistance instead. Every listicle still has it as an April highlight.

  Refuse to run a hotel directory we cannot maintain. /tourism/where-to-stay/ says so in the
  first line rather than publishing six places we found on the first page of a search.

The alert levels are the most perishable content on this site. Every page that prints one
prints the check date next to it.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
import data_tourism as V
from data import PROVINCES

CSS = """
.bb .alert{border-radius:var(--r);padding:22px 24px;margin-top:18px;border:1px solid}
.bb .alert.l1{background:#eff3ff;border-color:#c6dbef}
.bb .alert.l2{background:#fff7f0;border-color:#f3d9c2}
.bb .alert.l3{background:#fdf0ea;border-color:#eec3ad}
.bb .alert .ah{display:flex;flex-wrap:wrap;align-items:baseline;gap:0 12px;margin-bottom:10px}
.bb .alert h3{margin:0;font-family:var(--fh);font-size:1.28rem;color:var(--d);letter-spacing:-.015em}
.bb .alert .lv{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.68rem;
font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:4px 11px;border-radius:99px}
.bb .alert.l1 .lv{background:#c6dbef;color:#08519c}
.bb .alert.l2 .lv{background:#f6e2d0;color:#8f4a1f}
.bb .alert.l3 .lv{background:#f3d2c0;color:#8f3416}
.bb .alert .pv{font-size:.8rem;color:var(--ink3)}
.bb .alert p{margin:0 0 10px;font-size:.9rem;color:var(--ink2);line-height:1.65}
.bb .alert .pdz{background:#fff;border:1px solid var(--ln);border-radius:9px;padding:12px 15px;
margin:12px 0;font-size:.88rem;color:var(--ink2);line-height:1.6}
.bb .alert .pdz b{color:var(--a3)}
.bb .alert .as{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.68rem;
color:var(--ink3);margin:0;letter-spacing:.02em}
.bb .alert .as a{color:var(--a3);font-weight:700}
.bb .plist{margin-top:22px}
.bb .pl{border-top:1px solid var(--ln);padding:20px 0}
.bb .pl:first-child{border-top:0;padding-top:0}
.bb .pl h3{margin:0 0 2px;font-family:var(--fh);font-size:1.1rem;color:var(--d)}
.bb .pl .loc{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.68rem;
font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:var(--b);margin:0 0 8px}
.bb .pl p{margin:0 0 9px;font-size:.9rem;color:var(--ink2);line-height:1.65}
.bb .pl .cav{margin:0;font-size:.85rem;color:var(--ink2);background:var(--pg2);
border-left:3px solid var(--b);border-radius:0 7px 7px 0;padding:10px 14px;line-height:1.55}
.bb .pl .cav b{color:var(--d)}
.bb .fest{border:1px solid var(--ln);border-radius:var(--r);background:var(--pg);
padding:19px 21px;margin-bottom:12px}
.bb .fest .fh{display:flex;flex-wrap:wrap;align-items:baseline;gap:0 12px;margin-bottom:3px}
.bb .fest h3{margin:0;font-family:var(--fh);font-size:1.08rem;color:var(--d)}
.bb .fest .tag{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.6rem;
font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:3px 9px;border-radius:99px;
background:#eff3ff;color:#08519c}
.bb .fest .tag.off{background:#f6e2d0;color:#8f4a1f}
.bb .fest .fw{font-size:.79rem;color:var(--ink3);margin:0 0 9px;
font-family:ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:.02em}
.bb .fest p{margin:0 0 8px;font-size:.89rem;color:var(--ink2);line-height:1.65}
.bb .fest .fs{margin:0;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.67rem;color:var(--ink3);letter-spacing:.02em}
.bb .dish{border-top:1px solid var(--ln);padding:16px 0}
.bb .dish:first-child{border-top:0;padding-top:0}
.bb .dish b{display:block;font-family:var(--fh);font-size:1.02rem;color:var(--d);margin-bottom:4px}
.bb .dish p{margin:0;font-size:.89rem;color:var(--ink2);line-height:1.65}
.bb .apt{display:grid;grid-template-columns:1fr;gap:12px;margin-top:20px}
.bb .ap{border:1px solid var(--ln);border-radius:var(--r);background:var(--pg);padding:18px 20px}
.bb .ap .ah2{display:flex;flex-wrap:wrap;align-items:baseline;gap:0 11px;margin-bottom:3px}
.bb .ap h3{margin:0;font-family:var(--fh);font-size:1.05rem;color:var(--d)}
.bb .ap .code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.68rem;
font-weight:700;letter-spacing:.09em;background:var(--pg2);color:var(--b);padding:3px 9px;
border-radius:5px}
.bb .ap .loc2{font-size:.78rem;color:var(--ink3);margin:0 0 8px}
.bb .ap p{margin:0 0 7px;font-size:.88rem;color:var(--ink2);line-height:1.6}
.bb .ap .s{margin:0;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.66rem;
color:var(--ink3)}
.bb .dsrc{display:block;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;
font-size:.7rem;color:var(--ink3);margin-top:14px;letter-spacing:.02em;line-height:1.7}
.bb .dsrc a{display:inline;font-weight:700;color:var(--a3)}
"""


def alert_card(v):
    cls = f'alert l{min(v["level"], 3)}'
    return (
        f'<div class="{cls}"><div class="ah"><h3>{v["name"]}</h3>'
        f'<span class="lv">Alert Level {v["level"]} · {v["level_label"]}</span>'
        f'<span class="pv">{v["province"]}</span></div>'
        f'<p>{v["note"]}</p>'
        f'<div class="pdz"><b>Permanent Danger Zone: {v["pdz"]} km.</b> {v["warning"]}</div>'
        f'<p class="as">Alert level set {v["as_of"]} · verified {V.CHECKED} · '
        f'<a class="ex" href="{v["source_url"]}" target="_blank" rel="noopener noreferrer">'
        f'{v["source"]}</a></p></div>')


LIVE = (f'<p class="dsrc">Alert levels verified {V.CHECKED}. PHIVOLCS changes them without '
        f'notice, so check the live bulletin before you travel: '
        f'<a class="ex" href="{V.PHIVOLCS}" target="_blank" rel="noopener noreferrer">'
        f'phivolcs.dost.gov.ph</a> and '
        f'<a class="ex" href="{V.HAZARDHUNTER}" target="_blank" rel="noopener noreferrer">'
        f'HazardHunterPH</a>.</p>')


# ---------------------------------------------------------------- hub

def build_hub():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Tourism", "")]) +
        '<p class="kick">Bicol Region · Philippines</p>'
        '<h1>Bicol, and what to know before you come</h1>'
        '<p class="lede2">There are enough listicles about Bicol. This section carries the '
        'things a travel blog leaves out: the volcano alert level today, the festival that '
        'was cancelled this year, and a straight answer about where we do not have data.</p>'
        + "".join(alert_card(v) for v in V.VOLCANOES) + LIVE + '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">The sections</p><h2>What is here</h2></div>'
        '<div class="g g3">' + "".join(
            f'<div class="c" data-href="{h}">'
            f'<h3 style="margin:0 0 6px;font-family:var(--fh);font-size:1.05rem;color:var(--d)">'
            f'<a href="{h}">{t}</a></h3>'
            f'<p style="margin:0;font-size:.88rem;color:var(--ink2);line-height:1.6">{d}</p></div>'
            for t, h, d in [
                ("Things to do", "/tourism/things-to-do/",
                 "Eight places, each with the caveat that actually applies to it."),
                ("Festivals and fiestas", "/tourism/festivals/",
                 "Six festivals with 2026 dates where they exist, and one marked cancelled."),
                ("Bicolano food", "/tourism/food/",
                 "Coconut milk and chilli, and why laing is the dish that defines the region."),
                ("Beaches and islands", "/tourism/beaches/",
                 "Pink sand at Matnog, whale sharks at Donsol, manta rays off Ticao."),
                ("Mayon and the volcanoes", "/tourism/mayon/",
                 "Current alert levels, danger zones, and the 1814 eruption that buried a town."),
                ("Getting around", "/tourism/getting-around/",
                 "Four airports, the Maharlika Highway, the ferries, and weather as timetable."),
                ("Where to stay", "/tourism/where-to-stay/",
                 "The honest answer: we do not run an accommodation directory. Here is why."),
                ("History of Bicol", "/history/",
                 "A sourced chronology, with the dates we could not confirm marked as open."),
            ]) + '</div></div></section>'

        '<section class="sec"><div class="w">'
        '<div class="note" style="margin-top:0"><b>Why a transparency site has a tourism '
        'section.</b> Tourism is a large part of the Bicol economy and it runs on local '
        'government decisions: which festival gets funded, which road gets built, whether the '
        'city website works well enough to answer a visitor. The same LGUs we score on '
        '<a href="/transparency/">disclosure</a> are the ones running the tourism offices. '
        'It is one subject.</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "WebPage", "name": "Tourism in the Bicol Region",
           "url": "https://betterbicol.org/tourism/",
           "about": {"@type": "AdministrativeArea", "name": "Bicol Region"}}]
    S.build("tourism/", "Bicol Tourism | Volcano Alerts, Festivals, Food and Coast",
            "Bicol travel with the parts left out elsewhere: current Mayon and Bulusan alert "
            "levels, the 2026 festival that was cancelled, and honest gaps where we lack data.",
            body, ld, "tour-hub", CSS)


# ---------------------------------------------------------------- things to do

def build_things():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Tourism", "/tourism/"), ("Things to do", "")]) +
        '<p class="kick">Eight places</p>'
        '<h1>Things to do in Bicol</h1>'
        '<p class="lede2">Not a ranking. Eight places worth the trip, each with the one thing '
        'that will actually affect your visit: a weather-dependent boat crossing, a reef '
        'break that is not for beginners, a danger zone that does not move with the alert '
        'level.</p></div></section>'

        '<section class="sec alt"><div class="w"><div class="plist">' + "".join(
            f'<div class="pl"><h3>{name}</h3><p class="loc">{prov}</p>'
            f'<p>{what}</p><p class="cav"><b>Worth knowing.</b> {cav}</p></div>'
            for name, prov, what, cav in V.PLACES) + '</div>'
        '<div class="note"><b>No fees, no opening hours, no travel times on this page.</b> '
        'Those change constantly and a wrong one costs you a day. Municipal tourism offices '
        'hold the current numbers, and the '
        '<a href="/lgus/">LGU pages</a> carry each one\'s contact details as we collect '
        'them.</div></div></section>'

        '<section class="sec"><div class="w"><div class="btns">'
        '<a class="bt p" href="/tourism/mayon/">Volcano alert levels</a>'
        '<a class="bt o" href="/tourism/beaches/">Beaches and islands</a>'
        '<a class="bt o" href="/tourism/getting-around/">Getting around</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "ItemList", "name": "Places to visit in the Bicol Region",
           "numberOfItems": len(V.PLACES),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p[0]}
                               for i, p in enumerate(V.PLACES)]}]
    S.build("tourism/things-to-do/", "Things to Do in Bicol | Eight Places and the Caveats",
            "Eight places worth the trip in Bicol, each with the one thing that will actually "
            "affect your visit: weather-dependent crossings, reef breaks and danger zones.",
            body, ld, "tour-things", CSS)


# ---------------------------------------------------------------- festivals

def build_festivals():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Tourism", "/tourism/"), ("Festivals", "")]) +
        '<p class="kick">Six festivals</p>'
        '<h1>Festivals and fiestas in Bicol</h1>'
        '<p class="lede2">One of these is cancelled for 2026 and most listings still have it '
        'as an April highlight. That is the reason this page exists rather than pointing you '
        'at a calendar someone wrote in 2019.</p>'
        '<div class="note" style="margin-top:18px"><b>Magayon Festival 2026 is cancelled.</b> '
        'The Provincial Government of Albay called it off on 18 March 2026, citing Mayon '
        'unrest and the fuel price situation, and redirected 20 million pesos to assistance '
        'for residents instead. If you see it listed as running, the listing is '
        'stale.</div></div></section>'

        '<section class="sec alt"><div class="w">' + "".join(
            f'<div class="fest"><div class="fh"><h3>{name}</h3>'
            f'<span class="tag{" off" if "ancel" in status else ""}">{status}</span></div>'
            f'<p class="fw">{where} · {when}</p><p>{what}</p>'
            f'<p class="fs">Source · {src}</p></div>'
            for name, where, when, what, status, src in V.FESTIVALS) +
        '<div class="todo" style="margin-top:22px"><b>Dates move.</b> Only Peñafrancia has a '
        'published 2026 schedule we could verify, from the Naga City Tourism Office. The '
        'others are marked "check before travelling" because we would rather say that than '
        'print a month from a previous year and let you book flights around it.</div>'
        '</div></section>'

        '<section class="sec"><div class="w"><div class="btns">'
        '<a class="bt p" href="/tourism/">Back to tourism</a>'
        '<a class="bt o" href="/history/">History of Bicol</a>'
        '<a class="bt o" href="/tourism/getting-around/">Getting around</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "ItemList", "name": "Festivals in the Bicol Region",
           "numberOfItems": len(V.FESTIVALS),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f[0]}
                               for i, f in enumerate(V.FESTIVALS)]}]
    S.build("tourism/festivals/", "Bicol Festivals 2026 | Peñafrancia, Ibalong and More",
            "Six Bicol festivals with verified 2026 dates where they exist, including the "
            "Magayon Festival which Albay cancelled in March and most listings still show.",
            body, ld, "tour-festivals", CSS)


# ---------------------------------------------------------------- food

def build_food():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Tourism", "/tourism/"), ("Food", "")]) +
        '<p class="kick">Gata and sili</p>'
        '<h1>Bicolano food</h1>'
        '<p class="lede2">Two ingredients explain nearly all of it. Coconut milk, gata, and '
        'chilli, sili. Bicol cooks with more of both than anywhere else in the Philippines, '
        'and that is not a marketing line, it is what the food tastes like.</p>'
        '<div class="plist">' + "".join(
            f'<div class="dish"><b>{name}</b><p>{d}</p></div>' for name, d in V.FOOD) +
        '</div></div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">What we will not do</p><h2>No restaurant list</h2>'
        '<p>We are not going to publish a list of restaurants we have not eaten at, sourced '
        'from the first page of a search. Places open and close, and a stale recommendation '
        'wastes a meal and a trip.</p></div>'
        '<div class="todo"><b>What would be worth building</b>'
        'A directory of Bicol food businesses, sourced from actual business permit records '
        'rather than search results, so it reflects who is registered and operating. That is '
        'the same data problem as the <a href="/business/">business directory</a>, and when '
        'that lands this page will point at it.</div>'
        '<div class="note"><b>One thing to ask about.</b> Kinunot is traditionally made with '
        'stingray or shark. Some species are protected under Philippine law. Asking what is '
        'in the pot is a reasonable question and a good cook will not mind it.</div>'
        '</div></section>'

        '<section class="sec"><div class="w"><div class="btns">'
        '<a class="bt p" href="/tourism/">Back to tourism</a>'
        '<a class="bt o" href="/tourism/festivals/">Festivals</a>'
        '<a class="bt o" href="/business/">Business directory</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "WebPage", "name": "Bicolano food",
           "url": "https://betterbicol.org/tourism/food/"}]
    S.build("tourism/food/", "Bicolano Food | Laing, Pinangat, Bicol Express and Pili",
            "What Bicolano cooking actually is: coconut milk and chilli in almost everything, "
            "the six dishes worth knowing, and why we will not publish a restaurant list.",
            body, ld, "tour-food", CSS)


# ---------------------------------------------------------------- beaches

def build_beaches():
    coast = [p for p in V.PLACES if p[0] in
             {"Donsol", "Caramoan", "Calaguas", "Subic Beach", "Puraran", "Ticao Island"}]
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Tourism", "/tourism/"), ("Beaches and islands", "")]) +
        '<p class="kick">Coast and islands</p>'
        '<h1>Beaches and islands of Bicol</h1>'
        '<p class="lede2">Bicol has coastline on both the Pacific and the Sibuyan Sea, plus '
        'two island provinces. Almost everything on this page is reached by boat, and in this '
        'region the boat is the thing weather cancels first.</p>'
        '<div class="plist">' + "".join(
            f'<div class="pl"><h3>{name}</h3><p class="loc">{prov}</p>'
            f'<p>{what}</p><p class="cav"><b>Worth knowing.</b> {cav}</p></div>'
            for name, prov, what, cav in coast) + '</div></div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">Donsol</p><h2>The whale sharks, and the rules that protect them</h2>'
        '<p>Donsol regulates its whale shark interaction: licensed boats, a Butanding '
        'Interaction Officer aboard, no touching the animal and no scuba. The rules came '
        'before most of the world had any, and they are the reason the animals still '
        'come.</p></div>'
        '<div class="note" style="margin-top:0"><b>The season is not a date.</b> Whale sharks '
        'follow plankton and plankton follows conditions. Any site giving you fixed months is '
        'guessing. Book through the Donsol municipal tourism office and ask what the sightings '
        'have been that week.</div></div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">Before you book a crossing</p><h2>Weather decides</h2>'
        '<p>Bicol takes more tropical cyclones than any other region in the Philippines. '
        'Boat crossings to Caramoan, Calaguas, Ticao and Catanduanes are suspended when the '
        'coast guard says so, and that call is usually correct.</p></div>'
        '<div class="btns">'
        '<a class="bt p" href="/tourism/getting-around/">Getting around Bicol</a>'
        '<a class="bt o" href="/tourism/things-to-do/">All eight places</a>'
        '<a class="bt o" href="/tourism/mayon/">Volcano alerts</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "ItemList", "name": "Beaches and islands of the Bicol Region",
           "numberOfItems": len(coast),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p[0]}
                               for i, p in enumerate(coast)]}]
    S.build("tourism/beaches/", "Bicol Beaches and Islands | Donsol, Caramoan, Calaguas",
            "Six coastal destinations in Bicol including pink sand at Matnog, whale sharks at "
            "Donsol and manta rays off Ticao, with the crossing conditions that decide access.",
            body, ld, "tour-beaches", CSS)


# ---------------------------------------------------------------- mayon

def build_mayon():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Tourism", "/tourism/"), ("Mayon and the volcanoes", "")]) +
        '<p class="kick">PHIVOLCS · live alert levels</p>'
        '<h1>Mayon and the volcanoes of Bicol</h1>'
        '<p class="lede2">Mayon is the reason most people come to Albay and it is an active '
        'volcano that has been in some state of unrest for most of 2026. Bulusan in Sorsogon '
        'has moved twice this year. Here is where both stand, with the date each level was '
        'set.</p>' + "".join(alert_card(v) for v in V.VOLCANOES) + LIVE + '</div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">What the levels mean</p><h2>Reading a PHIVOLCS alert</h2>'
        '<p>Five levels, 0 to 5. The important thing is that the Permanent Danger Zone does '
        'not shrink when the level drops.</p></div>'
        '<div class="g g3">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in [
                ("Level 0, normal", "No unrest detected. The Permanent Danger Zone is still "
                 "closed, because the zone is about what the volcano can do without warning, "
                 "not about what it is doing today."),
                ("Level 1, low-level unrest", "Detectable activity above background. Bulusan "
                 "sits here. Entry to the danger zone remains prohibited."),
                ("Level 2, moderate unrest", "Increasing unrest, with a possibility of "
                 "phreatic or minor eruptions. Mayon sits here as of 5 August 2026."),
                ("Level 3, intensified unrest", "Magma is at or near the crater and a "
                 "hazardous eruption is possible within weeks. Mayon was at this level from "
                 "6 January to 5 August 2026."),
                ("Level 4, hazardous eruption imminent", "Evacuation of an extended danger "
                 "zone. This is not a wait-and-see level."),
                ("Level 5, hazardous eruption ongoing", "Pyroclastic flows and ashfall are "
                 "happening. Evacuation zones widen."),
            ]) + '</div>'
        '<div class="note"><b>The Permanent Danger Zone is permanent.</b> Six kilometres at '
        'Mayon, four at Bulusan, at every alert level including zero. People do enter these '
        'zones. People have also died in them, and the 1814 eruption that buried Cagsawa is '
        'the reason the number exists.</div></div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">1814</p><h2>What Mayon has already done</h2>'
        '<p>On 1 February 1814 Mayon buried the town of Cagsawa under several hundred million '
        'cubic metres of tephra and lahar. An estimated 2,000 people were killed. The belfry '
        'is still standing and it is now the most photographed view of the volcano.</p></div>'
        '<div class="btns">'
        '<a class="bt p" href="/history/">The full chronology</a>'
        f'<a class="bt o ex" href="{V.PHIVOLCS}" target="_blank" rel="noopener noreferrer">'
        'PHIVOLCS live bulletins</a>'
        '<a class="bt o" href="/services/public-safety-disaster/">Disaster services</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "WebPage", "name": "Mayon and the volcanoes of Bicol",
           "url": "https://betterbicol.org/tourism/mayon/",
           "description": "Current PHIVOLCS alert levels for Mayon and Bulusan with danger "
                          "zone radii and the date each level was set."}]
    S.build("tourism/mayon/", "Mayon Volcano Alert Level Today | Bicol Volcanoes",
            "Current PHIVOLCS alert levels for Mayon and Bulusan with the date each was set, "
            "the permanent danger zones that never close, and what each level actually means.",
            body, ld, "tour-mayon", CSS)


# ---------------------------------------------------------------- getting around

def build_transport():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Tourism", "/tourism/"), ("Getting around", "")]) +
        '<p class="kick">Four airports, one highway, several ferries</p>'
        '<h1>Getting around Bicol</h1>'
        '<p class="lede2">The single most expensive mistake is flying into the wrong airport. '
        'Bicol has four, they serve different provinces, and the drive between them is not '
        'short.</p>'
        '<div class="apt">' + "".join(
            f'<div class="ap"><div class="ah2"><h3>{name}</h3>'
            f'<span class="code">{code}</span></div>'
            f'<p class="loc2">{loc}</p><p>{what}</p><p class="s">Source · {src}</p></div>'
            for name, loc, code, what, src in V.AIRPORTS) + '</div></div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">Overland and sea</p><h2>The rest of it</h2></div>'
        '<div class="g g2">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1.02rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in V.GETTING_AROUND) + '</div>'
        '<div class="note"><b>Fares are public.</b> Jeepney and tricycle fares are set by '
        'local ordinance and are supposed to be posted. If a posted fare and a quoted fare '
        'disagree, the posted one is the fare, and the ordinance is a public document your '
        'LGU should be able to produce.</div></div></section>'

        '<section class="sec"><div class="w"><div class="sh">'
        '<p class="kick">Roads</p><h2>Who builds the road you are driving on</h2>'
        '<p>National roads and bridges in Bicol are DPWH work, procured through district '
        'engineering offices. We publish all 17,200 contracts with the winning contractor and '
        'the value.</p></div><div class="btns">'
        '<a class="bt p" href="/projects/infrastructure/">Roads, bridges and buildings</a>'
        '<a class="bt o" href="/tourism/beaches/">Island crossings</a>'
        '<a class="bt o" href="/tourism/mayon/">Volcano alerts</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "WebPage", "name": "Getting around the Bicol Region",
           "url": "https://betterbicol.org/tourism/getting-around/"}]
    S.build("tourism/getting-around/", "Getting Around Bicol | Airports, Buses and Ferries",
            "Bicol's four airports and which province each serves, the Maharlika Highway, the "
            "Matnog ferry, and why weather is the real timetable for any island trip.",
            body, ld, "tour-transport", CSS)


# ---------------------------------------------------------------- where to stay

def build_stay():
    body = (
        '<div class="bb">' + S.TOPBAR + S.header() +
        '<section class="sec"><div class="w">' +
        S.crumb([("Home", "/"), ("Tourism", "/tourism/"), ("Where to stay", "")]) +
        '<p class="kick">A short page, on purpose</p>'
        '<h1>Where to stay in Bicol</h1>'
        '<p class="lede2">We do not run an accommodation directory and we are not going to '
        'publish one we cannot maintain. A hotel list that goes stale is worse than no list, '
        'because it looks current.</p>'
        '<div class="todo" style="margin-top:20px"><b>What we would need to do this properly</b>'
        'Accommodation businesses register with their LGU and are accredited by the Department '
        'of Tourism. That accreditation list is the honest basis for a directory: it says who '
        'is registered and inspected, not who paid for placement. We have not collected it '
        'yet. When we do, it goes in the <a href="/business/">business directory</a> and this '
        'page will point there.</div></div></section>'

        '<section class="sec alt"><div class="w"><div class="sh">'
        '<p class="kick">In the meantime</p><h2>What to actually use</h2></div>'
        '<div class="g g3">' + "".join(
            f'<div class="c"><h3 style="margin:0 0 8px;font-family:var(--fh);font-size:1rem;'
            f'color:var(--d)">{t}</h3><p style="margin:0;font-size:.88rem;color:var(--ink2);'
            f'line-height:1.6">{d}</p></div>' for t, d in [
                ("The municipal tourism office",
                 "Every city and most municipalities have one. They know which places are "
                 "operating this month, which is more than any website reliably does."),
                ("DOT accreditation",
                 "The Department of Tourism accredits accommodation. Accredited is not the "
                 "same as good, but it does mean inspected, and for an island trip that is "
                 "worth something."),
                ("Booking platforms, with a caveat",
                 "They work for Legazpi, Naga and Sorsogon City. Coverage thins fast outside "
                 "the cities, and for Caramoan, Calaguas and Catanduanes the operator's own "
                 "phone number is often the only real channel."),
            ]) + '</div>'
        '<div class="note"><b>One practical thing.</b> For anywhere reached by boat, confirm '
        'your accommodation the same day you confirm the crossing. If the crossing is '
        'cancelled and the booking is not refundable, you pay for a bed on an island you are '
        'not on.</div></div></section>'

        '<section class="sec"><div class="w"><div class="btns">'
        '<a class="bt p" href="/tourism/">Back to tourism</a>'
        '<a class="bt o" href="/tourism/getting-around/">Getting around</a>'
        '<a class="bt o" href="/lgus/">LGU contact pages</a>'
        '</div></div></section>' + S.footer() + '</div>')

    ld = [{"@type": "WebPage", "name": "Where to stay in Bicol",
           "url": "https://betterbicol.org/tourism/where-to-stay/"}]
    S.build("tourism/where-to-stay/", "Where to Stay in Bicol | An Honest Short Answer",
            "We do not run a hotel directory, and here is why that is the right call, plus "
            "the three channels that actually tell you what is operating in Bicol this month.",
            body, ld, "tour-stay", CSS)


build_hub()
build_things()
build_festivals()
build_food()
build_beaches()
build_mayon()
build_transport()
build_stay()
print("tourism: 8 pages built")
