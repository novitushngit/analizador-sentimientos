# 🧠 Servicio Web de Análisis de Sentimientos (NLP)

**Estudiante:** [Tu Nombre Completo]  
**Asignatura:** Computación en La Nube — Ing. Asalia Zavala  

## 📋 Descripción del Servicio
Aplicación web desplegada en la nube capaz de clasificar automáticamente reseñas de clientes en tres categorías de sentimiento (**Positivo**, **Negativo** o **Neutral**) junto con su porcentaje de confianza. El modelo utiliza un pipeline de Procesamiento de Lenguaje Natural basado en vectorización **TF-IDF** (unigramas y bigramas) y **Regresión Logística**, entrenado sobre una muestra balanceada de reseñas reales.

## 🔗 Enlaces del Proyecto
- **Aplicación en Producción (Streamlit):** [Pegar aquí tu URL de Streamlit al terminar la Fase 4]
- **Notebook de Entrenamiento (Google Colab):** [Pegar aquí tu enlace compartido de Colab con permiso de lectura]
- **Dataset Original (Kaggle):** [Amazon Fine Food Reviews](https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews)

## 📊 Evidencia de Entrenamiento y Evaluación (Google Colab)
Métricas de exactitud (*Accuracy*) y matriz de confusión obtenidas sobre el conjunto de prueba (20%):

![Métricas de Evaluación en Colab](captura_colab.png)

## 🚀 Evidencia de Despliegue en Producción (Streamlit)
Prueba en vivo del clasificador funcionando en Streamlit Community Cloud:

![Clasificador en Streamlit](captura_streamlit.png)