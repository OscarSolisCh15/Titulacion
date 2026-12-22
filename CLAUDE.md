# Programación en Python para Actuarios

Material didáctico para la asignatura **Programación I**, Licenciatura en Actuaría,
Facultad de Ciencias, UNAM.

Proyecto de titulación por **Actividad de Apoyo a la Docencia** (Art. 10 del
Reglamento de Titulación, FC-UNAM).

- Autor: Oscar Roberto Solís Chávez
- Tutor: Act. Roberto Rosas Espinosa
- Entregables comprometidos en el registro: texto base didáctico, banco de
  ejercicios, biblioteca `actuaria_tools`, guía de errores frecuentes y
  material de apoyo docente.

---

## Idioma

- El texto del libro se escribe en **español de México**.
- Los nombres de archivos, variables, funciones y módulos van **sin acentos ni ñ**.
- Los comentarios dentro del código van en español, también sin acentos (evita
  problemas de codificación al compilar con `listings`).
- La salida que imprimen los programas de ejemplo va sin acentos, por la misma razón.

---

## Estructura del proyecto

```
libro.tex                 Documento maestro: portada, indice, \input de capitulos
preambulo.tex             Estilo, paquetes, cajas didacticas, estilo de listings
capitulos/                Un archivo .tex por capitulo
actuaria_tools/           Biblioteca Python que el libro construye
  __init__.py
  tasas.py                Capitulo 1
  riesgo.py               Capitulo 2
  acumulacion.py          Capitulos 3 y 4
  cartera.py              Capitulo 5
  flujos.py               Capitulo 11
  simulacion.py           Capitulo 13
  verificacion.py         Capitulo 7
  __main__.py             Capitulo 7: python -m actuaria_tools
pyproject.toml            Hace instalable la biblioteca (capitulo 7)
ejemplos/capNN/           Programas de ejemplo que el libro muestra
salidas/capNN/            Lo que imprime cada ejemplo. Se genera, no se edita
herramientas/salidas.py   Ejecuta los ejemplos y genera o comprueba salidas/
herramientas/instalacion.sh  Prueba la instalacion en un entorno limpio
datos/                    Tablas de mortalidad y archivos de ejemplo
Makefile                  make verificar | make salidas | make libro | make todo
```

Un capítulo nunca se escribe dentro de `libro.tex`. Siempre en su propio archivo
bajo `capitulos/`, incorporado con `\input`.

---

## Reglas inviolables

Estas cinco reglas no se negocian. Si una instrucción mía parece contradecir
alguna, pregunta antes de actuar.

1. **Ningún resultado numérico se escribe a mano.** Toda cifra que aparezca en el
   libro debe provenir de ejecutar el código. Si no la puedes ejecutar, no la
   escribas: dilo.

2. **Todas las funciones de `actuaria_tools` llevan doctests.** Los ejemplos de la
   documentación son ejecutables y se verifican con `make verificar`. Esa
   verificación debe pasar antes de compilar.

3. **El código del libro se importa, no se copia.** Usa
   `\lstinputlisting[firstline=N, lastline=M]{actuaria_tools/archivo.py}`.
   Nunca transcribas el cuerpo de una función dentro del `.tex`: se desincroniza.
   Fragmentos didácticos cortos (versiones mínimas, ejemplos de error) sí van
   escritos directo en `lstlisting`.

4. **Los parámetros conservan el símbolo matemático original.** Si la fórmula dice
   $i$, el parámetro se llama `i`. Si dice $x$ para la edad, se llama `x`.
   Esto se aparta de la convención general de Python a propósito, y está
   justificado en el texto. No lo "corrijas" a nombres descriptivos.

5. **Notación actuarial internacional (SOA).** La de Bowers et al.,
   *Actuarial Mathematics*, y Klugman et al., *Loss Models*. No inventes notación
   ni la adaptes "para que se entienda mejor".

---

## Notación de referencia

| Símbolo | Parámetro | Significado |
|---|---|---|
| $i$ | `i` | Tasa efectiva anual |
| $i^{(m)}$ | `i_m` | Tasa nominal convertible $m$ veces al año |
| $d$ | `d` | Tasa de descuento efectiva anual (módulo `tasas`) |
| $\delta$ | `delta` | Fuerza de interés |
| $v$ | `v` | Factor de descuento |
| $x$ | `x` | Edad del asegurado |
| $X$ | `X` | Monto de la pérdida |
| $d$ | `d` | Deducible (módulo `riesgo`) |
| $u$ | `u` | Pérdida máxima cubierta |
| $P$ | `P` | Prima |
| $n$ | `n` | Plazo en periodos |
| $C$ | `C` | Capital inicial |
| $R$ | `R` | Pago periódico |

