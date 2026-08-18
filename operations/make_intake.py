"""Generate the intake module that gets appended to betterbicol-directory.php.

Why generated and not hand-written
----------------------------------
The province-to-LGU cascade needs all 120 LGU names. Typing those into PHP by hand is 120
chances to misspell a municipality, and the site already has them in data.py, verified against
the PSA PSGC list. So the map is emitted from the same source the pages are built from. Change
data.py and re-run this; the form and the pages can never disagree about what an LGU is called.

What the module does NOT do, deliberately
-----------------------------------------
No photo upload and no GPS pin. Both were promised by the old /report/ mockup and neither
existed. Rather than keep promising them, this version drops the promise and ships a form that
actually receives a report. The copy on the page is changed to match in page_report.py.

Barangay is a TEXT field, not a select. Bicol has 3,471 barangays and we hold a verified list
for exactly one city. A select with 70 real options and 3,401 missing ones is worse than a text
box, because it silently tells most of the region their barangay does not exist.

Nothing submitted is ever public. post_status is hardcoded 'pending' and the CPT is not
public, so there is no front-end route to an unmoderated report even if one is guessed.
"""
import os
import sys
import json

# Repo-relative so a clone runs from wherever it is checked out. See README, Paths.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from data import PROVINCES

# The report categories come from page_report.py, not from a second list written in PHP.
# There were nearly two: the page renders 16 category cards in a deliberate order (highest
# harm first, genuine catch-all last) and the first draft of this generator invented a
# tidier list of 9. A form whose options do not match the cards above it is a form that
# teaches people the page was not built for them.
import re as _re
_src = open(os.path.join(ROOT, "page_report.py")).read()
_m = _re.search(r"CATEGORIES = \[(.*?)\n\]", _src, _re.S)
assert _m, "CATEGORIES not found in page_report.py"
REPORT_CATS = _re.findall(r'\("([^"]+)", "[^"]*"\)', _m.group(1))
assert len(REPORT_CATS) == 16, f"expected 16 report categories, got {len(REPORT_CATS)}"


def _catkey(label):
    k = _re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")
    return k[:32]


CAT_PHP = "".join(
    f"        '{_catkey(c)}' => '{c}',\n" for c in REPORT_CATS)
assert len({_catkey(c) for c in REPORT_CATS}) == 16, "category keys collide"

# province slug -> [LGU display names], from the same source the LGU pages use.
CASCADE = {p["slug"]: [lgu[0] for lgu in p["lgus"]] for p in PROVINCES}
PROV_NAMES = [(p["slug"], p["name"]) for p in PROVINCES]

# The independent-city seam, and why the form resolves it the other way from the URLs.
#
# data.py deliberately leaves Naga out of the Camarines Sur lgus list, because Naga is an
# independent component city: it is not under provincial supervision and its residents do not
# vote for Camarines Sur provincial officials. That is why the page lives at /naga/ and not at
# /camarines-sur/naga/, and built.py carries it in TOP_LEVEL_LGUS.
#
# A form is not a URL structure. A resident of Naga filling this in will pick Camarines Sur,
# because that is where Naga is. Administrative independence is not geography. So the cascade
# puts Naga back under its province, and the count checks against 114 city and municipality
# LGUs rather than the 120 that the PSA total reaches by also counting the six provinces.
INDEPENDENT_CITIES = {"camarines-sur": ["Naga"]}
for prov_slug, extra in INDEPENDENT_CITIES.items():
    assert prov_slug in CASCADE, prov_slug
    for city in extra:
        assert city not in CASCADE[prov_slug], f"{city} already listed under {prov_slug}"
        CASCADE[prov_slug].append(city)
    CASCADE[prov_slug].sort()

total = sum(len(v) for v in CASCADE.values())
assert total == 114, f"expected 114 cities and municipalities, got {total}"
for p in PROVINCES:
    want = p["n_cities"] + p["n_munis"]
    got = len(CASCADE[p["slug"]])
    assert want == got, f'{p["name"]}: n_cities+n_munis={want} but cascade has {got}'

CASCADE_JSON = json.dumps(CASCADE, separators=(",", ":"))
# Double quotes for the HTML attributes: this string is embedded inside a single-quoted PHP
# string literal, where a raw ' would terminate it and a \' would need escaping twice over.
PROV_OPTIONS = "".join(
    f'<option value="{s}">{n}</option>' for s, n in PROV_NAMES)

