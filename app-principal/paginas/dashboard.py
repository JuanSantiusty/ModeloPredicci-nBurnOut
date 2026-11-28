import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from config import COLOR_CLASE, NOMBRE_CLASE
from utils.estilos import hero
from utils.modelo import nombre_legible
from utils.recursos import resultados_o_detener

plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 10})
r = resultados_o_detener()
elegido = r["modelo"]
test = next(m for m in r["metricas_test"] if m["index"] == elegido)
val = next(m for m in r["metricas_validacion"] if m["index"] == elegido)
clases = ["Low", "Moderate", "High"]

hero("DASHBOARD", "Desempeño del modelo",
     f"Resultados del modelo elegido ({elegido}, variante {r['variante']}) en los conjuntos de validación y prueba de la Fase 5.",
     chips=[f"{r['registros']['train']:,} registros de entrenamiento".replace(",", "."), f"{r['n_variables']} variables", r["regla_decision"]])

t1, t2, t3, t4 = st.tabs(["Resumen", "Comparación de modelos", "Variables influyentes", "Equidad"])

# ------------------------------------------------------------------ Resumen
with t1:
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("F1 macro (test)", f"{test['f1_macro']:.3f}", help="Promedio del F1 de las tres clases; todas pesan igual.")
    m2.metric("Recall de riesgo alto", f"{test['recall_high']:.3f}", help="De cada 100 personas con riesgo alto, cuántas detecta el modelo.")
    m3.metric("Exactitud", f"{test['accuracy']:.3f}")
    m4.metric("ROC AUC", f"{test['roc_auc']:.3f}", help="Qué tan bien ordena a las personas de menor a mayor riesgo.")
    st.caption(f"IC 95 % del F1 macro en test: [{r['ic95_f1_macro_test'][0]:.3f}, {r['ic95_f1_macro_test'][1]:.3f}] · "
               f"del recall de riesgo alto: [{r['ic95_recall_high_test'][0]:.3f}, {r['ic95_recall_high_test'][1]:.3f}] · "
               f"F1 macro en validación: {val['f1_macro']:.3f}")

    izq, der = st.columns(2)
    with izq:
        st.markdown("**Matriz de confusión (conjunto de prueba)**")
        cm = pd.DataFrame(r["matriz_confusion_test"]).values
        fig, ax = plt.subplots(figsize=(4.6, 3.8))
        ax.imshow(cm, cmap="Blues")
        etiquetas = [NOMBRE_CLASE[c] for c in clases]
        ax.set_xticks(range(3)); ax.set_xticklabels(etiquetas); ax.set_yticks(range(3)); ax.set_yticklabels(etiquetas)
        ax.set_xlabel("Predicción"); ax.set_ylabel("Clase real")
        for i in range(3):
            for j in range(3):
                ax.text(j, i, f"{cm[i, j]:,}".replace(",", "."), ha="center", va="center",
                        color="white" if cm[i, j] > cm.max() * 0.55 else "#1c2433")
        st.pyplot(fig); plt.close(fig)
    with der:
        st.markdown("**Desempeño por nivel de riesgo (prueba)**")
        filas = [{"Nivel": NOMBRE_CLASE[c], "Precisión": r["por_clase_test"][c]["precision"], "Recall": r["por_clase_test"][c]["recall"],
                  "F1": r["por_clase_test"][c]["f1-score"], "Personas": int(r["por_clase_test"][c]["support"])} for c in clases]
        st.dataframe(pd.DataFrame(filas).style.format({"Precisión": "{:.3f}", "Recall": "{:.3f}", "F1": "{:.3f}"}), hide_index=True)
        fig, ax = plt.subplots(figsize=(4.6, 2.3))
        valores = [r["distribucion_clases_test"][c] for c in clases]
        ax.bar([NOMBRE_CLASE[c] for c in clases], valores, color=[COLOR_CLASE[c] for c in clases])
        ax.set_ylabel("Personas"); ax.set_title("Distribución real en el conjunto de prueba", fontsize=10)
        st.pyplot(fig); plt.close(fig)

    alto = r["matriz_confusion_test"][2]
    st.info(f"De {sum(alto):,} personas con riesgo alto en el conjunto de prueba, el modelo detectó {alto[2]:,} "
            f"y dejó {alto[1]:,} como riesgo moderado y {alto[0]:,} como riesgo bajo.".replace(",", "."))

    st.markdown("**Criterios de éxito**")
    criterios = pd.DataFrame(r["criterios"]).rename(columns={"criterio": "Criterio", "meta": "Meta", "resultado": "Resultado", "cumple": "¿Cumple?"})
    criterios["¿Cumple?"] = criterios["¿Cumple?"].map({True: "Sí", False: "No"})
    st.dataframe(criterios, hide_index=True)

