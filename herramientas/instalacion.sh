#!/bin/sh
# Instala actuaria_tools en un entorno limpio y guarda lo que ve el usuario
# antes y despues. Necesita internet para que pip obtenga setuptools.
set -e
RAIZ=$(cd "$(dirname "$0")/.." && pwd)
SALIDA="$RAIZ/salidas/cap07"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/fuente" "$TMP/otra_carpeta" "$SALIDA"
cp -r "$RAIZ/actuaria_tools" "$RAIZ/pyproject.toml" "$TMP/fuente"
cp "$RAIZ/ejemplos/cap07/instalacion/reporte.py" "$TMP/otra_carpeta"
python3 -m venv "$TMP/entorno"
PY="$TMP/entorno/bin/python"
unset PYTHONPATH
cd "$TMP/otra_carpeta"
{ "$PY" reporte.py 2>&1 || true; } | tail -n 1 > "$SALIDA/instalacion_antes.txt"
"$PY" -m pip install -q --disable-pip-version-check "$TMP/fuente"
"$PY" reporte.py > "$SALIDA/instalacion_despues.txt"
"$PY" -m actuaria_tools > /dev/null
echo "Instalacion: correcto"
