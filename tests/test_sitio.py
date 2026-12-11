import copy
import json
import os
import shutil
import subprocess

import pytest

from herramientas import build_sitio
from herramientas.build_sitio import PENDIENTE, render, valores
from herramientas.config import cargar, RAIZ
from herramientas.preflight import revisar

CFG = cargar()


def cfg_completa():
    c = copy.deepcopy(CFG)
    c["whatsapp"] = "0376 15 412-3456"
    for p in c["productos"].values():
        p["link_mp"] = "https://mpago.la/1AbCdEf"
    return c


def test_preflight_detecta_faltantes_en_config_actual():
    problemas = revisar({**CFG, "whatsapp": "COMPLETAR",
                         "productos": {k: {**v, "link_mp": "COMPLETAR"} for k, v in CFG["productos"].items()}})
    assert any("whatsapp" in p for p in problemas)
    assert any("'pack'" in p for p in problemas) and any("'calendario'" in p for p in problemas)


def test_preflight_ok_con_config_completa():
    c = cfg_completa()
    assert revisar(c, render(c)) == []


def test_preflight_detecta_sitio_desactualizado():
    c = cfg_completa()
    viejo = render(c)
    c["productos"]["pack"]["precio_ars"] += 10000
    assert any("desactualizado" in p for p in revisar(c, viejo))


def test_sin_whatsapp_los_botones_quedan_marcados_pendientes():
    c = copy.deepcopy(CFG)
    c["whatsapp"] = "COMPLETAR"
    assert valores(c)["wa_pack"] == PENDIENTE


def test_precios_salen_de_config():
    c = cfg_completa()
    html = render(c)
    assert "$190.000" in html and "$12.900" in html and "$280.000" in html and "$90.000" in html
    assert "{{" not in html


def test_sin_link_mp_calendario_va_a_whatsapp():
    c = cfg_completa()
    c["productos"]["calendario"]["link_mp"] = "COMPLETAR"
    v = valores(c)
    assert v["link_calendario"].startswith("https://wa.me/") and "WhatsApp" in v["texto_calendario"]


def test_botones_de_pago_usan_mp_o_caen_a_whatsapp():
    c = cfg_completa()
    html = render(c)
    assert html.count('href="https://mpago.la/1AbCdEf"') >= 3 and "Reservar mi lugar" not in html
    c["productos"]["pack"]["link_mp"] = "COMPLETAR"
    v = valores(c)
    assert v["link_pago_pack"].startswith("https://wa.me/") and "WhatsApp" in v["texto_pago_pack"]


def test_oferta_temporada_llena_va_a_whatsapp():
    c = cfg_completa()
    v = valores(c)
    assert v["wa_temporada_llena"].startswith("https://wa.me/") and "Temporada%20llena" in v["wa_temporada_llena"]
    html = render(c)
    assert 'data-cta="mp_temporada_llena"' in html and "Consultar por este pack" not in html
    assert "1 video, 1 carrusel y 1 imagen estática" in html


def test_sin_mencion_de_factura():
    assert "factura" not in render(cfg_completa()).lower()


def test_sitio_publicado_corresponde_a_config():
    publicado = (RAIZ / "temporada" / "index.html").read_text(encoding="utf-8")
    assert publicado == render(CFG), "Corré: python3 -m herramientas.build_sitio"


@pytest.mark.skipif(shutil.which("node") is None, reason="requiere node + playwright")
def test_landing_en_navegador(tmp_path):
    c = cfg_completa()
    cfg_path = tmp_path / "config.json"
    cfg_path.write_text(json.dumps(c), encoding="utf-8")
    html_path = tmp_path / "index.html"
    build_sitio.main(["", str(cfg_path), str(html_path)])
    capturas = os.environ.get("CAPTURAS", "")
    r = subprocess.run(["node", str(RAIZ / "tests" / "revisar_sitio.js"), str(html_path), "5493764123456", capturas],
                       capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr + r.stdout


def test_imagenes_de_ejemplo_existen():
    import re
    from herramientas.build_sitio import SALIDA
    pagina = SALIDA.read_text(encoding="utf-8")
    fotos = re.findall(r'src="(ejemplos/[^"]+\.jpg)"', pagina)
    assert len(fotos) == 6
    for f in fotos:
        assert (SALIDA.parent / f).exists(), f
    assert "negocios inventados" in pagina


def test_videos_de_ejemplo_solo_si_hay_archivo(tmp_path):
    from herramientas.build_sitio import videos_de_ejemplo
    base = "a\n  <!--VIDEO:hotel-->\n<video src=\"x\"></video>\n<!--/VIDEO:hotel-->\nb"
    assert "<video" not in videos_de_ejemplo(base, tmp_path)
    (tmp_path / "hotel_video.mp4").write_bytes(b"0")
    con = videos_de_ejemplo(base, tmp_path)
    assert "<video" in con and "VIDEO:" not in con
