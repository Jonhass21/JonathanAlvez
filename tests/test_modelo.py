from datetime import date

import pytest

from herramientas.config import cargar, comision_efectiva
from herramientas.modelo import (ESCENARIOS, calcular_escenario, estado, leer_ventas, neto_ars,
                                 RAIZ)

CFG = cargar()


def test_comision_incluye_iva():
    assert comision_efectiva(CFG) == pytest.approx(0.0629 * 1.21)


def test_transferencia_no_paga_comision():
    assert neto_ars(100000, CFG, "transferencia") == 100000
    assert neto_ars(100000, CFG) == pytest.approx(100000 * (1 - 0.0629 * 1.21))


def test_escenario_base_cumple_meta_y_pesimista_no():
    assert calcular_escenario(ESCENARIOS["base"], CFG)["cumple_meta"]
    assert calcular_escenario(ESCENARIOS["optimista"], CFG)["cumple_meta"]
    # El pesimista existe para mostrar que sin continuidad mensual no alcanza
    assert not calcular_escenario(ESCENARIOS["pesimista"], CFG)["cumple_meta"]


def test_estado_sin_ventas():
    e = estado(CFG, [], hoy=date(2026, 12, 10))
    meta_neta_ars = CFG["meta_usd_neto"] * CFG["tipo_cambio_ars_usd"]
    assert e["falta_ars"] == meta_neta_ars
    assert e["semanas_restantes"] == 16
    pack_neto = CFG["productos"]["pack"]["precio_ars"] * (1 - comision_efectiva(CFG))
    assert e["packs_equivalentes_faltantes"] * pack_neto >= meta_neta_ars
    assert (e["packs_equivalentes_faltantes"] - 1) * pack_neto < meta_neta_ars


def test_estado_con_ventas_de_ejemplo():
    ventas = leer_ventas(RAIZ / "datos" / "ventas_ejemplo.csv")
    assert len(ventas) == 3
    e = estado(CFG, ventas, hoy=date(2027, 1, 5))
    esperado = neto_ars(190000 + 12900, CFG) + 190000
    assert e["neto_ars"] == pytest.approx(esperado)
    assert 0 < e["avance_pct"] < 100


def test_estado_tope_100():
    e = estado(CFG, [{"monto_ars": 10_000_000, "medio_pago": "transferencia"}], hoy=date(2027, 3, 30))
    assert e["avance_pct"] == 100 and e["falta_ars"] == 0 and e["semanas_restantes"] == 1


def test_csv_incompleto_falla(tmp_path):
    p = tmp_path / "v.csv"
    p.write_text("fecha,cliente,producto,monto_ars,medio_pago,notas\n2026-12-01,,pack,190000,,\n")
    with pytest.raises(ValueError, match="linea 2"):
        leer_ventas(p)
