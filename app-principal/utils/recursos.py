"""Carga de recursos con caché de Streamlit (el modelo se carga una sola vez por servidor)."""
import streamlit as st

from utils import modelo as M


@st.cache_resource(show_spinner="Cargando el modelo...")
def obtener_bundle():
    return M.cargar_bundle()


@st.cache_data(show_spinner=False)
def obtener_resultados():
    return M.cargar_resultados()


def bundle_o_detener():
    try:
        return obtener_bundle()
    except Exception as error:
        st.error("No se pudo cargar el modelo (`artefactos/modelo_burnout.joblib`). Casi siempre se debe a que la versión de "
                 "scikit-learn de `requirements.txt` no es la misma con la que se guardó el modelo.")
        st.caption(f"Detalle técnico: {error}")
        st.stop()


def resultados_o_detener():
    try:
        return obtener_resultados()
    except Exception as error:
        st.error("No se encontró `artefactos/resultados_dashboard.json`. Se genera con la celda de exportación de la Fase 5.")
        st.caption(f"Detalle técnico: {error}")
        st.stop()
