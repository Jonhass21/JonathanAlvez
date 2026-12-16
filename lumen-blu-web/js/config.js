/* ============================================================
   LUMEN BLU · CONFIGURACIÓN ÚNICA
   Todo lo que cambia seguido se edita acá, sin tocar el HTML.
   ============================================================ */
window.LB = {

  /* Número de WhatsApp (solo dígitos, con código de país). Es el mismo configurado en el proyecto. */
  whatsapp: "5493764637951",

  /* Mensajes predefinidos según el botón que se toque. */
  mensajes: {
    general: "Hola! Quiero cotizar un video para mi marca.",
    pack3:   "Hola! Quiero el Pack de 3 videos ($30.000).",
    pack8:   "Hola! Quiero el Pack de 8 videos ($60.000).",
    custom:  "Hola! Quiero consultar por un proyecto personalizado."
  },

  /* Medición. Poné tu ID de Google Analytics 4 (formato "G-XXXXXXXXXX").
     Mientras sea null no se carga ningún script externo; los eventos igual
     se publican en window.dataLayer, listos para Google Tag Manager. */
  ga4Id: null,

  /* Condiciones comerciales. null = todavía sin definir (no se muestra nada inventado).
     Cuando completes un valor, aparece solo en las tarjetas de packs y en las preguntas frecuentes. */
  condiciones: {
    plazo: null,       // ej: "5 días hábiles"
    revisiones: null,  // ej: "2 rondas de cambios"
    duracion: null,    // ej: "hasta 30 segundos por video"
    pago: null         // ej: "50% al comenzar, 50% al entregar"
  },

  /* Categorías del portfolio (el orden es el de los filtros). */
  categorias: [
    { id: "productos",  nombre: "Publicidad de productos" },
    { id: "motion",     nombre: "Motion graphics" },
    { id: "redes",      nombre: "Contenido para redes" },
    { id: "comerciales", nombre: "Videos comerciales" },
    { id: "ia",         nombre: "Animación con IA" }
  ],

  /* Showreel del Hero. Se reproducen en orden y en bucle.
     orientacion: "horizontal" | "vertical". Agregá clips con el mismo formato. */
  showreel: [
    {
      video: "media/hero.mp4",
      poster: "media/hero-poster.jpg",
      orientacion: "horizontal",
      titulo: "Animación de identidad de Lumen Blu"
    }
  ],

  /* Trabajos del portfolio. Solo se muestran trabajos reales: si no hay videos
     suficientes, la galería completa el espacio con tarjetas "Próximamente".
     Para sumar un trabajo: copiá el video y su miniatura a media/trabajos/ y agregá un bloque así:
       { id: "mi-trabajo", titulo: "Nombre", categoria: "productos", orientacion: "vertical",
         video: "media/trabajos/mi-trabajo.mp4", poster: "media/trabajos/mi-trabajo.jpg",
         descripcion: "Texto corto opcional" }                                                    */
  trabajos: [
    {
      id: "identidad-lumen-blu",
      titulo: "Animación de identidad Lumen Blu",
      categoria: "motion",
      orientacion: "horizontal",
      video: "media/hero.mp4",
      poster: "media/hero-poster.jpg",
      descripcion: "Presentación animada del logo y del personaje de la marca."
    }
  ]
};
