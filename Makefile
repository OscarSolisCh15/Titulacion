MODULOS = actuaria_tools/tasas.py actuaria_tools/riesgo.py

.PHONY: verificar salidas libro todo limpiar

verificar:
	@for f in $(MODULOS); do python3 -m doctest $$f || exit 1; done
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
