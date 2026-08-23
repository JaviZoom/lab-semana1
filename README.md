# Lab Semana 1 - Heart Disease

- Persona A: Javier Zúñiga
- Persona B: Jonatan Buenaño
- Dataset: [Heart Disease - UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/45/heart+disease)
- Tarea: clasificación
- Variable objetivo: `num`

## Cómo correr

```text
uv sync
uv run pytest -q
uv run python src/carga.py
```

## Hallazgos
- (A) El dataset de Cleveland tiene 303 registros y 14 columnas. Al revisarlo, encontramos que el principal problema de calidad está en algunos valores faltantes, representados por ?, en las columnas ca y thal. Por eso los convertimos a NaN desde la carga, lo que nos permite contarlos y tratarlos después durante la limpieza. Como son pocos casos en comparación con el total de registros, decidimos imputar esos valores en lugar de eliminar filas completas.

## Pregunta de investigación 1:

¿por qué uv sync puede reconstruir el entorno aunque .venv/ no esté versionado en el repositorio? ¿Qué archivo se
lo permite y qué guarda exactamente ese archivo? Dos líneas bastan

  - uv sync puede reconstruir el entorno aunque .venv no esté versionado porque uv.lock registra las versiones exactas y las fuentes de las dependencias. pyproject.toml declara las dependencias del proyecto y uv.lock fija la resolución reproducible.

## Decisiones de limpieza

- Usamos la URL directa de processed.cleveland.data, ya que es el archivo que contiene los datos y está separado por comas, por lo que pandas puede leerlo directamente con pd.read_csv.
- Como el archivo no incluye una fila de encabezados, añadimos manualmente los 14 nombres de columnas proporcionados por UCI: age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal y num.
- Durante la lectura, indicamos que el símbolo ? representa un dato faltante. De esta forma, pandas lo convierte automáticamente en NaN y luego podemos identificar esos valores en las columnas ca y thal.
- Antes de tratar los faltantes, reemplazamos los valores infinitos por NaN y eliminamos los registros duplicados.
- En caso de encontrar columnas de texto, quitamos los espacios sobrantes y convertimos los valores a minúsculas para mantener un formato uniforme.
- Si alguna columna tiene al menos un 80% de valores faltantes, la eliminamos porque conservarla aportaría muy poca información al análisis.
- Para los faltantes de las columnas numéricas usamos la mediana, porque no se ve tan afectada por valores extremos como la media.
- Si hubiera faltantes en columnas de texto, los completaríamos con la moda, es decir, con el valor que aparece con mayor frecuencia.
- Al final reiniciamos el índice y guardamos los datos limpios en data/limpio.parquet.