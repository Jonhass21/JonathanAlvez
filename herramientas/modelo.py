"""Modelo de ingresos y tablero de avance hacia la meta (USD neto).

Uso:
  python3 -m herramientas.modelo escenarios      # pesimista / base / optimista
  python3 -m herramientas.modelo estado          # avance real segun datos/ventas.csv
"""
import csv
import math
import sys
from datetime import date
from pathlib import Path

from herramientas.config import cargar, comision_efectiva, RAIZ

VENTAS_CSV = RAIZ / "datos" / "ventas.csv"
COLUMNAS_VENTAS = ["fecha", "cliente", "producto", "monto_ars", "medio_pago", "notas"]

# Unidades vendidas por escenario entre dic-2026 y mar-2027.
# "mensual" se cuenta en meses cobrados (1 cliente x 2 meses = 2).
ESCENARIOS = {
    "pesimista": {"calendario": 10, "pack": 4, "mensual": 0, "reels": 0},
    "base": {"calendario": 25, "pack": 6, "mensual": 2, "reels": 1},
    "optimista": {"calendario": 50, "pack": 9, "mensual": 4, "reels": 3},
}


def neto_ars(bruto_ars, cfg, medio_pago="mercadopago"):
    if medio_pago == "transferencia":
        return bruto_ars
    return bruto_ars * (1 - comision_efectiva(cfg))


def calcular_escenario(unidades, cfg):
    productos = cfg["productos"]
    bruto = sum(productos[p]["precio_ars"] * n for p, n in unidades.items())
    neto = neto_ars(bruto, cfg)
    usd = neto / cfg["tipo_cambio_ars_usd"]
    return {"bruto_ars": bruto, "neto_ars": neto, "neto_usd": usd,
            "cumple_meta": usd >= cfg["meta_usd_neto"]}


def leer_ventas(path=VENTAS_CSV):
    path = Path(path)
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    for i, fila in enumerate(filas, start=2):
        faltan = [c for c in COLUMNAS_VENTAS[:4] if not (fila.get(c) or "").strip()]
        if faltan:
            raise ValueError(f"ventas.csv linea {i}: faltan {faltan}")
        fila["monto_ars"] = float(fila["monto_ars"])
    return filas


def estado(cfg, ventas, hoy=None):
    hoy = hoy or date.today()
    neto = sum(neto_ars(v["monto_ars"], cfg, (v.get("medio_pago") or "mercadopago").strip().lower())
               for v in ventas)
    meta_ars_neto = cfg["meta_usd_neto"] * cfg["tipo_cambio_ars_usd"]
    falta_ars = max(0.0, meta_ars_neto - neto)
    factor = 1 - comision_efectiva(cfg)
    limite = date.fromisoformat(cfg["fecha_limite"])
    semanas = max(1, math.ceil((limite - hoy).days / 7))
    packs = math.ceil(falta_ars / (cfg["productos"]["pack"]["precio_ars"] * factor))
    return {
        "ventas": len(ventas),
        "neto_ars": neto,
        "neto_usd": neto / cfg["tipo_cambio_ars_usd"],
        "avance_pct": min(100.0, 100 * neto / meta_ars_neto),
        "falta_ars": falta_ars,
        "packs_equivalentes_faltantes": packs,
        "semanas_restantes": semanas,
        "packs_por_semana": packs / semanas,
    }


def _ars(x):
    return "$" + f"{x:,.0f}".replace(",", ".")


def main(argv):
    cfg = cargar()
    cmd = argv[1] if len(argv) > 1 else "estado"
    if cmd == "escenarios":
        print(f"Meta: USD {cfg['meta_usd_neto']} neto | TC {cfg['tipo_cambio_ars_usd']} | "
              f"comision MP efectiva {comision_efectiva(cfg)*100:.2f}%\n")
        for nombre, u in ESCENARIOS.items():
            r = calcular_escenario(u, cfg)
            marca = "OK " if r["cumple_meta"] else "NO "
            detalle = ", ".join(f"{n} {p}" for p, n in u.items() if n)
            print(f"[{marca}] {nombre:<10} USD {r['neto_usd']:>6.0f} neto  "
                  f"(bruto {_ars(r['bruto_ars'])})  <- {detalle}")
    elif cmd == "estado":
        e = estado(cfg, leer_ventas())
        print(f"Ventas registradas: {e['ventas']}")
        print(f"Neto: {_ars(e['neto_ars'])}  (USD {e['neto_usd']:.0f})  -> {e['avance_pct']:.0f}% de la meta")
        print(f"Falta: {_ars(e['falta_ars'])} = {e['packs_equivalentes_faltantes']} packs "
              f"en {e['semanas_restantes']} semanas ({e['packs_por_semana']:.1f} por semana)")
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
