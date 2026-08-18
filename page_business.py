"""BetterBicol business directory, /business/.

This is the commercial layer. It sits on the same domain as the civic data because that is
where the traffic and the topical authority are, but it is deliberately walled off:

  - Its own namespace, /business/, never mixed into the LGU or transparency pages.
  - Paid placement only ever reorders results inside /business/. It cannot touch a budget
    figure, an officials list, or an ordinance page. That separation is stated on the page,
    not just intended, because the whole site's value is that nothing on it is for sale.
  - Every listing carries a source or a claim status, same standard as the civic side.

Prices below are LAUNCH DRAFT figures. Win sets the real ones.
"""
import os
import sys
# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from data import PROVINCES, REGION
from assets import ICONS
import shell as S

n = lambda v: f"{v:,}"

# Categories are the ones a Bicolano actually searches for, ordered by commercial intent
# rather than alphabetically. Trades and services first, because those are the businesses
# that pay to be found. No listing counts printed: we have no listings yet and inventing
# them would be the first lie on a site whose pitch is that it does not estimate.
CATEGORIES = [
    ("Food and Restaurants", "food-restaurants", "Carinderias, cafes, resorts and catering across the region.", "building"),
    ("Hotels and Accommodation", "hotels-accommodation", "Hotels, inns, homestays and resorts near Mayon, Donsol and Caramoan.", "building"),
    ("Construction and Hardware", "construction-hardware", "Contractors, hardware suppliers, aggregates and heavy equipment.", "building"),
    ("Automotive and Repair", "automotive-repair", "Casas, talyers, parts, tyres and motorcycle service.", "building"),
    ("Health and Medical", "health-medical", "Clinics, dental, diagnostic labs, pharmacies and optical.", "heart"),
    ("Professional Services", "professional-services", "Accounting, legal, architecture, engineering and surveying.", "doc"),
    ("Retail and Shopping", "retail-shopping", "Groceries, apparel, appliances, agri-supply and sari-sari wholesale.", "coin"),
    ("Financial Services", "financial-services", "Banks, lending, pawnshops, remittance and insurance.", "coin"),
    ("Real Estate", "real-estate", "Brokers, developers, lot listings and property management.", "building"),
    ("Transport and Logistics", "transport-logistics", "Van rental, trucking, courier, ferry and habal-habal operators.", "wrench"),
    ("Education and Training", "education-training", "Review centres, tutorials, TESDA training and driving schools.", "cap"),
    ("Agriculture and Fisheries", "agriculture-fisheries", "Feeds, veterinary, farm supply, fish trading and cold storage.", "tree"),
    ("Events and Media", "events-media", "Photo and video, printing, sound systems, catering and coordination.", "doc"),
    ("Home and Personal Services", "home-personal-services", "Aircon, electrical, plumbing, laundry, salons and barbershops.", "home"),
    ("Technology and Internet", "technology-internet", "Computer shops, ISPs, repair, web design and digital marketing.", "shield"),
    ("Tourism and Activities", "tourism-activities", "Tour operators, ATV and island hopping, dive shops and guides.", "tree"),
]

# ── Pricing, switched OFF for launch ────────────────────────────────────────────────
# Kept as data, not deleted, because the tier structure is the plan and retyping it later
# invites drift. Set PRICING_LIVE = True and the section renders again.
#
# Why it is off: an empty directory that already has a rate card reads like a shop with a
# till and no stock. Free-for-everyone until there is enough inventory that a paid tier
# buys something real, then prices go up with a date on them.
PRICING_LIVE = False

TIERS = [
    ("Free", "₱0", "forever", False, [
        "Name, address, phone and hours",
        "One category, one town",
        "Appears in search and category pages",
        "Anyone can submit, you can claim it",
    ], "Get listed free", "/business/submit/"),
    ("Verified", "₱2,500", "per year", True, [
        "Everything in Free",
        "Verified badge, checked against DTI or SEC registration",
        "Website, email and social links",
        "Photos, full description and service list",
        "Ranks above unverified in its category",
    ], "Get verified", "/business/verify/"),
    ("Featured", "₱7,500", "per year", False, [
        "Everything in Verified",
        "Top placement in your category and town",
        "Featured card on the province page",
        "Up to three categories",
        "Monthly view and click report",
    ], "Talk to us", "/business/featured/"),
]

