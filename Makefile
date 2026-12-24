# Sin cache: evita verificar una version anterior de la biblioteca
export PYTHONDONTWRITEBYTECODE = 1

MODULOS = actuaria_tools/tasas.py actuaria_tools/riesgo.py actuaria_tools/acumulacion.py actuaria_tools/cartera.py actuaria_tools/flujos.py actuaria_tools/simulacion.py actuaria_tools/verificacion.py

.PHONY: verificar salidas instalacion libro todo limpiar

verificar:
	@printf '%s\n' $(MODULOS) ejemplos/cap*/solucion_*.py | PYTHONPATH=. xargs -P 4 -I{} \
		sh -c 's=$$(python3 -m doctest {}) || { echo "$$s"; exit 1; }'
	@echo "Doctests: correcto"
	@python3 herramientas/salidas.py --verificar
	@python3 herramientas/guia.py

salidas:
	python3 herramientas/salidas.py

instalacion:
	sh herramientas/instalacion.sh

libro:
	pdflatex -interaction=nonstopmode -halt-on-error libro.tex
	pdflatex -interaction=nonstopmode -halt-on-error libro.tex

todo: verificar libro

limpiar:
	rm -f *.aux *.log *.out *.toc capitulos/*.aux
