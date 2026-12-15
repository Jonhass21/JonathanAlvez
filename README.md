# Jonathan Alvez — Landing

Landing page estática (HTML + CSS + un archivo JS, sin build ni dependencias),
lista para publicar en Netlify.

## Estructura

```
index.html            Página principal
404.html              Página de error
privacidad.html       Política de privacidad
diagnostico.html      Formulario de diagnóstico (Netlify Forms)
gracias.html          Confirmación de envío
css/styles.css        Todos los estilos (tokens, componentes, layout, responsive)
js/main.js            Animaciones al scrollear, menú móvil, barra de progreso
js/analytics.js       GA4 + Meta Pixel con consentimiento previo
assets/fonts/         Inter (variable, subsets latin y latin-ext) autoalojada
assets/img/           Retrato optimizado (WebP + JPG), imagen para redes e íconos
favicon.svg           Ícono del sitio
site.webmanifest      Manifiesto (ícono al agregar a la pantalla de inicio)
robots.txt            Indexación
sitemap.xml           Mapa del sitio
netlify.toml          Configuración de Netlify (headers, caché, seguridad)
```

## Publicar en Netlify

**Opción 1 — arrastrar y soltar (lo más rápido)**

1. Entrá a <https://app.netlify.com/drop>.
2. Arrastrá **la carpeta completa** del proyecto (no un zip de un solo archivo).
3. Netlify te da una URL del tipo `https://nombre-random.netlify.app`.

**Opción 2 — desde Git (recomendado, se actualiza solo)**

1. En Netlify: *Add new site → Import an existing project → GitHub*.
2. Elegí este repositorio y la rama.
3. Build command: **vacío**. Publish directory: **`.`** (ya está en `netlify.toml`).
4. *Deploy*. Cada push a la rama vuelve a publicar el sitio.

**Dominio propio:** *Site configuration → Domain management → Add a domain*.
Netlify emite el certificado HTTPS automáticamente.

## Datos de contacto configurados

- **WhatsApp:** `5493764637951` (+54 376 463 7951). En los links de WhatsApp los
  celulares argentinos llevan el **9** después del 54: `549` + característica sin
  el 0 + número sin el 15. Sin ese 9, el link abre un chat con un número
  inexistente.
- **Mensaje predeterminado:** el link incluye `?text=` con el mensaje ya escrito,
  así el cliente solo tiene que apretar enviar:

  > Hola Jonathan, vengo de tu web. Quiero agendar el diagnóstico para revisar
  > los números de mi negocio.

  Para cambiarlo hay que escribirlo codificado para URL (espacio = `%20`,
  coma = `%2C`, á = `%C3%A1`, é = `%C3%A9`, í = `%C3%AD`, ó = `%C3%B3`,
  ú = `%C3%BA`, ñ = `%C3%B1`). Está en dos lugares de `index.html`: el botón de
  contacto y el pie.

- **Instagram:** <https://www.instagram.com/jonathanalvez.mk/>

## Dominio

Todas las URLs absolutas (canonical, Open Graph, JSON-LD, sitemap y robots)
apuntan a `https://jonathanalvez.com`. En Netlify hay que agregar el dominio en
*Site configuration → Domain management* y apuntar los DNS; el certificado HTTPS
lo emite Netlify solo.

Actualizá `<lastmod>` en `sitemap.xml` cuando cambies el contenido.

## SEO

Señales trabajadas en el sitio:

- **Geográficas:** Misiones como región de trabajo (provincia, no una sola
  ciudad), mencionada en title, description, hero, sección "Sobre mí", contacto,
  pie y datos estructurados. Las ciudades (Posadas, Oberá, Eldorado, Puerto
  Iguazú) aparecen en las FAQ, sin cerrar la puerta a clientes del resto del país.
- **Datos estructurados:** `WebSite`, `Person`, `ProfessionalService` (con
  `areaServed` provincial, teléfono y catálogo de los tres servicios) y
  `FAQPage`. Validalos en <https://validator.schema.org>.
- **FAQ:** seis preguntas con texto visible en la página — el schema `FAQPage`
  solo cuenta si la respuesta está en el HTML, no únicamente en el JSON-LD.
- **Términos de búsqueda:** "marketing digital", "publicidad en Facebook e
  Instagram" y "campañas" incorporados al texto de servicios.

Lo que **no** depende del sitio y define el ranking local:

1. **Google Business Profile** — ficha de área de servicio (sin publicar
   dirección). Es la palanca más grande para búsquedas locales.
2. **Reseñas** en esa ficha.
3. **Enlaces y menciones** desde otros sitios.
4. **Google Search Console** — dar de alta el dominio y enviar el sitemap.

Pendientes de mayor impacto en el sitio: páginas propias por servicio (hoy todo
vive en una sola URL) y contenido nuevo de forma sostenida.

## Formulario de diagnóstico

`diagnostico.html` usa **Netlify Forms**: no hay backend ni servicio externo.
Netlify detecta el formulario al desplegar (por `data-netlify="true"` y el campo
oculto `form-name`) y guarda los envíos en el panel del sitio.

