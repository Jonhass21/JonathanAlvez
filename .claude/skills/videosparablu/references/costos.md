# Costos de producir un video Lumen Blu (medidos en el promo v3, 16/12/2026)

## ElevenLabs (plan Starter; descuento de lanzamiento 50 % en imágenes/video mientras duren los cupos: 45 de 50 imágenes, 10 de 10 videos)
| Ítem | Créditos | USD aprox. (con descuento) | USD sin descuento |
|---|---|---|---|
| Locución de ~36 s (85 palabras, 1 toma, eleven_v4) | ~256 | 0,05 | 0,05 |
| Imagen de producto (Seedream 5 Pro, 2K), cada una | ~409 | 0,08 | 0,16 |
| 3 imágenes (café, botella, zapatilla) | ~1.227 | 0,25 | 0,49 |
| **Total del promo v3** | **~1.480** | **~0,30** | **~0,54** |
Precios tomados de `price_cents` que devuelve la herramienta. Intentos rechazados por parámetros inválidos no cobran. La música y el render no gastan créditos (código propio + Chromium + ffmpeg).
Antes de generar: `account_get_usage` y `estimate_only`. Nunca repetir una generación "para reintentar".

## Claude Code (la parte que no es ElevenLabs)
No hay un número fijo por video: depende del plan (suscripción = consume el límite de uso; API = tokens). Lo caro es la primera vez (descubrir marca, iterar, revisar fotogramas). Con la plantilla (`plantilla-promo/`) un video nuevo solo cambia textos/imágenes/voz y se renderiza en ~1 minuto.
