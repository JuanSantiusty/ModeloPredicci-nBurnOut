# Sistema para la Predicción del Riesgo de Burnout

Prototipo académico (Universidad del Cauca · Inteligencia de datos · CRISP-DM, Fase 6: Despliegue). Aplicación Streamlit que
estima el riesgo de burnout (bajo, moderado o alto) con una regresión logística entrenada en un dataset **sintético**.
No es una herramienta de diagnóstico.

## Páginas
| Página | Ruta | Qué hace |
|---|---|---|
| Inicio | `/` | Presentación y resultados principales |
| Dashboard | `/Dashboard` | Métricas, matriz de confusión, comparación de modelos, variables influyentes y equidad |
| Predicción | `/Prediccion` | Formulario para una persona: nivel de riesgo, probabilidades y factores clave |
| Predicción masiva | `/Prediccion_Masiva` | Sube un CSV, valida las columnas y descarga el resultado |
| Acerca | `/Acerca` | Objetivo, fases del proyecto, datos, limitaciones |

## Estructura
```
requirements.txt              <- dependencias (en la RAÍZ del repositorio)
.streamlit/config.toml        <- colores y tema
app-principal/
├── app.py                    <- punto de entrada y menú de navegación
├── config.py                 <- rutas, campos del formulario, textos
├── paginas/                  <- una página por archivo
├── utils/
│   ├── modelo.py             <- validación, preparación (Fase 3) y predicción
│   ├── recursos.py           <- carga del modelo con caché
│   └── estilos.py            <- CSS y componentes visuales
├── artefactos/
│   ├── modelo_burnout.joblib       <- preprocesador de la Fase 3 + modelo + versiones
│   └── resultados_dashboard.json   <- cifras del Dashboard
└── assets/logo.png           <- (opcional) logo de la universidad
```

## Ejecutar en el computador
```
python -m venv .venv
.venv\Scripts\activate          # en Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app-principal/app.py
```

## Desplegar en Streamlit Community Cloud
1. Subir este contenido al repositorio de GitHub.
2. En share.streamlit.io, la app debe tener **Main file path = `app-principal/app.py`**.
3. `requirements.txt` debe estar en la raíz del repositorio. Si ya hay uno dentro de `app-principal/`, bórrelo para evitar confusiones.
4. Después de cada cambio en GitHub, la app se actualiza sola (o con *Reboot app* en el menú «Manage app»).

## Actualizar el modelo
El modelo y las cifras del Dashboard salen del notebook de la Fase 5 (celda «Exportar artefactos para el despliegue»), que crea la
carpeta `Fase6_artefactos/` con `modelo_burnout.joblib`, `resultados_dashboard.json` y un `requirements.txt` con la versión exacta
de scikit-learn. Copie esos tres archivos al repositorio (los dos primeros a `app-principal/artefactos/`).

> **Regla importante:** un modelo guardado con scikit-learn solo se puede cargar con la misma versión de scikit-learn. Si el
> `requirements.txt` no coincide con la versión del notebook donde se guardó el modelo, la app mostrará un error al cargarlo.

## Problemas frecuentes
* **`ModuleNotFoundError: No module named 'joblib'`** (o `sklearn`): Streamlit Cloud no instaló las dependencias. Revise que
  `requirements.txt` esté en la raíz y abra *Manage app → logs* para ver si la instalación falló (versiones que no existen o que no
  son compatibles con la versión de Python elegida en *Advanced settings*).
* **Error al cargar el modelo:** casi siempre es una diferencia de versión de scikit-learn (ver la regla de arriba).
