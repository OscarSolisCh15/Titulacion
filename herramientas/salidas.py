"""Ejecuta los programas de ejemplos/ y guarda lo que imprimen en salidas/.

    python3 herramientas/salidas.py              genera las salidas
    python3 herramientas/salidas.py --verificar  comprueba que estan al dia

Los programas llamados error_*.py pueden fallar a proposito. En ese caso
se conserva solo la ultima linea del mensaje de error.
"""

import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def ejecutar(programa):
    r = subprocess.run(
        [sys.executable, str(programa)],
        cwd=RAIZ, capture_output=True, text=True,
        env={**os.environ, "PYTHONPATH": str(RAIZ)},
    )
    texto = r.stdout
    if r.returncode != 0:
        if not programa.name.startswith("error_"):
            sys.exit(f"Fallo {programa.name}:\n{r.stderr}")
        texto += r.stderr.strip().splitlines()[-1] + "\n"
    return texto.replace(f"{RAIZ}/", "")


def main():
    verificar = "--verificar" in sys.argv
    atrasadas = []
    programas = sorted((RAIZ / "ejemplos").glob("cap*/*.py"))
    with ThreadPoolExecutor(os.cpu_count()) as grupo:
        textos = list(grupo.map(ejecutar, programas))
    for programa, texto in zip(programas, textos):
        destino = RAIZ / "salidas" / programa.parent.name / (programa.stem + ".txt")
        if verificar:
            if not destino.exists() or destino.read_text() != texto:
                atrasadas.append(str(destino.relative_to(RAIZ)))
        else:
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(texto)
    if atrasadas:
        sys.exit("Salidas desactualizadas (corre make salidas):\n" + "\n".join(atrasadas))
    print(f"{len(programas)} programas de ejemplo: correcto")


main()