# ------------------------------------------------------------------ Comparación de modelos
with t2:
    st.markdown("**Modelos comparados** (entrenados solo con *train*; la elección se hizo con *validación*)")
    def tabla(lista):
        d = pd.DataFrame(lista).rename(columns={"index": "Modelo", "f1_macro": "F1 macro", "recall_high": "Recall alto",
                                                 "precision_high": "Precisión alto", "balanced_acc": "Exactitud balanceada",
                                                 "accuracy": "Exactitud", "roc_auc": "ROC AUC", "segundos_entrenar": "Entrenamiento (s)"})
        return d.style.format({c: "{:.3f}" for c in d.columns if c not in ("Modelo", "Entrenamiento (s)")} | {"Entrenamiento (s)": "{:.1f}"}, na_rep="")
    st.markdown("Validación"); st.dataframe(tabla(r["metricas_validacion"]), hide_index=True)
    st.markdown("Prueba (solo confirmación)"); st.dataframe(tabla(r["metricas_test"]), hide_index=True)
    st.markdown("**¿Las diferencias son reales?** Comparación con *bootstrap* pareado en validación (diferencia de F1 macro e intervalo de confianza del 95 %):")
    b = pd.DataFrame(r["comparacion_bootstrap_val"]).rename(columns={"index": "Comparación", "diferencia media F1 macro": "Diferencia media",
                                                                    "IC95% inferior": "IC 95 % inferior", "IC95% superior": "IC 95 % superior"})
    st.dataframe(b.style.format({c: "{:+.4f}" for c in b.columns if c != "Comparación"}), hide_index=True)
    st.write("Cuando el intervalo incluye el cero, los modelos no se pueden distinguir; en ese caso se elige el más simple. "
             "Por eso el modelo final es una regresión logística y no un Random Forest.")
    st.markdown("**Ajuste del umbral para detectar más casos de riesgo alto** (validación)")
    u = pd.DataFrame(r["umbrales_val"]).rename(columns={"umbral": "Umbral", "recall_high": "Recall alto", "precision_high": "Precisión alto",
                                                        "f1_macro": "F1 macro", "recall_min_clase": "Recall mínimo por clase",
                                                        "falsas_alarmas_High": "Falsas alarmas"})
    u["Umbral"] = u["Umbral"].astype(str)
    st.dataframe(u.style.format({c: "{:.3f}" for c in u.columns if c not in ("Umbral", "Falsas alarmas")}), hide_index=True)
    st.caption("Bajar el umbral detecta más casos de riesgo alto, pero aumenta las falsas alarmas y baja el recall del nivel moderado.")

# ------------------------------------------------------------------ Variables influyentes
with t3:
    st.markdown("**Variables que más influyen en el modelo**")
    imp = pd.Series(r["importancia"]).sort_values()
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.barh([nombre_legible(v) for v in imp.index], imp.values, color="#1b5f8c")
    ax.set_xlabel("Caída del F1 macro al desordenar la variable (validación)")
    st.pyplot(fig); plt.close(fig)
    st.write("El **índice de malestar psicológico** resume cuatro síntomas (ansiedad, depresión, ánimo y estabilidad emocional), por eso "
             "comparte información con ellos. El modelo se apoya sobre todo en síntomas psicométricos y muy poco en variables laborales "
             "o de estilo de vida, algo propio de este dataset sintético.")

# ------------------------------------------------------------------ Equidad
with t4:
    st.markdown("**Desempeño por grupo en el conjunto de prueba**")
    st.write("`Gender`, `Age` y `Country` no se usan como variables del modelo; se conservaron aparte para revisar si el desempeño es parecido entre grupos.")
    for titulo, clave in [("Por género", "equidad_genero"), ("Por grupo de edad", "equidad_edad")]:
        d = pd.DataFrame(r[clave]).rename(columns={"grupo": "Grupo", "n": "Personas", "f1_macro": "F1 macro", "recall_high": "Recall alto"})
        st.markdown(titulo)
        st.dataframe(d.style.format({"F1 macro": "{:.3f}", "Recall alto": "{:.3f}"}), hide_index=True)
    st.caption("Se omiten los grupos con menos de 50 registros. Aunque las brechas son pequeñas, conviene vigilar el recall de riesgo alto por grupo.")
