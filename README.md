# Lab Semana 1 - Heart Disease

- Persona A: Javier Zúñiga
- Persona B: Jonatan Buenaño
- Dataset: [Heart Disease - UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/45/heart+disease)
- Tarea: clasificación
- Variable objetivo: num

## Cómo correr

    uv sync
    uv run pytest -q
    uv run python main.py

## Hallazgos

- (A) El dataset de Cleveland tiene 303 registros y 14 columnas. Al revisarlo, encontramos seis valores faltantes, todos representados por `?`: cuatro aparecen en `ca` (1.32%) y dos en `thal` (0.66%). No encontramos valores codificados como `-200` ni como `unknown`. Por eso convertimos los códigos contemplados a `NaN` desde la carga, lo que nos permite contar los faltantes y tratarlos después durante la limpieza. Como el porcentaje es bajo, decidimos imputarlos en lugar de eliminar filas completas.

- (B) Al comparar las categorías de la variable num, se observan diferencias en varias variables numéricas. Esto puede indicar que existen patrones relacionados con la presencia de enfermedad cardíaca.

- (A+B) En el gráfico y en la recta de mínimos cuadrados que generamos en main.py se observa una tendencia ligeramente positiva entre la edad y el colesterol. La pendiente es de aproximadamente 1.2, lo que indica que, en este dataset, el colesterol tiende a aumentar cerca de 1.2 unidades por cada año adicional de edad. Esta es una relación descriptiva de los datos y no significa necesariamente que la edad sea la causa directa del aumento del colesterol.

## Pregunta de investigación 1:

¿por qué uv sync puede reconstruir el entorno aunque .venv/ no esté versionado en el repositorio? ¿Qué archivo se
lo permite y qué guarda exactamente ese archivo? Dos líneas bastan

  - uv sync puede reconstruir el entorno aunque .venv no esté versionado porque uv.lock registra las versiones exactas y las fuentes de las dependencias. pyproject.toml declara las dependencias del proyecto y uv.lock fija la resolución reproducible.

## Pregunta de investigación 2:

¿qué diferencia hay entre correr pytest a secas y uv run pytest? Pista: tiene que ver con cuál Python y cuál entorno terminan ejecutando las pruebas, y con qué pasa si alguien no activó el entorno virtual

   - La diferencia depende del entorno desde el que se ejecuta el comando. pytest a secas busca el ejecutable en el PATH: si el entorno virtual está activado, usa sus dependencias; si no, puede usar una instalación global, otra versión de Python o no encontrar el comando. En cambio, uv run pytest ejecuta las pruebas dentro del entorno del proyecto y con las dependencias declaradas, aunque el entorno virtual no haya sido activado. Por eso uv run hace la ejecución más reproducible entre usuarios.

## Decisiones de limpieza

- Usamos la URL directa de processed.cleveland.data, ya que es el archivo que contiene los datos y está separado por comas, por lo que pandas puede leerlo directamente con pd.read_csv.
- Como el archivo no incluye una fila de encabezados, añadimos manualmente los 14 nombres de columnas proporcionados por UCI: age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal y num.
- Durante la lectura, indicamos que `?`, `-200` y `unknown` representan datos faltantes. En este archivo solo aparece `?`, concretamente en `ca`, que es una variable entera, y `thal`, que es una variable categórica. Pandas convierte esos códigos automáticamente en `NaN`.
- Antes de tratar los faltantes, reemplazamos los valores infinitos por NaN y eliminamos los registros duplicados.
- En caso de encontrar columnas de texto, quitamos los espacios sobrantes y convertimos los valores a minúsculas para mantener un formato uniforme.
- Si alguna columna tiene al menos un 80% de valores faltantes, la eliminamos porque conservarla aportaría muy poca información al análisis. En este dataset `ca` tiene 1.32% y `thal` 0.66%, por lo que ninguna columna alcanza ese límite.
- Para los faltantes de las columnas numéricas usamos la mediana, porque no se ve tan afectada por valores extremos como la media. Esto se aplica a `ca`.
- Para los faltantes de variables categóricas usamos la moda, es decir, el valor que aparece con mayor frecuencia. Esto se aplica a `thal`.
- Al final reiniciamos el índice y guardamos los datos limpios en data/limpio.parquet.