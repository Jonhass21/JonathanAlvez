---
name: videosparablu
description: Produce cualquier video para Lumen Blu (agencia creativa con IA) con su manual de marca, voz y estilo ya cargados — promocionales, reels, historias, presentaciones de servicios, casos y piezas para clientes de la agencia. Usala SIEMPRE que se pida un video, reel, historia animada, spot o mensaje promocional de Lumen Blu / Blu / Blue, aunque el pedido sea distinto de lo habitual (otro formato, otra duración, otro tema): el estilo de marca se mantiene igual. No es para videos de otras marcas (Agendate, Borgo, etc.) salvo que se pida explícitamente en clave Lumen Blu.
---

# videosparablu

Cada video de Lumen Blu tiene que parecer hecho por la misma agencia. Esta skill fija marca, voz y estilo; el pedido de turno solo cambia el contenido (tema, duración, formato).

**Antes de producir nada, leé estos tres archivos, en este orden:**
1. `references/marca.md`: logo, colores, tipografías, mascota, movimiento.
2. `references/voz.md`: cómo habla la marca y cómo se escribe el guion/locución.
3. `references/estilo-video.md`: estructura, realismo, receta técnica y control de calidad.

Los logos y la animación del logo están en `assets/`.

## Reglas que no se negocian (aunque el pedido diga otra cosa)

- **Marca fija:** paleta, tipografías, mascota y tono salen del manual. Si el pedido pide "algo distinto", se cambia formato/ritmo/tema, no la identidad.
- **Realismo:** los videos muestran **material real** (fotos, videos, pantallas, resultados de trabajos reales). Nada de videos "stop motion básicos" hechos solo de gráficos o de imágenes quietas. Si falta material real, se pide al usuario antes de inventar.
- **Si usás clips o imágenes generados con IA**, se avisa al usuario y se presentan como ilustrativos, nunca como trabajo real de un cliente.
- **Clientes:** solo se muestra trabajo de clientes si el usuario confirma que se puede mostrar.
- **Datos:** ningún número, resultado o testimonio inventado. Si no hay dato, no se pone.
- **Idioma:** español rioplatense (voseo), salvo pedido contrario.

## Flujo

1. Leer las tres referencias.
2. Aclarar lo mínimo: objetivo, formato/duración, material disponible. Si ya está en el pedido, no preguntar.
3. Guion + locución (ver `voz.md`) y plan de escenas con el material real asignado a cada una. Mostrar al usuario antes de renderizar si el video es largo o usa material de terceros.
4. Producir (ver receta en `estilo-video.md`).
5. Control de calidad: revisar fotogramas, medir duración, comprobar audio. Decir qué se verificó y qué no (por ejemplo, el audio no se puede escuchar).
6. Entregar el MP4 (más portada y fuente editable) y subirlo a la rama de trabajo.
