
# generar_anomalias.py
# Genera 10 ventanas de anomalias sinteticas para probar el autoencoder.

import os
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ENTRADA = os.path.join(BASE_DIR, "datos", "datos_limpios.csv")
SALIDA = os.path.join(BASE_DIR, "datos", "anomalias.csv")

if not os.path.exists(ENTRADA):
    raise FileNotFoundError("No se encontro datos/datos_limpios.csv")

datos = pd.read_csv(ENTRADA)

columnas = ["ventana", "t", "valor_corregido"]

for columna in columnas:
    if columna not in datos.columns:
        raise ValueError(f"Falta la columna: {columna}")

np.random.seed(42)

ventanas = list(datos.groupby("ventana"))

if not ventanas:
    raise ValueError("No hay ventanas en datos_limpios.csv")

desviacion = datos["valor_corregido"].std()

filas = []

for i in range(10):
    numero, grupo = ventanas[i % len(ventanas)]

    grupo = grupo.sort_values("t")

    valores = grupo["valor_corregido"].to_numpy(dtype=float)
    tiempos = grupo["t"].to_numpy(dtype=float)

    media = np.mean(valores)
    factor = 3.0 + (i % 3)

    valores_anomalos = (
        media
        + (valores - media) * factor
        + desviacion * (4 + i % 3)
    )

    for tiempo, valor in zip(tiempos, valores_anomalos):
        filas.append({
            "ventana": i + 1,
            "t": tiempo,
            "valor_corregido": valor,
            "etiqueta": "anomalia_sintetica"
        })

resultado = pd.DataFrame(filas)

os.makedirs(os.path.dirname(SALIDA), exist_ok=True)
resultado.to_csv(SALIDA, index=False)

print("\nANOMALIAS GENERADAS CORRECTAMENTE")
print("Ventanas:", 10)
print("Muestras:", len(resultado))
print("Archivo:", SALIDA)
