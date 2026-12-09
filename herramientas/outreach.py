"""Genera el panel de prospeccion por WhatsApp a partir de datos/leads.csv.

Uso:  python3 -m herramientas.outreach [datos/leads.csv]
Sale: salida/panel_outreach.html  (abrilo en el navegador; cada boton abre WhatsApp
      con el mensaje ya escrito para ese negocio. Vos solo revisas y apretas enviar.)
"""
import csv
import html
import sys
from collections import Counter
from pathlib import Path

from herramientas.config import cargar, RAIZ
from herramientas.wa import link, TelefonoInvalido

COLUMNAS = ["negocio", "contacto", "telefono", "rubro", "ciudad", "instagram", "estado", "notas"]
ESTADOS = ["nuevo", "contactado", "respondio", "llamada", "propuesta", "cliente", "no_interesa"]
CERRADOS = {"cliente", "no_interesa"}

GANCHO = {
    "turismo": ("En temporada es cuando más gente busca dónde quedarse o qué hacer en Misiones, "
                "y también cuando menos tiempo hay para publicar."),
    "gastronomia": ("En verano es cuando más gente busca dónde comer o tomar algo, "
                    "y justo cuando menos tiempo hay para publicar."),
    "educacion": ("Las familias deciden dónde comprar y dónde anotar a los chicos en febrero, "
                  "antes de la vuelta a clases."),
    "estetica": ("Diciembre y marzo son los dos picos del año para estética y gimnasios: "
                 "la gente decide en esas semanas."),
    "comercio": ("Enero y febrero son meses en los que el que sigue publicando se queda con "
                 "los clientes del que desapareció."),
}
GANCHO["otro"] = GANCHO["comercio"]

RUBROS_ALIAS = {
    "hotel": "turismo", "cabanas": "turismo", "cabañas": "turismo", "alojamiento": "turismo",
    "excursiones": "turismo", "restaurante": "gastronomia", "bar": "gastronomia",
    "heladeria": "gastronomia", "heladería": "gastronomia", "cerveceria": "gastronomia",
    "gastronomía": "gastronomia", "libreria": "educacion", "librería": "educacion",
    "instituto": "educacion", "colegio": "educacion", "uniformes": "educacion",
    "educación": "educacion", "gimnasio": "estetica", "gym": "estetica", "estética": "estetica",
    "peluqueria": "estetica", "peluquería": "estetica",
}


def rubro_normalizado(rubro):
    r = (rubro or "").strip().lower()
    r = RUBROS_ALIAS.get(r, r)
    return r if r in GANCHO else "otro"


def mensajes(lead, cfg):
    saludo = (lead.get("contacto") or "").strip().split(" ")[0] or "¿cómo va?"
    saludo = f"Hola {saludo}!" if saludo != "¿cómo va?" else "Hola, ¿cómo va?"
    negocio = (lead.get("negocio") or "tu negocio").strip()
    pack = cfg["productos"]["pack"]
    gancho = GANCHO[rubro_normalizado(lead.get("rubro"))]
    m1 = (f"{saludo} Soy Jona, hago marketing para negocios de Misiones. {gancho}\n\n"
          f"Por eso armé el {pack['nombre']}: un mes entero de contenido listo para publicar "
          f"(carruseles, historias y guiones de reels con los colores de {negocio}), "
          f"entregado en {pack['entrega_horas_habiles']} h hábiles.\n\n"
          f"¿Te cuento cómo es? Son 2 minutos.")
    m2 = (f"{saludo} ¿Pudiste ver mi mensaje? Te dejo acá qué incluye y el precio, "
          f"así lo mirás tranquilo: {cfg['url_sitio']}")
    m3 = (f"Último mensaje para no llenarte el chat 🙂 Este mes tomo {pack['cupos_por_mes']} "
          f"packs y ya estoy armando la agenda. Si no es el momento, cero drama: "
          f"¿te escribo de nuevo en marzo?")
    return [("Primer mensaje", m1), ("Seguimiento día 3", m2), ("Cierre día 7", m3)]


