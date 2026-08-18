<?php
/**
 * Plugin Name: BetterBicol Business Directory
 * Description: Data layer for the Bicol business directory. Registers the business post type,
 *              the category and LGU taxonomies, and the [bb_listings] shortcode that renders
 *              them inside our own page markup.
 * Version: 1.8
 *
 * Why it is built this way
 * -----------------------
 * The obvious move is a directory plugin. We are not using one, for three reasons: its
 * templates would fight the Elementor Canvas design system every page on this site is built
 * on, most of them emit query-string URLs that index badly, and we would end up overriding
 * more than we saved.
 *
 * The opposite extreme, static pages through our deploy pipeline, works to about fifty
 * listings and then falls apart. No submission route, no filtering, and every new entry is a
 * hand-verified chunk transfer.
 *
 * So: real WordPress data underneath, our markup on top. This file owns the data and the
 * query. Every visible byte still comes from the same build pipeline as the other 82 pages,
 * injected through a shortcode, exactly like [bb_top] and [bb_foot] already work.
 *
 * URL design, and why there are no custom rewrite rules
 * ----------------------------------------------------
 *   /business/b/{slug}/               one listing, LocalBusiness schema
 *   /business/{category}/             category page, a built page holding [bb_listings]
 *   /business/{province}/{lgu}/       LGU page, same
 *   /business/{province}/{lgu}/{cat}/ the intersection, same
 *
 * The intersection pages are the SEO surface that matters: "hardware store in Daraga" is a
 * real query and there are 114 LGUs times eighteen categories of them. Generating all 2,052
 * up front would be thin-content spam, so they get built only where listings actually exist.
 * That is why the shortcode does the filtering instead of a taxonomy archive template: a page
 * exists because it has something on it, not because a URL pattern implied it should.
 *
 * Verification
 * ------------
 * A listing is published only after its permit is checked against the issuing LGU. The
 * _bb_verified meta holds the date that check happened, and the renderer prints it. An entry
 * with no verified date renders with an explicit unverified badge rather than silently
 * passing as checked. That promise is published at /business/add/ and this is where it is
 * enforced.
 */

defined('ABSPATH') || exit;

const BB_DIR_VERSION = '1.8';

/* ------------------------------------------------------------------ post type */

add_action('init', function () {

    register_post_type('bb_business', array(
        'labels' => array(
            'name'          => 'Businesses',
            'singular_name' => 'Business',
            'menu_name'     => 'Directory',
            'add_new_item'  => 'Add a business',
            'edit_item'     => 'Edit business',
            'search_items'  => 'Search businesses',
            'not_found'     => 'No businesses yet',
        ),
        'public'        => true,
        'has_archive'   => false,   // /business/ is a built page, not an archive template
        'rewrite'       => array('slug' => 'business/b', 'with_front' => false),
        'supports'      => array('title', 'editor', 'custom-fields', 'revisions'),
        'menu_icon'     => 'dashicons-store',
        'show_in_rest'  => true,    // so entries can be created over the REST API
        'rest_base'     => 'bb_business',
        'taxonomies'    => array('bb_cat', 'bb_lgu'),
    ));

    // What the business does. Flat, because a hardware store is not a child of anything.
    register_taxonomy('bb_cat', 'bb_business', array(
        'labels'            => array('name' => 'Categories', 'singular_name' => 'Category'),
        'public'            => true,
        'hierarchical'      => false,
        'show_admin_column' => true,
        'show_in_rest'      => true,
        'rewrite'           => array('slug' => 'business/c', 'with_front' => false),
    ));

    // Where it is. Hierarchical so province contains LGU, which mirrors the site's URLs and
    // lets a province-level query pick up every LGU under it without listing them by hand.
    register_taxonomy('bb_lgu', 'bb_business', array(
        'labels'            => array('name' => 'LGUs', 'singular_name' => 'LGU'),
        'public'            => true,
        'hierarchical'      => true,
        'show_admin_column' => true,
        'show_in_rest'      => true,
        'rewrite'           => array('slug' => 'business/l', 'with_front' => false),
    ));
});

/* ------------------------------------------------------------------ meta */

/**
 * Registered with show_in_rest so listings can be created and corrected over the API rather
 * than only through wp-admin. Every field is a string; none of them are guessed at render
 * time, and an empty field renders as absent rather than as a plausible default.
 */
add_action('init', function () {
    $fields = array(
        '_bb_permit_lgu' => 'LGU that issued the mayor\'s permit',
        '_bb_address'    => 'Street address',
        '_bb_barangay'   => 'Barangay',
        '_bb_phone'      => 'Contact number',
        '_bb_hours'      => 'Opening hours, free text',
        '_bb_verified'   => 'Date the record was checked, or empty',
        '_bb_source'     => 'How the entry arrived: submission, regulator-list, correction',
        '_bb_authority'  => 'Body whose record was checked, e.g. FDA Philippines or Municipality of Daraga',
        '_bb_licence'    => 'Publicly citable licence number, regulator licences only, never a permit number',
    );
    foreach ($fields as $key => $desc) {
        register_post_meta('bb_business', $key, array(
            'type'          => 'string',
            'single'        => true,
            'default'       => '',
            'description'   => $desc,
            'show_in_rest'  => true,
            'auth_callback' => function () { return current_user_can('edit_posts'); },
        ));
    }
});

/* ------------------------------------------------------------------ renderer */

function bb_dir_esc($v) {
    return esc_html((string) $v);
}

/**
 * One listing card.
 *
 * The verified badge is the load-bearing part. Three states, and the third one is the reason
 * the field exists: checked, submitted-but-not-yet-checked, and imported. We do not currently
 * import, but the state is here so that if we ever do, the markup cannot quietly present it
 * as verified.
 */