# ── Sample listings ─────────────────────────────────────────────────────────────────
# These are DESIGN SAMPLES, not businesses. Every one carries a visible Example badge and
# a placeholder phone in the 555 range so nobody mistakes a demo card for a real entry, and
# so no actual Bicol business gets its details published here without asking.
# Replace this list with real records once the submission form is live.
SAMPLES = [
    ("Example Hardware and Construction Supply", "Construction and Hardware",
     "Legazpi, Albay", "verified",
     "Cement, steel, plywood and hand tools. Delivery within Albay.",
     "Rizal Street, Barangay 44 Pawa", "(052) 555 0100", "Mon to Sat, 7am to 6pm"),
    ("Example Diagnostic and Medical Clinic", "Health and Medical",
     "Naga City", "verified",
     "Laboratory, X-ray and ultrasound. Walk-ins accepted before 3pm.",
     "Panganiban Drive", "(054) 555 0142", "Mon to Sat, 6am to 5pm"),
    ("Example Van Rental and Tours", "Transport and Logistics",
     "Daraga, Albay", "claimed",
     "Airport transfers, Mayon ATV runs and Caramoan trips. Seats 12.",
     "Near Daraga Church", "0917 555 0188", "Daily, 5am to 9pm"),
    ("Example Bakery and Coffee", "Food and Restaurants",
     "Sorsogon City", "unclaimed",
     "Pan de sal, pili tarts and brewed coffee. Dine in and take out.",
     "Magsaysay Street", "(056) 555 0163", "Daily, 5am to 8pm"),
]

BADGES = {
    "verified": ("Verified", "Checked against DTI or SEC registration"),
    "claimed": ("Claimed", "The owner manages this listing"),
    "unclaimed": ("Unclaimed", "Submitted by someone else, owner can take it over"),
}

FAQ = [
    ("How much does a listing cost?",
     "Nothing. Every listing is free while the directory is being built, with no card and no "
     "trial that quietly turns into a bill. Paid options will come later, they will be optional, "
     "and the free tier stays free."),
    ("Does anything on this site influence the government data?",
     "No, and it never will. Nothing in this directory has any effect on a budget figure, "
     "officials list, ordinance or transparency page. Those come from government records and "
     "are not for sale at any price."),
    ("What does Verified mean?",
     "That we checked the business exists as registered, against DTI for sole proprietors or "
     "SEC for corporations, and that the contact details reach the business. It is not a "
     "quality rating and we do not vouch for anyone's work."),
    ("Can I list a business that is not in Bicol?",
     "No. This directory covers the six provinces of the Bicol Region only. That limit is the "
     "point, a national directory would be shallower everywhere."),
    ("Someone listed my business without asking. What now?",
     "Claim it and it becomes yours to edit, or ask us to remove it. Free listings can be "
     "submitted by anyone, which is how directories fill up, but the owner always wins a dispute."),
    ("How do I get removed?",
     "Email the takedown address on the corrections page with proof you represent the business. "
     "We remove on request, no argument and no retention offer."),
]

body = []
A = body.append

A('<div class="bb">')
A(S.TOPBAR)
A(S.header())

# Hero. Deliberately lighter than the civic homepage hero: this is a commercial section and
# dressing it in the same full-bleed Mayon artwork would blur the line the page is drawing.
A('<section class="hr hrb"><div class="w">'
  + S.crumb([("Home", "/"), ("Business directory", "/business/")]) +
  '<p class="kick">Bicol Business Directory</p>'
  '<h1>Every business in Bicol,<br><em>findable</em>.</h1>'
  '<p class="ld">A directory for the six provinces of Region V. Free to be listed, free to '
  'search, and kept separate from the government data on the rest of this site.</p>'
  '<div class="btns"><a class="bt p" href="#categories">Browse by category</a>'
  '<a class="bt s" href="#listings">See a sample listing</a></div>'
  '</div></section>')

# The separation notice. First thing under the hero on purpose.
A('<section class="sec"><div class="w">'
  '<div class="wall"><b>Where the money can and cannot reach.</b>'
  '<p>BetterBicol publishes government records for 120 LGUs and takes no money to do it. '
  'This directory is how the hosting and the data work get paid for. Paid placement moves a '
  'listing up inside this section and nowhere else. No budget, officials list, ordinance or '
  'transparency page on this site can be bought, edited or removed by a paying business, and '
  'no advertiser sees them before you do.</p></div>'
  '</div></section>')

