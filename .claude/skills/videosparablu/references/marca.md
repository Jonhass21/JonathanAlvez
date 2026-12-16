# Marca Lumen Blu (resumen del manual v1, 16/12/2026)

Fuente: `Manual_de_marca_Lumen_Blu.pdf`. Ante duda, manda el PDF.

## La marca
- **Nombre:** Lumen Blu. **Descriptor:** Agencia creativa con IA.
- **Qué hacemos:** videos y motion graphics para comercios, profesionales y emprendedores; los producimos y los vendemos como servicio.
- **Promesa:** hacer brillar tu marca con inteligencia artificial y ojo de diseñador. Rápido, profesional y accesible.
- **Frase de cierre:** "Hagamos brillar tu marca."
- **Mascota:** fantasmita celeste con degradé azul y brillo. Es la guía en los videos: abre los ojos, mira, duda, brilla.
- **Idioma y tono:** español rioplatense (vos, "escribinos", "armamos"). Cercano, directo, comercial, sin tecnicismos.

## Colores
| Uso | Nombre | Hex |
|---|---|---|
| Celeste claro (brillo, degradé) | Celeste hielo | `#b8f3ff` |
| Celeste vivo (degradé, halos) | Celeste eléctrico | `#1fdcff` |
| Azul (degradé, acentos) | Azul medio | `#2a74ff` |
| Azul intenso (degradé, titulares) | Azul fuerte | `#2f5bff` |
| Ojos y boca de la mascota, texto oscuro | Azul noche | `#031236` |
| Halo de fondo | Lavanda muy claro | `#e6edff` |
| Fondo principal | Blanco | `#ffffff` |

**Regla de uso:** fondo blanco con halo suave `#e6edff`. El degradé de la mascota va de `#b8f3ff` y `#1fdcff` hacia `#2a74ff` y `#2f5bff`. El texto oscuro siempre en `#031236`.

> Nota: el logo y la animación entregados antes (`assets/`) usan una variante sobre fondo azul noche (`#060B1F`, cian `#19D8FF`). Para videos nuevos manda el manual (fondo blanco). La versión oscura del logo solo se usa si el usuario lo pide o para cierres/placas de contraste.

## Tipografías
- **Titulares:** **Sora 800 (ExtraBold)**. Textos grandes, cortos, de impacto.
- **Bajadas y apoyo:** **Montserrat 300 (Light)** con mucho tracking.
- Cargar fuentes locales (`@fontsource/sora`, `@fontsource/montserrat`) para renderizar sin internet.

## Estilo visual y de animación
- Vertical **9:16, 1080×1920, 30 fps**.
- Fondo blanco con halo azul, mascota como guía, textos grandes, animación fluida.
- Ritmo comercial y **stop motion, con cortes al beat**.
- Productos reales-genéricos en las demos (una botella, una zapatilla), **nunca formas abstractas ni cuadraditos sin vida**.
- Toda demo lleva el sello **"DEMO · LUMEN BLU"** y usa marcas, cuentas y números ficticios (p. ej. el refresco "Fresca Azul").
- Evitar parecerse a marcas reales: nada de Coca-Cola ni similares; las rayas de la zapatilla no deben recordar a una marca deportiva.

## Sonido
- **Música:** minimal house, dance o techno a **124 BPM**, cortes en el beat. Nada de la musiquita ambiental típica de las IA. La del video v2 se compuso por código, sin derechos de terceros.
- **Efectos:** pocos y realistas. Evitar los "dings" y sonidos típicos de IA.

## Voz en off (ElevenLabs)
- **Voz:** "Mauricio – Publicidad cálida, Argentina". **voice_id:** `jIgvw3W75cbd6IP0JYwL`. **Modelo:** `eleven_v4`.
- **Estilo:** comercial, cálido, acento argentino, que venda.
- Guion de la voz del video v2: *"Tu negocio tiene algo para mostrar… pero nadie lo está viendo. En Instagram, el scroll no perdona: si tu contenido no se mueve, se pierde. Por eso existe Lumen Blu: una agencia creativa con inteligencia artificial, que hace brillar tu marca. Animamos tu logo. Creamos reels que muestran tus productos como se merecen. Y hacemos que tus lanzamientos se noten. Para comercios, profesionales y emprendedores. Rápido, profesional y accesible: inteligencia artificial con ojo de diseñador. ¿Listo para que te vean? Escribinos, y armamos tu primer video. Lumen Blu. Hagamos brillar tu marca."*

## Buyer personas (hipótesis a validar)
- **Lucía, 34, dueña de comercio local (prioridad):** sin tiempo ni equipo, contenido amateur. Quiere más consultas y ventas por Instagram. Objeciones: "es caro", "no sé si me sirve". Llegarle con reels de antes y después, ejemplos de su rubro y precios claros.
- **Martín, 41, profesional independiente:** su imagen digital no refleja su nivel. Quiere verse serio y generar confianza. Contenido sobrio, tono más premium.
- **Camila, 28, emprendedora que lanza un producto:** presupuesto ajustado, necesita contenido constante. Videos rápidos y llamativos para lanzamientos, paquetes accesibles.

## Estrategia de contenido
- Mezcla inicial **60 % atraer, 30 % nutrir, 10 % vender** (luego 40/35/25).
- Atraer: parar el scroll. Nutrir: educar y dar confianza. Vender: paquetes, proceso, llamado a escribir por DM o WhatsApp.
- Formatos: reels y carruseles en formato video de hasta 4 slides.
- Hay un documento aparte con 50 ideas con guion y orden de publicación a 12 semanas: https://claude.ai/artifact/KfZmm1xBkDjfCAj9XtxnL8

## Reglas de oro
1. No inventar testimonios, clientes, resultados ni estadísticas (aún no hay casos de éxito).
2. Ventas como cupos de lanzamiento a cambio de poder mostrar el trabajo.
3. Toda demo se marca como demo.
4. No afirmar datos sin fuente.
5. Marcas ficticias, nunca reales.
6. Español rioplatense, tono cercano y comercial.

## Video de presentación v2 (referencia técnica)
45 s, 9:16, 1080×1920, 30 fps. Remotion (React), montaje cortado al beat a 124 BPM. Escenas: gancho, problema (feed de Instagram con likes y comentarios), presentación (logo armándose en stop motion), qué hacemos (logo en movimiento, reel con "Fresca Azul", lanzamiento de una zapatilla) y cierre con llamado a escribir. Imágenes generadas con ElevenLabs Seedream 5 Pro. Archivos en la carpeta `lumen-blu-video` del proyecto (MP4 v1 y v2, proyecto Remotion editable). Editar: `npm install`, `npx remotion studio src/index.ts`; textos y escenas en `src/Video.tsx`, colores en `src/brand.ts`, mascota en `src/Ghost.tsx`.

## Pendientes del manual
- Confirmar el usuario real de Instagram (hoy `@lumenblu` es un marcador).
- Logo en SVG o PNG sin fondo para que el cierre quede idéntico.
- Rediseñar la zapatilla para que no recuerde a una marca real.
- Corregir el texto "Nueva colección" tapado por formas translúcidas.
- Recargar créditos de ElevenLabs.
