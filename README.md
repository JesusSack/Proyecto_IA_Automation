# 🧠 AI Multimodal Intelligence Dashboard

Aplicación de **Inteligencia de Negocios y Análisis de Mercado** potenciada por IA Generativa.
Este sistema permite la ingesta y análisis de información multimodal (Texto, Web, Imágenes y Audio/Video) para extraer insights estratégicos en tiempo real.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![OpenAI](https://img.shields.io/badge/AI-GPT--4o%20%7C%20Whisper-green)

## 🚀 Funcionalidades Principales

### 1. 🔍 Análisis Web (Web Scraping)
- Extracción automática de noticias eliminando publicidad y ruido (`BeautifulSoup`).
- Resumen ejecutivo y detección de oportunidades de negocio.

### 2. 🏭 Procesamiento Masivo (Batch Processing)
- Conexión directa con **Google Sheets API**.
- Capacidad de leer listas de URLs, procesarlas en cola y volcar los resultados en una base de datos en la nube automáticamente.

### 3. 👁️ Visión Computacional (Multimodalidad)
- Análisis de imágenes (gráficos de bolsa, productos, capturas) utilizando **GPT-4o**.
- Interpretación de contexto visual para reportes.

### 4. 👂 Transcripción de Audio/Video
- Uso del modelo **Whisper** para transcribir audios, entrevistas o videos (mp3, mp4).
- Análisis de sentimiento sobre el texto transcrito.

## 🛠️ Stack Tecnológico

- **Frontend:** Streamlit (Interfaz reactiva y responsive).
- **Backend:** Python.
- **Modelos IA:** OpenAI GPT-4o-mini (Texto), GPT-4o (Visión), Whisper-1 (Audio).
- **Integraciones:** Google Sheets API, Google Drive API.

## 📋 Instalación y Uso

1. Clonar el repositorio.
2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
3. Configurar credenciales:

Añadir credenciales_google.json en la raíz.

Configurar OPENAI_API_KEY en el script o variables de entorno.

4. Ejecutar la aplicación:
   streamlit run app.py  


Proyecto desarrollado como solución de automatización de procesos mediante IA