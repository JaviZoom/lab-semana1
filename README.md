# Lab Semana 1 - <nombre del dataset>
 - Persona A: <Javier Zúñiga>- Persona B: <Jonatan Buenaño>- Dataset: <link>- Tarea: <regresion | clasificacion>   Variable objetivo: <columna>
 
## Como correr
 
    uv sync
    uv run python -m pytest -q
    uv run python main.py
 
## Hallazgos

-(B) Al comparar las categorías de la variable num, se observan diferencias en varias variables numéricas. Esto puede indicar que existen patrones relacionados con la presencia de enfermedad cardíaca.


## Pregunta de investigación 1

¿qué diferencia hay entre correr pytest a secas y uv run pytest? Pista: tiene que ver con cuál Python y cuál entorno terminan ejecutando las pruebas, y con qué pasa si alguien no activó el entorno virtual


La diferencia depende del entorno desde el que se ejecuta el comando. pytest a secas busca el ejecutable en el PATH: si el entorno virtual está activado, usa sus dependencias; si no, puede usar una instalación global, otra versión de Python o no encontrar el comando. En cambio, uv run pytest ejecuta las pruebas dentro del entorno del proyecto y con las dependencias declaradas, aunque el entorno virtual no haya sido activado. Por eso uv run hace la ejecución más reproducible entre usuarios.

## Decisiones de limpieza