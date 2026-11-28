"""Configuración central de la app: rutas, variables del formulario y textos."""
from pathlib import Path

RUTA_APP = Path(__file__).resolve().parent


def _resolver(base, *partes):
    """Busca cada carpeta/archivo sin distinguir mayúsculas (GitHub y Linux sí las distinguen: 'Artefactos' != 'artefactos')."""
    ruta = base
    for parte in partes:
        if (ruta / parte).exists() or not ruta.exists():
            ruta = ruta / parte
            continue
        coincidencias = [p for p in ruta.iterdir() if p.name.lower() == parte.lower()]
        ruta = coincidencias[0] if coincidencias else ruta / parte
    return ruta


RUTA_BUNDLE = _resolver(RUTA_APP, "artefactos", "modelo_burnout.joblib")
RUTA_RESULTADOS = _resolver(RUTA_APP, "artefactos", "resultados_dashboard.json")
RUTA_LOGO = _resolver(RUTA_APP, "assets", "logo.png")   # opcional: poner aquí el logo de la universidad

TITULO_APP = "Sistema para la Predicción del Riesgo de Burnout"
UNIVERSIDAD = "Universidad del Cauca"

# Clases tal como las produce el modelo (orden = columnas de predict_proba)
CLASES = ["Low", "Moderate", "High"]
NOMBRE_CLASE = {"Low": "Bajo", "Moderate": "Moderado", "High": "Alto"}
COLOR_CLASE = {"Low": "#2e8b57", "Moderate": "#e0922f", "High": "#c0392b"}
MENSAJE_CLASE = {
    "Low": "El perfil ingresado se parece al de personas con riesgo bajo de burnout.",
    "Moderate": "El perfil muestra señales intermedias: conviene hacer seguimiento y revisar hábitos de trabajo y descanso.",
    "High": "El perfil se parece al de personas con riesgo alto de burnout: se recomienda priorizar una revisión con un profesional.",
}

# ---------------- Campos numéricos del formulario ----------------
# columna: etiqueta, mínimo, máximo, valor inicial (mediana del dataset), paso, ayuda
def _num(etiqueta, minimo, maximo, defecto, paso, ayuda):
    return {"etiqueta": etiqueta, "min": minimo, "max": maximo, "defecto": defecto, "paso": paso, "ayuda": ayuda,
            "entero": isinstance(paso, int)}

NUMERICAS = {
    "Work_Hours_Per_Week": _num("Horas de trabajo por semana", 20, 70, 45, 1, "Entre 20 y 70 horas."),
    "Monthly_Income_USD": _num("Ingreso mensual (USD)", 500, 12000, 6200, 100, "Entre 500 y 12.000 USD."),
    "Job_Satisfaction": _num("Satisfacción laboral", 1, 10, 6, 1, "1 = muy baja, 10 = muy alta."),
    "Work_Life_Balance": _num("Equilibrio entre vida laboral y personal", 1, 10, 6, 1, "1 = muy malo, 10 = muy bueno."),
    "Absenteeism_Days": _num("Días de ausencia laboral", 0, 30, 15, 1, "Días ausente en el periodo de referencia."),
    "Sleep_Hours": _num("Horas de sueño por noche", 4.0, 10.0, 7.0, 0.1, "Entre 4 y 10 horas."),
    "Physical_Activity_Hours": _num("Actividad física (horas por semana)", 0.0, 10.0, 5.0, 0.1, "Entre 0 y 10 horas."),
    "Meditation_Minutes": _num("Meditación (minutos)", 0, 60, 30, 1, "Minutos dedicados a meditación."),
    "Screen_Time_Hours": _num("Tiempo de pantalla (horas por día)", 2.0, 14.0, 8.0, 0.1, "Entre 2 y 14 horas."),
    "Social_Media_Hours": _num("Redes sociales (horas por día)", 0.0, 8.0, 4.0, 0.1, "Entre 0 y 8 horas."),
    "Gaming_Hours": _num("Videojuegos (horas por día)", 0.0, 6.0, 3.0, 0.1, "Entre 0 y 6 horas."),
    "Coffee_Cups_Per_Day": _num("Tazas de café por día", 0, 8, 4, 1, "Entre 0 y 8 tazas."),
    "Anxiety_Score": _num("Puntaje de ansiedad", 0, 100, 39, 1, "0 = sin ansiedad, 100 = máxima."),
    "Depression_Score": _num("Puntaje de depresión", 0, 100, 39, 1, "0 = sin síntomas, 100 = máximo."),
    "Mood_Score": _num("Estado de ánimo", 0, 100, 61, 1, "0 = muy bajo, 100 = muy alto."),
    "Emotional_Stability": _num("Estabilidad emocional", 0, 100, 60, 1, "0 = muy baja, 100 = muy alta."),
    "Productivity_Score": _num("Productividad autopercibida", 0, 100, 61, 1, "0 = muy baja, 100 = muy alta."),
    "Life_Satisfaction": _num("Satisfacción con la vida", 1, 10, 6, 1, "1 = muy baja, 10 = muy alta."),
}

BINARIAS = ["Alcohol_Consumption", "Smoking", "Healthy_Diet", "Chronic_Stress", "Family_History_Mental_Illness"]
DEFECTO_BINARIAS = {"Alcohol_Consumption": "No", "Smoking": "No", "Healthy_Diet": "Yes",
                    "Chronic_Stress": "No", "Family_History_Mental_Illness": "No"}

