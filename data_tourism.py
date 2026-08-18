"""Tourism data for Bicol. Verified 17 August 2026.

A civic portal's tourism section should carry what a travel blog will not: the current
volcano alert level with the date it was set, the festival that got cancelled and why, and
an honest "we do not have that" where a blog would invent a top-ten list.

Everything with a number or a date in this file came from a named source and the source is
printed on the page. Everything without one is description, and description is where the
temptation to invent lives, so the descriptions here carry no fees, no travel times, no
"best time to visit" claims we cannot support.

The two volcano entries are the most important content in this section and also the most
perishable. PHIVOLCS changes alert levels without warning. Every page that prints a level
prints the date it was checked and links to the live bulletin, because a stale alert level
on a tourism page is not a stale fact, it is a safety problem.
"""

CHECKED = "17 August 2026"
PHIVOLCS = "https://www.phivolcs.dost.gov.ph/"
HAZARDHUNTER = "https://hazardhunter.georisk.gov.ph/monitoring/volcano"

VOLCANOES = [
    {
        "name": "Mayon", "province": "Albay",
        "level": 2, "level_label": "moderate unrest",
        "pdz": 6,
        "as_of": "5 August 2026",
        "note": "Downgraded from Alert Level 3 on 5 August 2026. Level 3 had been in place "
                "since 6 January 2026. PHIVOLCS recorded lava collapse rockfalls falling "
                "from an average of 278 a day to 12 a day after 23 July, and volcanic "
                "earthquakes from 57 a day to 13. Sulphur dioxide emission peaked at 13,128 "
                "tonnes a day on 11 July.",
        "warning": "The 6 kilometre Permanent Danger Zone is off limits at any alert level. "
                   "Communities along the river channels draining the Mi-isi, Bonga and "
                   "Basud gullies were told to stay vigilant for lahars.",
        "source": "PHIVOLCS via Manila Bulletin, 5 August 2026",
        "source_url": "https://mb.com.ph/2026/08/05/phivolcs-downgrades-mayon-volcano-alert-status-to-level-2",
    },
    {
        "name": "Bulusan", "province": "Sorsogon",
        "level": 1, "level_label": "low-level unrest",
        "pdz": 4,
        "as_of": "6 August 2026",
        "note": "Bulusan has moved twice this year. PHIVOLCS lowered it to Alert Level 0 on "
                "9 February 2026, then raised it back to Alert Level 1 on 22 March 2026. It "
                "was still at Level 1 in the 24-hour bulletin of 6 August 2026, which "
                "recorded 70 volcanic earthquakes.",
        "warning": "The 4 kilometre Permanent Danger Zone stays off limits even at Alert "
                   "Level 0, because phreatic eruptions at Bulusan happen without warning.",
        "source": "PHIVOLCS 24-hour bulletin, 6 August 2026",
        "source_url": "https://www.phivolcs.dost.gov.ph/",
    },
]

# name, province, when, what, status, source
FESTIVALS = [
    ("Peñafrancia Fiesta", "Naga City, Camarines Sur", "September, third Saturday and the days around it",
     "The largest Marian devotion in the Philippines. The image of Our Lady of Peñafrancia "
     "is carried from the old shrine to the Naga Metropolitan Cathedral in the Traslacion, "
     "and returns to the Basilica nine days later by river, on a barge, accompanied by "
     "thousands of male devotees called voyadores. In 2026 the Traslacion is 11 September "
     "and the Fluvial Procession is 19 September at 3pm.",
     "Scheduled", "Naga City Tourism Office, 2026 schedule"),
    ("Magayon Festival", "Albay, province-wide", "Usually April to May",
     "Albay's provincial festival, built around the Daragang Magayon legend that gives "
     "Mayon its name. Street dancing, provincial competitions and a month of events "
     "centred on Legazpi.",
     "Cancelled for 2026", "Provincial Government of Albay, 18 March 2026"),
    ("Ibalong Festival", "Legazpi City, Albay", "Usually October",
     "Named for the Ibalong epic and its heroes. A street pageant built around the "
     "region's own origin story rather than a colonial one, which makes it unusual among "
     "Philippine festivals.",
     "Check with the city before travelling", "Legazpi City"),
    ("Kasanggayahan Festival", "Sorsogon", "October",
     "Sorsogon's founding celebration, marking the province's establishment. Agricultural "
     "fairs, a civic parade and provincial competitions.",
     "Check with the province before travelling", "Provincial Government of Sorsogon"),
    ("Rodeo Masbateño", "Masbate City, Masbate", "Usually April",
     "Masbate is cattle country, and this is a working rodeo rather than a themed parade: "
     "bull riding, lassoing and cattle wrestling. Nothing else in the Philippines looks "
     "like it.",
     "Check with the city before travelling", "Masbate City"),
    ("Catandungan Festival", "Virac, Catanduanes", "October",
     "Marks Catanduanes becoming a province separate from Albay. Held in Virac with "
     "province-wide participation.",
     "Check with the province before travelling", "Provincial Government of Catanduanes"),
]