# Categories
A('<section class="sec alt" id="categories"><div class="w"><div class="sh">'
  '<p class="kick">Categories</p><h2>What are you looking for</h2>'
  '<p>Sixteen categories chosen for how people actually search, not how a chamber of commerce '
  'files things. Every listing sits in a category and a town.</p></div>')
# The whole card is clickable via data-href, but the anchor only ever wraps the heading
# text. Wrapping <h3> and <p> in an <a> is the wpautop trap from the gotcha list.
A('<div class="g g4">' + "".join(
    f'<div class="c" data-href="/business/{s}/"><div class="ic">'
    f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS.get(i, ICONS["doc"])}</svg></div>'
    f'<h3><a href="/business/{s}/">{t}</a></h3><p>{d}</p></div>'
    for t, s, d, i in CATEGORIES) + '</div></div></section>')

# Browse by place
A('<section class="sec"><div class="w"><div class="sh">'
  '<p class="kick">Location</p><h2>Browse by province</h2>'
  f'<p>Every listing is pinned to one of the {REGION["municipalities"] + REGION["cities"]} '
  'cities and municipalities of Bicol, so a search for a town returns that town.</p></div>')
A('<div class="g g3">' + "".join(
    f'<div class="c" data-href="/business/{p["slug"]}/">'
    f'<h3><a href="/business/{p["slug"]}/">{p["name"]}</a></h3>'
    f'<p>{p["n_cities"] + p["n_munis"]} cities and municipalities · '
    f'{n(p["barangays"])} barangays</p></div>' for p in PROVINCES) + '</div></div></section>')

# Sample listings. Shows the card design and what a filled directory looks like, without
# publishing any real business's details before they have agreed to be here.
A('<section class="sec alt" id="listings"><div class="w"><div class="sh">'
  '<p class="kick">Listings</p><h2>How a listing looks</h2>'
  '<p>The directory is empty on purpose, it opens as businesses add themselves. These four are '
  'design samples so you can see the format before you submit.</p></div>')


def listing_card(name, cat, place, status, blurb, addr, phone, hours):
    label, tip = BADGES[status]
    return (f'<div class="lst"><div class="lsh">'
            f'<div><h3>{name}</h3>'
            f'<p class="meta">{cat} · {place}</p></div>'
            f'<span class="bdg b-{status}" title="{tip}">{label}</span></div>'
            f'<p class="blurb">{blurb}</p>'
            f'<dl class="lsd"><dt>Address</dt><dd>{addr}</dd>'
            f'<dt>Phone</dt><dd>{phone}</dd>'
            f'<dt>Hours</dt><dd>{hours}</dd></dl>'
            f'<span class="demo">Example listing</span></div>')


A('<div class="g g4 lsg">' + "".join(listing_card(*s) for s in SAMPLES) + '</div>')
A('<div class="note"><b>These are samples, not businesses.</b> The names, numbers and '
  'addresses are placeholders. No real Bicol business appears here until its owner submits it '
  'or claims it.</div>')
A('</div></section>')

# Pricing. Off for launch, see PRICING_LIVE at the top of this file.
if PRICING_LIVE:
    A('<section class="sec" id="pricing"><div class="w"><div class="sh">'
      '<p class="kick">Pricing</p><h2>Get your business listed</h2>'
      '<p>Free stays free. Paid tiers buy position and proof, never a claim we cannot check.</p>'
      '</div>')

    def tier_card(name, price, per, best, feats, cta, href):
        cls = "tier best" if best else "tier"
        tag = '<span class="tag">Most popular</span>' if best else ""
        btn = "p" if best else "o"
        lis = "".join(f"<li>{f}</li>" for f in feats)
        return (f'<div class="{cls}">{tag}<h3>{name}</h3>'
                f'<p class="price">{price}<small>{per}</small></p>'
                f'<ul>{lis}</ul>'
                f'<a class="bt {btn}" href="{href}">{cta}</a></div>')

    A('<div class="g g3 tiers">' + "".join(tier_card(*t) for t in TIERS) + '</div>')
    A('<div class="note"><b>Launch pricing.</b> Introductory rates for the first year while the '
      'directory fills up. Existing listings keep their rate at renewal.</div>')
    A('</div></section>')
