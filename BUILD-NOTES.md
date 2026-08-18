# Plan: betterbicol.org build

LOCK plan file. Lock Intent layer. Updated, never deleted; history stays.

## Goal
Publish a regional civic portal for the 120 LGUs of Bicol (Region V) on WordPress with
Elementor Canvas, one page at a time, every figure traceable to a government record. A
business directory funds it without touching the civic data.

## Inputs
- PSA PSGC 2Q 2026 (authoritative LGU counts, verified 2026-08-16 against the region table)
- Win's Mayon artwork, `mayon-volcano.webp`, media id 11
- Win's mark, `betterbicol-mark-256.png`, media id 17
- Brand tokens: green `#2e8156`, deep `#0c3a25`, orange `#f0873a`, curved shape language
- WordPress at betterbicol.org, page id 9 = home, Hello Elementor theme

## Outputs
- `out/<page>.postcontent.html`  the exact bytes for WP post_content
- `out/<page>.preview.html`      standalone, opens in a browser
- Hash parity between the local deploy file and the live `content.raw`

## Constraints
- wpautop: no double newlines, no block element inside an anchor, one H1, script under 1000 chars
- Title 30 to 60 chars, meta 150 to 158, asserted at build time
- No invented figures. No invented names, ever. Unsourced renders as an explicit gap.
- Paid placement never touches civic data. Stated on the page, not just intended.

## Failure modes seen so far
1. Image uploaded as a fully transparent PNG, rendered as nothing, looked like a CSS bug.
   Guard: decode and count opaque pixels before the upload fires.
2. Local and live drifted 46 bytes because the deploy step was retyped each time.
   Guard: `operations/deploy.py`, plus a hash check against `content.raw`.
3. Page CSS accumulated on the shared shell module, leaking one page's rules into the next.
   Guard: `page_css` is passed as an argument; shared state is read-only.
4. Class name collision (`.src`) silently inherited `display:grid` from an unrelated rule.
   Guard: grep the built sheet for a selector before naming a new one.

## Steps, with verification
1. `operations/build_pages.py`   → verify: gates pass, byte counts printed
2. `operations/deploy.py`        → verify: sha printed
3. push via WP REST              → verify: live `content.raw` sha equals local
4. render check                  → verify: front page 200 logged out, all uploads 200

## Open, blocking
- Palette: live colours stay. Sage scheme goes in per-section on Win's instruction.
- Directory pricing off (`PRICING_LIVE = False`) until there is inventory.
- Business directory sits under Discover. Top-level is one line if Win changes his mind.

## Open, not blocking
- AIOSEO not installed. Mandated by win-web-design for every tier.
- wp-mail-smtp has no transport, which is why password resets never sent.
- 48 nav URLs are 404 today.
- Orphaned media ids 10, 13, 14.
