<?php
/**
 * KASS-mtv trust fixes (theme 1.4.4):
 * - Publishes a Privacy Policy page once (covers cookies and Google AdSense).
 * - Shows a clean About Us page instead of the old template demo page.
 * - Fixes the Contacts map address and the newsroom placeholder names.
 * - Gives the home page a proper title instead of "Home 2".
 *
 * Nothing in the database is deleted. The old About Us page stays saved.
 *
 * @package kassmtv
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

function kassmtv_address() {
	return '1806 NE 104th Street, Vancouver, WA 98686, USA';
}

function kassmtv_home_title() {
	return 'KASS-mtv Diaspora News | Kenyan news for the diaspora';
}

function kassmtv_privacy_content() {
	$email   = esc_html( kassmtv_option( 'email' ) );
	$phone   = esc_html( kassmtv_option( 'phone' ) );
	$address = esc_html( kassmtv_address() );
	$contact = 'KASS MTV USA LLC, ' . $address . '. Phone: ' . $phone . '. Email: <a href="mailto:' . $email . '">' . $email . '</a>.';

	return kassmtv_p( '<em>Last updated: December 3, 2026</em>' )
		. kassmtv_p( 'This Privacy Policy explains how KASS MTV USA LLC ("KASS-mtv", "we", "us") collects and uses information when you visit kassmtvusa.com.' )
		. kassmtv_h( 'Who we are' )
		. kassmtv_p( $contact )
		. kassmtv_h( 'Information we collect' )
		. kassmtv_ul(
			array(
				'<strong>Information you give us:</strong> your name, email and message when you use our contact form, send a story tip, leave a comment or sign up for our newsletter.',
				'<strong>Information collected automatically:</strong> your IP address, browser type, device, the pages you visit and how you found our site. We collect this through cookies and similar tools.',
			)
		)
		. kassmtv_h( 'How we use information' )
		. kassmtv_p( 'We use it to run and improve the website, reply to your messages, send newsletters you asked for, understand which stories readers like, prevent spam and abuse, and show advertising.' )
		. kassmtv_h( 'Cookies' )
		. kassmtv_p( 'Cookies are small files saved in your browser. We use them to remember your settings, count visits and show ads. You can block or delete cookies in your browser settings. Some parts of the site may not work properly without them.' )
		. kassmtv_h( 'Google AdSense and advertising' )
		. kassmtv_p( 'We use Google AdSense to show ads. Third-party vendors, including Google, use cookies to serve ads based on your earlier visits to this website and other websites. Google\'s advertising cookies let Google and its partners show you ads based on your visits to our site and other sites on the internet.' )
		. kassmtv_p( 'You can turn off personalized advertising at <a href="https://www.google.com/settings/ads" rel="nofollow noopener">Google Ads Settings</a>. You can also opt out of some third-party vendors\' cookies at <a href="https://www.aboutads.info/choices" rel="nofollow noopener">aboutads.info</a>.' )
		. kassmtv_p( 'To learn how Google uses information from sites that use its services, visit <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow noopener">policies.google.com/technologies/partner-sites</a>.' )
		. kassmtv_h( 'Analytics and embedded content' )
		. kassmtv_p( 'We may use analytics tools to count visits. Our pages may include videos, maps or posts from other websites such as YouTube, Google Maps, Facebook and WhatsApp. Those sites may collect data about you under their own privacy policies.' )
		. kassmtv_h( 'Sharing your information' )
		. kassmtv_p( 'We do not sell your personal information. We share it only with service providers that help run the website, such as hosting, email and advertising partners, or when the law requires it.' )
		. kassmtv_h( 'How long we keep information' )
		. kassmtv_p( 'We keep comments and messages for as long as needed to run the website, or until you ask us to delete them.' )
		. kassmtv_h( 'Your choices and rights' )
		. kassmtv_p( 'You can ask us to see, correct or delete the personal information we hold about you. You can unsubscribe from our newsletter at any time. Depending on where you live (for example California, Washington State, or the EU/UK), you may have more rights under local law. Email <a href="mailto:' . $email . '">' . $email . '</a> to make a request.' )
		. kassmtv_h( 'Children' )
		. kassmtv_p( 'This website is not meant for children under 13. We do not knowingly collect personal information from children.' )
		. kassmtv_h( 'Changes' )
		. kassmtv_p( 'We may update this policy. The date at the top shows the latest version.' )
		. kassmtv_h( 'Contact us' )
		. kassmtv_p( $contact );
}

/**
 * Publish the Privacy Policy once. If WordPress's own unpublished
 * "Privacy Policy" draft exists, it is filled in and published.
 * A Privacy Policy page that is already published is never touched.
 */
