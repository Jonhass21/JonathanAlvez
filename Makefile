PY ?= python3

.PHONY: test build preflight outreach estado escenarios

test:        ## Corre todos los tests (incluye la web en navegador real)
	$(PY) -m pytest -q tests

build:       ## Regenera temporada/index.html desde config.json
	$(PY) -m herramientas.build_sitio

preflight:   ## Verifica que todo este listo para vender
	$(PY) -m herramientas.preflight

outreach:    ## Genera salida/panel_outreach.html desde datos/leads.csv
	$(PY) -m herramientas.outreach

estado:      ## Avance real contra la meta (datos/ventas.csv)
	$(PY) -m herramientas.modelo estado

escenarios:  ## Escenarios pesimista / base / optimista
	$(PY) -m herramientas.modelo escenarios
