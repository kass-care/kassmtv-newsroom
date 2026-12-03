<?php
/**
 * Clean About Us page (replaces the old template demo layout).
 *
 * @package kassmtv
 */

$kassmtv_email = kassmtv_option( 'email' );
$kassmtv_phone = kassmtv_option( 'phone' );
$kassmtv_tel   = preg_replace( '/[^0-9+]/', '', (string) $kassmtv_phone );
$kassmtv_news  = get_page_by_path( 'about-the-newsroom', OBJECT, 'page' );
$kassmtv_std   = get_page_by_path( 'editorial-standards', OBJECT, 'page' );
$kassmtv_cont  = get_page_by_path( 'contacts', OBJECT, 'page' );
?>
<header class="k-container k-page-head">
	<h1><?php esc_html_e( 'About us', 'kassmtv' ); ?></h1>
</header>

<div class="k-light">
	<div class="k-container k-article">
		<div class="k-prose">
			<p><strong>KASS MTV USA LLC</strong> is a media and technology company based in Vancouver, Washington, USA. We run <strong>KASS-mtv Diaspora News</strong> and build software for communities.</p>

			<p><?php echo esc_html( kassmtv_option( 'mission' ) ); ?></p>

			<h2><?php esc_html_e( 'KASS-mtv Diaspora News', 'kassmtv' ); ?></h2>
			<p>We report for Kenyans and Africans living abroad, and for the communities they come from. Every day we publish news on Kenyan politics, life in the diaspora, world events and sports, in writing and on video. Every story lists its sources<?php if ( $kassmtv_std && 'publish' === $kassmtv_std->post_status ) : ?> and follows our <a href="<?php echo esc_url( get_permalink( $kassmtv_std ) ); ?>">editorial standards</a><?php endif; ?>.</p>

			<h2><?php esc_html_e( 'Our platforms', 'kassmtv' ); ?></h2>
			<ul>
				<?php foreach ( kassmtv_platforms() as $kassmtv_platform ) : ?>
					<li>
						<?php if ( ! empty( $kassmtv_platform['link'] ) ) : ?>
							<a href="<?php echo esc_url( $kassmtv_platform['link'] ); ?>"><?php echo esc_html( $kassmtv_platform['name'] ); ?></a>
						<?php else : ?>
							<?php echo esc_html( $kassmtv_platform['name'] ); ?>
						<?php endif; ?>
					</li>
				<?php endforeach; ?>
			</ul>

			<h2><?php esc_html_e( 'Leadership', 'kassmtv' ); ?></h2>
			<p><strong>Gideon Ngigi</strong> — Founder and Editor-in-Chief<?php if ( $kassmtv_news && 'publish' === $kassmtv_news->post_status ) : ?>. <a href="<?php echo esc_url( get_permalink( $kassmtv_news ) ); ?>">Meet the newsroom</a><?php endif; ?>.</p>

			<h2><?php esc_html_e( 'Contact us', 'kassmtv' ); ?></h2>
			<ul>
				<li><strong><?php esc_html_e( 'Address:', 'kassmtv' ); ?></strong> <?php echo esc_html( kassmtv_address() ); ?></li>
				<?php if ( $kassmtv_phone ) : ?>
					<li><strong><?php esc_html_e( 'Phone:', 'kassmtv' ); ?></strong> <a href="tel:<?php echo esc_attr( $kassmtv_tel ); ?>"><?php echo esc_html( $kassmtv_phone ); ?></a></li>
				<?php endif; ?>
				<?php if ( $kassmtv_email ) : ?>
					<li><strong><?php esc_html_e( 'Email:', 'kassmtv' ); ?></strong> <a href="mailto:<?php echo esc_attr( $kassmtv_email ); ?>"><?php echo esc_html( $kassmtv_email ); ?></a></li>
				<?php endif; ?>
			</ul>
			<?php if ( $kassmtv_cont ) : ?>
				<p><a href="<?php echo esc_url( get_permalink( $kassmtv_cont ) ); ?>"><?php esc_html_e( 'Send us a message →', 'kassmtv' ); ?></a></p>
			<?php endif; ?>
		</div>
	</div>
</div>
