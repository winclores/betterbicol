"""DPWH infrastructure data for Region V, pulled 2026-08-17.

Source: https://api.dpwh.bettergov.ph/projects , the API behind bisto.ph, which is a
BetterGov.ph and TAPAT initiative under the Memorandum of Cooperation with DPWH. Same
network this site belongs to, so the data is ours to publish.

Every number in this file came off that endpoint with region="Region V". Nothing is
estimated, interpolated or rounded up. Where two counting methods disagree the file
records BOTH and the pages print the disagreement rather than picking the flattering one.

Two disagreements worth knowing about:

  Province sums      The six province filters return 15,219 projects. The region returns
                     17,200. The 1,981-project gap is booked to a location literally
                     named "Region V", the regional office, not to any district
                     engineering office. That is 158.1 billion pesos with no province
                     attached, and it is the single most interesting number on this page.

  Category sums      The six clean categories total 13,698. The other 3,502 carry
                     compound categories ("Bridges, Roads") or fund codes in the category
                     field. The source data is dirty there and we say so.

PULLED is printed on every page. A figure without a date is a figure you cannot check.
"""

PULLED = "17 August 2026"
API = "https://api.dpwh.bettergov.ph/projects"
BISTO = "https://bisto.ph/"

TOTAL = {
    "n": 17200,
    "budget": 530263012565,
    "done": 12920,
    "ong": 3175,
    "proc": 1031,
    "nys": 37,
    "term": 37,
    "contractors": 952,
}

# slug -> (label, n, budget, completed, ongoing, for procurement, not started, terminated)
PROVINCE = [
    ("albay", "Albay", 3716, 120705070204, 2350, 1217, 144, 4, 1),
    ("camarines-sur", "Camarines Sur", 4595, 92678808420, 3916, 339, 306, 24, 10),
    ("sorsogon", "Sorsogon", 1916, 75786562729, 1435, 331, 149, 0, 1),
    ("masbate", "Masbate", 2132, 37399574859, 1687, 249, 192, 3, 1),
    ("camarines-norte", "Camarines Norte", 1791, 30160243253, 1578, 139, 63, 0, 11),
    ("catanduanes", "Catanduanes", 1069, 15475804432, 902, 71, 84, 2, 10),
]
PROVINCE_SUM_N = 15219
PROVINCE_SUM_B = 372206063897
REGIONAL_OFFICE = {"n": 1981, "budget": 158056948667}

CATEGORY = [
    ("Roads", 5056, 173693593721),
    ("Flood control and drainage", 2380, 124941722451),
    ("Buildings and facilities", 5093, 62398635402),
    ("Bridges", 677, 19908075464),
    ("Water provision and storage", 491, 4193479940),
    ("Septage and sewerage plants", 1, 31501987),
]
CATEGORY_SUM_N = 13698
CATEGORY_UNCLASSED = 3502

# year, n, budget, completed, ongoing, for procurement, not started, terminated
YEAR = [
    (2016, 1259, 25633168115, 1241, 14, 0, 0, 4),
    (2017, 1808, 30536972203, 1787, 10, 0, 0, 11),
    (2018, 2151, 51483876626, 2076, 63, 0, 0, 12),
    (2019, 1604, 36182823398, 1476, 128, 0, 0, 0),
    (2020, 1415, 42477830658, 1270, 144, 0, 0, 1),
    (2021, 1407, 36369700098, 1259, 146, 0, 0, 2),
    (2022, 1670, 69624233010, 1373, 293, 0, 0, 4),
    (2023, 1675, 77984271611, 1294, 377, 0, 1, 3),
    (2024, 1978, 101054198962, 948, 939, 85, 5, 1),
    (2025, 1693, 58144095883, 227, 1014, 428, 24, 0),
    (2026, 572, 1645603290, 0, 47, 518, 7, 0),
]

# District engineering office, n, budget
DEO = [
    ("Region V (regional office)", 1981, 158056948667),
    ("Albay 2nd DEO", 2006, 67760627021),
    ("Sorsogon DEO", 1026, 47230553578),
    ("Camarines Norte DEO", 1791, 30160243253),
    ("Albay 1st DEO", 663, 29676478286),
    ("Sorsogon 2nd DEO", 890, 28556009152),
    ("Albay 3rd DEO", 1047, 23267964897),
    ("Camarines Sur 2nd DEO", 730, 21985889313),
    ("Camarines Sur 5th DEO", 965, 21596183191),
    ("Camarines Sur 4th DEO", 1189, 20807451917),
    ("Camarines Sur 1st DEO", 850, 16938197004),
    ("Masbate 2nd DEO", 866, 15830158014),
    ("Catanduanes DEO", 1069, 15475804432),
    ("Masbate 3rd DEO", 757, 11522298794),
    ("Camarines Sur 3rd DEO", 861, 11351086995),
    ("Masbate 1st DEO", 509, 10047118051),
]

