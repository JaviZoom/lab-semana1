import matplotlib.pyplot as plt

from src.analisis import recta_minimos_cuadrados, resumen_por_grupo, top_k
from src.carga import VALORES_FALTANTES, cargar, limpiar, reporte_nulos

URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data"


def main():
    df_crudo = cargar(URL, na_values=VALORES_FALTANTES)

    print("Reporte de nulos del dataset crudo:")
    print(reporte_nulos(df_crudo))

    df_limpio = limpiar(df_crudo)

    print("\nResumen por grupo de num:")
    print(resumen_por_grupo(df_limpio, "num", ["age", "chol", "thalach"]))

    print("\nCinco valores más altos de colesterol:")
    print(top_k(df_limpio, "chol", 5))

    x = df_limpio["age"].to_numpy()
    y = df_limpio["chol"].to_numpy()
    pendiente, intercepto = recta_minimos_cuadrados(x, y)

    print("\nRecta de mínimos cuadrados entre age y chol:")
    print(f"Pendiente: {pendiente}")
    print(f"Intercepto: {intercepto}")

    plt.figure(figsize=(8, 5))
    plt.scatter(x, y, alpha=0.7, label="Datos")
    plt.plot(x, pendiente * x + intercepto, color="red", label="Recta ajustada")
    plt.xlabel("Edad")
    plt.ylabel("Colesterol")
    plt.title("Relación entre edad y colesterol")
    plt.legend()
    plt.tight_layout()
    plt.savefig("figura.png")
    plt.close()


if __name__ == "__main__":
    main()
