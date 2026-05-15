---
name: requirement-extraction
description: Extracción y validación de requerimientos de software (SRS) siguiendo estándares de ArkSPR. Úsalo para identificar, redactar y validar Requerimientos Funcionales (RF) y No Funcionales (RNF) desde conversaciones.
---

# Skill: Extracción de Requerimientos (SRS)

Este skill guía la identificación, redacción y validación de requerimientos para el documento de Especificación de Requerimientos de Software (SRS).

## 1. Requerimientos Funcionales (RF)
- **ID Format:** `RF-XX` (ej. RF-01, RF-02).
- **Redacción:** Siempre usar verbos en **infinitivo** (ej. "Permitir", "Registrar", "Validar").
- **Atomicidad:** Cada RF debe describir una única acción o funcionalidad.
- **Prioridad:** Clasificar como Alta, Media o Baja.

## 2. Requerimientos No Funcionales (RNF)
- **ID Format:** `RNF-XX` (ej. RNF-01).
- **Categorías Estándar:**
  - **Rendimiento:** Tiempos de respuesta, concurrencia.
  - **Seguridad:** Autenticación, cifrado, integridad.
  - **Usabilidad:** Facilidad de uso, accesibilidad.
  - **Disponibilidad:** Tiempo de actividad, recuperación.
  - **Mantenibilidad:** Documentación, estándares de código.

## 3. Estrategia de Elicitación y Preguntas
Cuando un requerimiento sea vago o ambiguo, el agente debe:
1. **Identificar la ambigüedad:** Señalar específicamente qué falta (ej. "¿Quién realiza la acción?", "¿Qué sucede si falla?").
2. **Formular Preguntas de Clarificación:**
   - **Cerradas:** Para confirmar datos técnicos (ej. "¿El tiempo de respuesta debe ser < 2s?").
   - **Abiertas:** Para explorar procesos (ej. "¿Cómo debería ser el flujo de recuperación de contraseña?").
3. **Uso de la Matriz de Interacción:** Consultar `references/interaccion.md` para elegir el tipo de pregunta adecuado según el contexto.

## 4. Validación y Criterios de Aceptación
Un requerimiento se considera válido si:
- Tiene un ID único.
- No contiene ambigüedades (adjetivos subjetivos como "rápido", "fácil").
- Es testeable (se puede verificar su cumplimiento).
- Está alineado con el nombre del proyecto detectado.

## 5. Salida Estructurada
Forzar siempre la salida hacia el modelo `RequirementExtraction` definido en `src/orchestrator/models.py`.
