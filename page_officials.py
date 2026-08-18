"""Elected officials, /albay/legazpi/officials/.

READ THIS BEFORE ADDING NAMES.

A name on this page is a claim about a real person holding real public office. It is the one
kind of content on this site where being wrong is not a typo, it is a defamation risk and it
destroys the thing that makes the whole portal worth building. So:

  1. No name is written here unless it came from a named, linkable source.
  2. Every name carries its source and the confidence level of that source.
  3. A seat we cannot fill renders as an empty seat that says so. It never renders as a
     plausible-looking placeholder, and it never gets quietly dropped so the list looks full.
  4. Partial results stay labelled partial until COMELEC's official canvass replaces them.

CURRENT STATE, Legazpi City

  Sourced   Mayor, vice mayor. Mayor confirmed twice, independently.
  Partial   City councillors. Eight names from a 100 percent precinct count that is still
            labelled partial and unofficial by its publisher. The seat total is unconfirmed,
            so the list is shown as incomplete rather than padded.
  Empty     All 70 barangays. 630-odd people. Not sourced, not invented. See BARANGAY_PLAN.

The barangay problem is arithmetic, not effort. One punong barangay, seven kagawad and one
SK chairperson is nine people per barangay. Legazpi alone is 630. Bicol's 3,471 barangays are
roughly 31,000 named individuals. That is a data pipeline off COMELEC and DILG records, not
something anyone types, and certainly not something a language model should produce from
memory. The page below is built to receive that data, and to be honest until it arrives.
"""
import os
import sys
# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import shell as S
from officials_css import CSS as OFF_CSS
from brgy_legazpi import BARANGAYS

LGU = {"name": "Legazpi", "formal": "City of Legazpi", "slug": "legazpi",
       "province": "Albay", "province_slug": "albay", "psgc": "0500506000"}
BASE = f'/{LGU["province_slug"]}/{LGU["slug"]}'

SRC_RAPPLER = ("Rappler 2025 election results, Legazpi City",
               "https://ph.rappler.com/elections/2025/local-race/albay/legazpi-city")
SRC_WIKI = ("Wikipedia, Legazpi, Albay", "https://en.wikipedia.org/wiki/Legazpi,_Albay")

# (office, name, party, confidence, note)
# confidence: "confirmed" = two independent sources, "partial" = one source, still unofficial
EXECUTIVE = [
    ("Mayor", "Hisham Ismail", "Lakas-CMD", "confirmed",
     "Former punong barangay of Cabangan West and president of the city's Liga ng mga "
     "Barangay. Reported as the youngest mayor in the city's history."),
    ("Vice Mayor", "Luis Gutierrez", "Lakas-CMD", "partial",
     "Presides over the Sangguniang Panlungsod."),
]

COUNCILLORS = [
    ("Vince Baltazar", "PDP-Laban"),
    ("Law Beltran", "Lakas-CMD"),
    ("Ismael Buban IV", "Lakas-CMD"),
    ("Alexander Jao", "Independent"),
    ("Butch Lucila", "Lakas-CMD"),
    ("JP Lee", "Lakas-CMD"),
    ("Charlton Lajara", "Lakas-CMD"),
    ("Sunshine Imperial", "Lakas-CMD"),
]

# Why the barangay table is empty, written out so the gap is a plan rather than a shrug.
BARANGAY_PLAN = [
    ("COMELEC canvass, 2025 BSKE",
     "The Barangay and Sangguniang Kabataan Elections produce an official per-barangay result. "
     "That is the primary record for punong barangay, the seven kagawad and the SK chairperson."),
    ("DILG barangay officials directory",
     "DILG maintains a standing directory that survives between elections and catches "
     "appointments and successions the election result never shows."),
    ("The barangay hall itself",
     "Every barangay posts its officials on a board at the hall. For the ones the national "
     "records miss, that board is the source, photographed and dated."),
]

body = []
A = body.append

A('<div class="bb">')
A(S.TOPBAR)
A(S.header())

