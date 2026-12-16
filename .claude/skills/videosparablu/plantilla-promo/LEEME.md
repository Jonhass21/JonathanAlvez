# Promo Lumen Blu v3
Video 9:16, 1080×1920, 30 fps, 42,6 s (22 compases a 124 BPM). Voz: Mauricio (ElevenLabs, eleven_v4).

- `promo.html`: animación completa (se controla con `render(t)`); textos y escenas se editan ahí. Escenas medidas en beats (`SC`).
- `img/`: imágenes de producto generadas con IA (café, botella "Fresca Azul", zapatilla "Nube 01"), marcas ficticias.
- `voz/voz.mp3` + `alinear_voz.py`: locución y su ubicación por frases en el video.
- `musica.py`: música minimal house sintetizada por código (sin derechos de terceros).
- `render.js`: captura los fotogramas con Chromium (`node render.js 30 4`).
- `montar.sh`: arma el MP4 (`./montar.sh` con voz, `./montar.sh sin-voz` solo música).
Todas las demos llevan el sello "DEMO · LUMEN BLU". No hay casos, clientes ni cifras reales.
