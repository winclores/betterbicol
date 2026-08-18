"""Which LGU pages actually exist, in one place.

Why this file exists
--------------------
The same set was hardcoded three times: BUILT in page_provinces.py, BUILT again in
page_footer.py, and BUILT_OFFICIALS in page_government.py. All three still said
{"albay/legazpi", "albay/tabaco"} long after five more city pages went live, so the site was
simultaneously:

  - not marking the 7 pages that DO exist as live, and
  - linking all 107 that do NOT exist as though they did

A full link crawl found 236 internal 404s from exactly this. None were in the nav, so nothing
was visibly broken from the menus, which is why it survived an earlier audit that only checked
the menus and the pages I had just built.

So the set lives here once. Anything that needs to know whether an LGU page exists imports it.
Adding a page means editing one line in one file, and every province page, officials page and
sitemap entry picks it up on the next build.

Keep this in sync with what is actually published. It is verified against the live site by
operations/check_links.py, which fails if this file claims a page that returns 404 or misses a
page that returns 200.
"""

# LGU pages, as "province-slug/lgu-slug". Naga is deliberately absent: it is an independent
# city and sits at /naga/, not under a province. See NAGA below.
LGU_PAGES = {
    "albay/legazpi",
    "albay/ligao",
    "albay/tabaco",
    "camarines-sur/iriga",
    "masbate/masbate-city",
    "sorsogon/sorsogon-city",
}

# Independent cities that live at the top level rather than under a province.
TOP_LEVEL_LGUS = {"naga"}

# Officials pages. Top-level LGUs are keyed by bare slug, the rest as "province/lgu".
#
# The threshold for adding one, agreed with Win 18 August 2026: mayor AND vice mayor AND a full
# council list, all sourced. Not "the mayor is confirmed", which would qualify most of the
# region and produce a page per LGU holding four facts, two of them the words "not sourced".
# That is thin content competing with the LGU page for the same query and winning nothing.
#
# Below the threshold the officials stay as a section on the LGU page. page_cities.py shrinks
# that section to a summary plus a link the moment a page here exists, so the full council list
# is never published in two places.
OFFICIALS_PAGES = {
    "albay/legazpi",
    "naga",
}


def lgu_exists(prov_slug, lgu_slug):
    """True if the LGU's own page is published."""
    if prov_slug is None:
        return lgu_slug in TOP_LEVEL_LGUS
    return f"{prov_slug}/{lgu_slug}" in LGU_PAGES


def officials_exist(prov_slug, lgu_slug):
    """True if the LGU's own officials page is published.

    Mirrors lgu_exists: a top-level LGU is keyed by bare slug, because Naga lives at
    /naga/officials/ and not /camarines-sur/naga/officials/.
    """
    if prov_slug is None or lgu_slug in TOP_LEVEL_LGUS:
        return lgu_slug in OFFICIALS_PAGES
    return f"{prov_slug}/{lgu_slug}" in OFFICIALS_PAGES


def officials_path(prov_slug, lgu_slug):
    """Canonical path for an LGU's officials page, whether or not it exists yet."""
    return lgu_path(prov_slug, lgu_slug) + "officials/"


def lgu_path(prov_slug, lgu_slug):
    """Canonical path for an LGU, whether or not the page exists yet."""
    if prov_slug is None or lgu_slug in TOP_LEVEL_LGUS:
        return f"/{lgu_slug}/"
    return f"/{prov_slug}/{lgu_slug}/"
