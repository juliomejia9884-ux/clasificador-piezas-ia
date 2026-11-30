
# autoencoder.py - Detector de anomalias por error de reconstruccion

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPRegressor
from sklearn.model_selection import train_test_split

# ==========================================
# RUTAS DEL PROYECTO
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

CARPETA_DATOS = os.path.join(BASE_DIR, "datos")
CARPETA_FIGURAS = os.path.join(BASE_DIR, "figuras")

ARCHIVO_FEATURES = os.path.join(
    CARPETA_DATOS, "features.csv"
)

ARCHIVO_ANOMALIAS = os.path.join(
    CARPETA_DATOS, "anomalias.csv"
)

os.makedirs(CARPETA_FIGURAS, exist_ok=True)

# ==========================================
# 1. CARGAR PIEZAS NORMALES
# ==========================================

features = pd.read_csv(ARCHIVO_FEATURES)

X = features.drop(
    columns=["ventana", "etiqueta"]
)

# ==========================================
# 2. SEPARAR ENTRENAMIENTO Y VALIDACION
# ==========================================

X_train, X_val = train_test_split(
    X,
    test_size=0.3,
    random_state=42
)

# ==========================================
# 3. ESCALAR LOS DATOS
# ==========================================

escalador = StandardScaler()

X_train_esc = escalador.fit_transform(X_train)
X_val_esc = escalador.transform(X_val)

# ==========================================
# 4. ENTRENAR AUTOENCODER
# ==========================================

autoencoder = MLPRegressor(
    hidden_layer_sizes=(4, 2, 4),
    activation="relu",
    max_iter=5000,
    random_state=42
)

autoencoder.fit(
    X_train_esc,
    X_train_esc
)

# ==========================================
# 5. ERROR DE RECONSTRUCCION
# ==========================================

def error_reconstruccion(X_esc):

    reconstruido = autoencoder.predict(X_esc)

    return np.mean(
        (X_esc - reconstruido) ** 2,
        axis=1
    )


errores_normales = error_reconstruccion(
    X_val_esc
)

UMBRAL = np.percentile(
    errores_normales,
    95
)

print("\n========== AUTOENCODER ==========")
print(f"Umbral de deteccion: {UMBRAL:.4f}")

# ==========================================
# 6. EXTRAER CARACTERISTICAS DE ANOMALIAS
# ==========================================

def extraer_caracteristicas(archivo):

    datos = pd.read_csv(archivo)

    columnas = [
        "ventana",
        "t",
        "valor_corregido"
    ]

    datos = datos.dropna(
        subset=columnas
    )

    filas = []

    for ventana, g in datos.groupby("ventana"):

        g = g.sort_values("t")

        x = g["valor_corregido"].to_numpy(
            dtype=float
        )

        duracion = np.sum(np.abs(x) > 5.0)

        fila = {
            "ventana": ventana,
            "media": np.mean(x),
            "desv": np.std(x),
            "minimo": np.min(x),
            "maximo": np.max(x),
            "rango": np.max(x) - np.min(x),
            "duracion": int(duracion)
        }

        espectro = np.abs(
            np.fft.rfft(x)
        )[1:]

        frecuencias = np.fft.rfftfreq(
            len(x), 1 / 100.0
        )[1:]

        if len(espectro) > 0 and np.sum(espectro) > 0:

            fila["f_dominante"] = frecuencias[
                np.argmax(espectro)
            ]

            fila["centroide"] = (
                np.sum(frecuencias * espectro)
                / np.sum(espectro)
            )

        else:

            fila["f_dominante"] = 0
            fila["centroide"] = 0

        fila["energia_total"] = np.sum(
            espectro ** 2
        )

        fila["banda_baja"] = np.sum(
            espectro[
                (frecuencias >= 0) &
                (frecuencias < 10)
            ] ** 2
        )

        fila["banda_media"] = np.sum(
            espectro[
                (frecuencias >= 10) &
                (frecuencias < 25)
            ] ** 2
        )

        fila["banda_alta"] = np.sum(
            espectro[
                (frecuencias >= 25) &
                (frecuencias <= 50)
            ] ** 2
        )

        filas.append(fila)

    return pd.DataFrame(filas)


# ==========================================
# 7. CARGAR ANOMALIAS
# ==========================================

if not os.path.exists(ARCHIVO_ANOMALIAS):

    raise FileNotFoundError(
        "No existe datos/anomalias.csv. "
        "Ejecuta primero generar_anomalias.py"
    )

features_anomalias = extraer_caracteristicas(
    ARCHIVO_ANOMALIAS
)

X_anomalias = features_anomalias[
    X.columns
]

X_anomalias_esc = escalador.transform(
    X_anomalias
)

errores_anomalias = error_reconstruccion(
    X_anomalias_esc
)

# ==========================================
# 8. RESULTADOS
# ==========================================

anomalias_detectadas = np.sum(
    errores_anomalias > UMBRAL
)

anomalias_no_detectadas = np.sum(
    errores_anomalias <= UMBRAL
)

falsas_alarmas = np.sum(
    errores_normales > UMBRAL
)

print("\n========== RESULTADOS ==========")

print("Piezas normales:", len(errores_normales))
print("Piezas anomalas:", len(errores_anomalias))

print("Anomalias detectadas:", anomalias_detectadas)

print("Anomalias no detectadas:", anomalias_no_detectadas)

print("Falsas alarmas:", falsas_alarmas)

porcentaje = (
    anomalias_detectadas /
    len(errores_anomalias) * 100
)

print(f"Porcentaje de deteccion: {porcentaje:.2f}%")

# ==========================================
# 9. GUARDAR MODELO
# ==========================================

joblib.dump(
    {
        "autoencoder": autoencoder,
        "escalador": escalador,
        "umbral": UMBRAL,
        "columnas": list(X.columns)
    },
    os.path.join(BASE_DIR, "detector.pkl")
)

# ==========================================
# 10. GRAFICAR RESULTADOS
# ==========================================

plt.figure(figsize=(10, 6))

plt.hist(
    errores_normales,
    bins=20,
    alpha=0.6,
    label="Piezas normales"
)

plt.hist(
    errores_anomalias,
    bins=20,
    alpha=0.6,
    label="Piezas anomalas"
)

plt.axvline(
    UMBRAL,
    color="red",
    linestyle="--",
    linewidth=2,
    label=f"Umbral = {UMBRAL:.4f}"
)

plt.xlabel("Error de reconstruccion")
plt.ylabel("Cantidad de piezas")
plt.title("Deteccion de anomalias con Autoencoder")

plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    os.path.join(CARPETA_FIGURAS, "anomalias.png"),
    dpi=300
)

plt.show()

print("\nGrafica guardada en figuras/anomalias.png")
print("Proceso completado.")
