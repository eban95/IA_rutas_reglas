"""
modelo_arbol_decision.py
-------------------------------------------------
Autor: Mario Esteban Linares Montoya
Proyecto: IA_RUTAS_REGLAS / Actividad 3
Materia: Inteligencia Artificial – Corporación Universitaria Iberoamericana
Fecha: Octubre 2025

Descripción:
Entrena y evalúa un modelo de Árbol de Decisión para clasificar tipos de ruta 
(rápida, económica o con más transbordos) a partir de un dataset simulado 
del sistema de transporte masivo.
"""

# === Importación de librerías ===
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib

# === 1. Cargar el dataset ===
data_path = "ia_supervisado/dataset_transporte_simulado.csv"
df = pd.read_csv(data_path)

print("\n✅ Dataset cargado correctamente. Muestra de datos:")
print(df.head())

# === 2. Preparar variables ===
X = df[["Distancia", "Tiempo", "Transbordos", "Costo"]]
y = df["Tipo de Ruta"]

# === 3. Dividir los datos en entrenamiento y prueba ===
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# === 4. Entrenar el modelo ===
modelo = DecisionTreeClassifier(criterion="entropy", random_state=42)
modelo.fit(X_train, y_train)

# === 5. Evaluar el modelo ===
y_pred = modelo.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"\n🎯 Precisión del modelo: {accuracy:.3f}\n")

print("📊 Matriz de confusión:")
cm = confusion_matrix(y_test, y_pred, labels=["Ruta rápida", "Ruta económica", "Ruta con más transbordos"])
print(cm)

print("\n📋 Reporte de clasificación:")
print(classification_report(y_test, y_pred))

# === 6. Importancia de las características ===
importancias = modelo.feature_importances_
caracteristicas = X.columns

plt.figure(figsize=(6, 4))
plt.bar(caracteristicas, importancias)
plt.title("Importancia de características – Árbol de Decisión")
plt.ylabel("Importancia")
plt.tight_layout()
plt.savefig("ia_supervisado/importancia_caracteristicas.png", dpi=150)
plt.close()

# === 7. Visualizar árbol de decisión ===
plt.figure(figsize=(12, 8))
plot_tree(
    modelo,
    feature_names=caracteristicas,
    class_names=["Ruta rápida", "Ruta económica", "Ruta con más transbordos"],
    filled=False,
    rounded=True,
    fontsize=8
)
plt.title("Árbol de Decisión aprendido")
plt.tight_layout()
plt.savefig("ia_supervisado/arbol.png", dpi=200)
plt.close()

# === 8. Guardar modelo entrenado ===
joblib.dump(modelo, "ia_supervisado/modelo_entrenado.pkl")
print("\n💾 Modelo guardado como 'modelo_entrenado.pkl' en ia_supervisado/")

# === 9. Conclusión ===
print("""
✅ Entrenamiento completado exitosamente.
Los gráficos se guardaron en la carpeta 'ia_supervisado/'.
Puedes abrir:
 - importancia_caracteristicas.png
 - arbol.png
para visualizar los resultados.
""")
