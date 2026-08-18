"""Business directory categories for Bicol.

Eighteen categories, and the selection is the strategic decision, not the code.

The rejected approach was "every registered business in Bicol". That is thousands of entries
behind a verification promise we would have to break to fill, and the resulting directory
would rank for nothing in particular because it says nothing in particular. What we are
building instead is the set of categories a Bicolano actually types into a phone, which is a
much smaller list and a much more defensible one.

The Bicol angle is real and it is not decoration. This region takes more tropical cyclones
than anywhere else in the Philippines, and that changes which local searches spike and when.
After a storm the queries are roofing, hardware, hollow blocks, generators, water refilling,
LPG, electricians and vulcanizing, in that rough order. A generic Philippine business
directory does not know that. Ours orders the hub by it and says why.

Each row is:
  slug, display name, the Bicol reason it earns a page, what a listing here must carry,
  and the storm-demand flag.

storm=True means demand spikes after a typhoon. Those eighteen-minus-eight categories are not
less important, they are steadier: a pharmacy is searched every week, a roofer is searched
hard for three weeks and then not at all.

No entry counts are hardcoded anywhere. Counts come from [bb_count] at render time, so a
category page cannot claim listings it does not have.
"""

CATEGORIES = [
    ("hardware", "Hardware and construction supply",
     "The first search after every typhoon and the busiest category in the region. Cement, "
     "plywood, GI sheets, nails, tie wire. In a province that rebuilds roofs on a schedule, "
     "knowing which hardware store in your municipality is open and stocked is worth more "
     "than any other listing on this site.",
     "Whether they stock GI sheets and plywood, and whether they deliver.", True),

    ("hollow-blocks", "Hollow blocks and aggregates",
     "Sold by the piece from yards that rarely have a website and never have a map pin. "
     "Hollow blocks, sand, gravel, and the truck to move them. Almost entirely word of mouth "
     "right now, which is exactly the gap a directory fills.",
     "Price per piece if they publish it, and whether hauling is included.", True),

    ("roofing", "Roofing and tinsmith",
     "A separate category from hardware on purpose. After a storm you are not looking for a "
     "shop, you are looking for someone who will climb up there this week. Tinsmiths, roof "
     "installers, gutter fabrication.",
     "Whether they do repair as well as full replacement, and their response time.", True),

    ("electrician-plumber", "Electricians and plumbers",
     "Licensed and unlicensed both exist and the difference matters for anything touching a "
     "meter. Listings note which, because a resident deciding between them should know.",
     "Whether the electrician is PRC-licensed, which matters for utility work.", True),

    ("generator-solar", "Generators and solar",
     "Brownouts here are not hypothetical. Generator sales, rental and repair, plus the small "
     "but growing solar installer trade.",
     "Rental availability, because most people want to borrow rather than buy.", True),

    ("water-refilling", "Water refilling stations",
     "After a storm the mains go out and the refilling station is the water supply. Ordinary "
     "weeks it is a five-gallon delivery service. Both matter and both are searched by "
     "barangay, not by city.",
     "Whether they deliver, and the barangays they cover.", True),

    ("lpg", "LPG dealers",
     "Cooking gas, sold through a dealer network that is invisible online. Post-storm this "
     "becomes urgent and the official dealer list is not published anywhere a resident "
     "would find it.",
     "Cylinder sizes carried, and whether they deliver.", True),

    ("auto-motor-repair", "Auto and motorcycle repair",
     "Includes vulcanizing, which deserves its own mention: flooded roads shred tyres and a "
     "vulcanizing shop that is open at 6am is a genuinely searched thing.",
     "Motorcycle versus car, and whether they open early or on Sundays.", True),

    ("pharmacy", "Pharmacies",
     "Steady demand every week of the year, and the one category where opening hours are the "
     "single most valuable field. A 24-hour pharmacy in a municipality is information people "
     "will save.",
     "Opening hours, and whether they are open 24 hours.", False),

    ("clinic-lab", "Clinics and diagnostic labs",
     "Medical clinics, diagnostic laboratories, X-ray. Distinct from the government health "
     "centres we list under services, because these are the ones you pay for and the ones "
     "with no directory.",
     "Which tests they run on site, and PhilHealth accreditation.", False),

    ("dental", "Dental clinics",
     "High-intent, purely local, and almost never listed anywhere structured. A resident "
     "searches for a dentist in their own municipality and gets a Facebook page at best.",
     "Services offered, and whether they take walk-ins.", False),

    ("veterinary-agrivet", "Veterinary and agrivet",
     "Two things in one category because in practice they are the same shop. Animal health, "
     "feeds, vaccines. Masbate is cattle country and the whole region runs on backyard "
     "livestock, so this is a bigger category here than it would be elsewhere.",
     "Whether a licensed vet is on site or it is supply only.", False),

    ("feeds-agri-supply", "Feeds and agricultural supply",
     "Fertiliser, seed, pesticide, feed. The input side of an agricultural region, and the "
     "shops are scattered across municipalities with no list.",
     "Whether they carry the DA-subsidised lines.", False),

    ("internet-cable", "Internet and cable providers",
     "The most asked and worst answered local question in the Philippines: who actually has "
     "coverage on my street. Providers publish a city, not a barangay, so the honest listing "
     "here records the barangays where service is confirmed working.",
     "Barangays with confirmed coverage, not the marketing coverage map.", False),

    ("printing-tarpaulin", "Printing and tarpaulin",
     "Tarpaulin printing is its own economy here: every fiesta, election, birthday and store "
     "opening runs on it. Plus general printing, layout and photocopying.",
     "Turnaround time, and largest size they can print.", False),

    ("courier-remittance", "Courier, remittance and pawnshops",
     "Padala, palit, sanla. Money movement and package pickup, which for many residents is "
     "the most frequently visited business on this list.",
     "Which remittance networks they act as an agent for.", False),

    ("bakery-grocery", "Bakeries and groceries",
     "Neighbourhood-level and searched by barangay. Included because the smallest ones are "
     "the least documented and the most used.",
     "Whether they open before 6am, which for a bakery is the whole question.", False),

    ("funeral-memorial", "Funeral services and memorial",
     "A category nobody browses and everybody eventually searches, usually urgently and at a "
     "bad hour. Listed plainly, with contact numbers, because that is the entire need.",
     "A number that is answered at night.", False),
]

