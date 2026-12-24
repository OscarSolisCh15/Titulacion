"""Comprueba que cada error frecuente de los capitulos este una vez en la guia."""

import re
import sys
from collections import Counter
from pathlib import Path

CAPITULOS = Path(__file__).resolve().parent.parent / "capitulos"

texto = "".join(p.read_text() for p in sorted(CAPITULOS.glob("cap*.tex")))
errores = re.findall(r"\\begin\{errorfrecuente\}(.*)", texto)
etiquetas = [re.search(r"\\label\{(err:[^}]*)\}", e) for e in errores]
if None in etiquetas:
    sys.exit("Sin etiqueta err: " + errores[etiquetas.index(None)])
esperado = Counter(e[1] for e in etiquetas)

guia = (CAPITULOS / "guia_errores.tex").read_text()
filas = Counter(re.findall(r"\\(?:sintoma|consulta\{Error\})\{(err:[^}]*)\}", guia))
if filas != esperado:
    sys.exit(f"Faltan en la guia: {sorted(esperado - filas)}\n"
             f"Sobran o se repiten: {sorted(filas - esperado)}")

cpp = {t[1] for e, t in zip(errores, etiquetas) if e.startswith("[procedente de C++]")}
nota = set(re.findall(r"\\ref\{(err:[^}]*)\}", guia))
if nota != cpp:
    sys.exit(f"Revisar la observacion sobre C++: {sorted(cpp ^ nota)}")
print(f"Guia de errores: correcto ({len(errores)} errores)")
