"""Public money at the LGU level: one always-present national layer, one optional local layer.

Why the file is shaped this way
-------------------------------
The obvious build was "put Naga's project data on the Naga page". That works exactly once.
Naga is the only LGU in Bicol with a budget portal, so the same section applied to the other
119 would render 119 empty boxes, which is thin content and a worse page than no section.

So the layers are inverted. The DPWH layer comes from one API that covers every LGU in the
country, so it is the spine and it is always present. Whatever the LGU publishes itself is an
enrichment on top, and when an LGU publishes nothing the section says so in as many words and
turns the blank into the ask. An empty row here is a finding, not a hole.

The DPWH cut, and its two honest limits
---------------------------------------
Source: https://api.dpwh.bettergov.ph/projects , the API behind bisto.ph, a BetterGov.ph and
TAPAT initiative under the Memorandum of Cooperation with DPWH. Same network this site
belongs to.

The API exposes location only as province and district engineering office. There is no
city or municipality field. So an LGU cut has to be a full-text search of the project
description, and that carries two errors in opposite directions:

  Over-inclusion   A project whose description names two places is counted in both. We
                   checked the reverse case on Naga: all 221 matching rows do literally
                   contain "NAGA CITY", so there are no rows matched on something else.
                   The seven city cuts in this file therefore do NOT sum to the regional
                   17,200 and are not meant to.

  Under-inclusion  A project recorded only by barangay is missed. Measured, not assumed:
                   searching "NAGA" instead of "NAGA CITY" returns 333 rows, and 10 of the
                   extra ones name Naga City barangays (San Isidro, Tabuco, Balatas) while
                   writing "NAGA CAMARINES SUR" without the word CITY. Those 10 are worth
                   PHP 176,903,879 and they are NOT in the 221. Every count in this file is
                   therefore a floor, and each page says so.

Both limits are printed on the page. A number whose method is hidden is not a number.

The local layer for Naga
------------------------
Two sources, and they are different kinds of thing:

  budget.naga.gov.ph        The People's Budget Portal. Led by WeSolve Foundation, built by
                            Stride Technologies, supported by BetterGov.PH, in partnership
                            with the City Government of Naga and the Naga City People's
                            Council. AGPL-3.0 software, explicitly meant as a foundation any
                            LGU can adopt. Its terms permit reproduction for civic or
                            journalistic use with attribution to the City Government of Naga.
                            Its own /api/v1/ returns 401 Missing access token, so this was
                            read off the public page and not through the API.

  www2.naga.gov.ph          Bid opportunities, as ordinary WordPress posts.

What Naga does NOT publish, and this is the finding: any register of what got awarded, what
is under construction, or what finished. Proposals are up. Bid notices are up. The middle of
the pipeline is missing, and for city-funded work nothing fills it.

AIP figures are PROPOSED, not spending. The portal's own terms say figures are subject to
change through the LFC and Sangguniang Panlungsod processes and to consult the City Budget
Office for audit-grade numbers. Printing proposals as spending would be the fastest way for
a site like this to lose its standing, so the label is in the markup, not in a footnote.

Ten of the twelve registry rows are reproduced here. The other two are behind client-side
pagination that renders only page one to anything without a browser, and they hold
PHP 103,745,000 of the PHP 147,866,000 total. That gap is stated on the page in pesos
rather than glossed, because ten of twelve rows covering thirty per cent of the money would
read as a complete list and is not one.

Pulled 18 August 2026. Every figure carries that date.
"""

PULLED = "18 August 2026"
API = "https://api.dpwh.bettergov.ph/projects"
BISTO = "https://bisto.ph/"

# The clean category strings. Anything else in the category field is a fund code
# ("GAA 2025 SSP") or a compound string, which is dirt in the source and gets counted
# as unclassified rather than silently dropped.
CLEAN_CATEGORIES = (
    "Roads", "Buildings and Facilities", "Flood Control and Drainage",
    "Bridges", "Water Provision and Storage", "Septage and Sewerage Plants",
)

