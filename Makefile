# Sin cache: evita verificar una version anterior de la biblioteca
export PYTHONDONTWRITEBYTECODE = 1

MODULOS = actuaria_tools/tasas.py actuaria_tools/riesgo.py actuaria_tools/acumulacion.py actuaria_tools/cartera.py

.PHONY: verificar salidas libro todo limpiar

verificar:
	@for f in $(MODULOS) ejemplos/cap*/solucion_*.py; do \
		s=$$(PYTHONPATH=. python3 -m doctest $$f) || { echo "$$s"; exit 1; }; done
	@echo "Doctests: correcto"
	@python3 herramientas/salidas.py --verificar

salidas:
	python3 herramientas/salidas.py

libro:
	pdflatex -interaction=nonstopmode -halt-on-error libro.tex
	pdflatex -interaction=nonstopmode -halt-on-error libro.tex

todo: verificar libro

limpiar:
	rm -f *.aux *.log *.out *.toc capitulos/*.aux