# Name, contracts, total contract value. Names are printed exactly as DPWH records them,
# including the "FORMERLY" trails, because the rename history is part of the record.
CONTRACTOR = [
    ("Sunwest, Inc. (formerly Sunwest Construction and Development Corporation)", 396, 36746444761),
    ("Hi-Tone Construction and Development Corp.", 532, 31206623919),
    ("G.C.I. Construction and Dev't. Corp.", 234, 22399564686),
    ("Centerways Construction and Development Inc.", 238, 17872808751),
    ("Bicol Goldrock Construction Corporation", 232, 13492633462),
    ("Aremar Construction Corporation", 142, 9959306010),
    ("Makapa Corporation", 113, 9022188333),
    ("Muntopar Builders Corp.", 153, 8258158141),
    ("Eus Construction", 168, 7687340629),
    ("Brentmin Roofing Enterprise", 231, 7357702730),
    ("Steven Construction and Supply", 210, 7150380983),
    ("Legazpi Premium Development Corporation", 82, 7037219668),
    ("Philworks Construction and Supply", 81, 6485786639),
    ("C.T. Leoncio Construction and Trading", 116, 6433336478),
    ("NFH Construction and Supply", 137, 6344079693),
    ("Alro Construction and Development Corp.", 102, 6343035784),
    ("Partido Construction and Supply", 144, 6188292736),
    ("E. Garcia Construction Corp.", 111, 6064982074),
    ("HGG Builders and Supply", 121, 6025794064),
    ("Spring Star Construction and Supply", 183, 5998132422),
]
CONTRACTOR_SHARE = {"top1": 6.9, "top5": 23.0, "top20": 43.0}

# Flood control, exact-category subset. 2,365 of the 2,380 the API filter returns; the
# other 15 carry a compound category string and are counted by the filter but not here.
FC = {
    "api_n": 2380, "api_budget": 124941722451,
    "exact_n": 2365, "exact_budget": 123855519849,
    "done": 2030, "ong": 310, "proc": 38, "nys": 0, "term": 2,
    "contractors": 339, "top10_share": 43.9,
}

FC_YEAR = [
    (2016, 108, 3948065701), (2017, 192, 6820506028), (2018, 276, 11709512138),
    (2019, 186, 7087585429), (2020, 240, 9905541019), (2021, 262, 10027559915),
    (2022, 405, 21275479583), (2023, 341, 24790594995), (2024, 281, 24666871232),
    (2025, 74, 3623803804),
]

FC_DEO = [
    ("Region V (regional office)", 289, 30433706075),
    ("Albay 2nd DEO", 410, 20658388720),
    ("Camarines Sur 5th DEO", 167, 9140003063),
    ("Albay 3rd DEO", 176, 8689296208),
    ("Albay 1st DEO", 157, 8610220791),
    ("Camarines Sur 2nd DEO", 124, 7757039368),
    ("Camarines Norte DEO", 218, 7122766422),
    ("Sorsogon DEO", 137, 6958651361),
    ("Sorsogon 2nd DEO", 174, 6852855486),
    ("Camarines Sur 4th DEO", 91, 3959611122),
    ("Camarines Sur 1st DEO", 68, 3732817459),
    ("Catanduanes DEO", 121, 2921274692),
    ("Camarines Sur 3rd DEO", 108, 2834291709),
    ("Masbate 2nd DEO", 54, 1921458785),
    ("Masbate 1st DEO", 39, 1254394941),
    ("Masbate 3rd DEO", 32, 1008743645),
]

FC_CONTRACTOR = [
    ("Sunwest, Inc.", 104, 9354977657),
    ("Hi-Tone Construction and Development Corp.", 129, 8935004381),
    ("Centerways Construction and Development Inc.", 99, 7183211920),
    ("G.C.I. Construction and Dev't. Corp.", 69, 6054284784),
    ("Bicol Goldrock Construction Corporation", 90, 5757643264),
    ("Makapa Corporation", 59, 5227144592),
    ("Ramarplus Incorporated", 57, 4328536204),
    ("Steven Construction and Supply", 64, 2796206052),
    ("Eus Construction", 48, 2439795808),
    ("Brentmin Roofing Enterprise", 40, 2266979755),
]

# The largest single contracts in the region, any category.
BIGGEST = [
    (1377670890, 2024, "Region V", "On-Going", "Scheirman Construction Consolidated Inc.",
     "DOH Health Facilities Enhancement Program, Bicol Regional Hospital"),
    (482500000, 2022, "Region V", "Completed", "E.M. Cuerpo, Inc. and SHLA Construction",
     "National road network development, construction of bypass and diversion road"),
    (482499982, 2020, "Region V", "On-Going", "Nationstar Development Corporation",
     "Local programme, construction and rehabilitation of various infrastructure"),
    (475348478, 2023, "Region V", "On-Going", "Hi-Tone Construction and Development Corp.",
     "National Building Program, multipurpose buildings and other structures"),
    (423520264, 2024, "Region V", "On-Going", "Globalcrete Builders Inc. and Waycon Builders",
     "Cluster IV road network development programme"),
]
