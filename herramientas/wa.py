"""Normalizacion de telefonos argentinos para links de WhatsApp (wa.me).

WhatsApp necesita el formato internacional de celular argentino:
54 + 9 + codigo de area (sin 0) + numero (sin 15)  -> 13 digitos en total.
Ej.: "0376 15 412-3456" -> "5493764123456".
"""
import re
from urllib.parse import quote

# Codigos de area frecuentes (para detectar el "15" intercalado). Ampliable.
CODIGOS_AREA = {
    "11", "221", "223", "261", "264", "291", "297", "299", "341", "342", "343",
    "351", "358", "362", "370", "376", "379", "381", "385", "387", "388",
    "3743", "3751", "3754", "3755", "3757", "3758", "3772", "3773", "3777",
}


class TelefonoInvalido(ValueError):
    pass


def _quitar_15(nacional):
    """nacional: area + abonado, posiblemente con '15' entre medio (12 digitos)."""
    if len(nacional) != 12:
        return nacional
    posiciones = [a for a in (2, 3, 4) if nacional[a:a + 2] == "15"]
    conocidas = [a for a in posiciones if nacional[:a] in CODIGOS_AREA]
    elegidas = conocidas or posiciones
    if len(elegidas) != 1:
        raise TelefonoInvalido(f"No puedo saber donde esta el 15 en {nacional}")
    a = elegidas[0]
    return nacional[:a] + nacional[a + 2:]


def normalizar(telefono, area_default="376"):
    d = re.sub(r"\D", "", str(telefono or ""))
    if not d:
        raise TelefonoInvalido("Telefono vacio")
    if d.startswith("00"):
        d = d[2:]
    if d.startswith("54") and len(d) >= 12:
        d = d[2:]
        if d.startswith("9"):
            d = d[1:]
    d = d.lstrip("0")
    # Numero local sin codigo de area (ej. 15 412-3456 o 412-3456)
    if len(d) == 9 and d.startswith("15"):
        d = d[2:]
    if 6 <= len(d) <= 8:
        d = area_default + d
    d = _quitar_15(d)
    if len(d) != 10:
        raise TelefonoInvalido(f"'{telefono}' no da 10 digitos nacionales (quedo {d})")
    return "549" + d


def link(telefono, mensaje="", area_default="376"):
    numero = normalizar(telefono, area_default)
    url = f"https://wa.me/{numero}"
    if mensaje:
        url += "?text=" + quote(mensaje, safe="")
    return url
