"""Lógica del modelo (sin Streamlit): carga, validación, preparación de datos y predicción.

La preparación replica los pasos de la Fase 3 (limpieza sin estado y variables derivadas) para que un dato nuevo llegue
al preprocesador exactamente igual que los datos de entrenamiento.
"""
import json

import joblib
import numpy as np
import pandas as pd

from config import (BINARIAS, CATEGORIAS, CATEGORIAS_ES, COLUMNAS_ENTRADA, ETIQUETAS_VARIABLES, NUMERICAS,
                    PERFIL_PROMEDIO, PERFIL_RIESGO_ALTO, PERFIL_RIESGO_BAJO, RUTA_BUNDLE, RUTA_RESULTADOS)

_SI_NO = {"yes": 1.0, "no": 0.0, "sí": 1.0, "si": 1.0, "1": 1.0, "0": 0.0, "1.0": 1.0, "0.0": 0.0, "true": 1.0, "false": 0.0}


def cargar_bundle():
    return joblib.load(RUTA_BUNDLE)


def cargar_resultados():
    with open(RUTA_RESULTADOS, encoding="utf-8") as f:
        return json.load(f)


def normalizar(df):
    """Limpieza sin estado (Fase 3, reglas R1, R2 y R7): espacios, mayúsculas, tipos numéricos y Yes/No -> 1/0.
    Lo que no se reconoce queda como nulo."""
    d = df.copy()
    for col, cats in CATEGORIAS.items():
        canon = {c.lower(): c for c in cats}
        s = d[col].astype("string").str.strip().str.lower()
        d[col] = s.map(canon).astype(object)
    for col in BINARIAS:
        s = d[col].astype("string").str.strip().str.lower()
        d[col] = s.map(_SI_NO).astype(float)
    for col in NUMERICAS:
        d[col] = pd.to_numeric(d[col], errors="coerce")
    return d


def validar(df):
    """Devuelve (errores, avisos) para un DataFrame subido por la persona usuaria."""
    errores, avisos = [], []
    faltan = [c for c in COLUMNAS_ENTRADA if c not in df.columns]
    if faltan:
        return [f"Faltan {len(faltan)} columnas requeridas: {', '.join(faltan)}."], avisos
    if len(df) == 0:
        return ["El archivo no tiene filas."], avisos
    d = normalizar(df)
    for col in list(CATEGORIAS) + BINARIAS:
        malos = df[col].notna() & d[col].isna()
        if malos.any():
            ejemplos = ", ".join(map(str, df.loc[malos, col].astype(str).unique()[:3]))
            permitidos = ", ".join(CATEGORIAS[col]) if col in CATEGORIAS else "Yes, No"
            errores.append(f"'{col}': {int(malos.sum())} valores no válidos (por ejemplo: {ejemplos}). Valores permitidos: {permitidos}.")
    for col, c in NUMERICAS.items():
        no_num = df[col].notna() & d[col].isna()
        if no_num.any():
            errores.append(f"'{col}': {int(no_num.sum())} valores no numéricos.")
        fuera = int(((d[col] < c["min"]) | (d[col] > c["max"])).sum())
        if fuera:
            avisos.append(f"'{col}': {fuera} valores fuera del rango de entrenamiento ({c['min']} a {c['max']}); la predicción puede ser menos confiable.")
    vacios = int(d[[c for c in COLUMNAS_ENTRADA if c != "Therapy_Attendance"]].isna().any(axis=1).sum())
    if vacios:
        avisos.append(f"{vacios} filas tienen valores vacíos: se completan con la mediana o la categoría más frecuente del entrenamiento.")
    return errores, avisos


def preparar(df, derivadas=None):
    """Deja el DataFrame con las columnas que espera el preprocesador de la Fase 3 (incluye las variables derivadas).
    `derivadas` traduce el nombre canónico de cada variable derivada al nombre que tiene en el preprocesador guardado."""
    d = normalizar(df)[COLUMNAS_ENTRADA].copy()
    d["Therapy_Attendance"] = d["Therapy_Attendance"].fillna("Unknown")                 # regla R6
    d["Overwork_Flag"] = (d["Work_Hours_Per_Week"] > 50).astype(float)
    d["Sleep_Deficit_Hours"] = (7 - d["Sleep_Hours"]).clip(lower=0)
    d["Psych_Distress_Index"] = pd.concat([d["Anxiety_Score"], d["Depression_Score"],
                                           100 - d["Mood_Score"], 100 - d["Emotional_Stability"]], axis=1).mean(axis=1, skipna=True)
    ejercicio_activo = d["Exercise_Frequency"].isin(["Weekly", "Daily"]).astype(float)
    d["Healthy_Habits_Count"] = d["Healthy_Diet"] + (1 - d["Alcohol_Consumption"]) + (1 - d["Smoking"]) + ejercicio_activo
    if derivadas:
        d = d.rename(columns={canonico: real for canonico, real in derivadas.items() if canonico != real})
    return d


def predecir(df, bundle):
    """Devuelve (probabilidades [n x 3] en el orden Low, Moderate, High; matriz transformada)."""
    X = pd.DataFrame(bundle["preprocesador"].transform(preparar(df, bundle.get("derivadas"))), columns=bundle["nombres_features"])
    return bundle["modelo"].predict_proba(X), X


def nombre_legible(variable):
    """'Occupation_Doctor' -> 'Ocupación: Médico/a'."""
    if variable in ETIQUETAS_VARIABLES:
        return ETIQUETAS_VARIABLES[variable]
    for col in CATEGORIAS:
        if variable.startswith(col + "_"):
            valor = variable[len(col) + 1:]
            return f"{ETIQUETAS_VARIABLES[col]}: {CATEGORIAS_ES[col].get(valor, valor)}"
    return variable


def contribuciones(fila_transformada, bundle, clase="High"):
    """Aporte de cada variable a la puntuación de una clase (coeficiente x valor estandarizado). Solo para modelos lineales."""
    modelo = bundle["modelo"]
    if not hasattr(modelo, "coef_"):
        return None
    k = list(bundle["clases"]).index(clase)
    valores = modelo.coef_[k] * np.asarray(fila_transformada).ravel()
    canonicos = bundle.get("nombres_canonicos", bundle["nombres_features"])
    serie = pd.Series(valores, index=[nombre_legible(n) for n in canonicos])
    return serie.sort_values()


def plantilla_csv():
    """Tres filas de ejemplo (perfil promedio, de riesgo alto y de riesgo bajo) con todas las columnas requeridas."""
    return pd.DataFrame([PERFIL_PROMEDIO, PERFIL_RIESGO_ALTO, PERFIL_RIESGO_BAJO])[COLUMNAS_ENTRADA]
