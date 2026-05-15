from pydantic import BaseModel, Field
from typing import List, Optional

class FunctionalRequirement(BaseModel):
    id: str = Field(description="Identificador único del requerimiento (ej. RF-01)")
    description: str = Field(description="Descripción clara y concisa del requerimiento")
    priority: str = Field(description="Prioridad: Alta, Media, Baja")

class NonFunctionalRequirement(BaseModel):
    id: str = Field(description="Identificador único del requerimiento (ej. RNF-01)")
    category: str = Field(description="Categoría: Rendimiento, Seguridad, Usabilidad, etc.")
    description: str = Field(description="Descripción técnica del requerimiento")

class RequirementExtraction(BaseModel):
    functional_requirements: List[FunctionalRequirement] = Field(default_factory=list)
    non_functional_requirements: List[NonFunctionalRequirement] = Field(default_factory=list)
    project_name: Optional[str] = Field(None, description="Nombre del proyecto detectado")