STORM_FIRST = [c for c in CATEGORIES if c[4]]
STEADY = [c for c in CATEGORIES if not c[4]]

# What a submitted entry must contain before it can be verified and published. Printed on the
# hub so the requirement is visible before someone submits, not after.
REQUIRED = [
    ("Registered business name", "As it appears on the mayor's permit, not the signage."),
    ("The LGU that issued the permit", "This is what we check against. Without it there is "
     "nothing to verify."),
    ("Barangay and municipality", "A street address if there is one. Many businesses here are "
     "findable by barangay and landmark rather than by street number, and that is fine."),
    ("One contact number that is answered", "One working number beats three dead ones."),
    ("What you actually do", "In your own words. We are not writing marketing copy for "
     "anyone."),
]

# Deliberate exclusions, stated on the page. A directory that says what it refuses to list is
# easier to trust than one that quietly lists everything.
EXCLUDED = [
    ("Lending and online lending apps",
     "Predatory lending is a live problem in the region and we are not going to be a "
     "distribution channel for it. Legitimate cooperatives and rural banks are a different "
     "thing and are welcome."),
    ("Anything without a mayor's permit",
     "Not a judgement about the business. It is that the permit is the only thing we can "
     "actually verify, so without one there is no entry to make."),
    ("Paid placement, featured tiers, sponsored ranking",
     "There is no paid position in this directory and there will not be one. If that ever "
     "changes it gets announced on this page before it happens, not after."),
    ("Reviews and star ratings",
     "We are not running a reputation system. Ratings need moderation we cannot staff, and an "
     "unmoderated one punishes small businesses with a single angry customer."),
]
