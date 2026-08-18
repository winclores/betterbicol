"""LGU website transparency audit, Bicol Region. Run 17 August 2026.

This is original research. Nobody else has published a compliance check of Bicol LGU
websites, which is the whole reason it belongs here rather than another page of links to
DILG.

Method, stated plainly because the method is the limit of the claim: each site's HOMEPAGE
was fetched and checked for a link or section matching each of twelve disclosures. A site
that publishes its budget but does not link it from the homepage scores zero here and that
is not the same thing as not publishing it. The score measures findability, not compliance.
A resident who cannot find it from the front page might as well be told it does not exist,
so findability is worth measuring on its own, but it is not a legal finding and this file
does not pretend otherwise.

Five sites could not be scored at all, and why they could not is itself the finding:

  Iriga City         returns HTTP 403 to automated requests
  Ligao City         returns HTTP 403 to automated requests
  Masbate City       returns HTTP 403 to automated requests
  Tabaco City        requesting https:// returns a 302 to the http:// address, so there is
                     no working TLS on the city government site
  Sorsogon Province  serves "Javascript is required" instead of content, which blocks
                     search engines and anyone on a slow connection

Corrected 17 August 2026. An earlier version of this file recorded Masbate City and
Sorsogon City as having no website at all. Both have one. Masbate City returns 403 to
automated requests and Sorsogon City serves "noindex, nofollow", so neither surfaced in a
search, and we concluded absence from our own failure to find them. Sorsogon City in fact
has the third strongest disclosure record in the region. The rows are fixed, the mistake is
recorded, and the lesson is in the method note above: this audit measures findability, and
we managed to demonstrate that on ourselves.

And the one that should not be possible:

  fdpp.dilg.gov.ph   The DILG Full Disclosure Policy Portal, the national portal that holds
                     every LGU's mandated postings, does the same thing Tabaco does.
                     Requesting https:// returns a 302 to the http:// address. The national
                     transparency portal has no working TLS.

Verified 17 August 2026. Websites change. Every row carries the date it was checked, and if
one of these is wrong today we want to hear about it.
"""

AUDITED = "17 August 2026"

# The twelve disclosures checked, in the order they appear in the table.
CHECKS = [
    ("seal", "Transparency Seal"),
    ("fdp", "Full Disclosure Policy"),
    ("budget", "Annual budget"),
    ("bids", "Bids and procurement"),
    ("bac", "Bids and Awards Committee"),
    ("app", "Annual Procurement Plan"),
    ("charter", "Citizens Charter"),
    ("ord", "Ordinances"),
    ("eo", "Executive orders"),
    ("saln", "SALN"),
    ("coa", "COA audit reports"),
    ("officials", "Elected officials"),
]

# name, level, url, set of found keys, last visible update, note
SCORED = [
    ("Naga City", "Independent city", "https://www2.naga.gov.ph/",
     {"fdp", "budget", "bids", "charter", "ord", "eo", "officials"}, "16 August 2026",
     "The best LGU site in Bicol and it is not close. Runs a separate People's Budget "
     "Portal. Content sits on the www2 subdomain while naga.gov.ph is the canonical "
     "reference, which splits citations and search authority between two hostnames."),
    ("Milagros", "Municipality, Masbate", "https://milagrosmasbate.gov.ph/",
     {"seal", "fdp", "bids", "charter", "ord", "eo", "officials"}, "14 August 2026",
     "A municipality on a proper gov.ph domain, updated this month, that beats every "
     "province in the region and its own provincial capital. Masbate City has a site; it "
     "blocks automated access, so we could not score it."),
    ("Sorsogon City", "Component city, Sorsogon", "https://sorsogoncity.gov.ph/",
     {"fdp", "bids", "bac", "app", "charter", "eo"}, "28 July 2026",
     "The third best disclosure record in the region, and almost nobody can find it. The "
     "site publishes a Full Disclosure Policy section, a BAC bulletin board, an Annual "
     "Procurement Plan, a Citizens Charter and executive orders. It also serves "
     "\"noindex, nofollow\" to search engines, which instructs Google not to list any of "
     "it. A city that does the work and then tells the search engines to ignore it gets "
     "no credit from the residents it was for."),
    ("Masbate", "Province", "https://masbate.mycreativepanda.com/",
     {"seal", "charter", "ord", "eo", "officials"}, "15 November 2025",
     "Hosted on a web vendor's subdomain rather than a government domain. No masbate.gov.ph "
     "exists. A provincial government reachable only through a supplier's hostname has no "
     "control over its own address."),
    ("Camarines Norte", "Province", "https://camsnorte.com/",
     {"seal", "bids", "bac", "app", "charter"}, "1 June 2026",
     "The strongest procurement disclosure of any province here: Invitation to Bid, Notice "
     "of Award and an Annual Procurement Plan, all linked from the front page. Runs on a "
     ".com rather than a government domain."),
    ("Camarines Sur", "Province", "https://www.camarinessur.gov.ph/",
     {"seal", "bids", "bac", "charter"}, "12 August 2026",
     "Current, on a proper gov.ph domain, with a working bidding and procurement list. No "
     "budget documents or issuances reachable from the homepage."),
    ("Legazpi City", "Component city, Albay", "https://legazpi.gov.ph/",
     {"seal"}, "July 2026",
     "The regional centre of Bicol. Current and well maintained as a news site. The "
     "Transparency Seal link exists; nothing else on this list is reachable from the front "
     "page, including the list of city officials."),
    ("Albay", "Province", "https://albay.gov.ph/",
     set(), "18 January 2023",
     "Nothing on this list is linked from the homepage. The most recent item of any kind is "
     "from January 2023, which makes this the province of 1.38 million people whose website "
     "has not been updated in over three years."),
    ("Catanduanes", "Province", "https://catanduanes.gov.ph/",
     set(), "13 December 2018",
     "Nothing on this list is linked. Last visible content is from December 2018. A second "
     "site at provinceofcatanduanes.gov.ph looks newer but returns HTTP 403 to automated "
     "requests, so we could not check it."),
]

