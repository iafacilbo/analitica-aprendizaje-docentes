# Flujo Completo del Ciclo de Analítica del Aprendizaje (UCB)

Este documento describe la arquitectura metodológica, las fronteras entre etapas y la cadena de custodia de datos del ciclo completo de analítica del aprendizaje implementado para la Universidad Católica Boliviana (UCB).

```mermaid
flowchart TD
    subgraph E1["ETAPA 1: PREPARAR (ucb-preparar-datos)"]
        A[Archivos sueltos de la materia] --> B[organizar.py]
        B --> C[BASE_INTEGRADA.xlsx]
        B --> C1[INFORME_PREPARACION.md]
    end

    subgraph E2["ETAPA 2: PROCESAR (ucb-procesar-datos)"]
        C --> D[procesar.py]
        D --> E[BASE_DATOS_DEPURADA.xlsx]
        D --> E1[EQUIVALENCIA_CODIGOS.xlsx]
        D --> E2[INFORME_PROCESAMIENTO.docx]
    end

    subgraph E3["ETAPA 3: ANALIZAR (ucb-analizar-datos)"]
        E --> F[analizar.py]
        F --> G[RESULTADOS_ANALISIS.xlsx]
        F --> G1[INFORME_FINAL_ANALISIS.docx]
        F --> G2[Graficos PNG]
    end

    subgraph E4["ETAPA 4: VISUALIZAR (ucb-visualizar-datos)"]
        G --> H[visualizar.py]
        H --> I[DASHBOARD_ANALISIS.html]
    end
```

---

## 1. Principios y Fronteras Invariables

| Regla de Oro | Lo que hace la etapa | Lo que tiene ESTRICTAMENTE PROHIBIDO |
|---|---|---|
| **Etapa 1: PREPARAR** | Consolida y preserva la evidencia tal como vino; audita discrepancias. | **NO limpia**, no convierte escalas, no promedia, no anonimiza, no separa abandonos. |
| **Etapa 2: PROCESAR** | Transforma datos: anonimiza, estandariza escalas según normativa, clasifica vacíos y separa abandonos. | **NO analiza**, no calcula nota final, no correlaciona, no infiere perfiles ni califica el desempeño. |
| **Etapa 3: ANALIZAR** | Contrasta hipótesis, cruza variables con rigor estadístico y ajuste múltiple, genera indicadores y prioridades. | **NO limpia datos**, no inventa conclusiones sin respaldo estadístico, no acusa ni emite juicios éticos. |
| **Etapa 4: VISUALIZAR** | Proyecta los hallazgos en un tablero offline (HTML+SVG) con balance 60/40. | **NO calcula cifras nuevas**, no pide nada a internet, no incluye nombres reales ni correos. |

---

## 2. Mapa de Pausas Obligatorias en la Conversación

El agente interactúa con el docente siguiendo una coreografía precisa de 8 pausas esenciales a lo largo de las 4 fases:

1. **Pausa 1.1 (E1 Encuadre):** Pregunta por la carpeta y la existencia de silabos o normativas de evaluación.
2. **Pausa 1.2 (E1 Inventario):** Presenta la tabla de archivos clasificados (CLAVE / NO CLAVE) y espera aprobación explícita antes de ejecutar.
3. **Pausa 2.1 (E2 Encuadre):** Pregunta si revisó la base integrada o si tiene observaciones preliminares.
4. **Pausa 2.2 (E2 Criterios):** Ejecuta `--proponer`, muestra las 4 tablas (identidad, escalas, anomalías, abandonos) y espera aprobación explícita antes de transformar.
5. **Pausa 3.1 (E3 Hipótesis):** Pregunta por intuiciones o sospechas y guía la formulación de una hipótesis comprobable (a: a quién compara, b: qué mide, c: dirección, d: período).
6. **Pausa 3.2 (E3 Plan Estadístico):** Ejecuta `--plan`, muestra las 5 tablas metodológicas y espera aprobación antes de calcular.
7. **Pausa 4.1 (E4 Encuadre):** Pregunta qué métrica o hallazgo clave desea destacar en la portada del tablero.
8. **Pausa 4.2 (E4 Plan Visual):** Ejecuta `--plan --destacar`, muestra las 4 tablas con la estructura de pestañas y espera confirmación antes de generar el HTML.

---

## 3. Garantías de Privacidad e Integridad

- **Trazabilidad cruzada:** Cada etapa emite una huella criptográfica/resumen de control que permite verificar que dos computadoras distintas producen exactamente el mismo resultado con los mismos datos.
- **Inviolabilidad de originales:** La carpeta original `NOMBRE_CARPETA` permanece intacta. Todo se genera en `NOMBRE_CARPETA-REV`.
- **Privacidad estricta:** Ningún dato personal (nombres, correos, identificadores del estudiante) queda registrado en el código fuente de los scripts ni en el tablero HTML proyectable.
