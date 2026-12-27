# Reglas del repo apostando-top

- Mensajes al dueño (Peter) en español rioplatense, breves.
- `assets/` se sirve en producción vía jsDelivr (`@main`). Después de cada push a main, purgar:
  `https://purge.jsdelivr.net/gh/Elpetey22/apostando-top@main/assets/apostando.css` y `.../apostando.js`
  (abrir esas URLs con WebFetch o Firecrawl). LiteSpeed Cache del sitio puede tardar en reflejar el cambio.
- Verificar cada cambio visual en https://apostando.top/ y en una previa, en escritorio y a 390 px.
- Accesibilidad de color: contraste por luminosidad, nunca diferenciar estados solo por verde contra rojo.
- Paleta: noche #0A0F1C / #141E33 / #1B2742, lima #C8FF2E, papel #F4F2EC, tinta #10151F.
- Sin barras de color a un costado de cajas, sin etiquetas sueltas arriba de los títulos, sin brillos decorativos.
- Nunca escudos oficiales, imitaciones que se confundan con ellos ni fotos de jugadores.
- Nada de publicidad o promoción de apuestas en contenido en portugués (Brasil).
- No guardar contraseñas, tokens ni claves en el repo: es público.
