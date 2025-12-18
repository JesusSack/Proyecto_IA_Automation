import streamlit as st
import time
import os
import tempfile 
import main as motor 

st.set_page_config(page_title="Agente Multimodal IA", page_icon="🧠", layout="wide")

st.title("🧠 IA Multimodal: Texto, Visión y Oído")
st.markdown("---")

tab1, tab2, tab3 = st.tabs(["🔍 Análisis Web", "🏭 Proceso Masivo", "🎨 Multimedia (Img/Audio/Video)"])

with tab1:
    st.subheader("Analizar Noticia Web")
    url = st.text_input("URL de la noticia:")
    if st.button("Analizar Web", type="primary"):
        with st.spinner("Trabajando..."):
            texto = motor.scrapear_web(url)
            if texto:
                reporte = motor.analizar_con_ia(texto)
                st.info(reporte)
                motor.guardar_fila(url, reporte)
                st.toast("Guardado!")

with tab2:
    st.subheader("Carga Masiva de URLs")
    urls_text = st.text_area("Lista de URLs:", height=150)
    if st.button("🚀 PROCESAR LISTA"):
        lista = [l.strip() for l in urls_text.split('\n') if l.strip()]
        progreso = st.progress(0)
        for i, u in enumerate(lista):
            t = motor.scrapear_web(u)
            if t:
                r = motor.analizar_con_ia(t)
                if r:
                    motor.guardar_fila(u, r)
                    with st.expander(f"✅ {u[:40]}..."): st.write(r)
            progreso.progress((i+1)/len(lista))
        st.success("¡Listo!")

with tab3:
    col1, col2 = st.columns(2)
    
    with col1:
        st.header("📸 Imágenes")
        st.markdown("Sube una foto, gráfico o captura de pantalla.")
        imagen = st.file_uploader("Sube tu imagen (PNG, JPG)", type=['png', 'jpg', 'jpeg'])
        
        if imagen:
            st.image(imagen, caption="Imagen cargada", use_container_width=True)
            if st.button("👁️ Analizar Imagen"):
                with st.spinner("La IA está mirando la imagen..."):
                    bytes_data = imagen.getvalue()
                    analisis = motor.analizar_imagen(bytes_data)
                    
                    if analisis:
                        st.success("Análisis Visual Completado:")
                        st.info(analisis)
                        motor.guardar_fila("ARCHIVO_IMAGEN", analisis)
    
    with col2:
        st.header("🎵 Audio y Video")
        st.markdown("Sube una canción, nota de voz o video (MP3, MP4).")
        archivo_av = st.file_uploader("Sube audio/video", type=['mp3', 'wav', 'mp4', 'm4a'])
        
        if archivo_av:
            st.audio(archivo_av) if 'mp' in archivo_av.type or 'wav' in archivo_av.type else st.video(archivo_av)
            
            if st.button("👂 Analizar Contenido"):
                with st.spinner("Escuchando y transcribiendo..."):
                    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{archivo_av.name.split('.')[-1]}") as tmp_file:
                        tmp_file.write(archivo_av.getvalue())
                        tmp_path = tmp_file.name
                    
                    analisis = motor.analizar_audio_video(tmp_path)
                    
                    os.unlink(tmp_path)
                    
                    if analisis:
                        st.success("Análisis Auditivo Completado:")
                        st.info(analisis)
                        motor.guardar_fila(f"ARCHIVO_{archivo_av.name}", analisis)