A('<section class="hr hrl"><div class="w">'
  + S.crumb([("Home", "/"), (LGU["province"], f'/{LGU["province_slug"]}/'),
             (LGU["name"], f'{BASE}/'), ("Elected officials", f'{BASE}/officials/')]) +
  '<p class="kick">Legazpi City · Albay</p>'
  '<h1>Who governs Legazpi</h1>'
  '<p class="ld">The mayor, the vice mayor, the Sangguniang Panlungsod and all 70 barangays. '
  'Every name carries the record it came from, and every seat we cannot yet source says so.</p>'
  '</div></section>')

# Confidence key. Put it above the names, not in a footnote, so nobody reads a partial
# result as settled.
A('<section class="sec"><div class="w">'
  '<div class="wall"><b>How to read this page.</b>'
  '<p>The 2025 national and local election results are still published as partial and '
  'unofficial by the outlets that counted them, even at 100 percent of precincts reporting. '
  'We label each name accordingly and will replace these with COMELEC\'s official canvass when '
  'it is available. Nothing here is our own estimate.</p>'
  '<p class="keys"><span class="k k-confirmed">Confirmed</span> two independent sources agree'
  '<span class="k k-partial">Partial</span> one source, still labelled unofficial'
  '<span class="k k-empty">Not sourced</span> we do not know, and will not guess</p>'
  '</div></div></section>')

# Executive
A('<section class="sec alt"><div class="w"><div class="sh">'
  '<p class="kick">City executive</p><h2>Mayor and vice mayor</h2>'
  '<p>Elected 12 May 2025, term running to 2028.</p></div>')
A('<div class="g g3">' + "".join(
    f'<div class="off"><span class="k k-{conf}">{conf.title()}</span>'
    f'<p class="post">{office}</p><h3>{name}</h3>'
    f'<p class="party">{party}</p><p class="bio">{note}</p></div>'
    for office, name, party, conf, note in EXECUTIVE) + '</div></div></section>')

# Council
A('<section class="sec"><div class="w"><div class="sh">'
  '<p class="kick">Sangguniang Panlungsod</p><h2>City councillors</h2>'
  '<p>The council that passes Legazpi\'s ordinances and approves its budget.</p></div>')
A('<div class="g g4">' + "".join(
    f'<div class="off sm"><span class="k k-partial">Partial</span>'
    f'<h3>{name}</h3><p class="party">{party}</p></div>'
    for name, party in COUNCILLORS) + '</div>')
A('<div class="note"><b>This list is incomplete, and we would rather say so.</b> '
  f'These are the {len(COUNCILLORS)} highest-polling councillor candidates from a count its '
  'publisher still labels partial and unofficial. We have not confirmed how many seats the '
  'Sangguniang Panlungsod has, so we are not filling the rest from guesswork. The ex-officio '
  'members, the Liga ng mga Barangay president and the SK federation president, are also not '
  'yet sourced.</div>')
A('</div></section>')

# Barangays
A('<section class="sec alt" id="barangays"><div class="w"><div class="sh">'
  '<p class="kick">Barangay level</p><h2>All 70 barangays</h2>'
  '<p>Every barangay in Legazpi, confirmed against the PSA standard geographic code. The '
  'officials for each are not published yet, and the table says so rather than showing you a '
  'blank you might mistake for a vacancy.</p></div>'
  '<div class="btbl"><div class="btr bth"><span>No.</span><span>Barangay</span>'
  '<span>PSGC code</span><span>Punong Barangay</span></div>' +
  "".join(f'<div class="btr"><span class="bno">{num}</span>'
          f'<span class="bnm">{name}</span>'
          f'<span class="bcd">{code}</span>'
          f'<span class="k k-empty">Not sourced</span></div>'
          for code, num, name in BARANGAYS) +
  '</div></div></section>')

