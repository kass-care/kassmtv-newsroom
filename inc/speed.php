<?php
/**
 * KASS-mtv speed: load heavy plugin files only where they are used.
 *
 * Slider Revolution and Contact Form 7 add their files to every page.
 * Here they are kept only on pages whose content actually uses them
 * (as a shortcode or an Elementor widget). Everything else gets lighter.
 *
 * @package kassmtv
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Does the current page use any of these (shortcode or Elementor data)?
 */
function kassmtv_page_uses( $needles ) {
	if ( ! is_singular() ) {
		return false;
	}

	$post = get_queried_object();

	if ( ! $post || empty( $post->ID ) ) {
		return false;
	}

	$haystack = (string) $post->post_content . ' ' . (string) get_post_meta( $post->ID, '_elementor_data', true );

	foreach ( (array) $needles as $needle ) {
		if ( false !== stripos( $haystack, $needle ) ) {
			return true;
		}
	}

	return false;
}

function kassmtv_plugin_asset_rules() {
	return apply_filters(
		'kassmtv_plugin_asset_rules',
		array(
			'/plugins/revslider/'      => array( 'rev_slider', 'rev-slider', 'revslider', 'slider_revolution', 'sr7' ),
			'/plugins/contact-form-7/' => array( 'contact-form-7', 'contact_form_7', 'wpcf7' ),
		)
	);
}

function kassmtv_trim_plugin_assets() {
	if ( is_admin() || is_customize_preview() || ( defined( 'ELEMENTOR_VERSION' ) && isset( $_GET['elementor-preview'] ) ) ) { // phpcs:ignore WordPress.Security.NonceVerification.Recommended
		return;
	}

	$rules = kassmtv_plugin_asset_rules();
	$drop  = array();

	foreach ( $rules as $path => $needles ) {
		if ( ! kassmtv_page_uses( $needles ) ) {
			$drop[] = $path;
		}
	}

	if ( ! $drop ) {
		return;
	}

	foreach ( array( wp_scripts(), wp_styles() ) as $deps ) {
		foreach ( $deps->queue as $handle ) {
			$item = isset( $deps->registered[ $handle ] ) ? $deps->registered[ $handle ] : null;

			if ( ! $item || ! is_string( $item->src ) ) {
				continue;
			}

			foreach ( $drop as $path ) {
				if ( false !== strpos( $item->src, $path ) ) {
					if ( $deps instanceof WP_Scripts ) {
						wp_dequeue_script( $handle );
					} else {
						wp_dequeue_style( $handle );
					}
				}
			}
		}
	}
}
add_action( 'wp_enqueue_scripts', 'kassmtv_trim_plugin_assets', 9999 );
add_action( 'wp_print_styles', 'kassmtv_trim_plugin_assets', 9999 );
add_action( 'wp_print_scripts', 'kassmtv_trim_plugin_assets', 9999 );

/**
 * No emoji script: phones and computers draw emoji themselves.
 */
function kassmtv_no_emoji() {
	remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
	remove_action( 'wp_print_styles', 'print_emoji_styles' );
	remove_action( 'admin_print_scripts', 'print_emoji_detection_script' );
	remove_action( 'admin_print_styles', 'print_emoji_styles' );
	remove_filter( 'the_content_feed', 'wp_staticize_emoji' );
	remove_filter( 'comment_text_rss', 'wp_staticize_emoji' );
	remove_filter( 'wp_mail', 'wp_staticize_emoji_for_email' );
}
add_action( 'init', 'kassmtv_no_emoji' );

/**
 * Connect early to YouTube's picture server on the homepage.
 */
function kassmtv_speed_hints( $urls, $relation ) {
	if ( 'preconnect' === $relation && is_front_page() ) {
		$urls[] = 'https://i.ytimg.com';
	}

	return $urls;
}
add_filter( 'wp_resource_hints', 'kassmtv_speed_hints', 10, 2 );

/**
 * Clear the saved (cached) copies of the site's pages.
 *
 * Hosting caches keep a copy of each page to make the site fast. Without
 * this, the homepage can keep showing yesterday's stories for hours after
 * a new story goes live. Works with LiteSpeed Cache (Hostinger), WP Rocket,
 * W3 Total Cache, WP Super Cache, WP Fastest Cache and Breeze when present.
 */
function kassmtv_purge_page_cache() {
	do_action( 'litespeed_purge_all' );
	do_action( 'breeze_clear_all_cache' );

	if ( function_exists( 'rocket_clean_domain' ) ) {
		rocket_clean_domain();
	}

	if ( function_exists( 'w3tc_flush_all' ) ) {
		w3tc_flush_all();
	}

	if ( function_exists( 'wp_cache_clear_cache' ) ) {
		wp_cache_clear_cache();
	}

	if ( isset( $GLOBALS['wp_fastest_cache'] ) && is_object( $GLOBALS['wp_fastest_cache'] ) && method_exists( $GLOBALS['wp_fastest_cache'], 'deleteCache' ) ) {
		$GLOBALS['wp_fastest_cache']->deleteCache( true );
	}
}

/**
 * When a story goes live (now or at its scheduled time), clear the cache
 * so the homepage, section pages and "Most read" show it straight away.
 *
 * @param string  $new_status New status.
 * @param string  $old_status Old status.
 * @param WP_Post $post       Post.
 */
function kassmtv_purge_on_publish( $new_status, $old_status, $post ) {
	if ( 'post' !== $post->post_type ) {
		return;
	}

	if ( 'publish' === $new_status || 'publish' === $old_status ) {
		kassmtv_purge_page_cache();
	}
}
add_action( 'transition_post_status', 'kassmtv_purge_on_publish', 20, 3 );
