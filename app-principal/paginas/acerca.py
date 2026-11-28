import streamlit as st

from config import TITULO_APP, UNIVERSIDAD
from utils.estilos import aviso, hero
from utils.recursos import bundle_o_detener, resultados_o_detener

hero("ACERCA DEL PROYECTO", TITULO_APP,
     "Proyecto del curso de Inteligencia de datos desarrollado con la metodología CRISP-DM.", chips=[UNIVERSIDAD, "Ingeniería de Sistemas"])
r = resultados_o_detener()
bundle = bundle_o_detener()

st.markdown("### Objetivo")
st.write("Anticipar el riesgo de burnout (bajo, moderado o alto) a partir de datos de trabajo, hábitos de vida y salud mental, "
         "cuidando especialmente de no dejar pasar a las personas con riesgo alto.")

st.markdown("### Cómo se construyó (CRISP-DM)")
st.table({
    "Fase": ["1. Comprensión del negocio", "2. Comprensión de los datos", "3. Preparación de los datos", "4. Modelado", "5. Evaluación", "6. Despliegue"],
    "Qué se hizo": [
        "Definición del problema y de los criterios de éxito.",
        "Exploración de 50.000 registros y 40 variables; detección de fuga de información y del origen sintético.",
        "Limpieza, variables derivadas, división 70/15/15 estratificada y pipeline ajustado solo con entrenamiento.",
        "Seis técnicas de clasificación con búsqueda de hiperparámetros (Optuna).",
        "Comparación con bootstrap, ajuste del umbral, verificación de criterios y revisión de equidad.",
        "Esta aplicación en Streamlit."]})

st.markdown("### Datos y modelo")
st.write(f"* **Datos:** dataset público de Kaggle «Mental Health and Burnout Prediction Dataset» (sintético).\n"
         f"* **Modelo desplegado:** {r['modelo']} con {r['n_variables']} variables ya transformadas por el pipeline de la Fase 3.\n"
         f"* **Regla de decisión:** {r['regla_decision']}.\n"
         f"* **Desempeño en prueba:** F1 macro {next(m for m in r['metricas_test'] if m['index'] == r['modelo'])['f1_macro']:.3f}.")

st.markdown("### Alcance y limitaciones")
st.write("* Los datos son sintéticos, por lo que los resultados no se pueden generalizar a personas reales.\n"
         "* El modelo se apoya sobre todo en síntomas psicométricos y detecta riesgo ya visible más que anticiparlo.\n"
         "* Cerca de 16 de cada 100 personas con riesgo alto no son detectadas.\n"
         "* La app no almacena los datos que se ingresan ni los archivos que se suben: se procesan en memoria durante la sesión.")
aviso("Prototipo académico. No sustituye la valoración de un profesional de la salud.")

with st.expander("Información técnica"):
    st.write(f"Modelo guardado el {bundle['fecha']}. Versiones con las que se entrenó: " + ", ".join(f"{k} {v}" for k, v in bundle["versiones"].items()) + ".")
