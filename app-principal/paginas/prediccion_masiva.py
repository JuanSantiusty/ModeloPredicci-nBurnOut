import io

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from config import BINARIAS, CATEGORIAS, CLASES, COLOR_CLASE, COLUMNAS_ENTRADA, ETIQUETAS_VARIABLES, NOMBRE_CLASE, NUMERICAS
from utils import modelo as M
from utils.estilos import aviso, hero
from utils.recursos import bundle_o_detener

hero("PREDICCIÓN MASIVA", "Estime el riesgo de muchas personas a la vez",
     "Suba un archivo CSV con una fila por persona. La app valida las columnas, calcula el riesgo y le permite descargar el resultado "
     "con las probabilidades de cada nivel.")
bundle = bundle_o_detener()

with st.expander("Columnas requeridas y valores válidos", expanded=False):
    filas = []
    for col in COLUMNAS_ENTRADA:
        if col in NUMERICAS:
            tipo, valores = "Número", f"{NUMERICAS[col]['min']} a {NUMERICAS[col]['max']}"
        elif col in BINARIAS:
            tipo, valores = "Texto", "Yes, No"
        else:
            tipo, valores = "Texto", ", ".join(CATEGORIAS[col])
        filas.append({"Columna": col, "Descripción": ETIQUETAS_VARIABLES[col], "Tipo": tipo, "Valores válidos": valores})
    st.dataframe(pd.DataFrame(filas), hide_index=True)
    st.caption("El archivo puede traer columnas adicionales (se ignoran). Los valores vacíos se completan con la mediana o la categoría más "
               "frecuente del entrenamiento. `Therapy_Attendance` vacío se toma como «Unknown».")

plantilla = M.plantilla_csv().to_csv(index=False).encode("utf-8")
st.download_button("Descargar plantilla CSV de ejemplo", data=plantilla, file_name="plantilla_prediccion_masiva.csv", mime="text/csv")

archivo = st.file_uploader("Suba su archivo CSV", type=["csv"])
if archivo is not None:
    try:
        datos = pd.read_csv(archivo)
    except Exception as error:
        st.error(f"No se pudo leer el archivo como CSV: {error}")
        st.stop()

    errores, avisos = M.validar(datos)
    for e in errores:
        st.error(e)
    if errores:
        st.stop()
    for a in avisos:
        st.warning(a)

    proba, _ = M.predecir(datos, bundle)
    resultado = datos.copy()
    resultado["Riesgo_Predicho"] = [NOMBRE_CLASE[CLASES[i]] for i in proba.argmax(axis=1)]
    for i, c in enumerate(CLASES):
        resultado[f"Prob_{NOMBRE_CLASE[c]}"] = proba[:, i].round(4)

    st.success(f"Se procesaron {len(resultado):,} personas.".replace(",", "."))
    conteo = resultado["Riesgo_Predicho"].value_counts().reindex([NOMBRE_CLASE[c] for c in CLASES]).fillna(0).astype(int)
    c1, c2, c3 = st.columns(3)
    for col_st, c in zip((c1, c2, c3), CLASES):
        n = int(conteo[NOMBRE_CLASE[c]])
        col_st.metric(f"Riesgo {NOMBRE_CLASE[c].lower()}", f"{n:,}".replace(",", "."), f"{n / len(resultado):.1%} del total", delta_color="off")

    fig, ax = plt.subplots(figsize=(6, 2.6))
    ax.bar(conteo.index, conteo.values, color=[COLOR_CLASE[c] for c in CLASES])
    ax.set_ylabel("Personas"); ax.set_title("Distribución del riesgo predicho", fontsize=10)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    st.pyplot(fig); plt.close(fig)

    st.markdown("**Vista previa del resultado** (primeras 100 filas)")
    st.dataframe(resultado.head(100))
    st.download_button("Descargar resultado en CSV", data=resultado.to_csv(index=False).encode("utf-8"),
                       file_name="resultado_prediccion_masiva.csv", mime="text/csv", type="primary")

    if "Burnout_Risk" in datos.columns:
        real = datos["Burnout_Risk"].astype(str).str.strip().str.lower().map({"low": "Bajo", "moderate": "Moderado", "high": "Alto"})
        if real.notna().all():
            acuerdo = (real == resultado["Riesgo_Predicho"]).mean()
            st.info(f"El archivo incluye la columna `Burnout_Risk`: el modelo coincide con ella en el {acuerdo:.1%} de las filas. "
                    "Si el archivo contiene registros usados para entrenar, esta cifra es optimista.")
    st.write("")
    aviso("Resultados de un modelo entrenado en datos sintéticos: úselos como apoyo y no como diagnóstico.")
