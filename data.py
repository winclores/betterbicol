# BetterBicol source data.
# Every figure here is traceable. PSA PSGC 2Q 2026 + 2024 POPCEN.
# No estimated or derived numbers are presented as measurements.

REGION = {
    "name": "Bicol Region",
    "code": "Region V",
    "psgc": "0500000000",
    "provinces": 6,
    "cities": 7,
    "municipalities": 107,
    "barangays": 3471,
    "population": 6064426,
    "pop_source": "2024 POPCEN",
    "center": "Legazpi City",
}

# type: 'muni' | 'component-city' | 'independent-city'
# site: verified official URL, or None
# site_note: verified condition of that site
PROVINCES = [
    {
        "code": "AL", "slug": "albay", "name": "Albay", "psgc": "0500500000",
        "capital": "Legazpi City", "population": 1379398, "area": 2574.91,
        "barangays": 720, "n_cities": 3, "n_munis": 15,
        "site": "https://albay.gov.ph/",
        "site_note": "Live, but no news posted since January 2023. No transparency section found.",
        "blurb": "Home of Mayon Volcano and the regional centre of Bicol. Albay has three component cities and fifteen municipalities.",
        "lgus": [
            ("Legazpi", "component-city", "https://legazpi.gov.ph/", "Live and current through 2026. Publishes a Transparency Seal, City Budget Office and Accounting pages, but no searchable budget or bid archive."),
            ("Ligao", "component-city", "https://ligaocity.albay.gov.ph/", "Live. Hosted under the albay.gov.ph domain."),
            ("Tabaco", "component-city", "http://tabacocity.com.ph/", "Live on HTTP only. HTTPS redirects back to HTTP, so there is no working TLS. Non-government domain."),
            ("Bacacay", "muni", None, None), ("Camalig", "muni", None, None),
            ("Daraga", "muni", None, None), ("Guinobatan", "muni", None, None),
            ("Jovellar", "muni", None, None), ("Libon", "muni", None, None),
            ("Malilipot", "muni", None, None), ("Malinao", "muni", None, None),
            ("Manito", "muni", None, None), ("Oas", "muni", None, None),
            ("Pio Duran", "muni", None, None), ("Polangui", "muni", None, None),
            ("Rapu-Rapu", "muni", None, None), ("Santo Domingo", "muni", None, None),
            ("Tiwi", "muni", None, None),
        ],
    },
    {
        "code": "CN", "slug": "camarines-norte", "name": "Camarines Norte", "psgc": "0501600000",
        "capital": "Daet", "population": 604666, "area": 2277.93,
        "barangays": 282, "n_cities": 0, "n_munis": 12,
        "site": "https://camsnorte.com/",
        "site_note": "Live and current to June 2026. Has a Transparency section, Transparency Seal, Invitation to Bid, Notice of Award and Annual Procurement Plan. Runs on a .com, not a government domain.",
        "blurb": "The northernmost Bicol province. Twelve municipalities, no cities.",
        "lgus": [
            ("Basud", "muni", None, None), ("Capalonga", "muni", None, None),
            ("Daet", "muni", None, None), ("Jose Panganiban", "muni", None, None),
            ("Labo", "muni", None, None), ("Mercedes", "muni", None, None),
            ("Paracale", "muni", None, None), ("San Lorenzo Ruiz", "muni", None, None),
            ("San Vicente", "muni", None, None), ("Santa Elena", "muni", None, None),
            ("Talisay", "muni", None, None), ("Vinzons", "muni", None, None),
        ],
    },
    {
        "code": "CS", "slug": "camarines-sur", "name": "Camarines Sur", "psgc": "0501700000",
        "capital": "Pili", "population": 2063314, "area": 5511.90,
        "barangays": 1063, "n_cities": 2, "n_munis": 35,
        "site": "https://www.camarinessur.gov.ph/",
        "site_note": "Live and current to July 2026. Publishes a bidding and procurement list, Citizen's Charter and Transparency Seal.",
        "blurb": "The largest Bicol province by population. Its capital is Pili, not Naga, moved there by Republic Act 1336 in 1955.",
        "note": "Naga is an independent component city. It is not under provincial supervision and its residents do not vote for provincial officials, so it is listed separately from Camarines Sur.",
        "lgus": [
            ("Iriga", "component-city", "https://iriga.gov.ph/", "Live. Publishes a socio-economic profile and office directories."),
            ("Baao", "muni", None, None), ("Balatan", "muni", None, None),
            ("Bato", "muni", None, None), ("Bombon", "muni", None, None),
            ("Buhi", "muni", None, None), ("Bula", "muni", None, None),
            ("Cabusao", "muni", None, None), ("Calabanga", "muni", None, None),
            ("Camaligan", "muni", None, None), ("Canaman", "muni", None, None),
            ("Caramoan", "muni", None, None), ("Del Gallego", "muni", None, None),
            ("Gainza", "muni", None, None), ("Garchitorena", "muni", None, None),
            ("Goa", "muni", None, None), ("Lagonoy", "muni", None, None),
            ("Libmanan", "muni", None, "A community portal is already in progress at betterlibmanan.org, maintained by @enzox0."),
            ("Lupi", "muni", None, None), ("Magarao", "muni", None, None),
            ("Milaor", "muni", None, None), ("Minalabac", "muni", None, None),
            ("Nabua", "muni", None, None), ("Ocampo", "muni", None, None),
            ("Pamplona", "muni", None, None), ("Pasacao", "muni", None, None),
            ("Pili", "muni", None, None), ("Presentacion", "muni", None, None),
            ("Ragay", "muni", None, None), ("Sagñay", "muni", None, None),
            ("San Fernando", "muni", None, None), ("San Jose", "muni", None, None),
            ("Sipocot", "muni", None, None), ("Siruma", "muni", None, None),
            ("Tigaon", "muni", None, None), ("Tinambac", "muni", None, None),
        ],
    },
    {
        "code": "CT", "slug": "catanduanes", "name": "Catanduanes", "psgc": "0502000000",
        "capital": "Virac", "population": 261169, "area": 1492.16,
        "barangays": 315, "n_cities": 0, "n_munis": 11,
        "site": "https://catanduanes.gov.ph/",
        "site_note": "Live, but no news posted since December 2018. A second site at provinceofcatanduanes.gov.ph appears newer and needs verification.",
        "blurb": "An island province off the Bicol mainland. Eleven municipalities, no cities.",
        "lgus": [
            ("Bagamanoc", "muni", None, None), ("Baras", "muni", None, None),
            ("Bato", "muni", None, None), ("Caramoran", "muni", None, None),
            ("Gigmoto", "muni", None, None), ("Pandan", "muni", None, None),
            ("Panganiban", "muni", None, None), ("San Andres", "muni", None, None),
            ("San Miguel", "muni", None, None), ("Viga", "muni", None, None),
            ("Virac", "muni", None, None),
        ],
    },
    {
        "code": "MB", "slug": "masbate", "name": "Masbate", "psgc": "0504100000",
        "capital": "Masbate City", "population": 910813, "area": 4138.56,
        "barangays": 550, "n_cities": 1, "n_munis": 20,
        "site": "https://masbate.mycreativepanda.com/",
        "site_note": "Live, but hosted on a web vendor's subdomain rather than a government domain. No masbate.gov.ph was found.",
        "blurb": "An island province and the cattle centre of the Philippines. One city and twenty municipalities.",
        "lgus": [
            ("Masbate City", "component-city", None, "No city website was found. The only online presence is a BaLinkBayan investment page and social media."),
            ("Aroroy", "muni", None, None), ("Baleno", "muni", None, None),
            ("Balud", "muni", None, None), ("Batuan", "muni", None, None),
            ("Cataingan", "muni", None, None), ("Cawayan", "muni", None, None),
            ("Claveria", "muni", None, None), ("Dimasalang", "muni", None, None),
            ("Esperanza", "muni", None, None), ("Mandaon", "muni", None, None),
            ("Milagros", "muni", None, None), ("Mobo", "muni", None, None),
            ("Monreal", "muni", None, None), ("Palanas", "muni", None, None),
            ("Pio V. Corpuz", "muni", None, None), ("Placer", "muni", None, None),
            ("San Fernando", "muni", None, None), ("San Jacinto", "muni", None, None),
            ("San Pascual", "muni", None, "A community portal is in progress, maintained by @marcuwynu23."),
            ("Uson", "muni", None, None),
        ],
    },
    {
        "code": "SR", "slug": "sorsogon", "name": "Sorsogon", "psgc": "0506200000",
        "capital": "Sorsogon City", "population": 845066, "area": 2119.01,
        "barangays": 541, "n_cities": 1, "n_munis": 14,
        "site": "https://sorsogon.gov.ph/",
        "site_note": "Live but requires JavaScript to render, which blocks crawlers and low-bandwidth access. Transparency sections could not be assessed.",
        "blurb": "The southern tip of Luzon, known for Donsol's whale sharks and Bulusan Volcano. One city and fourteen municipalities.",
        "lgus": [
            ("Sorsogon City", "component-city", None, "No city website was found. The province site is the only official source."),
            ("Barcelona", "muni", None, None), ("Bulan", "muni", None, None),
            ("Bulusan", "muni", None, None), ("Casiguran", "muni", None, None),
            ("Castilla", "muni", None, None), ("Donsol", "muni", None, None),
            ("Gubat", "muni", None, None), ("Irosin", "muni", None, None),
            ("Juban", "muni", None, None), ("Magallanes", "muni", None, None),
            ("Matnog", "muni", None, None), ("Pilar", "muni", None, None),
            ("Prieto Diaz", "muni", None, None), ("Santa Magdalena", "muni", None, None),
        ],
    },
]

