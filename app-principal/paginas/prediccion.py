import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from config import (BINARIAS, CATEGORIAS, CATEGORIAS_ES, CLASES, COLOR_CLASE, DEFECTO_BINARIAS, DEFECTO_CATEGORIAS,
                    ETIQUETAS_VARIABLES, MENSAJE_CLASE, NOMBRE_CLASE, NUMERICAS, SECCIONES, SI_NO_ES)
from utils import modelo as M
from utils.estilos import aviso, barra_probabilidad, hero, resultado_riesgo
from utils.recursos import bundle_o_detener

hero("PREDICCIÓN INDIVIDUAL", "Estime el riesgo de burnout de una persona",
     "Complete los datos en las cuatro pestañas y pulse «Calcular riesgo». El modelo devuelve el nivel de riesgo, las probabilidades "
     "y los factores que más pesaron.")
bundle = bundle_o_detener()


def campo(col):
    etiqueta = ETIQUETAS_VARIABLES[col]
    if col in NUMERICAS:
        c = NUMERICAS[col]
        if c["entero"]:
            return st.slider(etiqueta, int(c["min"]), int(c["max"]), int(c["defecto"]), step=int(c["paso"]), help=c["ayuda"])
        return st.slider(etiqueta, float(c["min"]), float(c["max"]), float(c["defecto"]), step=float(c["paso"]), help=c["ayuda"])
    if col in BINARIAS:
        opciones = ["Yes", "No"]
        return st.radio(etiqueta, opciones, index=opciones.index(DEFECTO_BINARIAS[col]), format_func=SI_NO_ES.get, horizontal=True)
    opciones = list(CATEGORIAS[col])
    return st.selectbox(etiqueta, opciones, index=opciones.index(DEFECTO_CATEGORIAS[col]),
                        format_func=lambda v, c=col: CATEGORIAS_ES[c].get(v, v))


with st.form("formulario_individual"):
    valores = {}
    pestanas = st.tabs(list(SECCIONES))
    for pestana, columnas in zip(pestanas, SECCIONES.values()):
        with pestana:
            izq, der = st.columns(2)
            for i, col in enumerate(columnas):
                with (izq if i % 2 == 0 else der):
                    valores[col] = campo(col)
    enviado = st.form_submit_button("Calcular riesgo", type="primary")

if enviado:
    proba, X = M.predecir(pd.DataFrame([valores]), bundle)
    p = proba[0]
    k = int(p.argmax())
    clase = CLASES[k]
    st.write("")
    c_res, c_prob = st.columns([3, 2])
    with c_res:
        resultado_riesgo(NOMBRE_CLASE[clase], p[k], COLOR_CLASE[clase], MENSAJE_CLASE[clase])
    with c_prob:
        st.markdown("**Probabilidad por nivel**")
        for i, c in enumerate(CLASES):
            barra_probabilidad(NOMBRE_CLASE[c], float(p[i]), COLOR_CLASE[c])

    contrib = M.contribuciones(X.iloc[0].values, bundle, clase="High")
    if contrib is not None:
        st.markdown("#### Factores que más pesaron")
        st.caption("Cuánto empuja cada dato hacia un riesgo alto (rojo) o lo aleja (azul), frente a una persona promedio del entrenamiento.")
        mostrar = pd.concat([contrib.head(5), contrib.tail(5)])
        fig, ax = plt.subplots(figsize=(7, 3.6))
        ax.barh(mostrar.index, mostrar.values, color=["#2f6fb0" if v < 0 else "#c0392b" for v in mostrar.values])
        ax.axvline(0, color="#444", linewidth=0.8)
        ax.set_xlabel("Aporte a la puntuación de riesgo alto")
        plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False})
        st.pyplot(fig); plt.close(fig)
    st.write("")
    aviso("Esta estimación es solo una herramienta de apoyo con un modelo entrenado en datos sintéticos. No es un diagnóstico; ante "
          "cualquier preocupación sobre bienestar o salud mental, consulte con un profesional.")
