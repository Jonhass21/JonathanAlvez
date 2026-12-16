# Estilo y producción de video Lumen Blu

## Qué NO es
Gráficos animados sobre fondo liso, imágenes quietas con zoom, stop motion básico. Eso es lo que el usuario descartó.

## Qué SÍ es (receta "Agendate Agencia" + material real)
Basado en el video de Agendate Agencia: vertical, locución, música electro, texto animado palabra por palabra y un *drop* que cae justo en el nombre. La diferencia en Lumen Blu: **cada servicio se demuestra con trabajo real**.

### Formato por defecto
- Vertical **1080×1920**, 30 fps (60 si el movimiento lo pide), 25–35 s para promo; 9–15 s para teasers. Pedido distinto → se adapta el formato, la marca no cambia.
- Fondo `#060B1F` con degradado radial y partículas de luz tenues.

### Estructura
1. **Gancho (0–4 s):** pregunta en pantalla, palabras clave en cian `#19D8FF`, música subiendo.
2. **Drop + logo (≈4–8 s):** el fantasmita nace (usar/derivar `assets/animacion/`) en el golpe de la música, con el nombre y "AGENCIA CREATIVA CON IA".
3. **Servicios con prueba real (≈8–24 s):** por servicio, 2–4 s: número + título + **clip o pieza real** dentro de un marco de celular o placa con esquineros cian, con movimiento de cámara (scroll, paneo, zoom), antes/después o pantalla del proceso con IA. Lo que dice la locución es lo que se ve en ese momento.
4. **Por qué Lumen Blu (≈24–28 s):** una frase y un dato real o una imagen del equipo.
5. **Cierre (≈28–32 s):** logo, contacto y botón cian con la llamada a la acción.

### Tipos de material (en orden de preferencia)
1. Videos reales de trabajos (reels, anuncios, producciones) → clips recortados en marco de celular.
2. Fotos de piezas (carruseles, historias, flyers) → en mockup o marco, con paneo.
3. Grabaciones de pantalla del proceso con IA (Canva, prompts, resultados).
4. Resultados reales (alcance, ventas) como contador animado, solo con dato verificado.
5. Clips/imagen generados con IA (ElevenLabs `creative_generate_video` / `creative_generate_image`): último recurso, avisando que son ilustrativos y gastan créditos. No repetir una generación para "reintentar".

### Audio
- **Locución:** ElevenLabs `creative_generate_speech`. La voz se elige de `creative_list_voices` o la da el usuario, nunca de memoria. Para mantener "familia" con Agendate, usar la misma voz que ese video si el usuario la confirma. Pedir 1 toma.
- **Música:** electro/pop corporativo con un *drop* claro; ubicar el drop midiendo el RMS de la música y alinear el nombre a ese instante. Mezcla: voz arriba, música a ~−18 dB bajo la voz, *ducking* en la locución.
- Efectos: whoosh/click suaves en transiciones, flash en fotos, nunca saturar.

### Sincronización
Medir la duración y las pausas de la locución (ffmpeg `silencedetect` o transcripción con `creative_transcribe_audio`) y construir el guion de tiempos por palabra. El texto aparece justo cuando se dice.

### Render
- Animación en HTML/CSS/JS con tiempo controlado por `render(t)` (como `assets/animacion/fuente_animacion_oscuro.html`), capturada fotograma a fotograma con Playwright (Chromium ya instalado, `require('playwright')`), luego `ffmpeg` junta frames + clips reales + audio. Para clips reales, componerlos con ffmpeg (`overlay`, `scale`, `crop`) o como `<video>` con seek por fotograma.
- Fuentes locales (`@fontsource`), nada que dependa de internet.
- Codec: H.264, `yuv420p`, `-movflags +faststart`, AAC.

### Control de calidad (obligatorio)
- Hoja de contactos de fotogramas clave (`hstack` con ffmpeg) y revisar a ojo: texto cortado, logo deformado, solapamientos, legibilidad en celular.
- `ffprobe`: resolución, fps, duración, que exista pista de audio.
- No se puede escuchar el audio: decirlo; verificar con niveles (RMS) que haya voz y música.
- Revisar cada pieza real mostrada: sin datos privados de terceros (teléfonos, nombres de clientes no autorizados).

### Entregables
`lumen-blu-<tema>.mp4`, portada `.jpg`, fuente `.html` y guion `.md` en una carpeta propia del repo; subirlo a la rama de trabajo y enviar el MP4 al usuario.
