# Diseño Avanzado de Algoritmos — Actividad 1 (LCS)

Implementación y comparativa empírica de tres algoritmos para calcular la Subsecuencia Común Más Larga (LCS) en Python:

* **Versión A:** Recursiva directa (sin memorización).
* **Versión B:** Divide y conquista mediante el algoritmo de Hirschberg.
* **Versión C:** Programación dinámica tabular (*bottom-up*).

## Estructura de archivos

* `LCS.py`: Código fuente con las tres implementaciones, pruebas unitarias y benchmark automático.
* `resultados.csv`: Métricas de tiempo de CPU (ms) y pico de memoria RAM (KB) exportadas tras la ejecución.
* `experimentos.ipynb`: Cuaderno de Jupyter utilizado para generar las gráficas comparativas.
* `graficas_lcs.png`: Gráficas de tiempo y memoria incluidas en la memoria.

## Ejecución en un único comando

Requiere Python 3.10 o superior (solo utiliza la librería estándar):

```bash
python LCS.py