PHP = r'''

/* ---------------------------------------------------------------------------
 * INTAKE. Reports, project reports, corrections and contact messages.
 *
 * Added 18 August 2026 because four pages on this site invited people to send
 * something and then had nowhere to put it. /report/ was the worst of them: a
 * four-step form where every field was a styled <div> and the Submit button's
 * href was "#". A resident could fill in nothing, click Submit, and the site
 * would silently discard their report. On a portal whose entire claim is that
 * it is more trustworthy than the LGU sites, that is not a bug, it is the
 * opposite of the product.
 *
 * One post type and one handler serve all four forms. The kind is a meta value,
 * not four separate types, so the moderation queue is one list.
 *
 * Anti-spam is the same stack as [bb_submit] and in the same order: nonce, then
 * the free bot checks, then the rate limit, then validation. A bot never gets
 * far enough to cost a database write.
 *
 * post_status is hardcoded 'pending'. The post type is not public. There is no
 * front-end route to an unmoderated submission.
 * ------------------------------------------------------------------------- */

const BB_IT_MAX_PER_HOUR = 5;
const BB_IT_MIN_SECONDS  = 4;

add_action('init', 'bb_it_register');
function bb_it_register() {
    register_post_type('bb_intake', array(
        'labels' => array(
            'name'          => 'Intake',
            'singular_name' => 'Intake item',
            'menu_name'     => 'Intake',
            'all_items'     => 'All submissions',
        ),
        'public'              => false,   // no single view, no archive, no feed
        'publicly_queryable'  => false,
        'exclude_from_search' => true,
        'show_ui'             => true,
        'show_in_menu'        => true,
        'menu_icon'           => 'dashicons-megaphone',
        'menu_position'       => 27,
        'supports'            => array('title', 'editor'),
        'capability_type'     => 'post',
        'map_meta_cap'        => true,
        'has_archive'         => false,
        'rewrite'             => false,
        'show_in_rest'        => false,
    ));
}

/**
 * The four form shapes.
 *
 * Each field is key => array(label, required, hint, type). Type is one of
 * text, textarea, prov, lgu, email. The prov and lgu types are the cascade.
 */
function bb_it_schema($kind) {
    $who = array('Your name or a nickname', true,
                 'So we can credit the report and follow up. A nickname is fine.', 'text');
    $con = array('Email or mobile, optional', false,
                 'Only so we can ask you about this. Never published, never shared.', 'text');

    $s = array(
        'report' => array(
            'cat'   => array('What are you reporting?', true,
                             'Pick the closest match. If nothing fits, use Something else.', 'cat'),
            'prov'  => array('Province', true, '', 'prov'),
            'lgu'   => array('City or municipality', true, '', 'lgu'),
            'brgy'  => array('Barangay', true,
                             'Type it as your barangay is normally written.', 'text'),
            'where' => array('Street or landmark', true,
                             'Near the elementary school, corner of, and so on. Enough that a crew could find it.', 'text'),
            'what'  => array('What is wrong', true,
                             'What it is, how long it has been like that, and who it affects.', 'textarea'),
            'who'   => $who,
            'con'   => $con,
        ),
        'project' => array(
            'ref'   => array('Contract ID or project name', false,
                             'Optional. If you have the DPWH contract ID from our projects pages, it helps a lot.', 'text'),
            'prov'  => array('Province', true, '', 'prov'),
            'lgu'   => array('City or municipality', true, '', 'lgu'),
            'brgy'  => array('Barangay', false, 'Optional.', 'text'),
            'what'  => array('What is the problem', true,
                             'Not started, abandoned, finished but already failing, different from what was announced, or something else.', 'textarea'),
            'who'   => $who,
            'con'   => $con,
        ),
        'correction' => array(
            'url'   => array('Which page is wrong', true,
                             'Paste the address of the page. Our pages carry a source and a date on every figure, so tell us which one.', 'text'),
            'what'  => array('What is wrong with it', true,
                             'Be as specific as you can. "The mayor is wrong" is harder to act on than "the mayor changed in the May 2025 election".', 'textarea'),
            'right' => array('What it should say', false, 'Optional.', 'textarea'),
            'src'   => array('Source we can check', false,
                             'Optional but it moves a correction to the front of the queue. A link beats a claim.', 'text'),
            'who'   => $who,
            'con'   => $con,
        ),
        'contact' => array(
            'who'     => array('Your name', true, '', 'text'),
            'con'     => array('Email or mobile', true,
                               'Required here, because a message we cannot answer is not much use to either of us.', 'text'),
            'subject' => array('What is this about', true, '', 'text'),
            'what'    => array('Your message', true, '', 'textarea'),
        ),
    );
    return isset($s[$kind]) ? $s[$kind] : null;
}

/** The report categories. Something else is a real option, not a formality. */
function bb_it_cats() {
    // Generated from page_report.py CATEGORIES. Same list, same order as the cards on the page.
    return array(
CAT_PHP    );
}

function bb_it_labels($kind) {
    $l = array(
        'report'     => array('report', 'Send report'),
        'project'    => array('project report', 'Send report'),
        'correction' => array('correction', 'Send correction'),
        'contact'    => array('message', 'Send message'),
    );
    return isset($l[$kind]) ? $l[$kind] : array('submission', 'Send');
}

/** [bb_intake kind="report"] */
add_shortcode('bb_intake', function ($atts) {
    $atts = shortcode_atts(array('kind' => 'report'), $atts, 'bb_intake');
    $kind = sanitize_key($atts['kind']);
    $fields = bb_it_schema($kind);
    if (!$fields) {
        return '';
    }
    list($noun, $button) = bb_it_labels($kind);

    $notice = '';
    if (isset($_GET['bbit'])) {
        $code = sanitize_key(wp_unslash($_GET['bbit']));
        $map = array(
            'ok'      => array('good', 'Received. Thank you.', 'It is in a moderation queue now. Nothing you sent is public yet, and nothing gets published without a person reading it first.'),
            'missing' => array('bad', 'Something required was blank.', 'The fields marked required are all needed. Scroll up and check which one is empty.'),
            'spam'    => array('bad', 'That did not look like a person filling in a form.', 'If you are a person, reload the page and fill it in without autofilling every field at once.'),
            'rate'    => array('bad', 'Too many submissions from this connection.', 'Five an hour. If you have a lot to send, use the contact page and we will sort out a better route.'),
            'nonce'   => array('bad', 'The form expired.', 'Reload the page and send it again.'),
            'fail'    => array('bad', 'It could not be saved.', 'That is our fault, not yours. Please try once more, and if it fails again tell us through the contact page.'),
        );
        if (isset($map[$code])) {
            list($tone, $head, $body) = $map[$code];
            $style = $tone === 'good'
                ? 'background:#eff3ff;border:1px solid #9ecae1'
                : 'background:#fff7f0;border:1px solid #f3d9c2';
            $notice = '<div class="note" style="' . $style . ';margin:0 0 26px">'
                    . '<b>' . esc_html($head) . '</b> ' . esc_html($body) . '</div>';
        }
    }

    $ref = isset($_SERVER['REQUEST_URI'])
        ? home_url(strtok((string) wp_unslash($_SERVER['REQUEST_URI']), '?'))
        : home_url('/');

    $out  = '<div id="form">' . $notice;
    $out .= '<form class="bbf" method="post" action="' . esc_url(admin_url('admin-post.php')) . '">';
    $out .= '<input type="hidden" name="action" value="bb_intake">';
    $out .= '<input type="hidden" name="bb_kind" value="' . esc_attr($kind) . '">';
    $out .= wp_nonce_field('bb_intake', 'bb_nonce', true, false);
    $out .= '<input type="hidden" name="bb_t" value="' . esc_attr((string) time()) . '">';
    $out .= '<input type="hidden" name="bb_ref" value="' . esc_attr($ref) . '">';

    // Honeypot. Off-screen rather than display:none, which bots now check for.
    $out .= '<div style="position:absolute;left:-9999px;top:auto;width:1px;height:1px;overflow:hidden" aria-hidden="true">'
          . '<label>Website<input type="text" name="bb_website" tabindex="-1" autocomplete="off"></label></div>';

    foreach ($fields as $key => $f) {
        list($label, $req, $hint, $type) = $f;
        $id = 'bbi-' . $key;
        $tag = $req ? ' <span class="rq">required</span>' : ' <span class="op">optional</span>';
        $out .= '<div class="bbf-row"><label for="' . esc_attr($id) . '">'
              . esc_html($label) . $tag . '</label>';

        if ($type === 'textarea') {
            $out .= '<textarea id="' . esc_attr($id) . '" name="bb_' . esc_attr($key) . '" rows="5"'
                  . ($req ? ' required' : '') . '></textarea>';
        } elseif ($type === 'cat') {
            $out .= '<select id="' . esc_attr($id) . '" name="bb_' . esc_attr($key) . '" required>'
                  . '<option value="">Choose one</option>';
            foreach (bb_it_cats() as $ck => $cl) {
                $out .= '<option value="' . esc_attr($ck) . '">' . esc_html($cl) . '</option>';
            }
            $out .= '</select>';
        } elseif ($type === 'prov') {
            $out .= '<select id="bbi-prov" name="bb_prov" required>'
                  . '<option value="">Choose a province</option>PROV_OPTIONS</select>';
        } elseif ($type === 'lgu') {
            $out .= '<select id="bbi-lgu" name="bb_lgu" required>'
                  . '<option value="">Choose a province first</option></select>';
        } else {
            $out .= '<input id="' . esc_attr($id) . '" type="text" name="bb_' . esc_attr($key) . '"'
                  . ' autocomplete="off"' . ($req ? ' required' : '') . '>';
        }

        if ($hint !== '') {
            $out .= '<small>' . esc_html($hint) . '</small>';
        }
        $out .= '</div>';
    }

    $out .= '<button class="bt p" type="submit">' . esc_html($button) . '</button>';
    $out .= '<p class="bbf-foot">Nothing you send appears on the site automatically. Every '
          . esc_html($noun) . ' is read by a person first. We do not publish your contact '
          . 'details, and we do not pass them to anyone.</p>';
    $out .= '</form></div>';

    // The cascade. Inline because it is one object and one listener, and loading a file
    // for it would cost a request on every page that carries a form.
    if (isset($fields['lgu'])) {
        $out .= '<script>(function(){var M=CASCADE_JSON;'
              . 'var p=document.getElementById("bbi-prov"),l=document.getElementById("bbi-lgu");'
              . 'if(!p||!l)return;p.addEventListener("change",function(){'
              . 'var a=M[p.value]||[];l.innerHTML="";'
              . 'var o=document.createElement("option");o.value="";'
              . 'o.textContent=a.length?"Choose one":"Choose a province first";l.appendChild(o);'
              . 'a.forEach(function(n){var x=document.createElement("option");'
              . 'x.value=n;x.textContent=n;l.appendChild(x)})})})();</script>';
    }

    return $out;
});

add_action('admin_post_nopriv_bb_intake', 'bb_it_handle');
add_action('admin_post_bb_intake', 'bb_it_handle');

function bb_it_handle() {
    $kind   = isset($_POST['bb_kind']) ? sanitize_key(wp_unslash($_POST['bb_kind'])) : '';
    $fields = bb_it_schema($kind);

    $back = isset($_POST['bb_ref']) ? esc_url_raw(wp_unslash($_POST['bb_ref'])) : home_url('/report/');
    // Never redirect off-site on the strength of a posted value.
    if (strpos($back, home_url()) !== 0) {
        $back = home_url('/report/');
    }
    $bounce = function ($code) use ($back) {
        wp_safe_redirect(add_query_arg('bbit', $code, $back) . '#form');
        exit;
    };

    if (!$fields) {
        $bounce('fail');
    }
    if (!isset($_POST['bb_nonce']) || !wp_verify_nonce(wp_unslash($_POST['bb_nonce']), 'bb_intake')) {
        $bounce('nonce');
    }

    $hp = isset($_POST['bb_website']) ? trim((string) wp_unslash($_POST['bb_website'])) : '';
    $t  = isset($_POST['bb_t']) ? (int) $_POST['bb_t'] : 0;
    if ($hp !== '' || $t <= 0 || (time() - $t) < BB_IT_MIN_SECONDS || (time() - $t) > 7200) {
        $bounce('spam');
    }

    // Rate limit keyed on a hash of the IP, so no raw address is stored anywhere.
    $ip  = isset($_SERVER['REMOTE_ADDR']) ? (string) $_SERVER['REMOTE_ADDR'] : 'none';
    $key = 'bb_it_' . substr(md5($ip . wp_salt()), 0, 20);
    $n   = (int) get_transient($key);
    if ($n >= BB_IT_MAX_PER_HOUR) {
        $bounce('rate');
    }

    $vals = array();
    foreach ($fields as $fk => $f) {
        $raw = isset($_POST['bb_' . $fk]) ? wp_unslash($_POST['bb_' . $fk]) : '';
        $vals[$fk] = ($f[3] === 'textarea')
            ? sanitize_textarea_field($raw)
            : sanitize_text_field($raw);
        if ($f[1] && $vals[$fk] === '') {
            $bounce('missing');
        }
    }

    // A posted province or LGU has to be one we actually publish, or it is discarded.
    // Otherwise the queue fills with locations that cannot be grouped or counted.
    if (isset($vals['prov'])) {
        $map = BB_CASCADE_PHP;
        if (!isset($map[$vals['prov']])) {
            $bounce('missing');
        }
        if (isset($vals['lgu']) && !in_array($vals['lgu'], $map[$vals['prov']], true)) {
            $bounce('missing');
        }
    }

    $bits = array();
    foreach ($fields as $fk => $f) {
        if ($vals[$fk] !== '') {
            $bits[] = $f[0] . ': ' . $vals[$fk];
        }
    }

    $title = $kind . ': ';
    if ($kind === 'report' || $kind === 'project') {
        $title .= ($vals['lgu'] ?? '') . ' ' . (isset($vals['brgy']) && $vals['brgy'] !== '' ? '(' . $vals['brgy'] . ') ' : '');
        $title .= isset($vals['cat']) ? '[' . $vals['cat'] . ']' : '';
    } elseif ($kind === 'correction') {
        $title .= $vals['url'];
    } else {
        $title .= $vals['subject'];
    }

    $id = wp_insert_post(array(
        'post_type'    => 'bb_intake',
        'post_status'  => 'pending',        // hardcoded, never from input
        'post_title'   => wp_trim_words($title, 24, ''),
        'post_content' => implode("\n\n", $bits),
    ), true);

    if (is_wp_error($id) || !$id) {
        $bounce('fail');
    }

    update_post_meta($id, '_bb_kind', $kind);
    foreach ($vals as $fk => $v) {
        if ($v !== '') {
            update_post_meta($id, '_bb_' . $fk, $v);
        }
    }

    set_transient($key, $n + 1, HOUR_IN_SECONDS);
    $bounce('ok');
}

/** Moderation queue columns, so the list is readable without opening every item. */
add_filter('manage_bb_intake_posts_columns', function ($c) {
    $new = array('cb' => $c['cb'], 'title' => 'Submission');
    $new['bbkind'] = 'Kind';
    $new['bbwhere'] = 'Where';
    $new['bbwho'] = 'From';
    $new['date'] = isset($c['date']) ? $c['date'] : 'Date';
    return $new;
});

add_action('manage_bb_intake_posts_custom_column', function ($col, $post_id) {
    if ($col === 'bbkind') {
        echo esc_html(get_post_meta($post_id, '_bb_kind', true));
    } elseif ($col === 'bbwhere') {
        $lgu = get_post_meta($post_id, '_bb_lgu', true);
        $brgy = get_post_meta($post_id, '_bb_brgy', true);
        $url = get_post_meta($post_id, '_bb_url', true);
        echo esc_html($lgu ? trim($lgu . ' ' . $brgy) : $url);
    } elseif ($col === 'bbwho') {
        $who = get_post_meta($post_id, '_bb_who', true);
        $con = get_post_meta($post_id, '_bb_con', true);
        echo esc_html($who . ($con ? ' (' . $con . ')' : ''));
    }
}, 10, 2);
'''

PHP = (PHP
       .replace("CAT_PHP", CAT_PHP)
       .replace("PROV_OPTIONS", PROV_OPTIONS)
       .replace("CASCADE_JSON", CASCADE_JSON)
       .replace("BB_CASCADE_PHP", "json_decode('" + CASCADE_JSON.replace("'", "\\'") + "', true)"))

open(os.path.join(ROOT, "out", "intake.php"), "w").write(PHP)
print(f"intake module: {len(PHP):,} bytes, {PHP.count(chr(10)):,} lines")
print(f"cascade: {len(CASCADE)} provinces, {total} LGUs")
