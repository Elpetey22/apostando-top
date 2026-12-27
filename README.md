# apostando.top

Sitio de contenido deportivo que publica el **XI probable** de los partidos grandes del fútbol europeo 48 horas antes y el **XI confirmado** una hora antes del inicio, en nueve idiomas (es, en, de, it, fr, pt, tr, id, vi).

Este repositorio guarda el diseño del sitio y las herramientas que usa la publicación automática.

## Cómo funciona

- **Selección de partidos:** cada día se arma un calendario con los partidos de mayor interés de Premier League, LaLiga, Serie A, Bundesliga, Ligue 1 y copas europeas, hasta 10 por semana.
- **Idioma por demanda:** cada previa sale en español y en el idioma o los idiomas donde más se busca ese partido (por ejemplo, Premier en indonesio o vietnamita).
- **Publicación automática:** las notas se escriben con fuentes citadas, se generan sus imágenes y se publican en WordPress por correo (Postie). 55 minutos antes de cada partido se actualiza la previa con el XI oficial y se registra el porcentaje de acierto.
- **Monetización:** publicidad display (Adsterra) y espacios para sponsors en portada y previas. En las páginas en portugués no se muestra publicidad de apuestas, por la ley vigente en Brasil.

## Contenido

| Carpeta | Qué hay |
|---|---|
| `assets/apostando.css` | Identidad visual "noche de partido": paleta noche + lima, Barlow Condensed para títulos, Source Serif 4 para el texto, IBM Plex Sans Condensed para datos. |
| `assets/apostando.js` | Cuenta regresiva del partido destacado, cinta de partidos en movimiento y recuadro de sponsor de portada (traducidos a los 9 idiomas). |
| `wordpress/loader-snippet.php` | El único snippet de WordPress que carga estos archivos desde jsDelivr. |
| `tools/gen_imagen.py` | Generador de las imágenes destacadas 1200×630: cartel de partido con escudos de diseño propio en los colores reales de cada club. |

## Accesibilidad

El contraste se resuelve por luminosidad (claro contra oscuro) y no solo por tono, pensando en lectores con daltonismo. Foco de teclado visible, animaciones que respetan "reducir movimiento" y cancha del XI con lista alternativa para lectores de pantalla.

## Stack

WordPress (GeneratePress, Polylang, Code Snippets, LiteSpeed Cache) · jsDelivr · Python + Playwright para las imágenes · tareas programadas en la nube.