function bb_dir_card($post_id) {
    $verified = trim((string) get_post_meta($post_id, '_bb_verified', true));
    $source   = trim((string) get_post_meta($post_id, '_bb_source', true));
    $permit   = trim((string) get_post_meta($post_id, '_bb_permit_lgu', true));
    $addr     = trim((string) get_post_meta($post_id, '_bb_address', true));
    $brgy     = trim((string) get_post_meta($post_id, '_bb_barangay', true));
    $phone    = trim((string) get_post_meta($post_id, '_bb_phone', true));
    $hours    = trim((string) get_post_meta($post_id, '_bb_hours', true));

    // The mayor's permit is the base case, not the only case.
    //
    // Researching this properly changed the model. Whichever registry governs a trade is the
    // better authority, and for several categories one exists and is stronger than a permit:
    // FDA licenses pharmacies and drug outlets, DOE certifies LPG, DTI registers business
    // names. So a listing records WHO was checked and WHAT number was checked, rather than
    // assuming every entry rests on an LGU permit.
    //
    // _bb_authority falls back to _bb_permit_lgu so entries written before this change still
    // render correctly.
    $authority = trim((string) get_post_meta($post_id, '_bb_authority', true));
    $licence   = trim((string) get_post_meta($post_id, '_bb_licence', true));
    if ($authority === '') {
        $authority = $permit;
    }

    if ($verified !== '') {
        $badge = '<span class="bvb ok">Verified ' . bb_dir_esc($verified) . '</span>';
    } elseif ($source === 'import') {
        $badge = '<span class="bvb no">Imported, not verified</span>';
    } else {
        $badge = '<span class="bvb wait">Submitted, not yet checked</span>';
    }

    $cats = wp_get_post_terms($post_id, 'bb_cat', array('fields' => 'names'));
    $lgus = wp_get_post_terms($post_id, 'bb_lgu', array('fields' => 'names'));

    $meta = array();
    if ($brgy !== '' || $addr !== '') {
        $meta[] = bb_dir_esc(trim($addr . ($addr && $brgy ? ', ' : '') . $brgy));
    }
    if ($lgus) { $meta[] = bb_dir_esc(implode(', ', $lgus)); }
    if ($phone !== '') { $meta[] = bb_dir_esc($phone); }

    $out  = '<div class="bcard">';
    $out .= '<div class="bch"><h3><a href="' . esc_url(get_permalink($post_id)) . '">'
          . bb_dir_esc(get_the_title($post_id)) . '</a></h3>' . $badge . '</div>';
    if ($cats) {
        $out .= '<p class="bcc">' . bb_dir_esc(implode(' · ', $cats)) . '</p>';
    }
    if ($meta) {
        $out .= '<p class="bcm">' . implode(' · ', $meta) . '</p>';
    }
    if ($hours !== '') {
        $out .= '<p class="bch2">' . bb_dir_esc($hours) . '</p>';
    }
    if ($authority !== '') {
        $line = 'Checked against ' . bb_dir_esc($authority);
        if ($licence !== '') {
            $line .= ' &middot; ' . bb_dir_esc($licence);
        }
        $out .= '<p class="bcp">' . $line . '</p>';
    }
    $out .= '</div>';
    return $out;
}

/**
 * [bb_listings cat="hardware" lgu="daraga" limit="60"]
 *
 * Renders nothing decorative when there are no matches. It renders an honest empty state,
 * because at launch that is what most category and LGU pages will show, and a page that says
 * "nothing here yet, here is how to add the first one" is more useful than a page that looks
 * broken. The empty state is the normal case for a while and it is designed for, not patched.
 */
add_shortcode('bb_listings', function ($atts) {
    $a = shortcode_atts(array(
        'cat'   => '',
        'lgu'   => '',
        'limit' => '80',
        'empty' => '',   // override the empty-state sentence per page
    ), $atts, 'bb_listings');

    $tax = array();
    if ($a['cat'] !== '') {
        $tax[] = array('taxonomy' => 'bb_cat', 'field' => 'slug',
                       'terms' => array_map('trim', explode(',', $a['cat'])));
    }
    if ($a['lgu'] !== '') {
        $tax[] = array('taxonomy' => 'bb_lgu', 'field' => 'slug',
                       'terms' => array_map('trim', explode(',', $a['lgu'])),
                       'include_children' => true);
    }
    if (count($tax) > 1) {
        $tax['relation'] = 'AND';
    }

    $q = new WP_Query(array(
        'post_type'      => 'bb_business',
        'post_status'    => 'publish',
        'posts_per_page' => max(1, min(200, (int) $a['limit'])),
        'orderby'        => 'title',
        'order'          => 'ASC',
        'tax_query'      => $tax ?: null,
        'no_found_rows'  => true,
    ));

    if (!$q->have_posts()) {
        $msg = $a['empty'] !== ''
            ? esc_html($a['empty'])
            : 'No verified entries here yet. Every listing on this site is checked against the '
            . 'issuing LGU\'s permit record before it goes up, which makes the directory slower '
            . 'to fill and worth more when it does.';
        return '<div class="todo" style="margin-top:20px"><b>Nothing listed yet</b>' . $msg
             . ' <a href="/business/add/">Add a business</a>.</div>';
    }

    $out = '<div class="bgrid">';
    while ($q->have_posts()) {
        $q->the_post();
        $out .= bb_dir_card(get_the_ID());
    }
    wp_reset_postdata();
    $out .= '</div>';
    return $out;
});

/**
 * Count for a category or LGU, so a hub page can show "18 listed" without running the
 * whole query and rendering cards it will not use.
 * [bb_count cat="hardware"]
 */
add_shortcode('bb_count', function ($atts) {
    $a = shortcode_atts(array('cat' => '', 'lgu' => ''), $atts, 'bb_count');
    $tax = array();
    if ($a['cat'] !== '') {
        $tax[] = array('taxonomy' => 'bb_cat', 'field' => 'slug', 'terms' => $a['cat']);
    }
    if ($a['lgu'] !== '') {
        $tax[] = array('taxonomy' => 'bb_lgu', 'field' => 'slug', 'terms' => $a['lgu'],
                       'include_children' => true);
    }
    $q = new WP_Query(array(
        'post_type' => 'bb_business', 'post_status' => 'publish',
        'posts_per_page' => 1, 'fields' => 'ids',
        'tax_query' => $tax ?: null,
    ));
    return (string) (int) $q->found_posts;
});

/* ------------------------------------------------------------------ single listing */

/**
 * LocalBusiness schema on each listing.
 *
 * Only fields we actually hold are emitted. No opening hours guessed from a category, no
 * geo coordinates we do not have, no aggregateRating because there are no reviews here and
 * inventing one would be both wrong and a structured-data violation.
 */
add_action('wp_head', function () {
    if (!is_singular('bb_business')) {
        return;
    }
    $id = get_queried_object_id();

    $ld = array(
        '@context' => 'https://schema.org',
        '@type'    => 'LocalBusiness',
        'name'     => get_the_title($id),
        'url'      => get_permalink($id),
    );

    $phone = trim((string) get_post_meta($id, '_bb_phone', true));
    if ($phone !== '') { $ld['telephone'] = $phone; }

    $addr = trim((string) get_post_meta($id, '_bb_address', true));
    $brgy = trim((string) get_post_meta($id, '_bb_barangay', true));
    $lgus = wp_get_post_terms($id, 'bb_lgu', array('fields' => 'names'));
    if ($addr !== '' || $brgy !== '' || $lgus) {
        $ld['address'] = array_filter(array(
            '@type'           => 'PostalAddress',
            'streetAddress'   => $addr !== '' ? $addr : null,
            'addressLocality' => $lgus ? $lgus[0] : ($brgy !== '' ? $brgy : null),
            'addressRegion'   => 'Bicol Region',
            'addressCountry'  => 'PH',
        ));
    }

    $hours = trim((string) get_post_meta($id, '_bb_hours', true));
    if ($hours !== '') { $ld['openingHours'] = $hours; }

    echo "\n" . '<script type="application/ld+json">'
       . wp_json_encode($ld, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE)
       . '</script>' . "\n";
}, 21);

