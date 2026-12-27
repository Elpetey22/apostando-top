<?php
/**
 * Code Snippets → "Diseño desde GitHub (loader)". Ámbito: front-end.
 *
 * Carga el CSS y el JS del sitio desde este repositorio vía jsDelivr, después del CSS
 * adicional del Personalizador, así el repo manda sobre las reglas viejas.
 * Para publicar un cambio: commit + push a main y purgar jsDelivr:
 *   https://purge.jsdelivr.net/gh/Elpetey22/apostando-top@main/assets/apostando.css
 *   https://purge.jsdelivr.net/gh/Elpetey22/apostando-top@main/assets/apostando.js
 * y después purgar LiteSpeed Cache en WordPress (o esperar a que expire).
 */
add_action('wp_head', function () {
	$base = 'https://cdn.jsdelivr.net/gh/Elpetey22/apostando-top@main/assets/';
	echo '<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>' . "\n";
	echo '<link rel="stylesheet" id="ap-repo-css" href="' . esc_url($base . 'apostando.css') . '">' . "\n";
}, 120);

add_action('wp_footer', function () {
	$base = 'https://cdn.jsdelivr.net/gh/Elpetey22/apostando-top@main/assets/';
	echo '<script src="' . esc_url($base . 'apostando.js') . '" defer></script>' . "\n";
}, 50);
