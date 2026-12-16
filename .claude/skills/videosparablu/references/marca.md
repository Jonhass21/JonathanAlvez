# Marca Lumen Blu

> Fuente: logo y animación entregados en la sesión "Rediseño logo Lumen Blue" (rama `claude/awesome-cerf-ibz66e`, carpeta `lumen-blu-logos/`). Los valores salen del código de esa animación. **No se encontró un manual de marca en PDF**: si existe, el usuario debe pasarlo y este archivo se actualiza.

## Nombre y descriptor
- **Lumen Blu** (el usuario lo escribe a veces "Blue"; en piezas se usa *Lumen Blu*).
- Descriptor oficial: **AGENCIA CREATIVA CON IA** (mayúsculas, ligera, espaciado amplio).

## Logo
- Mascota: **el fantasmita** (forma de fantasma de base ondulada, dos ojos redondos y sonrisa), con degradé cian→azul y resplandor (glow).
- Versiones en `assets/logos/`: horizontal con y sin descriptor, claro y oscuro; ícono de perfil; apilado.
- Fondo oscuro → usar versiones `_oscuro`; fondo claro → versiones `_claro`.
- Respetar aire alrededor del logo; no deformar, no cambiar colores, no poner sobre fotos que le quiten legibilidad (usar placa oscura o velo).

## Paleta
| Uso | Hex |
|---|---|
| Fondo principal (azul noche) | `#060B1F` |
| Fondo degradé radial | `#0B1536` centro → `#060B1F` → `#04081A` borde |
| Cian de marca | `#19D8FF` |
| Cian claro (brillos) | `#7DF9FF` |
| Cian muy claro (reflejo) | `#9BF6FF` |
| Azul eléctrico | `#2F5BFF` |
| Azul medio (halo) | `#2F8BFF` |
| Azul tinta (ojos/sonrisa, textos sobre cian) | `#031236` |
| Blanco (texto sobre oscuro) | `#FFFFFF` |
| Fondo claro | `#F4F8FF` (texto `#0A0A0A`) |

- Degradé del fantasma: `#7DF9FF` (0) → `#19D8FF` (45 %) → `#2F5BFF` (100 %), en diagonal.
- Halo: radial `#19D8FF` 55 % opacidad → `#2F8BFF` 18 % → transparente.
- Predomina el fondo oscuro; el cian es el acento y se usa con medida.

## Tipografías
- **Títulos y nombre:** Plus Jakarta Sans ExtraBold (800), tracking −0.02 em.
- **Descriptor y textos de apoyo:** Montserrat Light (300), mayúsculas con espaciado amplio.
- Cuerpo de texto en pantalla: Montserrat 300–500, blanco al 85–100 %.
- Instalar con `npm i @fontsource/plus-jakarta-sans @fontsource/montserrat` y cargar los `.woff2` locales (sin depender de internet al renderizar).

## Movimiento de marca
- El logo **nace**: un foco se enciende con parpadeos, se convierte en el fantasmita con rebote elástico y ondas de luz, abre los ojos, sonríe y revela el nombre letra por letra. Código en `assets/animacion/fuente_animacion_oscuro.html` y videos de 5,6 s (1920×1080, 60 fps).
- Curvas: salidas suaves (ease-out exponencial), rebote leve en entradas del fantasmita, destellos que recorren el cuerpo.
- Partículas de luz muy tenues flotando de fondo; parpadeo ocasional del fantasmita.
- El fantasmita puede acompañar escenas (mirar al texto, reaccionar) pero sin protagonizar sobre el material real.