# name, level, url or None, what happened
UNSCORED = [
    ("Iriga City", "Component city, Camarines Sur", "https://iriga.gov.ph/",
     "Returns HTTP 403 to automated requests. The site is live in a browser. Blocking "
     "automated access also blocks the tools that would index its disclosures."),
    ("Ligao City", "Component city, Albay", "https://ligaocity.albay.gov.ph/",
     "Returns HTTP 403 to automated requests. Hosted under the albay.gov.ph domain rather "
     "than its own."),
    ("Tabaco City", "Component city, Albay", "http://tabacocity.com.ph/",
     "No working TLS. Requesting the https:// address returns a 302 redirect back to "
     "http://, so the connection cannot be secured. Also on a .com.ph rather than a "
     "government domain."),
    ("Sorsogon", "Province", "https://sorsogon.gov.ph/",
     "Serves the text \"Javascript is required. Please enable javascript before you are "
     "allowed to see this page\" in place of content. Search engines, screen readers and "
     "anyone on a slow connection get nothing."),
    ("Masbate City", "Component city, Masbate", "https://cityofmasbate.gov.ph/",
     "Returns HTTP 403 to automated requests, the third Bicol city to do so. Corrected on "
     "17 August 2026: we first recorded this city as having no website at all, because a "
     "search for it returned nothing official. The site exists. Our search method was the "
     "problem, and the correction is logged here rather than quietly applied."),
]

FDPP = {
    "name": "DILG Full Disclosure Policy Portal",
    "url": "http://fdpp.dilg.gov.ph/",
    "finding": "Requesting https://fdpp.dilg.gov.ph/ returns a 302 redirect to the http:// "
               "address. The national portal that holds every LGU's mandated financial "
               "postings has no working TLS.",
}

# The Full Disclosure Policy document set, per DILG MC 2010-83 and its successors.
FDP_DOCS = [
    ("Annual budget report", "The approved annual budget, by office and by expense class."),
    ("Statement of receipts and expenditures", "Quarterly. What came in and what went out."),
    ("Statement of cash flows", "Quarterly."),
    ("Local Disaster Risk Reduction and Management Fund", "Utilisation of the 5 percent "
     "calamity fund. In a region that takes this many typhoons, the single most consequential "
     "line on the list."),
    ("20 percent component of the National Tax Allotment", "The share of the NTA that must "
     "go to development projects, and what it went to."),
    ("Special Education Fund", "Utilisation of the SEF, which comes from a 1 percent levy on "
     "real property."),
    ("Annual Procurement Plan", "What the LGU intends to buy this year, before it buys it."),
    ("Bid results on civil works, goods and services", "Who won, at what price."),
    ("Supplemental procurement plan", "Anything added to the plan during the year."),
    ("Trust fund utilisation", "Money held for a specific purpose and what happened to it."),
    ("Manpower complement", "How many people the LGU employs and in what positions."),
]

SOURCES_DETAIL = [
    ("Philippine Statistics Authority, PSGC", "https://psa.gov.ph/classification/psgc",
     "Official LGU list, geographic codes, city class and population.",
     "Authoritative. Every LGU count, PSGC code and population figure on this site traces "
     "here, to the 2Q 2026 PSGC and the 2024 POPCEN."),
    ("DPWH via BetterGov.ph API", "https://api.dpwh.bettergov.ph/projects",
     "Every DPWH infrastructure contract, nationally.",
     "The source behind every peso figure in our Projects section. Public and "
     "unauthenticated. We pulled all 17,200 Region V rows on 17 August 2026 rather than "
     "quoting a headline number from somewhere else."),
    ("DILG Full Disclosure Policy Portal", "http://fdpp.dilg.gov.ph/",
     "Mandated LGU postings: budgets, procurement, development funds.",
     "The right source for LGU financial disclosure. Note the http:// address; the https "
     "version redirects back to plain HTTP."),
    ("Bureau of Local Government Finance", "https://blgf.gov.ph/lgu-fiscal-data/",
     "Statements of receipts and expenditures per LGU.",
     "Not yet collected. This is the dataset that would let us publish a real per-LGU budget "
     "page, and it is the next thing on our list."),
    ("Department of Budget and Management", "https://www.dbm.gov.ph/index.php/local-budget-memorandum",
     "National Tax Allotment shares per LGU.",
     "Not yet collected. NTA shares are the largest single revenue line for most Bicol LGUs."),
    ("Commission on Audit, Region V", "https://www.coa.gov.ph/wp-file-download/region-v-bicol-region/",
     "Annual audit reports per LGU.",
     "Not yet collected. COA reports are PDFs per LGU per year and are the hardest of these "
     "to turn into data, which is exactly why they are worth doing."),
    ("DTI Competitiveness Index", "https://cmci.dti.gov.ph/",
     "Per-LGU competitiveness scores.",
     "Useful for LGU profiles. Scores are composite and we would print the components, not "
     "just the rank."),
    ("DILG Region V", "https://region5.dilg.gov.ph/",
     "LGU profiles and regional bulletins.",
     "Reference for office names and DILG issuances affecting Bicol LGUs."),
    ("BetterGov Open Data", "https://data.bettergov.ph/",
     "Curated national datasets including procurement and boundaries.",
     "The sanctioned channel for BetterGov network data. Where we go first before scraping "
     "anything ourselves."),
]
