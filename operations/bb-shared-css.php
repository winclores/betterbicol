<?php
/**
 * Plugin Name: BetterBicol shared stylesheet
 * Description: Serves the BetterBicol design system once, sitewide, instead of inline on every page.
 * Version: 1.0
 *
 * Why this exists
 * ---------------
 * Every BetterBicol page is a self-contained Elementor Canvas build, which meant every page
 * carried the same ~96KB <style> block inside post_content. Three consequences, all bad:
 * the browser could never cache it, each page weighed 3x what it needed to, and every deploy
 * had to re-transmit the whole sheet to change one line of markup.
 *
 * The sheet is not pasted in here. It is read out of the homepage (page 9), which already
 * holds the canonical copy, then cached. So there is exactly one source of truth and this
 * file never needs editing when the design changes.
 *
 * After this is active, new pages ship body markup only. A page drops from ~60KB to ~20KB.
 */

defined('ABSPATH') || exit;

const BB_CSS_SOURCE_PAGE   = 9;
const BB_CSS_CACHE_KEY     = 'bb_shared_css_v1';
const BB_CHROME_CACHE_KEY  = 'bb_shared_chrome_v1';

/**
 * Pull the <style> block out of the source page and cache it.
 * Cache is busted whenever the source page is saved, see the hook at the bottom.
 */
function bb_shared_css() {
    $css = get_transient(BB_CSS_CACHE_KEY);
    if ($css !== false) {
        return $css;
    }

    $post = get_post(BB_CSS_SOURCE_PAGE);
    $css  = '';

    if ($post && preg_match('#<style[^>]*>(.*?)</style>#s', $post->post_content, $m)) {
        $css = $m[1];
    }

    // A week is arbitrary; the save hook below is what actually keeps this fresh. The TTL
    // is only a backstop in case a page is edited through a path that skips save_post.
    set_transient(BB_CSS_CACHE_KEY, $css, WEEK_IN_SECONDS);
    return $css;
}

/**
 * Print the sheet in <head>.
 *
 * Printed inline rather than enqueued as a file because there is no file to enqueue: the
 * sheet lives in the database. Priority 20 puts it after the theme's own styles so our
 * scoped .bb rules win without needing !important anywhere.
 */
add_action('wp_head', function () {
    if (is_admin()) {
        return;
    }

    $css = bb_shared_css();
    if ($css === '') {
        return;
    }

    echo "\n<style id=\"bb-shared\">" . $css . "</style>\n";
}, 20);

/**
 * Shared chrome: the top bar plus header, and the footer.
 *
 * These are byte-identical on every page and together run about 14KB. Serving them from
 * here instead of inlining them buys two things. Pages get smaller, and more importantly a
 * menu change stops requiring a redeploy of every page on the site: edit page 9, the
 * transient clears, every page picks up the new nav on the next request.
 *
 * Extracted from page 9 by the same logic as the stylesheet, so there is still one source
 * of truth and this file stays a fixed 200 lines no matter how the design grows.
 */
function bb_chrome($which) {
    $cache = get_transient(BB_CHROME_CACHE_KEY);

    if ($cache === false) {
        $post  = get_post(BB_CSS_SOURCE_PAGE);
        $html  = $post ? $post->post_content : '';
        $cache = array('top' => '', 'foot' => '');

        // Top bar and header run from the opening .tp div through </header>.
        if (preg_match('#<div class="tp">.*?</header>#s', $html, $m)) {
            $cache['top'] = $m[0];
        }
        // Footer is a single element, so this is unambiguous.
        if (preg_match('#<footer class="ft">.*?</footer>#s', $html, $m)) {
            $cache['foot'] = $m[0];
        }

        set_transient(BB_CHROME_CACHE_KEY, $cache, WEEK_IN_SECONDS);
    }

    return isset($cache[$which]) ? $cache[$which] : '';
}

// Shortcodes rather than filters on the_content, so a page can place the chrome exactly
// where it wants it and a page that does not want it simply omits the tag.
add_shortcode('bb_top',  function () { return bb_chrome('top'); });
add_shortcode('bb_foot', function () { return bb_chrome('foot'); });

/**
 * Bust both caches when the source page is saved, so a design change goes live immediately
 * rather than waiting out the TTL.
 */
add_action('save_post_page', function ($post_id) {
    if ((int) $post_id === BB_CSS_SOURCE_PAGE) {
        delete_transient(BB_CSS_CACHE_KEY);
        delete_transient(BB_CHROME_CACHE_KEY);
    }
});
