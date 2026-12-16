# Serie Ciencia de Datos

Código, datos y cuadernos de la serie de libros de ciencia de datos en español de
**José Fernando Meza**.

Los libros se venden por separado. Este repositorio contiene el material de prácticas:
el código de cada capítulo, listo para ejecutarse, y los conjuntos de datos que usan
los ejemplos.

## Tomo 1 — Introducción al Data Science y Programación con Python

Un cuaderno por capítulo. Se abren en Google Colab con un clic, sin instalar nada.

| Capítulo | Título | |
|---|---|---|
| 1 | ¿Qué es la ciencia de datos? Panorama, evolución y roles | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro1/notebooks/Cap01.ipynb) |
| 2 | Los pasos de un proyecto de datos: el método CRISP-DM y ejemplos del mundo real | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro1/notebooks/Cap02.ipynb) |
| 3 | Entorno de trabajo: Python, Google Colab y primeros pasos | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro1/notebooks/Cap03.ipynb) |
| 4 | Operadores, expresiones y lógica de control | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro1/notebooks/Cap04.ipynb) |
| 5 | Estructuras de control: bucles y flujo avanzado | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro1/notebooks/Cap05.ipynb) |
| 6 | Estructuras de datos: listas, tuplas, conjuntos y diccionarios | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro1/notebooks/Cap06.ipynb) |
| 7 | Funciones, manejo de errores y módulos | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro1/notebooks/Cap07.ipynb) |
| 8 | Taller integrador: Python aplicado a la ciencia de datos | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro1/notebooks/Cap08.ipynb) |

Cada cuaderno trae el código del capítulo y, al final, las soluciones de sus ejercicios
(34 en todo el tomo). Los capítulos 1 y 2 son conceptuales y no contienen código
ejecutable; sus cuadernos existen para mantener la correspondencia con el libro.

Ejecute las celdas en orden: algunas dependen de variables definidas antes. Las celdas
que usan `input()` esperan que usted escriba un valor. Las salidas que publica el libro
aparecen como texto, con el rótulo «Salida en el libro», debajo de cada celda.

Los datos del tomo están en `libro1/datos/`. El cuaderno del capítulo 8 los descarga
directamente de GitHub; no hace falta hacer nada antes.

| Archivo | Dónde se usa |
|---|---|
| `pedidos_tienda.csv` | Capítulo 8 (taller integrador) y ejercicios Ex-L1-C8-01 a Ex-L1-C8-03. |
| `generar_pedidos_tienda.py` | Lo genera. Semilla fija `20261125`. |

## Tomo 2 — Herramientas Python para Data Science: NumPy, Pandas y Visualización

Un cuaderno por capítulo, con las soluciones de los ejercicios de ese capítulo (43 en todo el tomo). Se abren en Google Colab con un clic, sin instalar nada en su ordenador.

| Capítulo | Título | |
|---|---|---|
| 1 | NumPy I: hacer cuentas con muchos datos a la vez | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro2/notebooks/Cap01.ipynb) |
| 2 | NumPy II: resumir, filtrar y comparar datos | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro2/notebooks/Cap02.ipynb) |
| 3 | Pandas I: tablas de datos, carga y selección | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro2/notebooks/Cap03.ipynb) |
| 4 | Pandas II: limpiar, transformar, agrupar y combinar | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro2/notebooks/Cap04.ipynb) |
| 5 | Visualización: ver los datos con Matplotlib y Seaborn | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro2/notebooks/Cap05.ipynb) |
| 6 | Revisar datos de principio a fin: método, herramientas y criterio | [Abrir en Colab](https://colab.research.google.com/github/josefer76/serie-ciencia-de-datos/blob/main/libro2/notebooks/Cap06.ipynb) |

La primera celda de los cuadernos de los capítulos 3 a 6 instala pandas 2.2.3 (y, en el capítulo 6, también fg-data-profiling 4.20.0), las versiones con las que se verificó el libro. Ejecútela antes que las demás.

Ejecute las celdas en orden: algunas dependen de variables definidas antes. Las salidas que publica el libro aparecen como texto, con el rótulo «Salida en el libro», debajo del código que las produce. Las soluciones de cada capítulo empiezan con una celda de preparación («Antes de empezar»): ejecútela primero.

Los datos del tomo están en `libro2/datos/`. Los cuadernos los leen directamente de GitHub; no hace falta descargarlos. Son datos sintéticos: la tienda de Doña Marta no existe, y los programas generadores, con semilla fija, reproducen exactamente los mismos archivos.

| Archivo | Dónde se usa |
|---|---|
| `pedidos_tienda_2.csv` | Capítulos 3 a 6 (desde la sección 3.4) y sus soluciones. |
| `clientes_tienda_2.csv` | Secciones 3.4, 4.7, 6.2 y 6.3; preparación de los capítulos 5 y 6; ejercicios Ex-L2-C3-04, Ex-L2-C4-07, Ex-L2-C6-01 y Ex-L2-C6-02. |
| `productos_tienda_2.csv` | Sección 4.1; preparación de los capítulos 5 y 6. |
| `generar_datos_tienda_2.py` | Genera los tres archivos anteriores. Semilla fija `20261130`. |
| `pedidos_app_domicilios.csv` | Sección 6.5 (taller integrador) y ejercicio Ex-L2-C6-03. |
| `generar_datos_app_domicilios.py` | Lo genera. Semilla fija `20261130`. |
| `anscombe.csv` | Sección 5.7 (cuarteto de Anscombe) y ejercicio Ex-L2-C5-07. |
| `anscombe_crear.py` | Lo crea a partir de los valores publicados por Anscombe (1973). |

Para trabajar en su propio equipo, use Python 3.13 y ejecute `pip install -r libro2/requirements.txt`: el archivo fija las versiones exactas del libro. Para abrir los cuadernos necesitará además Jupyter. `libro2/entorno_verificacion_2026-12-16.txt` es el registro completo del entorno con el que se verificaron los cuadernos.

## Datos

`datos/` contiene los generadores del conjunto de datos que recorre toda la serie y el
archivo ya generado.

| Archivo | Qué es |
|---|---|
| `pedidos.csv` | Conjunto de datos troncal de la serie. |
| `generar_pedidos.py` | Lo genera. Semilla fija `20260809`. |
| `generar_corpus.py` | Corpus de idiomas usado en los tomos 1 y 2. |
| `corpus_ampliado.py` | Ampliación del corpus para el tomo 3. |

Las semillas están fijadas: ejecutar los generadores reproduce exactamente las mismas
cifras que aparecen publicadas en los libros.

## Licencia

El **código** de este repositorio se publica bajo licencia MIT (véase `LICENSE`): puede
usarlo, modificarlo y reutilizarlo, incluso con fines comerciales, conservando el aviso
de autoría.

El **texto de los libros** no está cubierto por esa licencia y conserva todos los
derechos reservados.
