import streamlit as st
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

st.set_page_config(page_title="ArkSPR - Generador de SRS", layout="wide")

# Sidebar
with st.sidebar:
    st.title("Configuración")
    api_key = st.text_input("Gemini API Key", type="password", value=os.getenv("GEMINI_API_KEY", ""))
    if api_key:
        os.environ["GEMINI_API_KEY"] = api_key
        st.success("API Key configurada")
    else:
        st.warning("Falta API Key")
    
    st.divider()
    st.info("ArkSPR utiliza Gemini 1.5 Pro y LangGraph para orquestar la generación de requerimientos.")

# Main UI
st.title("📝 ArkSPR: Generador de SRS")
st.write("Bienvenido. Describe el software que deseas documentar para comenzar a extraer los requerimientos.")

# Inicializar historial de chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Mostrar mensajes anteriores
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input de chat
if prompt := st.chat_input("¿En qué puedo ayudarte hoy?"):
    # Agregar mensaje del usuario al historial
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Procesar con el orquestador LangGraph
    from orchestrator.graph import orchestrator, RequirementExtraction
    
    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            # Inicializar estado para el grafo
            initial_state = {
                "messages": st.session_state.messages,
                "requirements": RequirementExtraction(),
                "next_step": ""
            }
            
            # Ejecutar el orquestador (sincrónicamente por simplicidad en MVP)
            final_state = orchestrator.invoke(initial_state)
            
            # Obtener la última respuesta del asistente
            response = final_state["messages"][-1]["content"]
            st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})