# name, province, what it is, the honest caveat
PLACES = [
    ("Cagsawa Ruins", "Daraga, Albay",
     "The belfry of the church buried by Mayon's 1 February 1814 eruption, which killed an "
     "estimated 2,000 people. The most photographed view of Mayon in the country is taken "
     "from here.",
     "Inside Albay, and close enough to Mayon that the alert level matters. Check it first."),
    ("Donsol", "Sorsogon",
     "Whale sharks, butanding in Bicolano, gather in Donsol Bay. Interaction is regulated: "
     "licensed boats, a Butanding Interaction Officer on board, no touching and no scuba. "
     "Donsol built its interaction rules before most of the world had any.",
     "The season is weather and plankton dependent, not fixed. Book through the municipal "
     "tourism office rather than trusting a posted date."),
    ("Caramoan", "Camarines Sur",
     "A peninsula of limestone islands and white sand coves on the Pacific side. Reached by "
     "boat from Sabang or overland through Camarines Sur.",
     "Boat crossings are cancelled in rough weather and the Pacific side gets rough often."),
    ("Calaguas", "Vinzons, Camarines Norte",
     "Mahabang Buhangin on Tinaga Island is the beach Calaguas is known for. Undeveloped by "
     "design, which means bring what you need.",
     "Boat access only, and the crossing is exposed. Weather decides."),
    ("Subic Beach", "Matnog, Sorsogon",
     "Pink sand, from crushed red organ pipe coral mixed into white sand. At the southern "
     "tip of Luzon, near the ferry port that crosses to Samar.",
     "Reached by boat from Matnog. The colour is subtle in flat light and stronger when wet."),
    ("Puraran", "Baras, Catanduanes",
     "The Majestic, a right-hand reef break that draws surfers to the eastern side of "
     "Catanduanes. The season runs with the northeast swell.",
     "A reef break, not a beach break. It is not a learner's wave."),
    ("Ticao Island", "Monreal and San Jacinto, Masbate",
     "Manta Bowl, a cleaning station in the Ticao Pass where manta rays gather. One of the "
     "few reliable manta sites in the country.",
     "A dive site with current. Not a snorkelling stop."),
    ("Mount Isarog", "Camarines Sur",
     "A dormant volcano and a national park, with montane forest that still holds endemic "
     "species. Naga sits at its foot.",
     "Permits and guides are handled through the protected area office, not by us."),
]

FOOD = [
    ("Bicol Express", "Pork, coconut milk, shrimp paste and a great deal of chilli. Named "
     "after the Manila to Bicol train, and known in Bicol itself as an outsider's name for "
     "something people here just cook."),
    ("Laing", "Dried taro leaves simmered slowly in coconut milk with chilli and often "
     "pork or dried fish. Cooked badly it is itchy. Cooked properly it is the single dish "
     "that defines Bicolano food."),
    ("Pinangat", "Taro leaves wrapped into parcels around a filling and simmered in coconut "
     "milk. Camalig in Albay is the town most associated with it."),
    ("Kinunot", "Flaked fish, traditionally stingray or shark, in coconut milk with malunggay. "
     "The species question is worth asking your cook about; some are protected."),
    ("Sili ice cream", "Chilli ice cream, most famously from the Cagsawa area. It is a "
     "novelty and it is also a fair introduction to how much heat Bicolano cooking assumes "
     "you can take."),
    ("Pili nut", "The regional nut, grown across Bicol and Sorsogon in particular. Sold "
     "roasted, candied and as a paste. The tree only fruits properly in this part of the "
     "world, which is why you rarely see it elsewhere."),
]

AIRPORTS = [
    ("Bicol International Airport", "Daraga, Albay", "DRP",
     "The regional gateway. Opened 7 October 2021 and replaced the old Legazpi Airport, "
     "which sat 2 to 3 kilometres from Mayon; the new one is 15 kilometres away. Designed "
     "for about 2.2 million passengers a year. Served by Philippine Airlines and Cebu "
     "Pacific. Airbus A320 operations began 1 May 2022.",
     "Wikipedia, Bicol International Airport"),
    ("Naga Airport", "Pili, Camarines Sur", "WNP",
     "Serves Naga City and the Camarines Sur area. Domestic only.", "PSA and CAAP records"),
    ("Masbate Airport", "Masbate City, Masbate", "MBT",
     "The island province's air link. Domestic only.", "CAAP records"),
    ("Virac Airport", "Virac, Catanduanes", "VRC",
     "The only airport on Catanduanes, which matters because the sea crossing is often "
     "closed by weather.", "CAAP records"),
]

GETTING_AROUND = [
    ("By air", "Bicol International Airport at Daraga is the main gateway, with Naga, "
     "Masbate and Virac serving their own provinces. Flying into the wrong one can cost you "
     "a full day on the road."),
    ("By bus", "Overnight buses run from Manila to Legazpi, Naga, Sorsogon and Daet. The "
     "Maharlika Highway is the spine of the region and most of the region is reachable from "
     "it."),
    ("By boat", "Matnog in Sorsogon is the ferry port to Samar and the rest of the "
     "Visayas. Masbate and Catanduanes are reached by sea as well as by air, and both "
     "crossings close in bad weather."),
    ("By jeepney and tricycle", "Inside towns this is the transport. Fares are set by local "
     "ordinance and posted, and the posted fare is the fare."),
    ("Weather is the timetable", "Bicol takes more typhoons than any other region in the "
     "country. Sea crossings and small-plane flights get cancelled, and the cancellation is "
     "usually right. Build a spare day into any island itinerary."),
]
