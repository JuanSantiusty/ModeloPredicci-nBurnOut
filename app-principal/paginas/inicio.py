import streamlit as st

from config import TITULO_APP, UNIVERSIDAD
from utils.estilos import aviso, hero, tarjeta
from utils.recursos import resultados_o_detener

r = resultados_o_detener()
test = next(m for m in r["metricas_test"] if m["index"] == r["modelo"])   # métricas del modelo elegido

hero(UNIVERSIDAD.upper(), TITULO_APP,
     "Prototipo académico para apoyar la identificación temprana de personas con riesgo de burnout, construido a partir de un "
     "dataset sintético de salud mental y hábitos de vida.",
     chips=["Regresión logística", "Análisis del modelo", "Predicción individual y masiva"])

st.markdown("#### Descubra cómo el sistema apoya la detección temprana")
st.write("La herramienta combina variables de trabajo, hábitos y salud mental para estimar si el riesgo de burnout de una persona es "
         "**bajo, moderado o alto**, y muestra qué factores pesan más en cada estimación.")

c1, c2, c3 = st.columns(3)
with c1:
    tarjeta("Panorama", "Dashboard del modelo", "Métricas, matriz de confusión, variables influyentes y revisión de equidad por grupos.")
    st.page_link("paginas/dashboard.py", label="Abrir dashboard", icon=":material/monitoring:")
with c2:
    tarjeta("Caso a caso", "Predicción individual", "Ingrese los datos de una persona y obtenga el nivel de riesgo, las probabilidades y los factores clave.")
    st.page_link("paginas/prediccion.py", label="Hacer una predicción", icon=":material/target:")
with c3:
    tarjeta("Por lotes", "Predicción masiva", "Suba un archivo CSV con muchas personas y descargue el resultado con probabilidades.")
    st.page_link("paginas/prediccion_masiva.py", label="Subir un CSV", icon=":material/folder_open:")

st.markdown("#### Resultados del modelo en el conjunto de prueba")
m1, m2, m3, m4 = st.columns(4)
m1.metric("F1 macro", f"{test['f1_macro']:.3f}")
m2.metric("Recall de riesgo alto", f"{test['recall_high']:.3f}")
m3.metric("ROC AUC", f"{test['roc_auc']:.3f}")
m4.metric("Variables del modelo", r["n_variables"])

st.write("")
aviso("<b>Importante:</b> este es un prototipo académico entrenado con datos sintéticos. Sus resultados no constituyen un diagnóstico "
      "ni deben usarse para tomar decisiones sobre personas reales.")