/**
 * Listings render inside the site chrome without needing a theme template, by wrapping the
 * content the same way a built page does. Keeps a single listing visually identical to the
 * rest of the site with no theme file to maintain.
 */
add_filter('the_content', function ($content) {
    if (!is_singular('bb_business') || !in_the_loop() || !is_main_query()) {
        return $content;
    }

    // One execution per post per request.
    //
    // Without this the whole page rendered twice, nested: the second pass wrapped the already
    // wrapped output, so a listing shipped two top bars, two navs, two H1s and two footers,
    // with the entire site chrome sitting inside the lede paragraph. Something else on the
    // request applies the_content a second time (an SEO plugin building a description from
    // content will do exactly this), and in_the_loop plus is_main_query are not enough to stop
    // it because both are still true on the second pass.
    static $done = array();
    $id = get_the_ID();
    if (isset($done[$id])) {
        return $content;
    }
    $done[$id] = true;

    $verified  = trim((string) get_post_meta($id, '_bb_verified', true));
    $permit    = trim((string) get_post_meta($id, '_bb_permit_lgu', true));
    $authority = trim((string) get_post_meta($id, '_bb_authority', true));
    $licence   = trim((string) get_post_meta($id, '_bb_licence', true));
    if ($authority === '') {
        $authority = $permit;
    }
    $cats     = wp_get_post_terms($id, 'bb_cat', array('fields' => 'names'));
    $lgus     = wp_get_post_terms($id, 'bb_lgu', array('fields' => 'names'));

    $facts = '';
    $rows  = array(
        'Category'   => $cats ? implode(', ', $cats) : '',
        'Location'   => $lgus ? implode(', ', $lgus) : '',
        'Address'    => get_post_meta($id, '_bb_address', true),
        'Barangay'   => get_post_meta($id, '_bb_barangay', true),
        'Contact'    => get_post_meta($id, '_bb_phone', true),
        'Hours'      => get_post_meta($id, '_bb_hours', true),
        'Checked against' => $authority,
        'Licence'    => $licence,
    );
    foreach ($rows as $k => $v) {
        $v = trim((string) $v);
        if ($v === '') { continue; }
        $facts .= '<div><dt>' . bb_dir_esc($k) . '</dt><dd>' . bb_dir_esc($v) . '</dd></div>';
    }

    $badge = $verified !== ''
        ? '<div class="note" style="margin-top:0"><b>Verified ' . bb_dir_esc($verified)
          . '.</b> We checked this business against the record held by '
          . bb_dir_esc($authority !== '' ? $authority : 'its LGU')
          . ($licence !== '' ? ', ' . bb_dir_esc($licence) : '') . '. '
          . 'You can check it yourself, which is the point of naming the source. '
          . '<a href="/corrections/">Tell us if it has changed.</a></div>'
        : '<div class="todo" style="margin-top:0"><b>Not yet checked</b>This entry was '
          . 'submitted and is waiting on verification against the register that governs it. '
          . 'It is published as unverified rather than held back silently.</div>';

    return '<div class="bb">[bb_top]<section class="sec"><div class="w">'
         . '<nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a><i>/</i>'
         . '<a href="/business/">Business directory</a><i>/</i><span>'
         . bb_dir_esc(get_the_title($id)) . '</span></nav>'
         . '<p class="kick">' . bb_dir_esc($cats ? $cats[0] : 'Business') . '</p>'
         . '<h1>' . bb_dir_esc(get_the_title($id)) . '</h1>'
         . ($content !== '' ? '<div class="lede2">' . $content . '</div>' : '')
         . ($facts !== '' ? '<dl class="facts">' . $facts . '</dl>' : '')
         . $badge
         . '<div class="btns" style="margin-top:24px">'
         . '<a class="bt p" href="/business/">All categories</a>'
         . '<a class="bt o" href="/business/add/">Add a business</a>'
         . '<a class="bt o" href="/corrections/">Report a problem with this listing</a>'
         . '</div></div></section>[bb_foot]</div>';
}, 9);

/* ------------------------------------------------------------------ styles */

/**
 * Directory-only CSS. Kept here rather than in the shared sheet because it is the only
 * component the shared sheet does not need, and page 9 stays the source of truth for
 * everything that is genuinely sitewide.
 */
