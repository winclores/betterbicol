"""The parts that are identical on every page: utility bar, header, footer.

This module exists because of a real bug. shell.py held the footer, but page_home.py had
its own copy inlined from before shell.py existed. Updating shell.py updated four pages
and silently left the homepage, the one page that matters most, on the old markup. The
new CSS shipped, the new HTML did not, so live rendered three stale columns inside a
six-column grid.

Nothing imports page_home here, so both page_home.py and shell.py can import this without
a cycle. One definition, one place to change it.
"""
import os
import sys

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import nav as NAVM

MARK = '<span class="lgo" role="img" aria-label="BetterBicol"></span>'

# About, Contribute and Contact live up here rather than in the main nav. They are
# footer-intent items and they were holding a top-level slot that Projects needed.
TOPBAR = ('<div class="tp"><div class="w"><span><b>Emergency</b> · National 911 · '
          'NDRRMC (02) 8911-1406 · PHIVOLCS Mayon watch</span>'
          '<span class="tpl"><a href="/about/">About</a><a href="/about/#contribute">Contribute</a>'
          '<a href="/contact/">Contact</a>'
          '<a class="ex" href="https://bettergov.ph" target="_blank" rel="noopener noreferrer">Part of BetterGov.ph</a></span>'
          '</div></div>')

SOCIAL = {
    "fb": '<path d="M14 8.5V6.8c0-.8.2-1.3 1.5-1.3H17V2.6A20 20 0 0 0 14.8 2.5c-2.4 0-4 1.4-4 4.1v1.9H8.2V12h2.6v9.4H14V12h2.6l.4-3.5Z"/>',
    "gh": '<path d="M12 2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.8c-2.8.6-3.4-1.3-3.4-1.3-.4-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.6 2.4 1.1 3 .9.1-.7.4-1.1.6-1.4-2.2-.3-4.6-1.1-4.6-5 0-1.1.4-2 1-2.8-.1-.2-.4-1.2.1-2.6 0 0 .8-.3 2.7 1a9.4 9.4 0 0 1 5 0c1.9-1.3 2.7-1 2.7-1 .5 1.4.2 2.4.1 2.6.6.8 1 1.7 1 2.8 0 3.9-2.4 4.7-4.6 5 .4.3.7 1 .7 2v2.9c0 .3.2.6.7.5A10 10 0 0 0 12 2Z"/>',
    "dc": '<path d="M19.3 5.6A16.5 16.5 0 0 0 15.2 4.4l-.2.4a15 15 0 0 1 3.6 1.7 14 14 0 0 0-12.1 0 15 15 0 0 1 3.6-1.7l-.3-.4A16.5 16.5 0 0 0 5.7 5.6C3.1 9.4 2.4 13.1 2.7 16.8a16.6 16.6 0 0 0 5 2.5l1-1.7a10.8 10.8 0 0 1-1.7-.8l.4-.3a11.9 11.9 0 0 0 10.2 0l.4.3a10.8 10.8 0 0 1-1.7.8l1 1.7a16.6 16.6 0 0 0 5-2.5c.4-4.3-.6-8-2.8-11.2ZM9.3 14.6c-1 0-1.8-.9-1.8-2s.8-2 1.8-2 1.8.9 1.8 2-.8 2-1.8 2Zm5.4 0c-1 0-1.8-.9-1.8-2s.8-2 1.8-2 1.8.9 1.8 2-.8 2-1.8 2Z"/>',
}

SOCIAL_LINKS = [
    # Better Bicol's own page, not the network's. Discord and GitHub stay pointed at the
    # network because Better Bicol has neither of its own.
    ("fb", "https://www.facebook.com/betterbicol.org", "Facebook"),
    ("dc", "https://discord.gg/bettergovph", "Discord"),
    ("gh", "https://github.com/bettergovph", "GitHub"),
]


def header():
    return ('<header class="hd"><div class="w"><a class="br" href="/">' + MARK +
            '<span><b>Better<i>Bicol</i></b><span>Region V · Philippines</span></span></a>'
            + NAVM.build() + '</div></header>')


