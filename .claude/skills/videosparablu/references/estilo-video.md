# Estilo y producción de video Lumen Blu

Reglas visuales y de sonido: `marca.md` (manual). Acá, el cómo.

## Qué NO es
Gráficos sobre fondo liso, formas abstractas, "cuadraditos sin vida", imágenes quietas con zoom, música ambiental de IA, "dings".

## Estructura base (45 s; se acorta/alarga según pedido)
1. **Gancho** (0–4 s): pregunta o dolor en texto grande Sora 800 `#2f5bff`/`#031236` sobre blanco con halo `#e6edff`. La mascota mira, duda.
2. **Problema** (4–10 s): escena con vida (feed de Instagram con likes y comentarios, scroll que no se detiene).
3. **Presentación** (10–16 s): el logo se arma en stop motion; la mascota abre los ojos y brilla. Corte al beat.
4. **Qué hacemos** (16–38 s): una escena por servicio con **producto real-genérico** (botella "Fresca Azul", zapatilla sin rayas de marca, taza de café) en imágenes/clips realistas; sello **"DEMO · LUMEN BLU"** visible en cada demo.
5. **Cierre** (38–45 s): logo + "Escribinos, y armamos tu primer video." + **"Hagamos brillar tu marca."**

## Ritmo y sonido
- 30 fps, cortes en el beat a **124 BPM** (un beat ≈ 0,484 s; un compás de 4 = 1,935 s). Alinear cortes a múltiplos del beat.
- Música minimal house/dance/techno a 124 BPM. Puede componerse por código (WebAudio/ffmpeg) para evitar derechos de terceros, como en el v2. Voz arriba, música unos −16 a −18 dB bajo la voz con *ducking*.
- Efectos pocos y realistas (golpes secos, whoosh corto, clic de cámara).

## Imágenes y clips
- Imágenes: ElevenLabs `creative_generate_image` (el v2 usó Seedream 5 Pro); clips: `creative_generate_video`. Productos reales-genéricos, marcas ficticias, sin logos reales. Revisar cada imagen contra marcas reales antes de usarla.
- Material aportado por el usuario: usarlo y confirmar permiso si es de terceros; no presentarlo como caso de éxito de Lumen Blu (aún no los hay).
- Generaciones gastan créditos y no se repiten "para reintentar". **Chequear créditos antes** (`account_get_usage`).

## Audio
- Voz: `creative_generate_speech` con voice_id `jIgvw3W75cbd6IP0JYwL`, modelo `eleven_v4`. Medir duración y pausas (ffmpeg `silencedetect` o `creative_transcribe_audio`) y fijar los tiempos de texto en pantalla a las palabras.

## Render
- Preferido: **Remotion** (React), como el v2; proyecto de referencia en la carpeta `lumen-blu-video` (ver `marca.md`). Alternativa: HTML con `render(t)` capturado con Playwright (Chromium ya instalado) + ffmpeg.
- Fuentes locales (Sora, Montserrat). H.264, `yuv420p`, AAC, `-movflags +faststart`.

## Control de calidad (obligatorio)
- Hoja de contactos de fotogramas clave (ffmpeg `hstack`/`vstack`), revisar: texto tapado o cortado (error conocido: "Nueva colección"), legibilidad en celular, sello DEMO presente, sin parecido a marcas reales.
- `ffprobe`: 1080×1920, 30 fps, duración, pista de audio. El audio no se puede escuchar: verificar niveles (RMS) y decirlo.
- Checklist de reglas de oro antes de entregar.

## Entregables
`lumen-blu-<tema>.mp4`, portada `.jpg`, fuente editable y guion `.md` en carpeta propia; subir a la rama de trabajo y enviar el MP4 al usuario.

## Aprendizajes del promo v3
- La voz Mauricio es `jIgvw3W75cbd6IP0JYwL` (el PDF del manual lo muestra con "l" minúscula por la tipografía; es una "I" mayúscula).
- La locución de 85 palabras dura ~36 s: se arma el video **desde los tiempos de la voz** (`words` con start/end que devuelve ElevenLabs) y se corta/ubica por frases (`promo-v3/alinear_voz.py`), con escenas en múltiplos de beat a 124 BPM.
- Imágenes de producto: Seedream 5 Pro, fondo blanco, normalizar el fondo a blanco puro y componer con `mix-blend-mode:multiply`. Costo observado: ~409 créditos por imagen, ~256 por 36 s de voz.
- `loudnorm` recorta el final de la voz: aplicar `apad` + `atrim` antes de mezclar.