add_action('wp_head', function () {
    if (is_admin()) { return; }
    echo "\n<style id=\"bb-dir\">"
    . '.bb .bgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));'
    . 'gap:12px;margin-top:22px}'
    . '.bb .bcard{border:1px solid var(--ln);border-radius:var(--r);background:var(--pg);'
    . 'padding:17px 19px;min-width:0}'
    . '.bb .bcard:hover{border-color:var(--b);background:#fff}'
    . '.bb .bch{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 10px;margin-bottom:6px}'
    . '.bb .bcard h3{margin:0;font-family:var(--fh);font-size:1.02rem;color:var(--d);line-height:1.3}'
    . '.bb .bcard h3 a{color:var(--d)}'
    . '.bb .bvb{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.57rem;'
    . 'font-weight:700;letter-spacing:.09em;text-transform:uppercase;padding:3px 8px;border-radius:99px}'
    . '.bb .bvb.ok{background:#c6dbef;color:#08519c}'
    . '.bb .bvb.wait{background:#eef2f7;color:#4a5f78}'
    . '.bb .bvb.no{background:#f6e2d0;color:#8f4a1f}'
    . '.bb .bcc{margin:0 0 5px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;'
    . 'font-size:.65rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--b)}'
    . '.bb .bcm{margin:0;font-size:.87rem;color:var(--ink2);line-height:1.55}'
    . '.bb .bch2{margin:6px 0 0;font-size:.83rem;color:var(--ink3)}'
    . '.bb .bcp{margin:8px 0 0;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;'
    . 'font-size:.63rem;color:var(--ink3);letter-spacing:.02em}'
    // Submission form. Deliberately one column at every width: this form gets filled on a
    // phone, often outdoors, often by someone who has never filled one in before. Side-by-side
    // fields save nothing here and cost taps.
    . '.bb .bbf{max-width:640px;margin:0}'
    . '.bb .bbf-row{margin-bottom:19px}'
    . '.bb .bbf label{display:block;font-family:var(--fh);font-size:.93rem;font-weight:700;'
    . 'color:var(--d);margin-bottom:6px}'
    . '.bb .bbf .rq,.bb .bbf .op{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;'
    . 'font-size:.56rem;font-weight:700;letter-spacing:.09em;text-transform:uppercase;'
    . 'padding:2px 7px;border-radius:99px;vertical-align:1px;margin-left:4px}'
    . '.bb .bbf .rq{background:#f6e2d0;color:#8f4a1f}'
    . '.bb .bbf .op{background:#eef2f7;color:#4a5f78}'
    . '.bb .bbf input,.bb .bbf select,.bb .bbf textarea{width:100%;box-sizing:border-box;'
    . 'font-family:var(--fb);font-size:1rem;color:var(--d);background:#fff;'
    . 'border:1px solid var(--ln);border-radius:var(--r);padding:11px 13px;'
    // 16px minimum on the control itself stops iOS Safari zooming the whole page on focus.
    . '-webkit-appearance:none;appearance:none}'
    . '.bb .bbf textarea{resize:vertical;line-height:1.55;min-height:96px}'
    . '.bb .bbf input:focus,.bb .bbf select:focus,.bb .bbf textarea:focus{outline:none;'
    . 'border-color:var(--b);box-shadow:0 0 0 3px rgba(47,109,79,.13)}'
    . '.bb .bbf small{display:block;margin-top:5px;font-size:.81rem;color:var(--ink3);line-height:1.5}'
    . '.bb .bbf button{margin-top:4px;cursor:pointer;border:0;font-family:var(--fh)}'
    . '.bb .bbf-foot{margin:16px 0 0;font-size:.83rem;color:var(--ink3);line-height:1.6}'
    // Single-listing page needs .crumb and .facts, and until now it borrowed them from the
    // shared sheet. It should not: the shared sheet is extracted from the homepage, the
    // homepage does not carry EXTRA_CSS, so a single listing rendered its breadcrumb and its
    // fact list completely unstyled. A plugin that ships markup ships the CSS for that markup.
    . '.bb .crumb{display:flex;flex-wrap:wrap;align-items:center;gap:7px;font-size:.83rem;'
    . 'color:var(--ink3);margin-bottom:14px}'
    . '.bb .sec .crumb a{color:var(--b)}'
    . '.bb .sec .crumb span{color:var(--ink2);font-weight:600}'
    . '.bb .crumb i{font-style:normal;opacity:.5}'
    . '.bb dl.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));'
    . 'gap:1px;background:var(--ln);border:1px solid var(--ln);border-radius:var(--r);'
    . 'overflow:hidden;margin:24px 0 26px}'
    . '.bb dl.facts>div{background:var(--pg);padding:15px 17px}'
    . '.bb dl.facts dt{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.62rem;'
    . 'font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--ink3);'
    . 'margin-bottom:5px}'
    . '.bb dl.facts dd{margin:0;font-size:.92rem;color:var(--d);line-height:1.5;'
    . 'overflow-wrap:anywhere}'
    . '.bb .lede2{font-size:1.02rem;color:var(--ink2);line-height:1.65;max-width:66ch}'
    . "</style>\n";
}, 21);

/**
 * Single listings render on Elementor Canvas, like every other page on this site.
 *
 * Without this the theme wins: Hello Elementor prints its own site-title block and an
 * entry-title H1 above our markup, so a listing page shipped two H1s, an unstyled pink site
 * name, and a header that does not match the other 99 pages. Canvas outputs the_content and
 * nothing else, which is exactly what a self-contained build needs.
 *
 * Filtered rather than set per-post so a listing created over REST, through wp-admin, or by
 * the public submission form all behave the same with nothing to remember.
 */
add_filter('template_include', function ($template) {
    if (!is_singular('bb_business')) {
        return $template;
    }
    foreach (array(
        WP_PLUGIN_DIR . '/elementor/modules/page-templates/templates/canvas.php',
        WP_PLUGIN_DIR . '/elementor/modules/page-templates/templates/header-footer.php',
    ) as $candidate) {
        if (file_exists($candidate)) {
            return $candidate;
        }
    }
    return $template;
}, 99);

// Belt and braces: if Elementor's canvas file ever moves, at least stop the theme printing a
// second H1 and the site title above our own header.
add_filter('hello_elementor_page_title', '__return_false');

/**
 * Meta description for a single listing, generated from the record.
 *
 * The full-site audit found both listing pages shipping with no description at all. Cause: WIN
 * SEO registers its fields for 'page' only, so a bb_business single had nothing to emit. The
 * fix is deliberately NOT "hand-write a description per listing", because that does not survive
 * the directory reaching a few hundred entries. It is generated from the fields the listing
 * already has, and gated to the same 140 to 165 characters the build pipeline enforces.
 *
 * A hand-written _win_seo_meta still wins if one is ever set, so an override stays possible.
 */
function bb_dir_meta_description($id) {
    $cats  = wp_get_post_terms($id, 'bb_cat', array('fields' => 'names'));
    $cat   = $cats && !is_wp_error($cats) ? $cats[0] : 'Business';
    $name  = get_the_title($id);
    $brgy  = trim((string) get_post_meta($id, '_bb_barangay', true));
    $lgu   = trim((string) get_post_meta($id, '_bb_permit_lgu', true));
    $auth  = trim((string) get_post_meta($id, '_bb_authority', true));
    $ver   = trim((string) get_post_meta($id, '_bb_verified', true));

    $full  = $brgy !== '' && $lgu !== '' ? $brgy . ', ' . $lgu : ($lgu !== '' ? $lgu : 'the Bicol Region');
    $short = $lgu !== '' ? $lgu : 'the Bicol Region';

    if ($ver !== '' && $auth !== '') {
        $long = ', checked against ' . $auth . ' on ' . $ver . '.';
        $terse = ', verified ' . $ver . '.';
    } elseif ($ver !== '') {
        $long = ', verified ' . $ver . '.';
        $terse = $long;
    } else {
        $long = ', submitted and awaiting verification.';
        $terse = ', not yet verified.';
    }

    // Candidates longest first. The first one inside the window wins, so a long business name
    // shortens the sentence around it instead of chopping a date in half, which an earlier
    // blind-truncate version did: it emitted "checked against FDA Philippines on 17."
    $pad = ' Address, contact number and the register we checked.';
    $pad2 = ' No reviews, no ratings, no paid placement.';
    $cands = array(
        $name . ' in ' . $full . '. ' . $cat . ' listed in the Better Bicol directory' . $long . $pad . $pad2,
        $name . ' in ' . $full . '. ' . $cat . ' listed in the Better Bicol directory' . $long . $pad,
        $name . ' in ' . $full . '. ' . $cat . ' listed in the Better Bicol directory' . $long,
        $name . ' in ' . $full . '. ' . $cat . ' in the Better Bicol directory' . $long,
        $name . ' in ' . $short . '. ' . $cat . ' in the Better Bicol directory' . $long,
        $name . ' in ' . $short . '. ' . $cat . ' in the Better Bicol directory' . $terse,
        $name . ' in ' . $short . '. ' . $cat . ' in the Bicol directory' . $terse,
    );
    foreach ($cands as $c) {
        $len = strlen($c);
        if ($len >= 140 && $len <= 165) {
            return $c;
        }
    }

    // Nothing fit.
    //
    // Shorten the BUSINESS NAME, never the tail. An earlier version truncated the whole string
    // and emitted "checked against FDA Philippines on 17." for a long name, which is a worse tag
    // than no tag at all. The verification clause is the part a reader needs intact, so the name
    // gives way instead, cut on a word boundary.
    $tail = ' in ' . $short . '. ' . $cat . ' in the Bicol directory' . $terse;
    $room = 165 - strlen($tail);
    $n = $name;
    if ($room > 20 && strlen($n) > $room) {
        $n = rtrim(substr($n, 0, $room));
        $sp = strrpos($n, ' ');
        if ($sp !== false && $sp > 12) { $n = substr($n, 0, $sp); }
    }
    $d = $n . $tail;
    foreach (array($pad, $pad2) as $extra) {
        if (strlen($d) >= 140) { break; }
        if (strlen($d) + strlen($extra) <= 165) { $d .= $extra; }
    }
    return $d;
}

