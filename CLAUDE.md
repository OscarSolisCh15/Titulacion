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
herramientas/guia.py      Comprueba que la guia de errores este completa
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
| $C_0$, $C_1$ | `C_0`, `C_1` | Capital al inicio y monto al final de un periodo (definición 1.1) |
| $R$ | `R` | Pago periódico |
| $Y^L$ | — | Pago de la aseguradora por pérdida |
| $N$ | `N` | Número de siniestros en el periodo |
| $S$ | `S` | Pago total de la cartera |
| $\lambda$ | `lam` | Media de $N$ (Poisson) |
| $\theta$ | `theta` | Parámetro de escala de la pérdida (capítulo 13); recargo de seguridad (capítulo 4) |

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

## Identidad editorial

Definida por el autor. Aplica a todos los capítulos, incluidos los pendientes.

*Programación en Python para Actuarios* es un texto universitario de carácter
teórico-práctico. Su exposición es deductiva y progresiva: cada concepto se
introduce con una definición precisa, se desarrolla a través de sus propiedades y
después se implementa en Python mediante aplicaciones actuariales.

| Estilo | Presencia | En qué se refleja |
|---|---|---|
| Académico didáctico | 60 % | Explicación después de cada definición; transición natural entre matemáticas y código; lenguaje accesible para primeros semestres |
| Matemático formal | 25 % | Definiciones rigurosas, proposiciones y demostraciones cuando sean pertinentes |
| Técnico computacional | 15 % | Algoritmos, especificación de entradas y salidas, validación, pruebas |

**Registro impersonal.** Ni tuteo ni primera persona del plural: «se define», «se
obtiene», «considérese». Los ejercicios se redactan en infinitivo («Calcular»,
«Implementar»). Sin preguntas retóricas, anécdotas, coloquialismos ni sentencias.

---

## Plantilla de capítulo

Secuencia pedagógica: definición formal → interpretación conceptual → propiedades y
notación → representación en Python → aplicación actuarial → desarrollo del
algoritmo → implementación y resultados → interpretación de resultados →
validación y errores → ejercicios.

Extensión orientativa: 12 a 14 páginas. Las secciones son:

1. **Introducción** sin título: dos párrafos con el problema y el contenido.
2. **Fundamentos de…** Definiciones formales, cada una seguida de su interpretación.
3. **Propiedades y notación.** Tabla de símbolos y proposiciones con demostración.
4. **Secciones de Python**, una por elemento del lenguaje.
5. **Aplicación actuarial. Título.** Ejemplo con tabla de datos, programa, salida e
   interpretación actuarial.
6. **Desarrollo del algoritmo.** Algoritmo numerado y versión mínima, con su
   deficiencia.
7. **Implementación y resultados.** Tabla de especificación, versión con validación
   y versión final importada del `.py`.
8. **Validación y errores frecuentes.** Cuatro o cinco errores, con detección y
   prevención. Al menos uno procedente del material previo en C++.
9. **Síntesis del capítulo.** Tabla concepto de programación ↔ aplicación actuarial, y
   funciones incorporadas a la biblioteca.
10. **Ejercicios.** Cinco: tres de aplicación, uno de reescritura desde C++, uno de
    detección de errores.

Si el tema lo requiere, la aplicación puede preceder a las secciones de Python (como en
el capítulo 2) o haber dos aplicaciones (como en el 11).

Elementos definidos en `preambulo.tex`, numerados por capítulo: entornos `definicion`,
`proposicion` (con `proof`), `algoritmo` y `errorfrecuente`; órdenes `\ejemplo{}` y
`\ejercicio{}`. Sin número: entorno `especificacion` (su última fila es
`\resultado{tipo}{descripción}`), entorno `nota` («Observación») e `\interpretacion`, con
argumento opcional: `\interpretacion[de los resultados]`.

**Guía de errores frecuentes.** Cada error se explica dentro de su capítulo, junto al
concepto que lo produce. La Parte IV (`capitulos/guia_errores.tex`) los reúne según su
manifestación, con los dos apartados del registro: errores de sintaxis y tipos (producen
mensaje) y errores lógicos en cálculos (no lo producen). Al agregar un error:

- Escribir `\begin{errorfrecuente}{Título}\label{err:NN-nombre}`; si viene de C++,
  `\begin{errorfrecuente}[procedente de C++]{Título}...` e incluirlo en la observación
  final de la guía.
- Agregar su fila en la guía: `\sintoma{err:NN-nombre}{lo que se observa}` o
  `\consulta{Error}{err:NN-nombre}`. El número, el título y la página salen de la etiqueta.
- `make verificar` falla si un error no está en la guía exactamente una vez.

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

Definidas por el autor. Valen para los trece capítulos. No las cambies sin preguntar.

- **Clase del documento.** `report`, con partes y capítulos.
- **Registro del texto.** Impersonal, según la identidad editorial.
- **Presentación.** `capitulos/presentacion.tex` expone la identidad editorial, la
  organización de los capítulos y las convenciones.
- **Soluciones.** En un apéndice al final del libro (`capitulos/soluciones.tex`). El
  código de cada una es un programa `ejemplos/capNN/solucion_K.py`.
- **Cajas didácticas.** `tcolorbox` sobrias, con fondo claro y línea lateral, para
  `definicion`, `proposicion`, `nota` y `errorfrecuente`.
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
