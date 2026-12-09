from urllib.parse import unquote

from herramientas.config import cargar, RAIZ
from herramientas.outreach import construir_panel, leer_leads, mensajes, rubro_normalizado

CFG = cargar()
LEADS = leer_leads(RAIZ / "datos" / "leads_ejemplo.csv")


def test_rubros():
    assert rubro_normalizado("Cabañas") == "turismo"
    assert rubro_normalizado("heladería") == "gastronomia"
    assert rubro_normalizado("LIBRERIA") == "educacion"
    assert rubro_normalizado("ferretería") == "otro"
    assert rubro_normalizado(None) == "otro"


def test_mensaje_personalizado_y_con_precio_en_config():
    m = dict(mensajes(LEADS[0], CFG))
    assert m["Primer mensaje"].startswith("Hola Laura!")
    assert "Cabañas Ejemplo" in m["Primer mensaje"]
    assert "temporada" in m["Primer mensaje"]
    assert CFG["url_sitio"] in m["Seguimiento día 3"]
    assert str(CFG["productos"]["pack"]["cupos_por_mes"]) in m["Cierre día 7"]


def test_sin_contacto_saludo_generico():
    m = dict(mensajes(LEADS[1], CFG))
    assert m["Primer mensaje"].startswith("Hola, ¿cómo va?")


def test_mensajes_cortos_para_whatsapp():
    for lead in LEADS:
        for _, texto in mensajes(lead, CFG):
            assert len(texto) < 600


def test_panel_omite_cerrados_y_reporta_errores():
    pagina, errores = construir_panel(LEADS, CFG)
    assert "Comercio Cerrado Ejemplo" not in pagina
    assert [n for n, _ in errores] == ["Gimnasio Ejemplo"]
    assert pagina.count('class="btn"') == 3 * 3  # 3 leads validos x 3 mensajes
    assert "wa.me/5493764123456?text=" in pagina
    assert "wa.me/5493755423456?text=" in pagina   # Obera con +54 9
    assert "cliente: 1" in pagina and "nuevo: 3" in pagina


def test_html_escapado():
    lead = {"negocio": "<script>x</script>", "telefono": "3764123456", "rubro": "otro"}
    pagina, _ = construir_panel([lead], CFG)
    assert "<script>x" not in pagina


def test_texto_del_link_es_el_mensaje():
    pagina, _ = construir_panel([LEADS[0]], CFG)
    href = pagina.split('href="https://wa.me/')[1].split('"')[0].replace("&amp;", "&")
    assert unquote(href.split("?text=")[1]) == mensajes(LEADS[0], CFG)[0][1]
