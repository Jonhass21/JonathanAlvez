from datetime import date

from herramientas.fechas import (enesimo, fechas, fines_de_semana_largos, formato, pascua,
                                 trasladar)


def test_pascua_conocidas():
    assert pascua(2024) == date(2024, 3, 31)
    assert pascua(2025) == date(2025, 4, 20)
    assert pascua(2026) == date(2026, 4, 5)
    assert pascua(2027) == date(2027, 3, 28)


def test_regla_traslado_ley_27399():
    assert trasladar(date(2027, 6, 17)) == date(2027, 6, 21)   # jue -> lun siguiente
    assert trasladar(date(2027, 8, 17)) == date(2027, 8, 16)   # mar -> lun anterior
    assert trasladar(date(2027, 10, 12)) == date(2027, 10, 11)  # mar -> lun anterior
    assert trasladar(date(2027, 11, 20)) == date(2027, 11, 20)  # sab: queda
    assert trasladar(date(2026, 6, 17)) == date(2026, 6, 15)   # mie -> lun anterior


def test_fechas_2027():
    por_nombre = {}
    for f in fechas(2027):
        por_nombre.setdefault(f.nombre, []).append(f.dia)
    assert por_nombre["Carnaval"] == [date(2027, 2, 8), date(2027, 2, 9)]
    assert por_nombre["Viernes Santo"] == [date(2027, 3, 26)]
    assert por_nombre["Día del Padre"] == [date(2027, 6, 20)]
    assert por_nombre["Día del Niño"] == [date(2027, 8, 15)]
    assert por_nombre["Día de la Madre"] == [date(2027, 10, 17)]
    assert por_nombre["Black Friday"] == [date(2027, 11, 26)]


def test_dia_de_la_madre_2026_control():
    assert enesimo(2026, 10, 6, 3) == date(2026, 10, 18)


def test_fines_de_semana_largos_2027():
    bloques = fines_de_semana_largos(2027)
    assert (date(2027, 2, 6), date(2027, 2, 9)) in bloques     # Carnaval
    assert (date(2027, 3, 24), date(2027, 3, 28)) in bloques   # Memoria + Semana Santa
    assert (date(2027, 4, 2), date(2027, 4, 4)) in bloques     # Malvinas
    assert (date(2027, 6, 19), date(2027, 6, 21)) in bloques   # Guemes + Padre
    assert (date(2027, 7, 9), date(2027, 7, 11)) in bloques
    assert (date(2027, 8, 14), date(2027, 8, 16)) in bloques   # San Martin + Nino
    assert (date(2027, 10, 9), date(2027, 10, 11)) in bloques


def test_formato():
    assert formato(date(2027, 3, 24)) == "miércoles 24 de marzo"
