import numpy as np
import pandas as pd

NOMBRES_COLUMNAS = [
    "age", "sex", "cp", "trestbps", "chol", "fbs", "restecg",
    "thalach", "exang", "oldpeak", "slope", "ca", "thal", "num"
]
VALORES_FALTANTES = ["?", -200, "unknown"]
COLUMNAS_CATEGORICAS = ["sex", "cp", "fbs", "restecg", "exang", "slope", "thal"]


def cargar(url, na_values=None):
    return pd.read_csv(
    url,
    names=NOMBRES_COLUMNAS,
    header=None,
        na_values=na_values,
        dtype={columna: "string" for columna in COLUMNAS_CATEGORICAS}
    )


def reporte_nulos(df):
    reporte = pd.DataFrame({
        "nulos": df.isna().sum(),
        "porcentaje": df.isna().mean() * 100
    })

    return reporte.sort_values("porcentaje", ascending=False)


def limpiar(df):
    df = df.replace([np.inf, -np.inf], np.nan)
    df = df.drop_duplicates()

    # Limpiar columnas de texto
    columnas_texto = df.select_dtypes(include="str").columns

    for columna in columnas_texto:
        df[columna] = df[columna].str.strip().str.lower()

    # Tratar faltantes columna por columna
    for columna in df.columns:
        porcentaje_nulos = df[columna].isna().mean()

        if porcentaje_nulos >= 0.80:
            df = df.drop(columns=[columna])

        elif porcentaje_nulos > 0:
            if pd.api.types.is_numeric_dtype(df[columna]):
                df[columna] = df[columna].fillna(df[columna].median())
            else:
                moda = df[columna].mode()

                if not moda.empty:
                    df[columna] = df[columna].fillna(moda.iloc[0])

    return df.reset_index(drop=True)


def guardar(df, ruta):
    df.to_parquet(ruta, index=False)

if __name__ == "__main__":
    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data"

    df = cargar(
        url,
        na_values=VALORES_FALTANTES
    )

    print("Reporte de nulos antes de limpiar:")
    print(reporte_nulos(df))

    df_limpio = limpiar(df)

    guardar(df_limpio, "data/limpio.parquet")