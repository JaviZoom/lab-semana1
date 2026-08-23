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

- La URL apunta directamente a `processed.cleveland.data`, un archivo separado por comas que puede leer `pd.read_csv`.
- Como el archivo no contiene nombres de columnas, se añaden manualmente los 14 nombres definidos por UCI: `age`, `sex`, `cp`, `trestbps`, `chol`, `fbs`, `restecg`, `thalach`, `exang`, `oldpeak`, `slope`, `ca`, `thal` y `num`.
- `?` y `-200` se convierten en valores faltantes durante la lectura mediante `na_values`.
- Se reemplazan los infinitos por `NaN` y se eliminan los registros duplicados.
- Las columnas de texto se limpian con `strip` y `lower` para homogeneizar sus valores.
- Las columnas con al menos 80% de nulos se eliminan porque contienen muy poca información útil.
- Los faltantes numéricos se imputan con la mediana, ya que es menos sensible a valores extremos que la media.
- Los faltantes de texto se imputan con la moda, que representa el valor más frecuente.
- Finalmente, se reinicia el índice y se guarda el resultado en `data/limpio.parquet`.