# Independent component city. Sits at the site root, not under a province.
INDEPENDENT = [{
    "slug": "naga", "name": "Naga", "type": "independent-city",
    "province_context": "Camarines Sur",
    "site": "https://www2.naga.gov.ph/",
    "site_note": "The best maintained LGU site in Bicol. Publishes annual budgets, financial reports, procurement, executive orders and ordinances, plus a People's Budget Portal at budget.naga.gov.ph. Content sits on the www2 subdomain while naga.gov.ph is the canonical reference, which splits citations.",
    "blurb": "An independent component city in the Camarines Sur area. Naga is not under provincial supervision and its residents do not vote for provincial officials.",
}]

# Ordered by real search demand, not alphabetically. Certificates leads because birth,
# marriage and CENOMAR requests are the highest-volume LGU queries in the Philippines by
# a wide margin. Aklan gets that ordering right; Better Local Gov has no such category at all.
SERVICES = [
    ("Certificates and Vital Records", "certificates-vital-records", "Birth, death and marriage certificates, CENOMAR, and how to request a certified copy or correct an entry.", "doc"),
    ("Business Permits and Licences", "business-permits-licences", "Barangay clearance, mayor's permit, renewals, closures, and the requirements for each.", "building"),
    ("Taxes and Payments", "taxes-payments", "Real property tax, business tax, amilyar deadlines, discounts for early payment, and tax clearance.", "coin"),
    ("Health and Wellness", "health-wellness", "Free check-ups, vaccines and medicines, maternal and child care, and which hospital handles what.", "heart"),
    ("Social Services and Assistance", "social-services", "Senior citizen, PWD and solo parent IDs, AICS financial aid, burial assistance, and 4Ps.", "users"),
    ("Education and Scholarships", "education-scholarships", "Local scholarships and how to apply, daycare and preschool enrolment, and student assistance.", "cap"),
    ("Infrastructure and Public Works", "infrastructure-public-works", "Building and occupancy permits, road and drainage repair requests, water supply, and public facilities.", "wrench"),
    ("Agriculture and Fisheries", "agriculture-fisheries", "Seed and fertiliser support, veterinary services, fisherfolk registration, and training programmes.", "wheat"),
    ("Public Safety and Disaster", "public-safety-disaster", "Evacuation centres and routes, typhoon and Mayon alert levels, emergency hotlines, and fire safety.", "shield"),
    ("Environment and Natural Resources", "environment", "Environmental clearance, tree cutting permits, coastal and watershed protection, clean-up drives.", "tree"),
    ("Garbage and Waste Collection", "garbage-waste", "Collection schedules, segregation rules, special and hazardous waste, and reporting illegal dumping.", "trash"),
    ("Housing and Land Use", "housing-land-use", "Locational clearance, zoning, subdivision approval, and local housing programmes.", "home"),
    # The four below are national services, not LGU ones. They are here because people
    # search them locally, and because that is the gap BetterGov.ph structurally cannot
    # fill: they can tell you the service exists, we can tell you which Bicol branch
    # handles it, where it is, and what days it opens.
    ("Employment and Jobs", "employment-jobs", "PESO job fairs, DOLE programmes, TESDA training, and the requirements for working abroad.", "brief"),
    ("Contributions and Benefits", "contributions-benefits", "SSS, PhilHealth and Pag-IBIG offices across Bicol, membership, claims, and loan applications.", "card"),
    ("Passport, Travel and NBI", "passport-travel-nbi", "DFA passport appointments in Legazpi and Naga, NBI clearance, police clearance, and travel documents.", "plane"),
    ("Transport and Driving", "transport-driving", "LTO licence and registration, LTFRB franchises, tricycle permits, and the district offices that handle each.", "car"),
]

