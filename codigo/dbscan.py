
# dbscan.py
# Agrupamiento y deteccion de anomalias con DBSCAN

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# ==========================================
# 1. RUTAS
# ==========================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATOS_DIR = os.path.join(BASE_DIR, "datos")
FIGURAS_DIR = os.path.join(BASE_DIR, "figuras")

os.makedirs(FIGURAS_DIR, exist_ok=True)

# ==========================================
# 2. CARGAR DATOS NORMALES
# ==========================================

df = pd.read_csv(os.path.join(DATOS_DIR, "features.csv"))

if "etiqueta" not in df.columns:
    raise ValueError("No se encontro la columna etiqueta.")

X = df.drop(columns=["etiqueta"])
X = X.select_dtypes(include="number")

X = X.replace([np.inf, -np.inf], np.nan).dropna()

print("Total de piezas normales:", len(X))

# ==========================================
# 3. ESCALAR DATOS
# ==========================================

escalador = StandardScaler()
X_esc = escalador.fit_transform(X)

# ==========================================
# 4. BUSCAR EPS PARA 3 GRUPOS
# ==========================================

valores_eps = np.round(
    np.arange(1.50, 3.51, 0.05), 2
)

resultados = []

for eps in valores_eps:

    modelo = DBSCAN(
        eps=eps,
        min_samples=5
    )

    grupos = modelo.fit_predict(X_esc)

    n_grupos = len(set(grupos)) - (
        1 if -1 in grupos else 0
    )

    n_ruido = np.sum(grupos == -1)

    porcentaje_ruido = (
        n_ruido / len(grupos) * 100
    )

    resultados.append({
        "eps": eps,
        "grupos": n_grupos,
        "ruido": n_ruido,
        "porcentaje_ruido": round(
            porcentaje_ruido, 2
        )
    })

tabla = pd.DataFrame(resultados)

print("\n===== TABLA DE RESULTADOS =====")
print(tabla.to_string(index=False))

# ==========================================
# 5. SELECCIONAR EPS CON 3 GRUPOS
# ==========================================

candidatos = tabla[tabla["grupos"] == 3]

if len(candidatos) > 0:

    # Elegir el valor con menos puntos de ruido
    mejor = candidatos.sort_values(
        ["ruido", "eps"]
    ).iloc[0]

    eps_elegido = float(mejor["eps"])

    print("\nSe encontraron valores con 3 grupos.")

else:

    # Si no existen 3 grupos, elegir el valor
    # que genere una cantidad de grupos cercana a 3.
    tabla["diferencia"] = abs(tabla["grupos"] - 3)

    mejor = tabla.sort_values(
        ["diferencia", "porcentaje_ruido"]
    ).iloc[0]

    eps_elegido = float(mejor["eps"])

    print("\nNo se encontraron exactamente 3 grupos.")
    print("Se selecciono el resultado mas cercano.")

print("EPS elegido:", eps_elegido)

# ==========================================
# 6. EJECUTAR DBSCAN NORMAL
# ==========================================

modelo = DBSCAN(
    eps=eps_elegido,
    min_samples=5
)

grupos_db = modelo.fit_predict(X_esc)

n_grupos = len(set(grupos_db)) - (
    1 if -1 in grupos_db else 0
)

n_ruido = np.sum(grupos_db == -1)

print("\n===== RESULTADOS NORMALES =====")
print("EPS:", eps_elegido)
print("Grupos encontrados:", n_grupos)
print("Puntos considerados ruido:", n_ruido)

# ==========================================
# 7. GRAFICAR DBSCAN EN PCA
# ==========================================

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_esc)

plt.figure(figsize=(10, 7))

for grupo in sorted(set(grupos_db)):

    if grupo == -1:
        continue

    puntos = grupos_db == grupo

    plt.scatter(
        X_pca[puntos, 0],
        X_pca[puntos, 1],
        label=f"Grupo {grupo}",
        alpha=0.7
    )

# Graficar puntos de ruido
ruido = grupos_db == -1

plt.scatter(
    X_pca[ruido, 0],
    X_pca[ruido, 1],
    color="red",
    marker="x",
    s=70,
    label="Ruido"
)

plt.title(
    f"DBSCAN en PCA (eps={eps_elegido})"
)

plt.xlabel(
    f"PC1 ({pca.explained_variance_ratio_[0]*100:.2f}%)"
)

plt.ylabel(
    f"PC2 ({pca.explained_variance_ratio_[1]*100:.2f}%)"
)

plt.legend()
plt.grid(True)
plt.tight_layout()

# Guardar la gráfica
ruta_grafica = os.path.join(
    FIGURAS_DIR,
    "dbscan_pca.png"
)

plt.savefig(
    ruta_grafica,
    dpi=150,
    bbox_inches="tight"
)

print("\nGrafica guardada en:", ruta_grafica)

# Mostrar la gráfica
plt.show()
plt.close()

# ==========================================
# 8. CARGAR ANOMALIAS
# ==========================================

ruta_anomalias = os.path.join(
    DATOS_DIR,
    "anomalias.csv"
)

anomalias = pd.read_csv(ruta_anomalias)

# Las anomalías deben tener las mismas
# características que features.csv.

X_anomalias = anomalias.reindex(
    columns=X.columns
)

if X_anomalias.isna().any().any():
    raise ValueError(
        "Las columnas de anomalias.csv no coinciden "
        "con las caracteristicas de features.csv. "
        "Primero debes procesar las señales raras "
        "con el mismo features.py."
    )

X_anomalias = X_anomalias.replace(
    [np.inf, -np.inf],
    np.nan
)

if X_anomalias.isna().any().any():
    raise ValueError(
        "Hay valores invalidos en anomalias.csv."
    )

# Aplicar el mismo escalador
X_anomalias_esc = escalador.transform(
    X_anomalias
)

# ==========================================
# 9. UNIR DATOS NORMALES Y ANOMALIAS
# ==========================================

X_completo = np.vstack([
    X_esc,
    X_anomalias_esc
])

dbscan_completo = DBSCAN(
    eps=eps_elegido,
    min_samples=5
)

grupos_completos = dbscan_completo.fit_predict(
    X_completo
)

# Separar resultados de anomalías
total_normales = len(X_esc)

grupos_raros = grupos_completos[
    total_normales:
]

# ==========================================
# 10. CONTAR ANOMALIAS DETECTADAS
# ==========================================

total_anomalias = len(grupos_raros)

detectadas = np.sum(
    grupos_raros == -1
)

no_detectadas = (
    total_anomalias - detectadas
)

porcentaje = (
    detectadas / total_anomalias * 100
    if total_anomalias > 0 else 0
)

print("\n===== RESULTADO FINAL DE ANOMALIAS =====")

print(
    "Total de piezas raras:",
    total_anomalias
)

print(
    "Piezas raras detectadas como ruido:",
    detectadas
)

print(
    "Piezas raras no detectadas:",
    no_detectadas
)

print(
    f"Porcentaje de deteccion: {porcentaje:.2f}%"
)

print("\n===== REVISION DE PIEZAS NORMALES =====")

print(
    "Piezas normales marcadas como ruido:",
    np.sum(
        grupos_completos[:total_normales] == -1
    )
)

plt.show()
