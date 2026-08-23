import numpy as np
import pandas as pd
import pytest

from src.carga import cargar, limpiar, reporte_nulos


def test_cargar_reconoce_valores_faltantes(tmp_path):
    archivo = tmp_path / "datos.csv"

    fila = "63,1,1,145,233,1,2,150,0,2.3,3,?,6,0"

    archivo.write_text(fila + "\n")

    resultado = cargar(
        archivo,
        na_values=["?"]
    )

    assert pd.isna(resultado.loc[0, "ca"])


def test_reporte_nulos_calcula_cantidad_y_porcentaje():
    df = pd.DataFrame({
        "edad": [20, 30, np.nan, 40],
        "colesterol": [200, 220, 240, 250]
    })

    resultado = reporte_nulos(df)

    assert resultado.loc["edad", "nulos"] == 1
    assert resultado.loc["edad", "porcentaje"] == pytest.approx(25.0)
    assert resultado.loc["colesterol", "nulos"] == 0


def test_limpiar_elimina_duplicados():
    df = pd.DataFrame({
        "edad": [20, 20, 30],
        "colesterol": [200, 200, 250]
    })

    resultado = limpiar(df)

    assert len(resultado) == 2


def test_limpiar_normaliza_texto():
    df = pd.DataFrame({
        "nombre": ["  JUAN ", "MARIA  "]
    })

    resultado = limpiar(df)

    assert resultado["nombre"].tolist() == ["juan", "maria"]


def test_limpiar_imputa_nulos_numericos():
    df = pd.DataFrame({
        "edad": [10.0, 20.0, np.nan, 30.0]
    })

    resultado = limpiar(df)

    assert resultado["edad"].isna().sum() == 0
    assert resultado["edad"].iloc[2] == pytest.approx(20.0)


def test_limpiar_elimina_inf_y_nulos_numericos():
    df = pd.DataFrame({
        "edad": [20.0, np.inf, 30.0, np.nan]
    })

    resultado = limpiar(df)

    assert not np.isinf(resultado["edad"]).any()
    assert not resultado["edad"].isna().any()