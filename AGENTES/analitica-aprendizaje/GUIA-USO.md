# Guía de Uso — Skill Maestro de Analítica del Aprendizaje (UCB)

El Skill Maestro `analitica-aprendizaje` coordina la ejecución secuencial de las cuatro habilidades especializadas de la UCB:
1. `ucb-preparar-datos` (Etapa 1: Preparar)
2. `ucb-procesar-datos` (Etapa 2: Procesar)
3. `ucb-analizar-datos` (Etapa 3: Analizar)
4. `ucb-visualizar-datos` (Etapa 4: Visualizar)

---

## Invocación Rápida

El agente activará automáticamente este flujo cuando el usuario ejecute:
- `/analitica-aprendizaje`
- `analitica-aprendizaje`
- `Quiero hacer el análisis completo de mi materia`
- `Ciclo completo de analítica del aprendizaje`

---

## Estructura del Directorio de Resultados

Al finalizar el ciclo de 4 etapas, la carpeta de resultados tendrá esta estructura organizada:

```text
NOMBRE_CARPETA-REV/
├── bases_de_datos/
│   ├── BASE_INTEGRADA.xlsx          (Etapa 1: Base cruda consolidada + 7 hojas auditoría)
│   ├── BASE_DATOS_DEPURADA.xlsx     (Etapa 2: Base anonimizada, limpia y con escalas unificadas)
│   ├── EQUIVALENCIA_CODIGOS.xlsx    (Etapa 2: Clave privada código <-> estudiante)
│   └── RESULTADOS_ANALISIS.xlsx     (Etapa 3: Estadísticas, perfiles, hallazgos y prioridades)
├── RESULTADOS/
│   ├── ETAPA 2 - PROCESAR/
│   │   └── INFORME_PROCESAMIENTO.docx
│   ├── ETAPA 3 - ANALIZAR/
│   │   ├── INFORME_FINAL_ANALISIS.docx
│   │   └── graficos/
│   │       ├── g1_distribucion_rendimiento.png
│   │       ├── g2_comparacion_grupos.png
│   │       └── ...
│   └── ETAPA 4 - VISUALIZAR/
│       └── DASHBOARD_ANALISIS.html   (Tablero interactivo autónomo offline)
├── INFORME_PREPARACION.md            (Etapa 1: Bitácora de integración)
└── manifiesto.json                   (Etapa 1: Inventario técnico de archivos procesados)
```
