"""Chequeo antes de salir a vender. Falla (exit 1) si falta algo.

Uso: python3 -m herramientas.preflight
"""
import sys

from herramientas.build_sitio import SALIDA, link_mp_valido, render
from herramientas.config import cargar
from herramientas.wa import normalizar, TelefonoInvalido


def revisar(cfg, sitio_html=None):
    problemas = []
    try:
        normalizar(cfg["whatsapp"], cfg["codigo_area_default"])
    except TelefonoInvalido:
        problemas.append("config.json: 'whatsapp' no es un celular argentino válido")
    for clave in ("pack", "calendario"):
        if not link_mp_valido(cfg["productos"][clave]["link_mp"]):
            problemas.append(f"config.json: falta el link de Mercado Pago de '{clave}' (mpago.la/...)")
    for clave, prod in cfg["productos"].items():
        if not prod["precio_ars"] or prod["precio_ars"] <= 0:
            problemas.append(f"config.json: precio inválido en '{clave}'")
    if not cfg["url_sitio"].startswith("https://"):
        problemas.append("config.json: 'url_sitio' debe empezar con https://")
    if sitio_html is not None and sitio_html != render(cfg):
        problemas.append("temporada/index.html está desactualizado: corré 'make build'")
    return problemas


def main():
    cfg = cargar()
    sitio = SALIDA.read_text(encoding="utf-8") if SALIDA.exists() else ""
    problemas = revisar(cfg, sitio)
    if problemas:
        print("NO LISTO PARA VENDER:")
        for p in problemas:
            print("  -", p)
        return 1
    print("Todo listo para salir a vender.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
