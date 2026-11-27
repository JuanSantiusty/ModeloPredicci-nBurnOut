import streamlit as st
import joblib
import numpy as np

@st.cache_resource
def cargar_modelo():
    return joblib.load("modelo_regresion_logistica.joblib")

modelo = cargar_modelo()