GOVERNMENT = [
    ("Departments", "departments", "Local government departments, agencies and offices with their mandates, services and contact details."),
    ("Officials", "officials", "Elected officials and department heads across Bicol's provinces, cities and municipalities."),
    ("Transparency", "transparency", "Annual budgets, statements of receipts and expenditures, procurement records and audit reports."),
    ("Ordinances", "ordinances", "Local ordinances, resolutions and executive orders as published by each Sanggunian."),
    ("Reports and Statistics", "reports-and-statistics", "Population, land area, competitiveness scores and other official statistics by LGU."),
    ("Data Sources", "data-sources", "Every source this portal draws from, with links, so any figure can be checked against the original."),
]

SOURCES = [
    ("Philippine Statistics Authority, PSGC", "https://psa.gov.ph/classification/psgc", "Official LGU list, geographic codes, city class and population."),
    ("DILG Full Disclosure Policy Portal", "https://fdpp.dilg.gov.ph/", "Mandated LGU postings: budgets, procurement, development funds."),
    ("Bureau of Local Government Finance", "https://blgf.gov.ph/lgu-fiscal-data/", "Statements of receipts and expenditures per LGU."),
    ("Department of Budget and Management", "https://www.dbm.gov.ph/index.php/local-budget-memorandum", "National Tax Allotment shares per LGU."),
    ("Commission on Audit, Region V", "https://www.coa.gov.ph/wp-file-download/region-v-bicol-region/", "Annual audit reports."),
    ("DTI Competitiveness Index", "https://cmci.dti.gov.ph/", "Per-LGU competitiveness scores."),
    ("DILG Region V", "https://region5.dilg.gov.ph/", "LGU profiles and regional bulletins."),
    ("BetterGov Open Data", "https://data.bettergov.ph/", "Curated national datasets including procurement and boundaries."),
]