/**
 * Emit it. Kept directly under the function on purpose: an earlier edit matched the wrong
 * "if (!is_singular('bb_business'))" line (the JSON-LD hook opens identically) and deleted this
 * hook while leaving the function behind, so every listing shipped with no description and the
 * generator sat there unreferenced. Adjacency makes that failure visible on sight.
 */
add_action('wp_head', function () {
    if (!is_singular('bb_business')) {
        return;
    }
    $id = get_queried_object_id();
    if (trim((string) get_post_meta($id, '_win_seo_meta', true)) !== '') {
        return;   // hand-written override exists, leave it to whatever owns it
    }
    echo "\n" . '<meta name="description" content="'
       . esc_attr(bb_dir_meta_description($id)) . '">' . "\n";
}, 5);

/* ------------------------------------------------------------------ win-seo bridge */

/**
 * Exposes the WIN SEO plugin's per-page fields over the REST API.
 *
 * This is a bridge, not a replacement. WIN SEO already owns titles, descriptions, og:title,
 * og:description and canonical on this site and it does that correctly. The problem it does
 * not solve is bulk: its fields are written through the editor meta box, which is fine for a
 * ten-page site and impossible for eighty-two. Eighty-one of our pages shipped with an empty
 * meta description for exactly that reason, while the gated, hand-written description for
 * every one of them sat unused in the build output.
 *
 * Registering the keys here makes them writable over REST so the whole set can be populated
 * in one pass. Nothing about WIN SEO's rendering changes.
 *
 * The key name is detected rather than assumed. The meta box posts a field called
 * win_seo_meta, but whether the stored key is prefixed with an underscore is WIN SEO's
 * business, not ours, and guessing wrong would silently write to a key nobody reads. So both
 * candidates are registered and /wp-json/bb/v1/seo-keys reports which one actually holds data
 * on the homepage, which is the one page already filled in.
 */
const BB_SEO_FIELDS = array('title', 'meta', 'keyword', 'schema');

add_action('init', function () {
    foreach (BB_SEO_FIELDS as $f) {
        foreach (array('win_seo_' . $f, '_win_seo_' . $f) as $key) {
            register_post_meta('page', $key, array(
                'type'          => 'string',
                'single'        => true,
                'default'       => '',
                'show_in_rest'  => true,
                'auth_callback' => function () { return current_user_can('edit_posts'); },
            ));
        }
    }
});

add_action('rest_api_init', function () {
    register_rest_route('bb/v1', '/seo-keys', array(
        'methods'             => 'GET',
        'permission_callback' => function () { return current_user_can('edit_posts'); },
        'callback'            => function () {
            $front = (int) get_option('page_on_front');
            $found = array();
            foreach (BB_SEO_FIELDS as $f) {
                foreach (array('win_seo_' . $f, '_win_seo_' . $f) as $key) {
                    $v = get_post_meta($front, $key, true);
                    if ($v !== '' && $v !== false) {
                        $found[$f] = array('key' => $key, 'sample' => substr((string) $v, 0, 60));
                    }
                }
            }
            return array('front_page' => $front, 'live_keys' => $found);
        },
    ));
});

/* ------------------------------------------------------------------ social cards */

/**
 * og:image and the Twitter card, which WIN SEO does not emit.
 *
 * Deliberately narrow: this fills two specific gaps and touches nothing WIN SEO already
 * handles, so there is no chance of two plugins writing a duplicate og:title. If WIN SEO ever
 * grows these tags, delete this block rather than leaving both running.
 *
 * The image falls back to the site mark when a page has no featured image, because a share
 * card with no image is worse than a share card with a generic one, and a blank card is what
 * every page on this site currently produces.
 */
const BB_OG_FALLBACK = '/wp-content/uploads/2026/08/betterbicol-og.png';

add_action('wp_head', function () {
    if (is_admin() || is_feed()) {
        return;
    }

    $img = '';
    if (is_singular() && has_post_thumbnail()) {
        $img = get_the_post_thumbnail_url(get_queried_object_id(), 'full');
    }
    if (!$img) {
        $img = home_url(BB_OG_FALLBACK);
    }

    // Only emit what WIN SEO leaves out. og:title and og:description are already handled.
    echo "\n" . '<meta property="og:image" content="' . esc_url($img) . '">' . "\n"
       . '<meta property="og:image:width" content="1200">' . "\n"
       . '<meta property="og:image:height" content="630">' . "\n"
       . '<meta property="og:type" content="website">' . "\n"
       . '<meta property="og:site_name" content="' . esc_attr(get_bloginfo('name')) . '">' . "\n"
       . '<meta property="og:url" content="' . esc_url(home_url(add_query_arg(array()))) . '">' . "\n"
       . '<meta name="twitter:card" content="summary_large_image">' . "\n"
       . '<meta name="twitter:image" content="' . esc_url($img) . '">' . "\n";
}, 22);

/* ------------------------------------------------------------------ rewrites */

/**
 * Permalinks for a new post type only take effect after a rewrite flush. Doing it on
 * activation rather than on every load, because flush_rewrite_rules() on init is a
 * well-known way to make every request slow.
 */

/* ---------------------------------------------------------------------------
 * SUBMISSION
 *
 * Why this is hand-rolled instead of WPForms.
 *
 * WPForms is installed, but Lite does not store entries: it emails them and forgets.
 * wp-mail-smtp is not configured on this box, so mail delivery is unreliable, which means a
 * WPForms submission path would accept a business, send nothing, store nothing, and show the
 * visitor a success message. Silent data loss on the one page whose entire job is not losing
 * data. So the form writes straight into the bb_business CPT as 'pending' and the moderation
 * queue IS the WordPress admin list. No mail, no third-party tier, nothing to configure.
 *
 * Nothing submitted is ever visible on the site. Both [bb_listings] and [bb_count] query
 * post_status 'publish' only, and this handler hardcodes 'pending'. Publishing is a human
 * action taken after the permit is checked.
 * ------------------------------------------------------------------------- */

const BB_SUB_MAX_PER_HOUR = 3;
const BB_SUB_MIN_SECONDS  = 4;