function kassmtv_publish_privacy_page() {
	if ( get_option( 'kassmtv_privacy_v1' ) || wp_doing_ajax() ) {
		return;
	}

	update_option( 'kassmtv_privacy_v1', time(), false );

	$page = get_page_by_path( 'privacy-policy', OBJECT, 'page' );

	if ( ! $page ) {
		$draft_id = (int) get_option( 'wp_page_for_privacy_policy' );
		$draft    = $draft_id ? get_post( $draft_id ) : null;

		if ( $draft && 'page' === $draft->post_type && 'trash' !== $draft->post_status ) {
			$page = $draft;
		}
	}

	if ( $page && 'publish' === $page->post_status ) {
		update_option( 'wp_page_for_privacy_policy', (int) $page->ID );
		return;
	}

	$data = array(
		'post_type'    => 'page',
		'post_status'  => 'publish',
		'post_title'   => 'Privacy Policy',
		'post_name'    => 'privacy-policy',
		'post_content' => kassmtv_privacy_content(),
	);

	if ( $page ) {
		$data['ID'] = $page->ID;
		$id         = wp_update_post( $data, true );
	} else {
		$id = wp_insert_post( $data, true );
	}

	if ( $id && ! is_wp_error( $id ) ) {
		update_option( 'wp_page_for_privacy_policy', (int) $id );
	}
}
add_action( 'init', 'kassmtv_publish_privacy_page', 20 );

function kassmtv_privacy_url() {
	$id = (int) get_option( 'wp_page_for_privacy_policy' );

	if ( $id && 'publish' === get_post_status( $id ) ) {
		return get_permalink( $id );
	}

	$page = get_page_by_path( 'privacy-policy', OBJECT, 'page' );

	return ( $page && 'publish' === $page->post_status ) ? get_permalink( $page ) : '';
}

/**
 * Is this the About Us page? (shown by the theme, not the old demo layout)
 */
function kassmtv_is_about_page() {
	return is_page( 'about-us' );
}

/**
 * Fix leftovers inside page content (Contacts map, newsroom names).
 */
function kassmtv_fix_page_content( $content ) {
	if ( ! is_string( $content ) || '' === $content ) {
		return $content;
	}

	$new_map = rawurlencode( '1806 NE 104th Street, Vancouver, WA 98686' );

	$content = str_replace(
		array(
			'411%20University%20St%2C%20Seattle%2C%20USA',
			'411 University St, Seattle, USA',
			'engitech@oceanthemes.net',
			'+1 -800-456-478-23',
		),
		array(
			$new_map,
			esc_html( kassmtv_address() ),
			esc_html( kassmtv_option( 'email' ) ),
			esc_html( kassmtv_option( 'phone' ) ),
		),
		$content
	);

	if ( false !== strpos( $content, '[' ) && false !== stripos( $content, 'Editor-in-chief' ) ) {
		$content = preg_replace( '#<li>\s*\[[^\]<]*\]\s*(?:—|&\#8212;|&mdash;|-)\s*Editor-in-chief\s*</li>#iu', '<li>Gideon Ngigi — Founder and Editor-in-Chief</li>', $content );
		$content = preg_replace( '#<li>[^<]*\[(?:Name|Ngigi|city)\][^<]*</li>#u', '', $content );
		$content = str_replace( '[Bell]', 'Bell', $content );
	}

	return $content;
}
add_filter( 'the_content', 'kassmtv_fix_page_content', 9999 );
add_filter( 'elementor/frontend/the_content', 'kassmtv_fix_page_content', 9999 );

/**
 * Home page title (was "Home 2").
 */
function kassmtv_front_title( $title ) {
	return is_front_page() ? kassmtv_home_title() : $title;
}
add_filter( 'pre_get_document_title', 'kassmtv_front_title', 99 );

/* SEO plugins: home page title and share title (was "Home 2"). */
foreach ( array( 'wpseo_title', 'wpseo_opengraph_title', 'rank_math/frontend/title', 'rank_math/opengraph/facebook/og_title', 'aioseo_title' ) as $kassmtv_hook ) {
	add_filter( $kassmtv_hook, 'kassmtv_front_title', 99 );
}
