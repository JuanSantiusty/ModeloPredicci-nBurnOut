"""Punto de entrada de la app. Streamlit Cloud: Main file path = app-principal/app.py"""
import streamlit as st

from config import RUTA_LOGO, UNIVERSIDAD

st.set_page_config(page_title="Predictor de Burnout", page_icon=":material/psychology:", layout="wide")

from utils.estilos import aplicar_estilos  # noqa: E402  (debe importarse después de set_page_config)

aplicar_estilos()
if RUTA_LOGO.exists():
    st.logo(str(RUTA_LOGO))

paginas = [
    st.Page("paginas/inicio.py", title="Inicio", icon=":material/home:", default=True),
    st.Page("paginas/dashboard.py", title="Dashboard", icon=":material/monitoring:", url_path="Dashboard"),
    st.Page("paginas/prediccion.py", title="Predicción", icon=":material/target:", url_path="Prediccion"),
    st.Page("paginas/prediccion_masiva.py", title="Predicción masiva", icon=":material/folder_open:", url_path="Prediccion_Masiva"),
    st.Page("paginas/acerca.py", title="Acerca", icon=":material/info:", url_path="Acerca"),
]
navegacion = st.navigation(paginas)
st.sidebar.caption(f"Predicción temprana de riesgo de burnout · {UNIVERSIDAD}")
navegacion.run()
