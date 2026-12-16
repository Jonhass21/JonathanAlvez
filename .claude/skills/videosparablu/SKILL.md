---
name: videosparablu
description: Produce cualquier video para Lumen Blu (agencia creativa con IA) con su manual de marca, voz y estilo ya cargados — promocionales, reels, historias, presentaciones de servicios, demos y piezas de contenido de la agencia. Usala SIEMPRE que se pida un video, reel, historia animada, spot o mensaje promocional de Lumen Blu / Blu / Blue, aunque el pedido sea distinto de lo habitual (otro formato, otra duración, otro tema): el estilo de marca se mantiene igual. No es para videos de otras marcas (Agendate, Borgo, etc.) salvo que se pida explícitamente en clave Lumen Blu.
---

# videosparablu

Cada video de Lumen Blu tiene que parecer hecho por la misma agencia. Esta skill carga el **Manual de marca Lumen Blu v1 (16/12/2026)**; el pedido de turno solo cambia el contenido (tema, duración, formato).

**Antes de producir, leé en este orden:**
1. `references/marca.md`: colores, tipografías, mascota, estilo visual, sonido, voz en off, reglas de oro (resumen fiel del manual).
2. `references/voz.md`: cómo se escribe el guion y la locución.
3. `references/estilo-video.md`: estructura, realismo, receta técnica y control de calidad.
4. `references/Manual_de_marca_Lumen_Blu.pdf`: el manual original. **Si algo de las referencias contradice al PDF, manda el PDF** y se corrige la referencia.

**Plantilla lista para reutilizar:** `plantilla-promo/` (animación HTML con el estilo del promo v3, render con Chromium, música a 124 BPM por código, alineación de voz y montaje; ver su `LEEME.md`). Copiala a una carpeta de trabajo y cambiá textos, imágenes y voz en vez de empezar de cero. Costos medidos: `references/costos.md`.

Logos y animación del logo en `assets/` (ojo: la animación existente está hecha sobre fondo oscuro; el manual pide fondo blanco, ver `marca.md`).

## Reglas de oro (del manual; no se negocian aunque el pedido diga otra cosa)

1. **No inventar** testimonios, clientes, resultados ni estadísticas: todavía no hay casos de éxito.
2. Las ventas se plantean como **cupos de lanzamiento** a cambio de poder mostrar el trabajo.
3. **Toda demo se marca como demo** con el sello **"DEMO · LUMEN BLU"**.
4. No afirmar datos sin fuente.
5. **Marcas ficticias**, nunca marcas reales (p. ej. el refresco "Fresca Azul"; nada que recuerde a Coca-Cola ni a una marca deportiva).
6. Español rioplatense, tono cercano y comercial.

## Realismo

El usuario no quiere videos de gráficos básicos ni formas abstractas. Las demos muestran **productos reales-genéricos** (una botella, una zapatilla, una taza de café) en escenas con vida, con imágenes/clips realistas (generados con IA o aportados por el usuario). Si el usuario aporta material propio, se usa; si es de un tercero real, se confirma permiso y no se presenta como caso de éxito de Lumen Blu.

## Flujo

1. Leer las referencias.
2. Aclarar lo mínimo (objetivo, formato/duración, material). Si ya está en el pedido, no preguntar.
3. Guion + locución + plan de escenas; mostrarlo antes de gastar créditos de generación.
4. Producir (ver `estilo-video.md`). **Los créditos de ElevenLabs estaban casi agotados al 16/12/2026**: verificar con `account_get_usage` antes de generar voz o imágenes y avisar si no alcanzan.
5. Control de calidad y entrega (MP4 + portada + fuente + guion), subido a la rama de trabajo.