# slug -> the national-infrastructure cut. Keys:
#   term       the exact search string, printed on the page so the cut is reproducible
#   n, budget  project count and total contract value in pesos
#   status     completed, ongoing, for procurement, not yet started, terminated
#   ncontr     distinct contractor names
#   top1       (name, contracts, value, share of this LGU's total as a percentage)
#   top5       combined share of the five largest contractors, percentage
#   cats       [(clean category, n, budget)], descending by budget
#   dirty      rows whose category field holds a fund code or compound string
#   progress   mean physical progress of ongoing work, percentage, or None if not pulled
#   floor      (extra rows, extra pesos) found by a looser search, or None if not measured
DPWH = {
    "naga": {
        "term": "NAGA CITY", "n": 221, "budget": 5471554718,
        "status": {"done": 160, "ong": 30, "proc": 22, "nys": 6, "term": 3},
        "ncontr": 72,
        "top1": ("Philworks Construction & Supply", 25, 1700933683, 31.1),
        "top5": 56.6,
        "cats": [("Roads", 38, 1105811829),
                 ("Buildings and Facilities", 72, 944133875),
                 ("Flood Control and Drainage", 25, 799060612),
                 ("Bridges", 10, 215817517),
                 ("Water Provision and Storage", 1, 3181071)],
        "dirty": 75, "progress": 61.8, "floor": (10, 176903879),
    },
    "legazpi": {
        "term": "LEGAZPI CITY", "n": 782, "budget": 28265358609,
        "status": {"done": 452, "ong": 294, "proc": 36, "nys": 0, "term": 0},
        "ncontr": 143,
        "top1": ("Hi-Tone Construction & Development Corp.", 99, 5621123956, 19.9),
        "top5": 48.0,
        "cats": [("Roads", 185, 8044966464),
                 ("Flood Control and Drainage", 147, 7664907500),
                 ("Buildings and Facilities", 244, 4068007920),
                 ("Bridges", 14, 712078720),
                 ("Water Provision and Storage", 18, 158300298)],
        "dirty": 174, "progress": 71.7, "floor": None,
    },
    "ligao": {
        "term": "LIGAO CITY", "n": 184, "budget": 6604666851,
        "status": {"done": 110, "ong": 73, "proc": 1, "nys": 0, "term": 0},
        "ncontr": 67,
        "top1": ("Hi-Tone Construction & Development Corp.", 22, 953784424, 14.4),
        "top5": 47.0,
        "cats": [("Flood Control and Drainage", 42, 2292038410),
                 ("Roads", 47, 1558661486),
                 ("Buildings and Facilities", 56, 916865860),
                 ("Water Provision and Storage", 6, 100243344),
                 ("Bridges", 4, 55131294)],
        "dirty": 29, "progress": None, "floor": None,
    },
    "tabaco": {
        "term": "TABACO CITY", "n": 202, "budget": 9008997558,
        "status": {"done": 171, "ong": 13, "proc": 17, "nys": 1, "term": 0},
        "ncontr": 48,
        "top1": ("Sanrho Builders, Inc.", 47, 2632343955, 29.2),
        "top5": 56.1,
        "cats": [("Flood Control and Drainage", 45, 2615880712),
                 ("Roads", 40, 2030265499),
                 ("Buildings and Facilities", 41, 1243553551),
                 ("Bridges", 9, 402746778),
                 ("Water Provision and Storage", 5, 60314185)],
        "dirty": 62, "progress": None, "floor": None,
    },
    "iriga": {
        "term": "IRIGA CITY", "n": 251, "budget": 4740805057,
        "status": {"done": 206, "ong": 20, "proc": 24, "nys": 0, "term": 1},
        "ncontr": 71,
        "top1": ("Bicol Goldrock Construction Corporation", 6, 395075157, 8.3),
        "top5": 36.4,
        "cats": [("Roads", 110, 1658234481),
                 ("Flood Control and Drainage", 19, 945367767),
                 ("Buildings and Facilities", 64, 501821326),
                 ("Bridges", 2, 53163597),
                 ("Water Provision and Storage", 3, 16238948)],
        "dirty": 53, "progress": None, "floor": None,
    },
    "masbate-city": {
        "term": "MASBATE CITY", "n": 150, "budget": 2839203068,
        "status": {"done": 127, "ong": 11, "proc": 12, "nys": 0, "term": 0},
        "ncontr": 37,
        "top1": ("Hi-Tone Construction & Development Corp.", 3, 346498098, 12.2),
        "top5": 44.1,
        "cats": [("Roads", 49, 942337424),
                 ("Buildings and Facilities", 56, 691374215),
                 ("Flood Control and Drainage", 3, 111832656),
                 ("Bridges", 5, 64740351),
                 ("Water Provision and Storage", 4, 11116492)],
        "dirty": 33, "progress": None, "floor": None,
    },
    "sorsogon-city": {
        "term": "SORSOGON CITY", "n": 363, "budget": 19768410793,
        "status": {"done": 273, "ong": 60, "proc": 30, "nys": 0, "term": 0},
        "ncontr": 76,
        "top1": ("Legazpi Premium Development Corporation", 19, 2125441181, 10.8),
        "top5": 44.9,
        "cats": [("Roads", 93, 6138227974),
                 ("Buildings and Facilities", 99, 5682980455),
                 ("Flood Control and Drainage", 53, 2724581795),
                 ("Bridges", 7, 234166590),
                 ("Water Provision and Storage", 5, 71940147)],
        "dirty": 106, "progress": None, "floor": None,
    },
}

