# Promo Lumen Blu v3
Video 9:16, 1080×1920, 30 fps, 44,5 s. Guion en `../guion-promo-v3.md`.

- `promo.html`: animación completa (se controla con `render(t)`); editar textos/escenas ahí.
- `musica.py`: música minimal house a 124 BPM sintetizada por código (`python3 musica.py musica.wav`).
- `render.js`: captura los fotogramas con Chromium (`node render.js 30 4`).
- `montar.sh`: arma el MP4. **Con voz:** `./montar.sh voz.mp3` (la música baja mientras habla).
- Pendiente: generar la voz (Mauricio, eleven_v4) cuando haya créditos, y reemplazar las ilustraciones por imágenes realistas si se quieren.