- **Dónde llegan:** Netlify → el sitio → *Forms* → `diagnostico`.
- **Avisos por correo:** *Forms → Settings → Form notifications → Add
  notification → Email notification*. Sin esto los envíos quedan guardados pero
  nadie avisa.
- **Límite del plan gratuito:** 100 envíos por mes.
- **Anti-spam:** campo trampa (`sitio-web`) oculto por CSS y declarado con
  `netlify-honeypot`. Los robots lo completan y Netlify descarta el envío.
- **Al enviar** se redirige a `gracias.html`, que registra la conversión:
  `generate_lead` en GA4 y `Lead` en Meta, siempre que el visitante haya
  aceptado las cookies.
- `gracias.html` lleva `noindex`: es una página de paso, no de entrada.

Si el formulario no aparece en el panel después de desplegar, revisá que la
detección de formularios esté activa en *Site configuration → Forms*.

## Medición: GA4 y Meta Pixel

Los dos IDs se pegan en **`js/analytics.js`**, en las dos primeras líneas:

```js
var GA4_ID = '';        // Measurement ID de GA4, formato 'G-XXXXXXXXXX'
var META_PIXEL_ID = ''; // ID del Pixel de Meta, 15 o 16 dígitos
```

Mientras estén vacíos no se carga nada y el banner de cookies ni siquiera
aparece, así que el sitio se puede publicar sin ellos.

**Cómo funciona el consentimiento:** nada de Google ni de Meta se descarga
hasta que el visitante toca *Aceptar*. Si rechaza, no se pide un solo byte a
esos dominios. La decisión se guarda en el navegador y se puede cambiar desde
el enlace *Cookies* del pie.

**Qué se mide, además de las visitas:** los clics al botón de WhatsApp, que son
la conversión real del sitio.

| | GA4 | Meta |
|---|---|---|
| Evento | `click_whatsapp` | `Contact` |
| Parámetros | `metodo`, `ubicacion` | `content_name` |

`ubicacion` distingue si el clic salió de la sección de contacto o del pie.
En GA4 hay que marcar `click_whatsapp` como **evento clave** (*Administrar →
Eventos*) para que cuente como conversión; tarda hasta 24 h en aparecer listado.

**Content-Security-Policy:** `netlify.toml` ya habilita los dominios que
necesitan GA4 y el Pixel (`googletagmanager.com`, `connect.facebook.net`,
`google-analytics.com`, `facebook.com`). Si se suma otra herramienta de
medición, hay que agregar su dominio ahí o el navegador la bloquea en silencio.

**Aviso:** el bloque `<script>` de `index.html` está protegido por hash en la
CSP. Si se edita ese script inline, hay que recalcular el hash o la página deja
de funcionar.

## Ver el sitio en local

Doble clic en `index.html` y listo: las rutas son relativas, así que la página
se ve completa desde el disco. La única diferencia es que Chrome bloquea las
fuentes con `file://` y puede mostrar la tipografía de respaldo del sistema en
vez de Inter; servido por HTTP (Netlify o el comando de abajo) se ve con Inter.

```bash
python3 -m http.server 8080
# luego abrí http://localhost:8080
```

`404.html` es la excepción: usa rutas absolutas a propósito, porque Netlify lo
sirve desde cualquier dirección del sitio (incluso `/una/ruta/larga`). Abierto
con doble clic se ve sin estilos; publicado se ve bien.

## Qué se optimizó respecto del export original

- **Sin runtime de diseño.** El export traía `support.js` (69 KB) y un bundle
  que armaba la página con JavaScript en el navegador; ahora el HTML es real y
  se ve aunque el JS falle o esté desactivado (mejor para SEO y para el primer
  pintado).
- **Imágenes:** el retrato pasó de 559 KB (PNG) a 22 KB (WebP), con tres
  tamaños vía `<picture>` + `srcset`, `width`/`height` para evitar saltos de
  layout y carga diferida.
- **Tipografía autoalojada:** Inter se descarga del propio dominio (solo los
  subsets latin) en vez de pedirla a Google Fonts; se precarga la principal.
- **CSS propio y acotado:** se reemplazaron ~500 estilos inline y el design
  system completo (con decenas de componentes sin usar) por una hoja de estilos
  con clases; el responsive ahora usa media queries reales en lugar de
  selectores frágiles del tipo `[style*="padding: 0 32px"]`.
- **Navegación móvil:** antes los links del menú directamente se ocultaban en
  celulares; ahora hay un menú desplegable accesible (teclado, `aria-expanded`,
  cierre con `Escape`).
- **Accesibilidad:** link para saltar al contenido, jerarquía de encabezados,
  `alt` descriptivo, foco visible, decoración marcada como `aria-hidden` y
  contraste de los grises subido al mínimo AA.
- **SEO y redes:** título y descripción, canonical, Open Graph/Twitter con
  imagen 1200×630 generada a partir del diseño, datos estructurados JSON-LD,
  `sitemap.xml`, `robots.txt` y favicon.
- **Netlify:** headers de seguridad (incluido CSP), caché larga para fuentes e
  imágenes y revalidación del HTML.