# Contractor concentration across the seven cities, so a single share is read against its
# peers instead of in a vacuum. Concentration is not evidence of anything improper and the
# page says that in plain words. It is a question worth asking, which is different.
CONCENTRATION = [
    ("Naga", "naga", 31.1, 56.6),
    ("Tabaco", "tabaco", 29.2, 56.1),
    ("Legazpi", "legazpi", 19.9, 48.0),
    ("Ligao", "ligao", 14.4, 47.0),
    ("Masbate City", "masbate-city", 12.2, 44.1),
    ("Sorsogon City", "sorsogon-city", 10.8, 44.9),
    ("Iriga", "iriga", 8.3, 36.4),
]
# Regional baseline from data_projects.py, same API, same pull window.
REGION_TOP1_SHARE = 6.9
REGION_TOP5_SHARE = 23.0

# ---------------------------------------------------------------------------
# The optional local layer. Absent slug means "this LGU publishes nothing we found",
# and the renderer prints that rather than hiding the stage.
# ---------------------------------------------------------------------------

NAGA_AIP = {
    "portal": "People's Budget Portal",
    "url": "https://budget.naga.gov.ph/aip",
    "fy": "2027",
    "programs": 12,
    "total": 147866000,
    "offices_submitted": 6,
    "offices_total": 63,
    "read": 10,
    "read_total": 44121000,
    "unread_total": 103745000,
    "built_by": "WeSolve Foundation and Stride Technologies, supported by BetterGov.PH, "
                "in partnership with the City Government of Naga and the Naga City "
                "People's Council",
    "licence": "AGPL-3.0 software. Data reuse permitted for civic and journalistic "
               "purposes with attribution to the City Government of Naga.",
    # title, budget code, implementing office, proposed pesos, public feedback comments
    "rows": [
        ("Modernized Market Enterprise & Operations Program", "8000-000-2-3-043-002-000",
         "Market Enterprise and Promotions Office", 17510000, 0),
        ("Employment and Career Placement Program", "8000-000-2-3-039-002-000",
         "Metro Public Employment and Service Office", 11550000, 3),
        ("SARIG Inclusive Farm Credit and Agri-Marketing Program", "8000-000-2-2-019-003-000",
         "Office of the City Agriculturist", 5771000, 2),
        ("Tourism Marketing & Promotion Program", "8000-000-2-3-040-005-000",
         "Investment and Trade Promotion Office", 3700000, 1),
        ("Marketing & Investment Generation Program", "8000-000-2-3-040-003-000",
         "Investment and Trade Promotion Office", 1900000, 0),
        ("Cooperative Development and Capability Enhancement Program", "8000-000-2-3-057-003-000",
         "Naga City Cooperative Development Office", 790000, 0),
        ("Tourism Product Development Program", "8000-000-2-3-040-006-000",
         "Investment and Trade Promotion Office", 700000, 0),
        ("Grassroots Enterprise Development and Barangay Empowerment Program",
         "8000-000-2-3-040-004-000", "Investment and Trade Promotion Office", 700000, 0),
        ("Industry Priority Area Development Program", "8000-000-2-3-040-002-000",
         "Investment and Trade Promotion Office", 700000, 0),
        ("Ease of Doing Business (EODB) and Regulatory Streamlining Program",
         "8000-000-2-3-040-007-000", "Investment and Trade Promotion Office", 400000, 20),
    ],
}