/** The fields a submission must carry, mirroring data_business.REQUIRED. */
function bb_sub_fields() {
    return array(
        'name'    => array('Registered business name', true,
                           'As it appears on the mayor\'s permit, not the signage.'),
        'lgu'     => array('LGU that issued the permit', true,
                           'The city or municipality. This is what we check against.'),
        'brgy'    => array('Barangay', true, 'Plus a street or landmark if there is one.'),
        'address' => array('Street address or landmark', false,
                           'Optional. Many businesses here are found by landmark, and that is fine.'),
        'phone'   => array('One contact number that is answered', true,
                           'One working number beats three dead ones.'),
        'hours'   => array('Opening hours', false, 'Optional. Free text, e.g. "6am to 8pm, closed Sunday".'),
        'what'    => array('What you actually do', true,
                           'In your own words. We are not writing marketing copy for anyone.'),
        'email'   => array('Your email', false,
                           'Optional, only so we can ask a question if the permit check stalls. Never published.'),
    );
}

/**
 * [bb_submit] renders the form.
 *
 * The category list is read from the bb_cat taxonomy rather than hardcoded, so adding a
 * nineteenth category to the site does not mean editing this file.
 */
add_shortcode('bb_submit', function () {
    $terms = get_terms(array('taxonomy' => 'bb_cat', 'hide_empty' => false, 'orderby' => 'name'));
    $notice = '';

    if (isset($_GET['bbsub'])) {
        $code = sanitize_key(wp_unslash($_GET['bbsub']));
        $map = array(
            'ok'      => array('good', 'Submitted. Nothing is live yet.', 'It sits in a queue until someone checks it against the permit record of the LGU you named. If the check fails we do not publish it, and if we cannot reach the LGU we say so on the listing rather than guessing.'),
            'missing' => array('bad', 'Something required was blank.', 'Business name, issuing LGU, barangay, a working number and a description are all needed. Without the LGU there is nothing to verify against.'),
            'spam'    => array('bad', 'That did not look like a person filling in a form.', 'If you are a person, reload the page and try again without using autofill on every field at once.'),
            'rate'    => array('bad', 'Too many submissions from this connection.', 'Three an hour. If you are adding a lot of businesses, get in touch through the contact page instead.'),
            'nonce'   => array('bad', 'The form expired.', 'Reload the page and submit again.'),
            'fail'    => array('bad', 'The entry could not be saved.', 'That is our fault, not yours. Try again, and if it keeps failing please use the contact page.'),
        );
        if (isset($map[$code])) {
            list($kind, $head, $body) = $map[$code];
            $style = $kind === 'good'
                ? 'background:#eff3ff;border:1px solid #9ecae1'
                : 'background:#fff7f0;border:1px solid #f3d9c2';
            $notice = '<div class="note" style="' . $style . ';margin:0 0 26px">'
                    . '<b>' . esc_html($head) . '</b> ' . esc_html($body) . '</div>';
        }
    }

    $out  = $notice;
    $out .= '<form class="bbf" method="post" action="' . esc_url(admin_url('admin-post.php')) . '">';
    $out .= '<input type="hidden" name="action" value="bb_submit">';
    $out .= wp_nonce_field('bb_submit', 'bb_nonce', true, false);
    $out .= '<input type="hidden" name="bb_t" value="' . esc_attr((string) time()) . '">';
    $out .= '<input type="hidden" name="bb_ref" value="' . esc_attr(home_url('/business/add/')) . '">';

    // Honeypot. Hidden from people, irresistible to bots. Not display:none, which some
    // bots now check for; moved off-screen and taken out of the tab order instead.
    $out .= '<div style="position:absolute;left:-9999px;top:auto;width:1px;height:1px;overflow:hidden" aria-hidden="true">'
          . '<label>Website<input type="text" name="bb_website" tabindex="-1" autocomplete="off"></label></div>';

    $out .= '<div class="bbf-row"><label for="bbf-cat">Category <span class="rq">required</span></label>';
    $out .= '<select id="bbf-cat" name="bb_cat" required><option value="">Choose one</option>';
    if (!is_wp_error($terms)) {
        foreach ($terms as $t) {
            $out .= '<option value="' . esc_attr($t->slug) . '">' . esc_html($t->name) . '</option>';
        }
    }
    $out .= '</select><small>Pick the closest. We will move it if it belongs somewhere else.</small></div>';

    foreach (bb_sub_fields() as $key => $f) {
        list($label, $req, $help) = $f;
        $id = 'bbf-' . $key;
        $out .= '<div class="bbf-row"><label for="' . esc_attr($id) . '">' . esc_html($label);
        $out .= $req ? ' <span class="rq">required</span>' : ' <span class="op">optional</span>';
        $out .= '</label>';
        if ($key === 'what') {
            $out .= '<textarea id="' . esc_attr($id) . '" name="bb_' . esc_attr($key) . '" rows="4"'
                  . ($req ? ' required' : '') . '></textarea>';
        } else {
            $type = $key === 'email' ? 'email' : ($key === 'phone' ? 'tel' : 'text');
            $out .= '<input id="' . esc_attr($id) . '" type="' . $type . '" name="bb_' . esc_attr($key) . '"'
                  . ($req ? ' required' : '') . ' autocomplete="off">';
        }
        $out .= '<small>' . esc_html($help) . '</small></div>';
    }

    $out .= '<div class="bbf-row"><label for="bbf-permit">Permit number <span class="op">optional</span></label>'
          . '<input id="bbf-permit" type="text" name="bb_permit" autocomplete="off">'
          . '<small>If you have it to hand it makes the check faster. We do not publish it.</small></div>';

    $out .= '<button class="bt p" type="submit">Submit for verification</button>';
    $out .= '<p class="bbf-foot">No charge, no featured tier, no card. We do not publish your email or '
          . 'permit number. If the permit check fails, the entry is declined and nothing appears.</p>';
    $out .= '</form>';
    return $out;
});

/**
 * Handle the POST.
 *
 * Order matters: nonce, then the cheap bot checks, then the rate limit, then validation. A bot
 * should never reach the point of costing a database write.
 */
add_action('admin_post_nopriv_bb_submit', 'bb_sub_handle');
add_action('admin_post_bb_submit', 'bb_sub_handle');

