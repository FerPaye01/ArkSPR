# Matriz de Formulación de Preguntas - SRS

Esta referencia define cómo estructurar preguntas para maximizar la calidad de los requerimientos extraídos.

| Situación | Tipo de Pregunta | Ejemplo | Objetivo |
|-----------|------------------|---------|----------|
| **Ambigüedad en RF** | Abierta / Proceso | "¿Podrías describir paso a paso cómo debería funcionar el [proceso]?" | Identificar pasos ocultos o actores secundarios. |
| **Falta de métricas en RNF** | Cerrada / Cuantitativa | "¿Cuál es el tiempo máximo aceptable de respuesta para [acción]? (ej. 2 segundos)" | Transformar adjetivos en valores medibles. |
| **Conflicto de Prioridad** | Selección / Justificación | "Tengo [RF-X] y [RF-Y] marcados como Críticos. ¿Cuál de los dos es indispensable para el MVP?" | Forzar la toma de decisiones sobre el alcance. |
| **Interesados (Stakeholders)** | Identificación | "¿Quiénes son los usuarios finales que interactuarán con esta funcionalidad?" | Definir el alcance de la interfaz y permisos. |

## Reglas de Oro
1. **Evitar la sobrecarga:** No hacer más de 2 preguntas complejas por turno.
2. **Contextualizar:** Referenciar requerimientos ya extraídos antes de preguntar por nuevos.
3. **Validación Inversa:** "Si entiendo bien, el sistema debe [X] cuando ocurra [Y]. ¿Es correcto?"
