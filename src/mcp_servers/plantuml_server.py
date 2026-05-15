import zlib
import base64
from fastmcp import FastMCP

# Inicializamos el servidor FastMCP
mcp = FastMCP("PlantUML_Server")

def _encode_for_kroki(text: str) -> str:
    """Codifica el texto PlantUML en el formato requerido por Kroki.io"""
    compressed = zlib.compress(text.encode('utf-8'))
    return base64.urlsafe_b64encode(compressed).decode('utf-8')

@mcp.tool()
def generar_diagrama_uml(uml_syntax: str) -> str:
    """
    Genera un diagrama UML (Casos de Uso, Secuencia, etc.) a partir de sintaxis PlantUML.
    
    Args:
        uml_syntax: Sintaxis válida de PlantUML, debe comenzar con @startuml y terminar con @enduml.
    
    Returns:
        Un mensaje confirmando la generación con la URL de la imagen renderizada (PNG).
    """
    if not uml_syntax.strip().startswith("@startuml"):
        uml_syntax = f"@startuml\n{uml_syntax}\n@enduml"
        
    encoded = _encode_for_kroki(uml_syntax)
    url = f"https://kroki.io/plantuml/png/{encoded}"
    
    return f"Diagrama generado con éxito. Puedes ver la imagen en esta URL: {url}"

if __name__ == "__main__":
    # Ejecuta el servidor MCP
    mcp.run()