# Categorías válidas (valor canónico del dataset -> texto para mostrar)
CATEGORIAS_ES = {
    "Education_Level": {"High School": "Bachillerato", "Diploma": "Técnico / diploma", "Bachelor": "Pregrado",
                        "Master": "Maestría", "PhD": "Doctorado"},
    "Sleep_Quality": {"Poor": "Mala", "Average": "Regular", "Good": "Buena", "Excellent": "Excelente"},
    "Exercise_Frequency": {"Never": "Nunca", "Rarely": "Rara vez", "Weekly": "Semanal", "Daily": "Diario"},
    "Support_System": {"Poor": "Débil", "Average": "Regular", "Good": "Buena", "Excellent": "Excelente"},
    "Employment_Status": {"Employed": "Empleado", "Self-Employed": "Independiente", "Student": "Estudiante",
                          "Unemployed": "Desempleado"},
    "Remote_Work": {"Yes": "Sí", "No": "No", "Hybrid": "Híbrido"},
    "Therapy_Attendance": {"Yes": "Sí", "No": "No", "Unknown": "Prefiero no informar"},
    "Occupation": {"Accountant": "Contador/a", "Business Owner": "Dueño/a de negocio", "Chef": "Chef",
                   "Civil Engineer": "Ingeniero/a civil", "Data Scientist": "Científico/a de datos", "Designer": "Diseñador/a",
                   "Doctor": "Médico/a", "Farmer": "Agricultor/a", "Freelancer": "Freelance",
                   "HR Specialist": "Especialista en talento humano", "Lawyer": "Abogado/a",
                   "Marketing Manager": "Gerente de marketing", "Nurse": "Enfermero/a", "Pilot": "Piloto",
                   "Police Officer": "Policía", "Researcher": "Investigador/a", "Sales Executive": "Ejecutivo/a de ventas",
                   "Software Engineer": "Ingeniero/a de software", "Student": "Estudiante", "Teacher": "Docente"},
}
CATEGORIAS = {col: list(valores) for col, valores in CATEGORIAS_ES.items()}
DEFECTO_CATEGORIAS = {"Education_Level": "Bachelor", "Sleep_Quality": "Good", "Exercise_Frequency": "Weekly",
                      "Support_System": "Good", "Employment_Status": "Employed", "Remote_Work": "Hybrid",
                      "Therapy_Attendance": "No", "Occupation": "Teacher"}
SI_NO_ES = {"Yes": "Sí", "No": "No"}

ETIQUETAS_VARIABLES = {
    **{col: c["etiqueta"] for col, c in NUMERICAS.items()},
    "Alcohol_Consumption": "Consume alcohol", "Smoking": "Fuma", "Healthy_Diet": "Dieta saludable",
    "Chronic_Stress": "Estrés crónico", "Family_History_Mental_Illness": "Antecedentes familiares de enfermedad mental",
    "Education_Level": "Nivel educativo", "Sleep_Quality": "Calidad del sueño", "Exercise_Frequency": "Frecuencia de ejercicio",
    "Support_System": "Red de apoyo", "Employment_Status": "Situación laboral", "Remote_Work": "Trabajo remoto",
    "Therapy_Attendance": "Asistencia a terapia", "Occupation": "Ocupación",
    "Overwork_Flag": "Trabaja más de 50 h/semana", "Sleep_Deficit_Hours": "Déficit de sueño (horas)",
    "Psych_Distress_Index": "Índice de malestar psicológico", "Healthy_Habits_Count": "Hábitos saludables (0 a 4)",
}

# Secciones del formulario (cada sección es una pestaña)
SECCIONES = {
    "Trabajo": ["Work_Hours_Per_Week", "Monthly_Income_USD", "Job_Satisfaction", "Work_Life_Balance", "Absenteeism_Days",
                "Occupation", "Employment_Status", "Remote_Work"],
    "Sueño y hábitos": ["Sleep_Hours", "Sleep_Quality", "Physical_Activity_Hours", "Exercise_Frequency", "Meditation_Minutes",
                        "Screen_Time_Hours", "Social_Media_Hours", "Gaming_Hours", "Coffee_Cups_Per_Day",
                        "Alcohol_Consumption", "Smoking", "Healthy_Diet"],
    "Salud mental": ["Anxiety_Score", "Depression_Score", "Mood_Score", "Emotional_Stability", "Productivity_Score"],
    "Contexto personal": ["Education_Level", "Support_System", "Life_Satisfaction", "Chronic_Stress",
                          "Family_History_Mental_Illness", "Therapy_Attendance"],
}
COLUMNAS_ENTRADA = [c for columnas in SECCIONES.values() for c in columnas]
assert len(COLUMNAS_ENTRADA) == len(set(COLUMNAS_ENTRADA)) == 31

# Perfiles de ejemplo para la plantilla de predicción masiva
def _defectos():
    d = {c: v["defecto"] for c, v in NUMERICAS.items()}
    d.update(DEFECTO_BINARIAS); d.update(DEFECTO_CATEGORIAS)
    return d

PERFIL_PROMEDIO = _defectos()
PERFIL_RIESGO_ALTO = {**PERFIL_PROMEDIO, "Work_Hours_Per_Week": 64, "Sleep_Hours": 5.0, "Anxiety_Score": 82, "Depression_Score": 76,
                      "Mood_Score": 24, "Emotional_Stability": 28, "Productivity_Score": 30, "Chronic_Stress": "Yes",
                      "Healthy_Diet": "No", "Sleep_Quality": "Poor"}
PERFIL_RIESGO_BAJO = {**PERFIL_PROMEDIO, "Work_Hours_Per_Week": 36, "Sleep_Hours": 8.0, "Anxiety_Score": 14, "Depression_Score": 12,
                      "Mood_Score": 86, "Emotional_Stability": 85, "Productivity_Score": 85, "Sleep_Quality": "Excellent"}
