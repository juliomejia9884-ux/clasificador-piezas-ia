
# pca.py - reduce las caracteristicas a tres componentes y las grafica en 3D

import pandas as pd
import matplotlib.pyplot as plt
import os
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

from mpl_toolkits.mplot3d import Axes3D

features = pd.read_csv('datos/features.csv')

X = features.drop(columns=['ventana', 'etiqueta'])
y = features['etiqueta']

# Estandarizar los datos
X_esc = StandardScaler().fit_transform(X)

# PCA con tres componentes
pca = PCA(n_components=6)
componentes = pca.fit_transform(X_esc)

print("Varianza explicada por cada componente:", pca.explained_variance_ratio_)
print("Varianza acumulada de las tres:", pca.explained_variance_ratio_.sum())