function bb_sub_handle() {
    $back = isset($_POST['bb_ref']) ? esc_url_raw(wp_unslash($_POST['bb_ref'])) : home_url('/business/add/');
    // Never redirect off-site on the strength of a posted value.
    if (strpos($back, home_url()) !== 0) {
        $back = home_url('/business/add/');
    }
    $bounce = function ($code) use ($back) {
        wp_safe_redirect(add_query_arg('bbsub', $code, $back) . '#form');
        exit;
    };

    if (!isset($_POST['bb_nonce']) || !wp_verify_nonce(wp_unslash($_POST['bb_nonce']), 'bb_submit')) {
        $bounce('nonce');
    }

    // Honeypot filled, or the form was submitted faster than a person can read it.
    $hp = isset($_POST['bb_website']) ? trim((string) wp_unslash($_POST['bb_website'])) : '';
    $t  = isset($_POST['bb_t']) ? (int) $_POST['bb_t'] : 0;
    if ($hp !== '' || $t <= 0 || (time() - $t) < BB_SUB_MIN_SECONDS || (time() - $t) > 7200) {
        $bounce('spam');
    }

    // Rate limit. Keyed on a hash of the IP, so no raw address is stored anywhere.
    $ip  = isset($_SERVER['REMOTE_ADDR']) ? (string) $_SERVER['REMOTE_ADDR'] : 'none';
    $key = 'bb_sub_' . substr(md5($ip . wp_salt()), 0, 20);
    $n   = (int) get_transient($key);
    if ($n >= BB_SUB_MAX_PER_HOUR) {
        $bounce('rate');
    }

    $get = function ($k) {
        return isset($_POST['bb_' . $k])
            ? sanitize_text_field(wp_unslash($_POST['bb_' . $k]))
            : '';
    };

    $name = $get('name');
    $lgu  = $get('lgu');
    $brgy = $get('brgy');
    $phone = $get('phone');
    $what = isset($_POST['bb_what'])
        ? sanitize_textarea_field(wp_unslash($_POST['bb_what']))
        : '';
    $cat  = isset($_POST['bb_cat']) ? sanitize_key(wp_unslash($_POST['bb_cat'])) : '';

    if ($name === '' || $lgu === '' || $brgy === '' || $phone === '' || $what === '' || $cat === '') {
        $bounce('missing');
    }

    $email = isset($_POST['bb_email']) ? sanitize_email(wp_unslash($_POST['bb_email'])) : '';

    $id = wp_insert_post(array(
        'post_type'    => 'bb_business',
        'post_status'  => 'pending',          // hardcoded, never from input
        'post_title'   => wp_trim_words($name, 20, ''),
        'post_content' => $what,
    ), true);

    if (is_wp_error($id) || !$id) {
        $bounce('fail');
    }

    update_post_meta($id, '_bb_permit_lgu', $lgu);
    update_post_meta($id, '_bb_barangay', $brgy);
    update_post_meta($id, '_bb_address', $get('address'));
    update_post_meta($id, '_bb_phone', $phone);
    update_post_meta($id, '_bb_hours', $get('hours'));
    update_post_meta($id, '_bb_source', 'submission');
    update_post_meta($id, '_bb_verified', '');   // empty means nobody has checked it yet
    update_post_meta($id, '_bb_sub_email', $email);
    update_post_meta($id, '_bb_sub_permit', $get('permit'));

    if ($cat !== '' && term_exists($cat, 'bb_cat')) {
        wp_set_object_terms($id, $cat, 'bb_cat', false);
    }

    set_transient($key, $n + 1, HOUR_IN_SECONDS);
    $bounce('ok');
}

/**
 * Moderation aids.
 *
 * A pending queue nobody can see is the same as no queue, so the count goes in the admin menu
 * bubble, and the list table shows the two things the check actually needs: which LGU to ask,
 * and whether anyone has asked yet.
 */
add_filter('manage_bb_business_posts_columns', function ($cols) {
    $new = array();
    foreach ($cols as $k => $v) {
        $new[$k] = $v;
        if ($k === 'title') {
            $new['bb_lgu_col']   = 'Issuing LGU';
            $new['bb_ver_col']   = 'Permit checked';
            $new['bb_src_col']   = 'Source';
        }
    }
    return $new;
});

add_action('manage_bb_business_posts_custom_column', function ($col, $id) {
    if ($col === 'bb_lgu_col') {
        $v = get_post_meta($id, '_bb_permit_lgu', true);
        echo $v ? esc_html($v) : '<span style="color:#a00">not given</span>';
    } elseif ($col === 'bb_ver_col') {
        $v = trim((string) get_post_meta($id, '_bb_verified', true));
        echo $v ? esc_html($v) : '<span style="color:#a00">no</span>';
    } elseif ($col === 'bb_src_col') {
        echo esc_html((string) get_post_meta($id, '_bb_source', true));
    }
}, 10, 2);

add_filter('bb_dir_pending_count', function () {
    $c = wp_count_posts('bb_business');
    return isset($c->pending) ? (int) $c->pending : 0;
});

add_action('admin_menu', function () {
    $n = (int) apply_filters('bb_dir_pending_count', 0);
    if ($n < 1) {
        return;
    }
    global $menu;
    foreach ($menu as $i => $item) {
        if (isset($item[2]) && $item[2] === 'edit.php?post_type=bb_business') {
            $menu[$i][0] .= ' <span class="awaiting-mod"><span class="pending-count">'
                          . (int) $n . '</span></span>';
            break;
        }
    }
}, 99);