def leer_leads(path):
    with open(path, encoding="utf-8") as f:
        lector = csv.DictReader(f)
        faltan = [c for c in ("negocio", "telefono") if c not in (lector.fieldnames or [])]
        if faltan:
            raise ValueError(f"{path}: faltan columnas {faltan}")
        return [dict(fila) for fila in lector]


def construir_panel(leads, cfg):
    tarjetas, errores = [], []
    for lead in leads:
        estado = (lead.get("estado") or "nuevo").strip().lower() or "nuevo"
        if estado in CERRADOS:
            continue
        nombre = html.escape(lead.get("negocio") or "(sin nombre)")
        try:
            botones = "".join(
                f'<a class="btn" target="_blank" rel="noopener" href="{html.escape(link(lead["telefono"], texto, cfg["codigo_area_default"]))}">{titulo}</a>'
                f'<details><summary>ver texto</summary><pre>{html.escape(texto)}</pre></details>'
                for titulo, texto in mensajes(lead, cfg))
        except TelefonoInvalido as e:
            errores.append((lead.get("negocio"), str(e)))
            botones = f'<p class="err">Teléfono inválido: {html.escape(str(e))}</p>'
        ig = (lead.get("instagram") or "").strip().lstrip("@")
        ig_html = f' · <a target="_blank" href="https://instagram.com/{html.escape(ig)}">@{html.escape(ig)}</a>' if ig else ""
        tarjetas.append(
            f'<article data-estado="{html.escape(estado)}"><h2>{nombre}</h2>'
            f'<p class="meta">{html.escape(rubro_normalizado(lead.get("rubro")))} · '
            f'{html.escape(lead.get("ciudad") or "")} · estado: <b>{html.escape(estado)}</b>{ig_html}</p>'
            f'<p class="notas">{html.escape(lead.get("notas") or "")}</p>{botones}</article>')
    conteo = Counter((l.get("estado") or "nuevo").strip().lower() or "nuevo" for l in leads)
    resumen = " · ".join(f"{e}: {conteo.get(e, 0)}" for e in ESTADOS)
    pagina = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Panel de prospección</title>
<style>body{{font:16px system-ui,sans-serif;max-width:760px;margin:auto;padding:16px;background:#FBF7F2;color:#1E1A1A}}
article{{background:#fff;border-radius:12px;padding:12px 16px;margin:12px 0;box-shadow:0 1px 3px #0002}}
h2{{margin:.2em 0;font-size:1.1em}}.meta{{color:#666;font-size:.9em;margin:0}}.notas{{font-style:italic}}
.btn{{display:inline-block;background:#7A1F2B;color:#fff;padding:8px 12px;border-radius:8px;text-decoration:none;margin:6px 0}}
pre{{white-space:pre-wrap;background:#f4efe9;padding:8px;border-radius:8px}}.err{{color:#b00020;font-weight:bold}}</style>
</head><body><h1>Panel de prospección</h1><p>{resumen}</p>
<p>Regla: 15 mensajes por día hábil. Después de enviar, actualizá la columna <b>estado</b> en leads.csv y volvé a generar el panel.</p>
{''.join(tarjetas)}</body></html>"""
    return pagina, errores


def main(argv):
    cfg = cargar()
    path = Path(argv[1]) if len(argv) > 1 else RAIZ / "datos" / "leads.csv"
    if not path.exists():
        print(f"No existe {path}. Copiá datos/leads_ejemplo.csv a datos/leads.csv y cargá tus prospectos.")
        return 1
    if cfg["url_sitio"].startswith("COMPLETAR"):
        print("Aviso: url_sitio sin completar en config.json")
    leads = leer_leads(path)
    pagina, errores = construir_panel(leads, cfg)
    salida = RAIZ / "salida" / "panel_outreach.html"
    salida.parent.mkdir(exist_ok=True)
    salida.write_text(pagina, encoding="utf-8")
    print(f"{len(leads)} leads -> {salida}")
    for negocio, err in errores:
        print(f"  ! {negocio}: {err}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
