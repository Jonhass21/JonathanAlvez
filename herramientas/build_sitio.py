"""Genera temporada/index.html a partir de la plantilla y config.json.

Uso: python3 -m herramientas.build_sitio [config.json] [salida.html]
"""
import html
import re
import sys
from pathlib import Path

from herramientas.config import cargar, RAIZ
from herramientas.wa import link, TelefonoInvalido

PLANTILLA = RAIZ / "herramientas" / "plantilla_landing.html"
SALIDA = RAIZ / "temporada" / "index.html"
PENDIENTE = "#whatsapp-pendiente"

MENSAJES_WA = {
    "pack": "Hola Jona! Vengo de la web y quiero el Pack Temporada. Mi negocio es: ",
    "mensual": "Hola Jona! Vengo de la web y quiero saber del contenido mensual. Mi negocio es: ",
    "calendario": "Hola Jona! Vengo de la web y quiero el Calendario de Contenidos 2027.",
    "temporada_llena": "Hola Jona! Vengo de la web y quiero saber de Temporada llena. Mi negocio es: ",
}


def ars(n):
    return "$" + f"{n:,.0f}".replace(",", ".")


def link_mp_valido(url):
    return isinstance(url, str) and url.startswith(("https://mpago.la/", "https://link.mercadopago.com.ar/",
                                                    "https://www.mercadopago.com.ar/"))


def valores(cfg):
    p = cfg["productos"]

    def wa(clave):
        try:
            return link(cfg["whatsapp"], MENSAJES_WA[clave], cfg["codigo_area_default"])
        except TelefonoInvalido:
            return PENDIENTE

    cal_mp = p["calendario"]["link_mp"]

    def pago(clave):
        url = p[clave]["link_mp"]
        if link_mp_valido(url):
            return url, "Pagar con Mercado Pago"
        return wa(clave), "Consultar por WhatsApp"

    pago_pack, texto_pack = pago("pack")
    pago_tl, texto_tl = pago("temporada_llena")
    return {
        "marca": cfg["marca"], "instagram": cfg["instagram"], "ciudad": cfg["ciudad"],
        "url_sitio": cfg["url_sitio"],
        "entrega": str(p["pack"]["entrega_horas_habiles"]), "cupos": str(p["pack"]["cupos_por_mes"]),
        "precio_pack": ars(p["pack"]["precio_ars"]), "precio_mensual": ars(p["mensual"]["precio_ars"]),
        "precio_reels": ars(p["reels"]["precio_ars"]), "precio_temporada_llena": ars(p["temporada_llena"]["precio_ars"]),
        "inversion_minima": ars(p["temporada_llena"]["inversion_minima_ars"]), "precio_calendario": ars(p["calendario"]["precio_ars"]),
        "wa_pack": wa("pack"), "wa_mensual": wa("mensual"), "wa_temporada_llena": wa("temporada_llena"),
        "link_pago_pack": pago_pack, "texto_pago_pack": texto_pack,
        "link_pago_temporada_llena": pago_tl, "texto_pago_temporada_llena": texto_tl,
        "link_calendario": cal_mp if link_mp_valido(cal_mp) else wa("calendario"),
        "texto_calendario": "Comprar con Mercado Pago" if link_mp_valido(cal_mp) else "Pedirlo por WhatsApp",
    }


def videos_de_ejemplo(pagina, carpeta=None):
    """Muestra cada video de ejemplo solo si su archivo ya está en temporada/ejemplos."""
    carpeta = carpeta or SALIDA.parent / "ejemplos"

    def bloque(m):
        return m.group(2) if (carpeta / f"{m.group(1)}_video.mp4").exists() else ""

    return re.sub(r"\n?[ \t]*<!--VIDEO:(\w+)-->(.*?)<!--/VIDEO:\1-->", bloque, pagina, flags=re.S)


def render(cfg):
    pagina = videos_de_ejemplo(PLANTILLA.read_text(encoding="utf-8"))
    for clave, valor in valores(cfg).items():
        pagina = pagina.replace("{{" + clave + "}}", html.escape(valor, quote=True))
    if "{{" in pagina:
        faltante = pagina[pagina.index("{{"):pagina.index("{{") + 40]
        raise ValueError(f"Placeholder sin valor en la plantilla: {faltante}")
    return pagina


def main(argv):
    cfg = cargar(argv[1] if len(argv) > 1 else None)
    salida = Path(argv[2]) if len(argv) > 2 else SALIDA
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_text(render(cfg), encoding="utf-8")
    print(f"Sitio generado: {salida}")
    if valores(cfg)["wa_pack"] == PENDIENTE:
        print("Aviso: whatsapp sin completar en config.json; los botones no funcionan todavía.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
