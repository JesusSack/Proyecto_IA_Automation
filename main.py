import os
import requests
import time
from bs4 import BeautifulSoup
from google.oauth2 import service_account
from googleapiclient.discovery import build
from openai import OpenAI
import base64
import datetime

OPENAI_API_KEY = ""    # Colocar API 
SPREADSHEET_ID = ""    # Colocar ID       
CREDENTIALS_FILE = '' # Colocar Credecial
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

client = OpenAI(api_key=OPENAI_API_KEY)

def obtener_credenciales():
    return service_account.Credentials.from_service_account_file(
        CREDENTIALS_FILE, scopes=SCOPES)

def obtener_lista_urls():
    """Lee todas las URLs desde A2 hasta A10"""
    print("📡 1. Leyendo lista de tareas en Google Sheets...")
    creds = obtener_credenciales()
    service = build('sheets', 'v4', credentials=creds)
    
    result = service.spreadsheets().values().get(
        spreadsheetId=SPREADSHEET_ID, range="A2:A10"
    ).execute()
    
    filas = result.get('values', [])
    lista_limpia = [fila[0] for fila in filas if fila] 
    
    print(f"📋 Se encontraron {len(lista_limpia)} noticias para procesar.")
    return lista_limpia

def scrapear_web(url):
    print(f"   🕷️ Scrapeando: {url[:40]}...") 
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        for s in soup(["script", "style", "nav", "footer"]): s.extract()
        texto = soup.get_text()
        return texto[:8000] 
    except Exception as e:
        print(f"   ❌ Error en esta URL: {e}")
        return None

def analizar_con_ia(texto):
    print("   🧠 Analizando con IA...")
    prompt = f"Resume este texto en 1 frase clave de impacto y detecta el sentimiento (Positivo/Negativo). Texto: {texto}"
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except: return None

def guardar_fila(url, reporte):
    print("   💾 Guardando resultado...")
    try:
        creds = obtener_credenciales()
        service = build('sheets', 'v4', credentials=creds)
        
        fila = [[str(datetime.date.today()), url, reporte]]
        
        service.spreadsheets().values().append(
            spreadsheetId=SPREADSHEET_ID,
            range="A15", 
            valueInputOption="RAW",
            body={'values': fila}
        ).execute()
        return True
    except Exception as e:
        print(f"   ❌ Error guardando: {e}")
        return False
    
   # ---FUNCIONES MULTIMODALES ---

def analizar_imagen(archivo_imagen_bytes):
    """Envía una imagen a GPT-4o para que la describa y analice"""
    print("   👁️ Analizando imagen...")
    
    # 1. Convertir la imagen a Base64 (formato que entiende OpenAI)
    imagen_b64 = base64.b64encode(archivo_imagen_bytes).decode('utf-8')
    
    prompt = "Eres un experto analista. Describe detalladamente qué ves en esta imagen y qué implicaciones tiene para un negocio."
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o", # Modelo con visión
            messages=[
                {"role": "user", "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{imagen_b64}"}}
                ]}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"❌ Error Visión: {e}")
        return None

def analizar_audio_video(archivo_path):
    """Usa WHISPER para transcribir audio/video y luego GPT-4 para analizar el texto"""
    print("   👂 Escuchando archivo...")
    
    try:
        # 1. Transcribir (Convertir audio a texto)
        audio_file = open(archivo_path, "rb")
        transcripcion = client.audio.transcriptions.create(
            model="whisper-1", 
            file=audio_file
        )
        texto_extraido = transcripcion.text
        print(f"   📝 Transcripción: {texto_extraido[:50]}...")
        
        # 2. Analizar ese texto con tu función de siempre
        return analizar_con_ia(texto_extraido)
        
    except Exception as e:
        print(f"❌ Error Audio/Video: {e}")
        return None

if __name__ == "__main__":
    print("--- 🏭 INICIANDO FACTORÍA DE CONTENIDOS 🏭 ---")
    
    urls = obtener_lista_urls()
    
    if not urls:
        print("❌ No encontré URLs en el rango A2:A10.")
    else:
        for i, url in enumerate(urls):
            print(f"\n🔄 Procesando noticia {i+1} de {len(urls)}...")
            
            texto = scrapear_web(url)
            if texto:
                reporte = analizar_con_ia(texto)
                if reporte:
                    guardar_fila(url, reporte)
                else:
                    print("   ⚠️ Saltando: Falló IA")
            else:
                print("   ⚠️ Saltando: Falló Scraping")
            
            time.sleep(1)

    print("\n" + "="*50)
    print("✅ PROCESO MASIVO TERMINADO")
    print("Revisa tu Google Sheet (a partir de la fila 15).")
    print("="*50)