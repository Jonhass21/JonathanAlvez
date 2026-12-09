"""Fechas comerciales y feriados de Argentina para un año dado.

Feriados trasladables segun Ley 27.399: si caen martes o miercoles pasan al lunes
anterior; si caen jueves o viernes, al lunes siguiente. Los dias no laborables con
fines turisticos y los traslados excepcionales los fija el Gobierno por decreto:
verificar siempre en argentina.gob.ar/interior/feriados.
"""
from dataclasses import dataclass
from datetime import date, timedelta

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]


@dataclass(frozen=True)
class Fecha:
    dia: date
    nombre: str
    tipo: str          # feriado | no_laborable | comercial | efemeride
    nota: str = ""


def pascua(anio):
    """Domingo de Pascua (algoritmo gregoriano anonimo)."""
    a, b, c = anio % 19, anio // 100, anio % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mes = (h + l - 7 * m + 114) // 31
    dia = ((h + l - 7 * m + 114) % 31) + 1
    return date(anio, mes, dia)


def enesimo(anio, mes, dia_semana, n):
    """n-esimo dia_semana (0=lunes) del mes."""
    d = date(anio, mes, 1)
    d += timedelta(days=(dia_semana - d.weekday()) % 7)
    return d + timedelta(weeks=n - 1)


def trasladar(d):
    """Regla de la Ley 27.399 para feriados trasladables."""
    wd = d.weekday()
    if wd in (1, 2):
        return d - timedelta(days=wd)
    if wd in (3, 4):
        return d + timedelta(days=7 - wd)
    return d


def fechas(anio):
    p = pascua(anio)
    out = [
        Fecha(date(anio, 1, 1), "Año Nuevo", "feriado"),
        Fecha(date(anio, 1, 6), "Día de Reyes", "comercial"),
        Fecha(p - timedelta(days=48), "Carnaval", "feriado"),
        Fecha(p - timedelta(days=47), "Carnaval", "feriado"),
        Fecha(date(anio, 2, 14), "San Valentín", "comercial"),
        Fecha(date(anio, 3, 8), "Día Internacional de la Mujer", "efemeride"),
        Fecha(date(anio, 3, 24), "Día de la Memoria por la Verdad y la Justicia", "feriado"),
        Fecha(p - timedelta(days=3), "Jueves Santo", "no_laborable"),
        Fecha(p - timedelta(days=2), "Viernes Santo", "feriado"),
        Fecha(p, "Pascua", "comercial"),
        Fecha(date(anio, 4, 2), "Día del Veterano y de los Caídos en Malvinas", "feriado"),
        Fecha(date(anio, 4, 22), "Día de la Tierra", "efemeride"),
        Fecha(date(anio, 4, 23), "Día del Libro", "efemeride"),
        Fecha(date(anio, 5, 1), "Día del Trabajador", "feriado"),
        Fecha(date(anio, 5, 25), "Revolución de Mayo", "feriado"),
        Fecha(date(anio, 6, 5), "Día del Medio Ambiente", "efemeride"),
        Fecha(trasladar(date(anio, 6, 17)), "Paso a la Inmortalidad de Güemes", "feriado",
              "trasladable (17/6)"),
        Fecha(date(anio, 6, 20), "Día de la Bandera", "feriado"),
        Fecha(enesimo(anio, 6, 6, 3), "Día del Padre", "comercial"),
        Fecha(date(anio, 7, 9), "Día de la Independencia", "feriado"),
        Fecha(date(anio, 7, 20), "Día del Amigo", "comercial"),
        Fecha(enesimo(anio, 8, 6, 3), "Día del Niño", "comercial"),
        Fecha(trasladar(date(anio, 8, 17)), "Paso a la Inmortalidad de San Martín", "feriado",
              "trasladable (17/8)"),
        Fecha(date(anio, 9, 11), "Día del Maestro", "efemeride"),
        Fecha(date(anio, 9, 21), "Día del Estudiante y de la Primavera", "comercial"),
        Fecha(date(anio, 9, 26), "Día del Empleado de Comercio", "efemeride"),
        Fecha(trasladar(date(anio, 10, 12)), "Día del Respeto a la Diversidad Cultural", "feriado",
              "trasladable (12/10)"),
        Fecha(enesimo(anio, 10, 6, 3), "Día de la Madre", "comercial"),
        Fecha(date(anio, 10, 31), "Halloween", "comercial"),
        Fecha(date(anio, 11, 10), "Día de la Tradición", "efemeride"),
        Fecha(trasladar(date(anio, 11, 20)), "Día de la Soberanía Nacional", "feriado",
              "trasladable (20/11)"),
        Fecha(enesimo(anio, 11, 3, 4) + timedelta(days=1), "Black Friday", "comercial"),
        Fecha(date(anio, 12, 8), "Inmaculada Concepción de María", "feriado"),
        Fecha(date(anio, 12, 25), "Navidad", "feriado"),
        Fecha(date(anio, 12, 31), "Fin de año", "comercial"),
    ]
    return sorted(out, key=lambda f: f.dia)


def es_no_laborable(d, lista):
    return d.weekday() >= 5 or any(f.dia == d and f.tipo in ("feriado", "no_laborable") for f in lista)


def fines_de_semana_largos(anio):
    """Bloques de 3+ dias seguidos sin trabajo que incluyen al menos un feriado."""
    lista = fechas(anio)
    feriados = {f.dia for f in lista if f.tipo in ("feriado", "no_laborable")}
    bloques, d = [], date(anio, 1, 1)
    while d.year == anio:
        if es_no_laborable(d, lista):
            ini = d
            while es_no_laborable(d + timedelta(days=1), lista):
                d += timedelta(days=1)
            if (d - ini).days >= 2 and any(ini <= x <= d for x in feriados):
                bloques.append((ini, d))
        d += timedelta(days=1)
    return bloques


def formato(d):
    return f"{DIAS[d.weekday()]} {d.day} de {MESES[d.month - 1]}"