else:
    A('<section class="sec" id="pricing"><div class="w"><div class="sh">'
      '<p class="kick">Cost</p><h2>Free, all of it, while we build this</h2>'
      '<p>No card, no trial, no tier that quietly becomes a bill.</p></div>'
      '<div class="free"><div>'
      '<p class="big">₱0</p><p class="sub">Every listing, every category, every town.</p></div>'
      '<ul><li>Name, address, phone, hours and a description</li>'
      '<li>Your category and your town, so local searches find you</li>'
      '<li>A verified badge once we can check your DTI or SEC registration</li>'
      '<li>Claim a listing someone else submitted for you</li></ul>'
      '</div>'
      '<div class="note"><b>Paid options come later, and they will be optional.</b> Charging for '
      'position in an empty directory would be selling shelf space in an empty shop. When there '
      'is enough here that placement is worth something, we will say so with a date on it. The '
      'free tier stays free.</div>'
      '</div></section>')

# What a listing gets you, the honest version
A('<section class="sec"><div class="w"><div class="sh">'
  '<p class="kick">Why here</p><h2>What a listing on BetterBicol is worth</h2></div>')
A('<div class="g g3">'
  '<div class="c"><h3>The traffic is already civic</h3><p>People arrive looking for a business '
  'permit, a tax deadline or a barangay clearance. A hardware shop or an accountant sitting '
  'next to that is in front of someone already transacting.</p></div>'
  '<div class="c"><h3>Region-deep, not nationwide-thin</h3><p>National directories carry a few '
  'Bicol entries each. This one covers 120 LGUs down to the barangay, so a search for a small '
  'town returns that town instead of the nearest city.</p></div>'
  '<div class="c"><h3>Nothing is invented</h3><p>No fake review counts, no scraped listings '
  'padding the numbers, no rating you cannot trace. That is why the civic data ranks, and the '
  'directory is held to the same rule.</p></div>'
  '</div></div></section>')

# FAQ, PAA-shaped
A('<section class="sec alt"><div class="w"><div class="sh">'
  '<p class="kick">Questions</p><h2>People also ask</h2></div><div class="faq">' +
  "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ) +
  '</div></div></section>')

A('<section class="sec"><div class="w"><div class="cta">'
  '<h2>Run a business in Bicol?</h2>'
  '<p>Add it in a few minutes. Free listings need a name, an address and a working phone '
  'number, nothing else.</p>'
  '<a class="bt p" href="/business/submit/">Add your business</a>'
  '</div></div></section>')

A(S.footer())
A('</div>')