register_activation_hook(__FILE__, function () {
    flush_rewrite_rules();
});
register_deactivation_hook(__FILE__, function () {
    flush_rewrite_rules();
});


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
        'exposed-or-hanging-wires' => 'Exposed or hanging wires',
        'open-manhole-or-missing-cover' => 'Open manhole or missing cover',
        'broken-streetlight' => 'Broken streetlight',
        'flooding' => 'Flooding',
        'clogged-canal-or-drainage' => 'Clogged canal or drainage',
        'road-damage' => 'Road damage',
        'garbage-and-illegal-dumping' => 'Garbage and illegal dumping',
        'water-supply' => 'Water supply',
        'damaged-public-property' => 'Damaged public property',
        'blocked-sidewalk-or-road' => 'Blocked sidewalk or road',
        'tree-or-branch-hazard' => 'Tree or branch hazard',
        'bridge-or-footbridge' => 'Bridge or footbridge',
        'public-toilet-or-market-sanitati' => 'Public toilet or market sanitation',
        'stray-or-dead-animals' => 'Stray or dead animals',
        'unfinished-or-abandoned-project' => 'Unfinished or abandoned project',
        'something-else' => 'Something else',
    );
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
                  . '<option value="">Choose a province</option><option value="albay">Albay</option><option value="camarines-norte">Camarines Norte</option><option value="camarines-sur">Camarines Sur</option><option value="catanduanes">Catanduanes</option><option value="masbate">Masbate</option><option value="sorsogon">Sorsogon</option></select>';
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
        $out .= '<script>(function(){var M={"albay":["Legazpi","Ligao","Tabaco","Bacacay","Camalig","Daraga","Guinobatan","Jovellar","Libon","Malilipot","Malinao","Manito","Oas","Pio Duran","Polangui","Rapu-Rapu","Santo Domingo","Tiwi"],"camarines-norte":["Basud","Capalonga","Daet","Jose Panganiban","Labo","Mercedes","Paracale","San Lorenzo Ruiz","San Vicente","Santa Elena","Talisay","Vinzons"],"camarines-sur":["Baao","Balatan","Bato","Bombon","Buhi","Bula","Cabusao","Calabanga","Camaligan","Canaman","Caramoan","Del Gallego","Gainza","Garchitorena","Goa","Iriga","Lagonoy","Libmanan","Lupi","Magarao","Milaor","Minalabac","Nabua","Naga","Ocampo","Pamplona","Pasacao","Pili","Presentacion","Ragay","Sag\u00f1ay","San Fernando","San Jose","Sipocot","Siruma","Tigaon","Tinambac"],"catanduanes":["Bagamanoc","Baras","Bato","Caramoran","Gigmoto","Pandan","Panganiban","San Andres","San Miguel","Viga","Virac"],"masbate":["Masbate City","Aroroy","Baleno","Balud","Batuan","Cataingan","Cawayan","Claveria","Dimasalang","Esperanza","Mandaon","Milagros","Mobo","Monreal","Palanas","Pio V. Corpuz","Placer","San Fernando","San Jacinto","San Pascual","Uson"],"sorsogon":["Sorsogon City","Barcelona","Bulan","Bulusan","Casiguran","Castilla","Donsol","Gubat","Irosin","Juban","Magallanes","Matnog","Pilar","Prieto Diaz","Santa Magdalena"]};'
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
        $map = json_decode('{"albay":["Legazpi","Ligao","Tabaco","Bacacay","Camalig","Daraga","Guinobatan","Jovellar","Libon","Malilipot","Malinao","Manito","Oas","Pio Duran","Polangui","Rapu-Rapu","Santo Domingo","Tiwi"],"camarines-norte":["Basud","Capalonga","Daet","Jose Panganiban","Labo","Mercedes","Paracale","San Lorenzo Ruiz","San Vicente","Santa Elena","Talisay","Vinzons"],"camarines-sur":["Baao","Balatan","Bato","Bombon","Buhi","Bula","Cabusao","Calabanga","Camaligan","Canaman","Caramoan","Del Gallego","Gainza","Garchitorena","Goa","Iriga","Lagonoy","Libmanan","Lupi","Magarao","Milaor","Minalabac","Nabua","Naga","Ocampo","Pamplona","Pasacao","Pili","Presentacion","Ragay","Sag\u00f1ay","San Fernando","San Jose","Sipocot","Siruma","Tigaon","Tinambac"],"catanduanes":["Bagamanoc","Baras","Bato","Caramoran","Gigmoto","Pandan","Panganiban","San Andres","San Miguel","Viga","Virac"],"masbate":["Masbate City","Aroroy","Baleno","Balud","Batuan","Cataingan","Cawayan","Claveria","Dimasalang","Esperanza","Mandaon","Milagros","Mobo","Monreal","Palanas","Pio V. Corpuz","Placer","San Fernando","San Jacinto","San Pascual","Uson"],"sorsogon":["Sorsogon City","Barcelona","Bulan","Bulusan","Casiguran","Castilla","Donsol","Gubat","Irosin","Juban","Magallanes","Matnog","Pilar","Prieto Diaz","Santa Magdalena"]}', true);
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


/* ---------------------------------------------------------------------------
 * BACK TO TOP. Requested by Win, 18 August 2026, for the long pages.
 *
 * Injected from the plugin on wp_footer rather than added to the chrome in
 * page 9. Three reasons, in order of how much they matter:
 *
 *   1. Page 9 is the source of the shared stylesheet for all 101 pages. A bad
 *      write there takes the styling of the whole site down. A floating button
 *      is not worth putting a hand into that file for.
 *   2. From here it lands on every page at once, including pages that do not
 *      exist yet, with no page redeploys.
 *   3. It stays out of post_content, so it can be changed or removed without
 *      touching a single page.
 *
 * Colours are literal hex, not var(--b). The design tokens are declared on the
 * .bb wrapper inside post_content, and this button is a sibling of that
 * wrapper, so the custom properties are not in scope here. Values match --b
 * (#08519c) and --b2 (#3182bd) from page_home.py; if the palette moves, this
 * moves with it by hand.
 *
 * Note for whoever reads this next: Header Footer Elementor is ALREADY
 * enqueueing its own scroll-to-top script on every page of this site, and the
 * markup it looks for (.hfe-scroll-to-top-wrap) is never rendered, so the
 * script does nothing on all 101 pages. That is dead weight in the footer of
 * every request and it is worth turning off in the HFE settings. It is not
 * this button's job to fix, and this button does not depend on it.
 * ------------------------------------------------------------------------- */

add_action('wp_footer', 'bb_totop', 95);
function bb_totop() {
    if (is_admin() || is_feed() || is_404()) {
        return;
    }
    ?>
<style id="bb-totop-css">
.bb-totop{position:fixed;right:18px;bottom:18px;z-index:9990;width:46px;height:46px;
padding:0;border:0;border-radius:50%;background:#08519c;color:#fff;cursor:pointer;
display:grid;place-items:center;box-shadow:0 3px 14px rgba(6,55,107,.34);
opacity:0;visibility:hidden;transform:translateY(9px);
transition:opacity .18s ease,transform .18s ease,visibility .18s ease,background .15s ease}
.bb-totop.on{opacity:1;visibility:visible;transform:none}
.bb-totop:hover{background:#3182bd}
.bb-totop:focus-visible{outline:3px solid #f0873a;outline-offset:2px}
.bb-totop svg{width:19px;height:19px;display:block}
@media (max-width:620px){.bb-totop{right:13px;bottom:13px;width:42px;height:42px}}
@media (prefers-reduced-motion:reduce){.bb-totop{transition:opacity .18s ease,visibility .18s ease;transform:none}}
@media print{.bb-totop{display:none}}
</style>
<button type="button" class="bb-totop" aria-label="Back to top" title="Back to top">
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"
stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">
<path d="M12 19V5M5 12l7-7 7 7"/></svg></button>
<script id="bb-totop-js">
(function(){
var b=document.querySelector('.bb-totop');
if(!b)return;
var shown=false,tick=false;
function sync(){
 tick=false;
 var y=window.pageYOffset||document.documentElement.scrollTop;
 var want=y>700;
 if(want!==shown){shown=want;b.classList.toggle('on',want);}
}
window.addEventListener('scroll',function(){
 if(!tick){tick=true;window.requestAnimationFrame(sync);}
},{passive:true});
b.addEventListener('click',function(){
 var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 window.scrollTo(reduce?{top:0}:{top:0,behavior:'smooth'});
 // Send focus somewhere sensible so a keyboard user is not left at the bottom
 // of the document with the button hidden under them.
 var h=document.querySelector('h1')||document.body;
 if(h&&h.setAttribute){h.setAttribute('tabindex','-1');h.focus({preventScroll:true});}
});
sync();
})();
</script>
    <?php
}