def _fcol(title, items):
    """External links are detected from the href, not passed in as a flag.

    The flag version drifted: NETWORK and RESOURCES were marked external by hand while the
    lgu.bettergov.ph link in the brand band was not, so one outbound link opened in place
    and eighteen did not. Deciding from the URL cannot drift.

    target=_blank needs rel="noopener" to stop the new tab reaching back through
    window.opener, and noreferrer so we are not leaking our URLs into their analytics.
    """
    out = []
    for t, h in items:
        ext = h.startswith("http")
        attrs = (' target="_blank" rel="noopener noreferrer" class="ex"') if ext else ''
        out.append(f'<li><a href="{h}"{attrs}>{t}</a></li>')
    return f'<div><h4>{title}</h4><ul>{"".join(out)}</ul></div>'


# Sitemap is a real page, not a courtesy link. It is the only page that links to every
# section at once, so it is the cheapest way to push link equity into sections that are
# otherwise three or four clicks deep.
ABOUT_COL = [
    ("About us", "/about/"),
    ("How to contribute", "/about/#contribute"),
    ("Contact us", "/contact/"),
    ("Corrections and takedowns", "/corrections/"),
    ("Accessibility", "/accessibility/"),
    ("Privacy", "/privacy/"),
    ("Sitemap", "/sitemap/"),
]


def footer():
    """Brand band across the top, then six columns running the full width.

    The earlier version stacked the brand in a narrow left column with the links squeezed
    into what was left. That is the default two-column footer every generated site ships
    with, and it wastes the widest element on the page. Win called it: brand goes on top
    as a full-width band, columns get the whole 1536px underneath.

    Projects and Transparency are one column, not two. Two money columns side by side read
    as duplicates, and budgets, procurement, contractors and audit all answer the same
    question anyway.
    """
    soc = "".join(
        f'<a href="{h}" target="_blank" rel="noopener noreferrer" aria-label="{lbl}"><svg viewBox="0 0 24 24" '
        f'aria-hidden="true">{SOCIAL[k]}</svg></a>' for k, h, lbl in SOCIAL_LINKS)

    band = ('<div class="fband"><div class="fbrand">'
            '<div class="fb">' + MARK + '<b>Better<i>Bicol</i></b></div>'
            '<p>An independent, volunteer-run portal for public information about the 120 local '
            'government units of the Bicol Region. Not affiliated with any government agency.</p>'
            '</div><div class="fmeta">'
            '<a class="fnet ex" href="https://lgu.bettergov.ph/" target="_blank" rel="noopener noreferrer">Part of the '
            'BetterGov.ph LGU network</a>'
            '<div class="fsoc">' + soc + '</div></div></div>')

    return ('<footer class="ft"><div class="w">' + band +
            '<div class="fcols">' +
            _fcol("Services", [("All services", "/services/")] + NAVM.SERVICE_NAV[:6]) +
            _fcol("Government", NAVM.GOVERNMENT) +
            _fcol("Projects and money", NAVM.PROJECTS[:3] +
                  [("Contractors", "/projects/contractors/"),
                   ("Budgets and spending", "/transparency/budgets/"),
                   ("Procurement and bids", "/transparency/procurement/"),
                   ("Audit reports and SALN", "/transparency/audit/")]) +
            _fcol("About", ABOUT_COL) +
            _fcol("BetterGov Network", NAVM.NETWORK) +
            _fcol("Resources", NAVM.RESOURCES) +
            '</div>'
            '<div class="fbt"><span>© 2026 BetterBicol. Content under CC BY 4.0. '
            'Government records remain public domain.</span>'
            '<span class="fbl"><a href="/sitemap/">Sitemap</a>'
            '<a href="/wp-sitemap.xml">XML sitemap</a>'
            '<i>Data verified August 2026 · PSA PSGC 2Q 2026</i></span>'
            '</div></div></footer>')