# Bid notices. Only the ones carrying an Approved Budget for the Contract are listed;
# a notice with no ABC published is counted but not tabled, because a procurement row
# without a peso figure tells a reader nothing they can act on.
NAGA_BIDS = {
    "url": "https://www2.naga.gov.ph/procurement/",
    "listed": 10,
    "with_abc": 5,
    # title, ABC pesos, date shown, CRN, path on naga.gov.ph, kind
    "rows": [
        ("Installation of 80 CMD Membrane Bioreactor (MBR) System", 10441754.52,
         "29 January 2026", "009938-2025-01 (A)",
         "installation-of-80-cmd-membrane-bioreactor-mbr-system-crn-009938-2025-01-a/",
         "infrastructure"),
        ("Proposed Wastewater Treatment Facility: collection chamber, collection pipes, "
         "transfer pumps, septic tank and power supply, Naga City People's Mall",
         5057392.28, "29 January 2026", "009938-2025-01 (B)",
         "proposed-wastewater-treatment-facility-construction-of-collection-chamber-"
         "collection-pipes-transfer-pumps-septic-tank-and-power-supply-at-naga-city-"
         "peoples-mall-naga-city/", "infrastructure"),
        ("Walkway from Naga City General Hospital main building to the Out-Patient "
         "Department", 4599080.00, "8 December 2025", "009928-2025-01",
         "walkway-from-ncgh-main-bldg-to-out-patient-department-crn-009928-2025-01/",
         "infrastructure"),
        ("Supply and delivery of drugs and medicines, one lot", 2500081.60,
         "17 November 2025", "2025-040",
         "supply-and-delivery-of-drugs-and-medicines-1-lot-crn-2025-040/", "goods"),
        ("Supply and delivery of well-milled rice for indigent and abandoned senior "
         "citizens", 819500.00, "2 June 2026", None,
         "invitation-to-submit-written-proposal-supply-delivery/", "goods"),
    ],
}

LOCAL = {
    "naga": {
        "aip": NAGA_AIP,
        "bids": NAGA_BIDS,
        # The stage nobody in Bicol publishes.
        "implementation": None,
        "site": "https://www2.naga.gov.ph/",
        "budget_pdfs": "2011 to 2025, one approved city budget per year as a PDF, with "
                       "2015 missing.",
        "budget_pdfs_url": "https://www2.naga.gov.ph/annual-budgets-2/",
    },
}


def local(slug):
    """The LGU-published layer, or None when the LGU publishes nothing we found."""
    return LOCAL.get(slug)


def dpwh(slug):
    """The national-infrastructure layer. None only if we have not pulled that LGU yet."""
    return DPWH.get(slug)
