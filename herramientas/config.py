"""Carga de config.json (unica fuente de verdad de precios, links y metas)."""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CONFIG_PATH = RAIZ / "config.json"


def cargar(path=None):
    with open(path or CONFIG_PATH, encoding="utf-8") as f:
        return json.load(f)


def comision_efectiva(cfg):
    """Fraccion que se queda Mercado Pago (comision + IVA sobre la comision)."""
    c = cfg["comision_mp"]
    return c["porcentaje"] / 100 * (1 + c["iva"] / 100)
