# Pack Temporada: operación

Herramientas para vender y operar el **Pack Temporada** (contenido productizado para negocios de Misiones/NEA) y el **Calendario de Contenidos 2027**.
El plan completo (estrategia, guiones de venta, entrega y plan semanal) está en un Google Doc privado: no se publica acá porque este repo es público.

## Qué hay

| Ruta | Para qué |
|---|---|
| `config.json` | Única fuente de verdad: WhatsApp, precios, links de Mercado Pago, tipo de cambio y meta |
| `temporada/index.html` | Landing de venta (generada; no editar a mano). Con GitHub Pages queda en `/temporada/` |
| `herramientas/plantilla_landing.html` | Plantilla de la landing |
| `herramientas/outreach.py` | `datos/leads.csv` → panel con un botón de WhatsApp por negocio y el mensaje ya escrito |
| `herramientas/wa.py` | Normaliza celulares argentinos (0376 15… → 549376…) para wa.me |
| `herramientas/modelo.py` | Escenarios y avance real contra la meta de USD 1.000 netos |
| `herramientas/fechas.py` | Feriados (Ley 27.399), fechas comerciales y fines de semana largos |
| `herramientas/preflight.py` | Falla mientras falte algo para salir a vender |
| `tests/` | 49 tests, incluida la landing en Chromium (celular y escritorio) |

## Uso

```bash
make test         # todo debe pasar
make build        # después de tocar config.json
make preflight    # "Todo listo para salir a vender" o la lista de lo que falta
cp datos/leads_ejemplo.csv datos/leads.csv   # cargar prospectos reales (no se suben al repo)
make outreach     # abrir salida/panel_outreach.html
make estado       # cargar cobros en datos/ventas.csv (mismas columnas que ventas_ejemplo.csv)
```

Requisitos: Python 3.10+ y pytest. El test de la landing usa Node + Playwright (se saltea si no hay Node).