# The plan for filling it
A('<section class="sec"><div class="w"><div class="sh">'
  '<p class="kick">What happens next</p><h2>Where the barangay names will come from</h2>'
  '<p>Nine officials per barangay, one punong barangay, seven kagawad and one SK chairperson, '
  f'is about {len(BARANGAYS) * 9} people for Legazpi alone and roughly 31,000 across Bicol\'s '
  '3,471 barangays. That is a records job with three sources, in this order.</p></div>')
A('<div class="g g3">' + "".join(
    f'<div class="c"><h3>{t}</h3><p>{d}</p></div>' for t, d in BARANGAY_PLAN) + '</div>')
A('</div></section>')

# Sources
A('<section class="sec alt"><div class="w"><div class="sh">'
  '<p class="kick">Provenance</p><h2>Every source on this page</h2></div>'
  '<ul class="prov2">'
  f'<li><a href="{SRC_RAPPLER[1]}" rel="noopener nofollow">{SRC_RAPPLER[0]}</a>'
  '<span>Mayor, vice mayor and councillor names. Published as partial and unofficial.</span></li>'
  f'<li><a href="{SRC_WIKI[1]}" rel="noopener nofollow">{SRC_WIKI[0]}</a>'
  '<span>Second confirmation of the mayor and his background.</span></li>'
  f'<li><a href="https://psa.gov.ph/classification/psgc/barangays/{LGU["psgc"]}" '
  'rel="noopener nofollow">PSA PSGC, City of Legazpi</a>'
  '<span>All 70 barangay names and codes.</span></li>'
  '<li><a href="https://comelec.gov.ph/" rel="noopener nofollow">Commission on Elections</a>'
  '<span>Official canvass, which will replace the partial figures above.</span></li>'
  '</ul></div></section>')

A('<section class="sec"><div class="w"><div class="cta">'
  '<h2>Know who holds office in your barangay?</h2>'
  '<p>A photo of the officials board at your barangay hall, dated, is enough to fill a row. '
  'Seventy rows and Legazpi is done.</p>'
  '<a class="bt p" href="/about/#contribute">Send what you have</a>'
  '</div></div></section>')

A(S.footer())
A('</div>')

CSS = OFF_CSS


TITLE = "Legazpi City Mayor and Officials 2026 | 70 Barangays"
META = ("Who governs Legazpi City in 2026: Mayor Hisham Ismail, the vice mayor, the "
        "Sangguniang Panlungsod and all 70 barangays, with a source against every name.")

LD = [
    {"@type": "WebPage", "@id": f'{S.SITE}{BASE}/officials/#page',
     "url": f'{S.SITE}{BASE}/officials/', "name": TITLE,
     "isPartOf": {"@id": f"{S.SITE}/#site"}},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{S.SITE}/"},
        {"@type": "ListItem", "position": 2, "name": "Albay",
         "item": f'{S.SITE}/{LGU["province_slug"]}/'},
        {"@type": "ListItem", "position": 3, "name": "Legazpi", "item": f'{S.SITE}{BASE}/'},
        {"@type": "ListItem", "position": 4, "name": "Elected officials",
         "item": f'{S.SITE}{BASE}/officials/'}]},
    # Only the confirmed office holder gets a Person entity. Emitting structured data for a
    # partial result would hand a search engine a fact we ourselves have flagged as unsettled.
    {"@type": "GovernmentOrganization", "@id": f'{S.SITE}{BASE}/#govt',
     "name": "City Government of Legazpi",
     "areaServed": {"@type": "City", "name": "City of Legazpi"},
     "employee": {"@type": "Person", "name": "Hisham Ismail", "jobTitle": "Mayor"}},
    {"@type": "ItemList", "name": "Barangays of the City of Legazpi",
     "numberOfItems": len(BARANGAYS),
     "itemListElement": [{"@type": "ListItem", "position": num, "name": f"Barangay {num} {name}"}
                         for code, num, name in BARANGAYS]},
]

S.build(f'{LGU["province_slug"]}/{LGU["slug"]}/officials/', TITLE, META,
        "".join(body), LD, "legazpi-officials", page_css=CSS)