CSS = """
.bb .hrb{min-height:0;padding:34px 0 60px}
.bb .hrb h1{max-width:none;font-size:clamp(1.85rem,1rem+2.4vw,2.9rem);line-height:1.1}
.bb .hrb .ld{max-width:56ch}
.bb .wall{border:1px solid var(--ln);border-left:3px solid var(--a);border-radius:0 var(--r) var(--r) 0;background:var(--pg);padding:22px 26px}
.bb .wall b{font-family:var(--fh);color:var(--d);font-size:1.02rem;display:block;margin-bottom:6px}
.bb .wall p{margin:0;color:var(--ink2);font-size:.94rem}
.bb .tiers{align-items:stretch}
.bb .tier{background:var(--pg);border:1px solid var(--ln);border-radius:var(--r);padding:26px 24px;display:flex;flex-direction:column;position:relative}
.bb .tier.best{border-color:var(--a);box-shadow:0 18px 40px -22px rgba(192,90,25,.45)}
.bb .tier .tag{position:absolute;top:-11px;left:24px;background:var(--a);color:#fff;font-size:.68rem;font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:4px 11px;border-radius:99px}
.bb .tier h3{color:var(--d);font-size:1.1rem;margin-bottom:4px}
.bb .tier .price{font-family:var(--fh);font-size:2rem;font-weight:800;color:var(--d);margin:0 0 18px;letter-spacing:-.03em}
.bb .tier .price small{display:block;font-family:var(--fb);font-size:.82rem;font-weight:500;color:var(--ink3);letter-spacing:0}
.bb .tier ul{list-style:none;margin:0 0 22px;padding:0;flex:1}
.bb .tier li{position:relative;padding:0 0 9px 22px;font-size:.9rem;color:var(--ink2)}
.bb .tier li::before{content:"";position:absolute;left:2px;top:.52em;width:9px;height:5px;border-left:2px solid var(--b2);border-bottom:2px solid var(--b2);transform:rotate(-45deg)}

.bb .bt.o{background:var(--pg);color:var(--d);border-color:var(--ln)}
.bb .bt.o:hover{border-color:var(--b2);color:var(--b);text-decoration:none}
.bb .tier .bt{width:100%;text-align:center}

.bb .lsg{align-items:stretch}
.bb .lst{position:relative;background:var(--pg);border:1px solid var(--ln);border-radius:var(--r);padding:22px 24px 46px}
.bb .lsh{display:flex;gap:14px;justify-content:space-between;align-items:flex-start;margin-bottom:10px}
.bb .lst h3{margin:0 0 3px;color:var(--d);font-size:1.05rem}
.bb .lst .meta{margin:0;font-size:.83rem;color:var(--ink3);font-weight:600}
.bb .lst .blurb{margin:0 0 14px;font-size:.92rem;color:var(--ink2)}
.bb .bdg{flex:none;font-size:.66rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:5px 10px;border-radius:99px;border:1px solid currentColor;white-space:nowrap;cursor:help}
.bb .b-verified{color:var(--b)}
.bb .b-claimed{color:var(--ink2)}
.bb .b-unclaimed{color:var(--a3)}
.bb .lsd{margin:0;padding-top:14px;border-top:1px solid var(--ln);display:grid;grid-template-columns:auto 1fr;gap:6px 16px;font-size:.87rem}
.bb .lsd dt{color:var(--ink3);font-weight:600}
.bb .lsd dd{margin:0;color:var(--ink);font-weight:600;text-align:right}
.bb .demo{position:absolute;left:24px;bottom:16px;font-size:.68rem;font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:var(--ink3);background:var(--pg2);border-radius:99px;padding:4px 11px}
.bb .free{display:grid;grid-template-columns:minmax(190px,.5fr) 1fr;gap:24px 40px;align-items:center;background:var(--pg);border:1px solid var(--ln);border-radius:var(--r);padding:30px 32px}
.bb .free .big{font-family:var(--fh);font-size:3.4rem;font-weight:800;color:var(--b);margin:0;line-height:1;letter-spacing:-.04em}
.bb .free .sub{margin:8px 0 0;font-size:.9rem;color:var(--ink2)}
.bb .free ul{list-style:none;margin:0;padding:0}
.bb .free li{position:relative;padding:0 0 10px 24px;font-size:.94rem;color:var(--ink2)}
.bb .free li::before{content:"";position:absolute;left:2px;top:.55em;width:10px;height:5px;border-left:2px solid var(--b2);border-bottom:2px solid var(--b2);transform:rotate(-45deg)}
.bb .free li:last-child{padding-bottom:0}
@media(max-width:720px){.bb .free{grid-template-columns:1fr}}
.bb .faq details{border-bottom:1px solid var(--ln)}
.bb .faq summary{cursor:pointer;list-style:none;padding:17px 30px 17px 0;font-family:var(--fh);font-weight:700;color:var(--d);position:relative;font-size:1rem}
.bb .faq summary::-webkit-details-marker{display:none}
.bb .faq summary::after{content:"";position:absolute;right:6px;top:24px;width:9px;height:9px;border-right:2px solid var(--ink3);border-bottom:2px solid var(--ink3);transform:rotate(45deg)}
.bb .faq details[open] summary::after{transform:rotate(-135deg);top:27px}
.bb .faq p{margin:0 0 18px;color:var(--ink2);font-size:.94rem;max-width:78ch}
.bb .faq details::details-content{content-visibility:visible;block-size:auto}
.bb .faq details:not([open])::details-content{content-visibility:hidden;block-size:0}
"""

TITLE = "Bicol Business Directory | Local Businesses in Region V"
META = ("Find businesses across the six provinces of Bicol. Free listings, verified badges "
        "checked against DTI and SEC records, no paid influence on government data.")

LD = [
    {"@type": "WebPage", "@id": f"{S.SITE}/business/#page",
     "url": f"{S.SITE}/business/", "name": TITLE,
     "isPartOf": {"@id": f"{S.SITE}/#site"},
     "about": {"@type": "AdministrativeArea", "name": "Bicol Region",
               "alternateName": "Region V", "addressCountry": "PH"}},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{S.SITE}/"},
        {"@type": "ListItem", "position": 2, "name": "Business directory",
         "item": f"{S.SITE}/business/"}]},
    {"@type": "ItemList", "name": "Business categories in the Bicol Region",
     "numberOfItems": len(CATEGORIES),
     "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": t,
                          "url": f"{S.SITE}/business/{s}/"}
                         for i, (t, s, _, _) in enumerate(CATEGORIES)]},
    {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q,
         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
]

S.build("business/", TITLE, META, "".join(body), LD, "business", page_css=CSS)
