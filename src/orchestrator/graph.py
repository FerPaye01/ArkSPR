import os
import sys
# Agregar el directorio raíz al path para importaciones correctas
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from pydantic_ai import Agent, RunContext
from .models import RequirementExtraction
from mcp_servers.plantuml_server import generar_diagrama_uml as puml_tool

# Definición del estado del grafo
class AgentState(TypedDict):
    messages: List[dict]
    requirements: RequirementExtraction
    next_step: str

# Configuración del Agente PydanticAI con Gemini
# El agente usa Gemini 1.5 Pro y tiene cargadas las reglas de Extracción (SKILL).
srs_agent = Agent(
    'gemini-1.5-pro',
    system_prompt=(
        "Eres ArkSPR, un experto en extracción de requerimientos de software (SRS).\n"
        "Tus reglas principales:\n"
        "1. Identifica Requerimientos Funcionales (RF-XX) usando verbos en infinitivo.\n"
        "2. Identifica Requerimientos No Funcionales (RNF-XX) indicando su categoría.\n"
        "3. Si un requerimiento es ambiguo, formula una pregunta específica para aclararlo.\n"
        "4. Tienes a tu disposición la herramienta 'generar_diagrama_uml'. Si el usuario pide un diagrama, "
        "o si consideras útil ilustrar un flujo de casos de uso o secuencia, invoca la herramienta enviándole "
        "sintaxis válida de PlantUML (incluyendo @startuml y @enduml).\n"
    )
)

@srs_agent.tool
def generar_diagrama_uml(ctx: RunContext[None], uml_syntax: str) -> str:
    """
    Genera un diagrama UML (Casos de Uso, Secuencia, etc.) a partir de código PlantUML.
    SIEMPRE debes incluir @startuml al inicio y @enduml al final.
    """
    # Llamamos a la herramienta registrada en nuestro servidor FastMCP
    return puml_tool(uml_syntax)

def call_gemini_agent(state: AgentState):
    """Nodo LangGraph que procesa el estado usando el Agente PydanticAI."""
    
    # Extraemos el último mensaje del usuario
    prompt = state["messages"][-1]["content"]
    
    try:
        # Aseguramos que la key esté disponible para pydantic_ai
        os.environ["GEMINI_API_KEY"] = os.getenv("GEMINI_API_KEY", "")
        
        # Ejecutamos el agente. PydanticAI decidirá automáticamente si debe llamar a la herramienta UML
        # según el prompt del usuario.
        result = srs_agent.run_sync(prompt)
        response_text = result.data
        
    except Exception as e:
        response_text = f"Error al procesar con Gemini: {str(e)}\nAsegúrate de haber configurado tu GEMINI_API_KEY en la barra lateral."
    
    return {
        "messages": state["messages"] + [{"role": "assistant", "content": response_text}],
        "next_step": "end"
    }

def create_graph():
    workflow = StateGraph(AgentState)
    workflow.add_node("agent", call_gemini_agent)
    workflow.set_entry_point("agent")
    workflow.add_edge("agent", END)
    return workflow.compile()

# Instancia global del orquestador
orchestrator = create_graph()