**Colisión conocida:** `d` significa tasa de descuento en `tasas.py` y deducible
en `riesgo.py`. Es una colisión real de la literatura actuarial. No se resuelve
renombrando; se resuelve manteniendo los módulos separados y documentándola.
Ya está explicada en el capítulo 2.

Las tasas se expresan **siempre en forma decimal**: 36 % se escribe `0.36`.
La conversión a porcentaje ocurre solo al imprimir.

---

## Fuentes de datos

- Tablas de mortalidad: **CNSF 2000-I** (vida individual). CNSF 2000-G queda como
  comparativo opcional.
- Los archivos de datos viven en `datos/` y se versionan con el proyecto.

---

## Flujo de trabajo

```bash
make verificar    # corre los doctests y comprueba que salidas/ este al dia.
                  # Debe pasar antes de compilar.
make salidas      # regenera salidas/ tras cambiar un ejemplo o la biblioteca
make instalacion  # instala la biblioteca en un entorno temporal y guarda la salida.
                  # Necesita internet; no forma parte de make verificar
make libro        # compila libro.pdf (dos pasadas, sin shell-escape)
make todo         # verificar + libro
make limpiar      # borra .aux .log .out .toc
```

El preámbulo usa `listings`, **no** `minted`. Es deliberado: `minted` exige
`-shell-escape`, que complica Overleaf y TeXstudio. No lo cambies.

---

## Plantilla de capítulo

Cada capítulo sigue este orden. Extensión objetivo: 9 a 12 páginas.

1. **Apertura.** Una pregunta o situación concreta del oficio actuarial que el
   capítulo resuelve. Nunca empezar con definiciones.
2. **Puente conceptual.** Por qué el concepto matemático necesita representación
   computacional.
3. **Notación.** Símbolos del capítulo, con la identidad o definición central.
4. **Contenido de programación.** El tema de Python, con ejemplos actuariales
   desde la primera línea.
5. **De la fórmula a la función.** Construcción incremental: versión mínima →
   versión con validación → versión final importada del `.py`.
6. **Errores frecuentes.** Tres o cuatro errores reales observados en el aula.
   Al menos uno tomado del material previo en C++.
7. **Ejercicios.** Cinco: tres de aplicación, uno de reescritura desde C++, uno de
   detección de errores.
8. **Cierre.** Tabla concepto de programación ↔ aplicación actuarial, y lista de
   funciones añadidas a la biblioteca.

**La guía de errores frecuentes no es un apéndice separado.** Vive dentro de cada
capítulo, junto al concepto que la produce. Al final del libro va un índice
cruzado de dos páginas que cumple con lo comprometido en el registro.

---

## Material de referencia

- `Doc_Tit.pdf` — proyecto registrado y aprobado. El índice tentativo de 13
  capítulos y los objetivos específicos salen de ahí. Es el contrato con el
  Comité Académico de Titulación.
- `Draft_1.tex` — libro previo en C++ (servicio social). Referencia de tono,
  estructura y estilo. Su contenido no se traduce línea por línea.
- `Compendio_Programacion_C__.pdf` — 24 ejercicios en C++. Nueve tienen
  conversión actuarial directa y están mapeados a capítulos específicos.

---

## Decisiones de formato

Definidas por el autor y aplicadas desde el capítulo 1. Valen para los trece
capítulos. No las cambies sin preguntar.

- **Clase del documento.** `report`, con partes y capítulos.
- **Registro del texto.** Cercano al estudiante: se le habla de tú, sin perder
  rigor matemático. No se sigue el tono formal de `Draft_1.tex`.
- **Cierre de capítulo.** Tabla resumen (concepto de programación ↔ aplicación
  actuarial) y lista de funciones añadidas a la biblioteca. No se usa la lista de
  "Objetivos de aprendizaje".
- **Soluciones.** En un apéndice al final del libro (`capitulos/soluciones.tex`). El
  código de cada una es un programa `ejemplos/capNN/solucion_K.py`.
- **Cajas didácticas.** `tcolorbox` sobrias, con fondo claro y línea lateral. Solo
  tres tipos, definidos en `preambulo.tex`: `definicion`, `nota` y `errorfrecuente`.
- **Tipografía.** Latin Modern con serifas para texto y fórmulas.
- **Paleta.** Azul y oro de la portada de registro: `1E325A` (azul), `34568B`
  (azul medio), `BD9423` (oro) y `F5F5F5` (fondo).

---

## Qué no hacer

- No inventes cifras, tablas de mortalidad ni resultados de ejecución.
- No cambies la notación ni los nombres de parámetros sin preguntar.
- No reescribas `preambulo.tex` completo para "mejorarlo". Edita lo puntual.
- No agregues dependencias de LaTeX que no existan en Overleaf.
- No marques un capítulo como terminado si `make verificar` falla.
- No cambies el título registrado del proyecto sin consultarlo con el tutor.
