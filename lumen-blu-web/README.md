# Lumen Blu · sitio

HTML, CSS y JS puros (sin build). Abrí `index.html` o publicá la carpeta en cualquier hosting estático / GitHub Pages.

## Qué se edita y dónde
Todo lo que cambia seguido está en **`js/config.js`**:
- `whatsapp` y `mensajes`: número y texto predefinido por botón (general, pack3, pack8, custom).
- `ga4Id`: ID de Google Analytics 4 (`G-XXXXXXXXXX`). Con `null` no se carga ningún script externo.
- `condiciones`: plazo, revisiones, duración y forma de pago. Con `null` no se muestra nada; al completarlas aparecen en los packs y en las preguntas frecuentes.
- `showreel`: clips del Hero (horizontales o verticales).
- `trabajos`: portfolio. Copiá el video y la miniatura a `media/trabajos/` y sumá un bloque (ver ejemplo en el archivo).

## Eventos de seguimiento (window.dataLayer / gtag)
`whatsapp_click {contexto}` · `select_pack {pack}` · `portfolio_play {trabajo, categoria}` · `faq_open {pregunta}`

## Antes de publicar
- Si el dominio no es `jonhass21.github.io/JonathanAlvez/lumen-blu-web/`, actualizá la URL en `index.html` (canonical y Open Graph), `robots.txt` y `sitemap.xml`.
