# Reglas del repo apostando-top

- Mensajes al dueño (Peter) en español rioplatense, breves.
- `assets/` se sirve en producción vía jsDelivr (`@main`). Después de cada push a main, purgar:
  `https://purge.jsdelivr.net/gh/Elpetey22/apostando-top@main/assets/apostando.css` y `.../apostando.js`
  (abrirlas con Firecrawl firecrawl_scrape y maxAge 0: WebFetch guarda caché 15 minutos y puede no purgar de verdad). LiteSpeed Cache del sitio puede tardar en reflejar el cambio.
- Verificar cada cambio visual en https://apostando.top/ y en una previa, en escritorio y a 390 px.
- Accesibilidad de color: contraste por luminosidad, nunca diferenciar estados solo por verde contra rojo.
- Paleta: noche #0A0F1C / #141E33 / #1B2742, lima #C8FF2E, papel #F4F2EC, tinta #10151F.
- Sin barras de color a un costado de cajas, sin etiquetas sueltas arriba de los títulos, sin brillos decorativos.
- Nunca escudos oficiales, imitaciones que se confundan con ellos ni fotos de jugadores.
- Nada de publicidad o promoción de apuestas en contenido en portugués (Brasil).
- No guardar contraseñas, tokens ni claves en el repo: es público.
- Los visitantes que ya entraron pueden tardar hasta unas 12 h en ver un cambio (caché del navegador de jsDelivr); los nuevos lo ven apenas se purga.
- Snippets de WordPress relacionados: 15 "Diseño desde GitHub (loader)"; 10 y 11 guardan solo la parte PHP; 13 y 14 son respaldos inactivos del diseño anterior.
