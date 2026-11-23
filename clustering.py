
# clustering.py
# Agrupamiento de piezas utilizando K-Means

import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# Rutas
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATOS_DIR = os.path.join(BASE_DIR, "datos")
FIGURAS_DIR = os.path.join(BASE_DIR, "figuras")

os.makedirs(FIGURAS_DIR, exist_ok=True)

# Cargar características
df = pd.read_csv(os.path.join(DATOS_DIR, "features.csv"))

# Identificar columna de etiquetas
col_etiqueta = "etiqueta"

if col_etiqueta not in df.columns:
    raise ValueError("No se encontró la columna 'etiqueta' en features.csv")

# Separar características y etiquetas reales
y_real = df[col_etiqueta]
X = df.drop(columns=[col_etiqueta])

# Utilizar solamente características numéricas
X = X.select_dtypes(include="number")

# Eliminar filas incompletas
datos = pd.concat([X, y_real], axis=1).dropna()

y_real = datos[col_etiqueta]
X = datos.drop(columns=[col_etiqueta])

# Escalar datos
escalador = StandardScaler()
X_esc = escalador.fit_transform(X)

# Aplicar K-Means
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
grupos = kmeans.fit_predict(X_esc)

# Comparación entre etiquetas reales y grupos
tabla = pd.crosstab(
    y_real,
    grupos,
    rownames=["etiqueta"],
    colnames=["grupo"]
)

print("\nComparación entre etiquetas reales y grupos:")
print(tabla)

# Aplicar PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_esc)

# Graficar grupos
plt.figure(figsize=(10, 7))

for grupo in sorted(set(grupos)):
    puntos = grupos == grupo

    plt.scatter(
        X_pca[puntos, 0],
        X_pca[puntos, 1],
        label=f"Grupo {grupo}",
        alpha=0.7
    )

plt.title("Clustering K-Means - Grupos encontrados")
plt.xlabel(
    f"PC1 ({pca.explained_variance_ratio_[0]*100:.2f}% de varianza)"
)
plt.ylabel(
    f"PC2 ({pca.explained_variance_ratio_[1]*100:.2f}% de varianza)"
)

plt.legend(title="Grupos")
plt.grid(True)
plt.tight_layout()

plt.savefig(os.path.join(FIGURAS_DIR, "kmeans_pca.png"))
plt.show()
