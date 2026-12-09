import pytest
from herramientas.wa import normalizar, link, TelefonoInvalido

POSADAS = "5493764123456"


@pytest.mark.parametrize("entrada", [
    "3764123456",
    "376 4123456",
    "0376 15 412-3456",
    "(0376) 154-123456",
    "+54 9 376 412-3456",
    "+54 376 15 4123456",
    "5493764123456",
    "0054 9 376 4123456",
    "4123456",            # local sin area -> area default 376
    "15 412 3456",        # local con 15 sin area
])
def test_variantes_posadas(entrada):
    assert normalizar(entrada) == POSADAS


@pytest.mark.parametrize("entrada,esperado", [
    ("011 15 2345-6789", "5491123456789"),
    ("11 2345 6789", "5491123456789"),
    ("03757 15 423456", "5493757423456"),   # Puerto Iguazu
    ("3755 423456", "5493755423456"),       # Obera
    ("0379 15 4123456", "5493794123456"),   # Corrientes
])
def test_otras_areas(entrada, esperado):
    assert normalizar(entrada) == esperado


@pytest.mark.parametrize("entrada", ["", "123", "COMPLETAR", "37641234567890"])
def test_invalidos(entrada):
    with pytest.raises(TelefonoInvalido):
        normalizar(entrada)


def test_link_codifica_mensaje():
    url = link("3764123456", "Hola Ana! ¿Cómo va? 50% & más")
    assert url.startswith("https://wa.me/5493764123456?text=")
    assert " " not in url and "&" not in url.split("?text=")[1]
    assert "%C2%BF" in url  # signo de pregunta de apertura en UTF-8


def test_link_sin_mensaje():
    assert link("3764123456") == "https://wa.me/5493764123456"
