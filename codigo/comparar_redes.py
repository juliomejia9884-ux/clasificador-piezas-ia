
import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

# RUTAS
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCHIVO = os.path.join(BASE_DIR, "datos", "features.csv")
ARCHIVO_MODELO = os.path.join(BASE_DIR, "redes_comparacion.pkl")

# CARGAR DATOS
datos = pd.read_csv(ARCHIVO)

X = datos.drop(columns=["ventana", "etiqueta"])
y = datos["etiqueta"].astype(str).str.strip().str.lower()

X = X.apply(pd.to_numeric, errors="coerce")
validos = X.notna().all(axis=1) & y.notna() & (y != "")

X = X.loc[validos]
y = y.loc[validos]

# DIVISION 80/20
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    stratify=y,
    random_state=42
)

# NORMALIZACION
escalador = StandardScaler()
X_train_esc = escalador.fit_transform(X_train)
X_test_esc = escalador.transform(X_test)

# MODELOS
modelos = {
    "KNN semana 7": KNeighborsClassifier(n_neighbors=5),
    "Red 10 neuronas": MLPClassifier(
        hidden_layer_sizes=(10,),
        max_iter=2000,
        random_state=42
    ),
    "Red 50 neuronas": MLPClassifier(
        hidden_layer_sizes=(50,),
        max_iter=2000,
        random_state=42
    )
}

resultados = {}

print("========== COMPARACION DE MODELOS ==========")

for nombre, modelo in modelos.items():

    modelo.fit(X_train_esc, y_train)

    pred_train = modelo.predict(X_train_esc)
    pred_test = modelo.predict(X_test_esc)

    exactitud_train = accuracy_score(y_train, pred_train) * 100
    exactitud_test = accuracy_score(y_test, pred_test) * 100

    resultados[nombre] = {
        "modelo": modelo,
        "entrenamiento": exactitud_train,
        "prueba": exactitud_test
    }

    print(f"\n{nombre}")
    print(f"Exactitud entrenamiento: {exactitud_train:.2f}%")
    print(f"Exactitud prueba: {exactitud_test:.2f}%")

# GUARDAR MODELOS ENTRENADOS
joblib.dump(
    {
        "modelos": {
            nombre: resultado["modelo"]
            for nombre, resultado in resultados.items()
        },
        "escalador": escalador,
        "columnas": list(X.columns),
        "resultados": {
            nombre: {
                "entrenamiento": resultado["entrenamiento"],
                "prueba": resultado["prueba"]
            }
            for nombre, resultado in resultados.items()
        }
    },
    ARCHIVO_MODELO
)

print("\nModelos guardados en:", ARCHIVO_MODELO)
print("\nComparacion terminada.")
