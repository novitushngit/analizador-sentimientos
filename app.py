import re
import joblib
import streamlit as st
import pandas as pd

# Configuración de la página
st.set_page_config(
    page_title="Analizador de Sentimientos NLP",
    page_icon="🧠",
    layout="centered"
)

# Función de limpieza idéntica a la del entrenamiento
def limpiar_texto(texto):
    texto = str(texto).lower()
    texto = re.sub(r'<.*?>', ' ', texto)
    texto = re.sub(r'http\S+|www\S+', '', texto)
    texto = re.sub(r'[^a-záéíóúñü\s]', '', texto)
    texto = re.sub(r'\s+', ' ', texto).strip()
    return texto

# Cargar modelo en caché para optimizar rendimiento en la nube
@st.cache_resource
def cargar_modelo():
    return joblib.load("modelo_sentimientos.joblib")

modelo = cargar_modelo()

# Interfaz de usuario
st.title("🧠 Analizador de Sentimientos en la Nube")
st.markdown(
    "Modelo de Procesamiento de Lenguaje Natural (**TF-IDF + Regresión Logística**) "
    "entrenado con reseñas de *Amazon Fine Food Reviews*."
)

st.info("💡 **Nota:** El modelo fue entrenado con reseñas en **inglés**, por lo que ofrece su máxima precisión con textos en ese idioma.")

resena = st.text_area(
    "Escribe o pega una reseña de producto:",
    height=140,
    placeholder="Ejemplo: This product exceeded my expectations, great quality and fast shipping!"
)

if st.button("Analizar Sentimiento", type="primary"):
    if not resena.strip():
        st.warning("Por favor, ingresa una reseña antes de analizar.")
    else:
        texto_limpio = limpiar_texto(resena)
        prediccion = modelo.predict([texto_limpio])[0]
        probabilidades = modelo.predict_proba([texto_limpio])[0]
        clases = modelo.classes_
        confianza = max(probabilidades) * 100

        st.divider()
        st.subheader("Resultado del Análisis")

        col1, col2 = st.columns(2)
        with col1:
            if prediccion == "Positivo":
                st.success(f"**Sentimiento:** {prediccion} 😊")
            elif prediccion == "Negativo":
                st.error(f"**Sentimiento:** {prediccion} 😠")
            else:
                st.warning(f"**Sentimiento:** {prediccion} 😐")

        with col2:
            st.metric(label="Confianza del Modelo", value=f"{confianza:.2f}%")

        # Gráfico de probabilidades por clase
        df_probs = pd.DataFrame({
            "Categoría": clases,
            "Probabilidad (%)": probabilidades * 100
        }).set_index("Categoría")

        st.bar_chart(df_probs)