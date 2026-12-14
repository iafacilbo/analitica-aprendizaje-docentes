---
name: analitica-aprendizaje
description: >
  Skill maestro que orquesta de punta a punta el ciclo completo de analitica del
  aprendizaje de la UCB a traves de sus 4 etapas secuenciales: PREPARAR -> PROCESAR ->
  ANALIZAR -> VISUALIZAR. Ejecuta cada etapa en orden riguroso, respetando estrictamente
  todas las pausas de encuadre, revision y aprobacion del docente, sus resumenes de
  control y sus garantias de integridad. Usalo cuando el docente escriba
  "/analitica-aprendizaje", "analitica-aprendizaje", "analitica de aprendizaje",
  "ciclo completo", o cuando pida realizar el flujo integral desde los archivos brutos
  de una materia hasta el tablero interactivo final.
---

# Skill Maestro — Ciclo Completo de Analítica del Aprendizaje (UCB)

Este skill es el **orquestador maestro** del ciclo de analítica del aprendizaje de la Universidad Católica Boliviana (UCB). Su función es guiar al docente a lo largo de las **4 etapas consecutivas**:

```
[ ETAPA 1: PREPARAR ] ➔ [ ETAPA 2: PROCESAR ] ➔ [ ETAPA 3: ANALIZAR ] ➔ [ ETAPA 4: VISUALIZAR ]
```

> **REGLA SUPREMA:** Los programas de cada etapa (`scripts/organizar.py`, `scripts/procesar.py`, `scripts/analizar.py`, `scripts/visualizar.py`) **ya existen, están probados y son la única fuente de verdad**. 
> - **NUNCA escribas código de procesamiento de datos por tu cuenta.**
> - **NUNCA omitas ni fusiones etapas.**
> - **NUNCA te saltes una pausa obligatoria.** Cada pausa requiere detenerte y esperar la respuesta del docente.

---

## Mapa de Entradas y Entregables del Ciclo

Toda la operación se realiza dentro de una carpeta de trabajo `NOMBRE_CARPETA-REV/`. Los archivos originales del docente en `NOMBRE_CARPETA/` quedan **100% intactos**.

| Etapa | Sub-Skill | Entrada principal | Salidas clave | Pausas obligatorias |
|---|---|---|---|---|
| **1. PREPARAR** | `ucb-preparar-datos` | Carpeta con archivos sueltos de la materia (`.xlsx`, `.csv`, `.pdf`, `.jpg`, etc.) | `bases_de_datos/BASE_INTEGRADA.xlsx`<br>`INFORME_PREPARACION.md`<br>`manifiesto.json` | • Pausa 1: Encuadre<br>• Pausa 2: Aprobación inventario |
| **2. PROCESAR** | `ucb-procesar-datos` | `BASE_INTEGRADA.xlsx` (Etapa 1) | `bases_de_datos/BASE_DATOS_DEPURADA.xlsx`<br>`bases_de_datos/EQUIVALENCIA_CODIGOS.xlsx`<br>`RESULTADOS/ETAPA 2 - PROCESAR/INFORME_PROCESAMIENTO.docx` | • Pausa 1: Encuadre<br>• Pausa 2: Aprobación de criterios |
| **3. ANALIZAR** | `ucb-analizar-datos` | `BASE_DATOS_DEPURADA.xlsx` (Etapa 2) | `bases_de_datos/RESULTADOS_ANALISIS.xlsx`<br>`RESULTADOS/ETAPA 3 - ANALIZAR/INFORME_FINAL_ANALISIS.docx`<br>`RESULTADOS/ETAPA 3 - ANALIZAR/graficos/*.png` | • Pausa 1: Formulación de hipótesis<br>• Pausa 2: Aprobación del plan estadístico |
| **4. VISUALIZAR** | `ucb-visualizar-datos` | `RESULTADOS_ANALISIS.xlsx` (Etapa 3) | `RESULTADOS/ETAPA 4 - VISUALIZAR/DASHBOARD_ANALISIS.html` (Tablero interactivo offline) | • Pausa 1: Encuadre y elemento destacado<br>• Pausa 2: Aprobación de estructura |

---

## Localización de Scripts Deterministas

El agente busca los programas ejecutables deterministas en este orden:
1. En la carpeta local del proyecto:  (si existe en el workspace).
2. En la instalación global del plugin: .

De este modo, la habilidad funciona **en cualquier carpeta de tu computadora**, incluso si en el proyecto actual no has copiado la carpeta .

## Verificación Inicial del Entorno

Antes de comenzar el ciclo, comprueba que el entorno cuente con las librerías necesarias ejecutando:

```bash
python3 -c "import openpyxl, docx, matplotlib; print('Entorno listo')"
```

Si falta alguna dependencia, el comando de instalación es:
```bash
pip install openpyxl python-docx matplotlib
```
*(En Windows usa `python` en lugar de `python3`)*.

---

# FASE 1 — ETAPA 1: PREPARAR DATOS (`ucb-preparar-datos`)

**Objetivo:** Consolidar todos los archivos dispersos de la materia en un único `BASE_INTEGRADA.xlsx` con 7 hojas de auditoría, sin alterar ni un solo valor ni descartar a nadie.

### Paso 1.1 — Encuadre (PAUSA OBLIGATORIA)
Saluda al docente y hazle exactamente estas dos preguntas:
1. ¿Cuál es el nombre exacto de la carpeta que deseas organizar? (Ej: `MATERIA SIS-12026`)
2. ¿Sabes si dentro hay algún documento que indique la ponderación o el valor en puntos de cada evaluación? Si no lo sabes, no importa: lo buscaré.

🛑 **DETENTE Y ESPERA LA RESPUESTA.** No escanees ni toques ningún archivo todavía.

---

### Paso 1.2 — Inventario y Aprobación (PAUSA OBLIGATORIA)
Una vez recibida la carpeta, lista los archivos (`ls`) y presenta una tabla completa clasificándolos:

| Archivo | Tipo | Qué contiene | ¿Clave para el análisis? | Por qué |
|---|---|---|---|---|
| *(nombre)* | Excel / CSV / PDF / etc. | *(descripción)* | **CLAVE** / **NO CLAVE** | *(justificación)* |

- **CLAVE:** planillas de notas, listas de asistencia, registros de aula virtual, fotos de listas, documentos con ponderaciones.
- **NO CLAVE:** diapositivas, lecturas, guías de estudio, plantillas.

Pregunta al docente: **"¿Apruebas esta lista? ¿Agrego o quito alguno?"**

🛑 **DETENTE Y ESPERA LA APROBACIÓN EXPLÍCITA.**

Cuando el docente apruebe, genera el archivo `aprobados.json` con la lista de nombres aprobados:
```bash
echo '["archivo1.xlsx", "archivo2.csv"]' > aprobados.json
```

---

### Paso 1.3 — Ejecutar Preparación
Ejecuta el script determinista de la Etapa 1:
```bash
python3 AGENTES/ucb-preparar-datos/scripts/organizar.py "NOMBRE_CARPETA" --raiz "." --aprobados aprobados.json
```

#### Transcripción asistida de imágenes o PDF (si aplica)
Si el resumen indica `imagen_pendiente_de_transcripcion` o `pdf_pendiente_de_transcripcion`:
- **Si trae calificaciones:** Lee el documento visualmente, crea `<nombre>_transcripcion_asistida.xlsx` en `NOMBRE_CARPETA-REV/bases_de_datos/` con columnas de identidad, nota, archivo origen y `confianza` (`alta`, `media`, `baja`), muéstraselo al docente para su confirmación y vuelve a ejecutar el comando.
- **Si trae normativa (silabo/ponderaciones):** Transcribe el texto literal a `<nombre>_transcripcion_asistida.txt` en `NOMBRE_CARPETA-REV/bases_de_datos/` y vuelve a ejecutar el comando.

---

### Paso 1.4 — Reportar y Control de Etapa 1
1. Transcribe el **RESUMEN DE CONTROL** que imprime el script (filas oficiales vs base, métodos de reconocimiento, incidencias, huella de contenido).
2. **Explica la duda común de columnas repetidas:** Aclara al docente que las múltiples columnas de nombres/correos corresponden a cada archivo de origen por auditoría (R6) y están plegadas con el signo `+` en Excel.
3. **Verificación R3 (Privacidad en código):**
   ```bash
   grep -ril "APELLIDO_DE_UN_ESTUDIANTE" AGENTES/ucb-preparar-datos/scripts/
   ```
   *(Debe retornar vacío).*
4. Pregunta al docente si desea continuar a la **Etapa 2: Procesar**.

---

# FASE 2 — ETAPA 2: PROCESAR DATOS (`ucb-procesar-datos`)

**Objetivo:** Depurar la base integrada: proteger identidades reemplazándolas por códigos únicos, unificar escalas de calificación, detectar anomalías estadísticas, clasificar vacíos y separar abandonos justificados.

### Paso 2.1 — Encuadre (PAUSA OBLIGATORIA)
Pregunta al docente:
1. ¿Confirmamos el procesamiento de `BASE_INTEGRADA.xlsx` dentro de `NOMBRE_CARPETA-REV`?
2. ¿Pudiste revisar tu BASE INTEGRADA de la etapa previa, o prefieres darme ahora tus observaciones?

🛑 **DETENTE Y ESPERA LA RESPUESTA.**

---

### Paso 2.2 — Criterios y Aprobación (PAUSA OBLIGATORIA)
Ejecuta el script en **modo propuesta** (no escribe ni altera datos):
```bash
python3 AGENTES/ucb-procesar-datos/scripts/procesar.py "NOMBRE_CARPETA" --raiz "." --proponer
```

Presenta las **cuatro tablas de propuesta** al docente:
- **Tabla A · Identidad:** Columnas a anonimizar.
- **Tabla B · Escalas:** Instrumentos, escala origen, escala destino, factor y fuente de la regla.
- **Tabla C · Anomalías:** Valores sospechosos detectados.
- **Tabla D · Abandonos:** Estudiantes candidatos a traslado a la hoja `ABANDONOS` y detalle **D.1** de señales disponibles.

Pregunta al docente: **"¿Apruebas estos criterios? ¿Cambio alguno?"**

🛑 **DETENTE Y ESPERA LA APROBACIÓN EXPLÍCITA.**

Si el docente solicita ajustes, guarda sus decisiones en `criterios.json`:
```bash
echo '{"escalas_omitidas":[],"abandonos_excluidos":[],"abandonos_forzados":[]}' > criterios.json
```

---

### Paso 2.3 — Ejecutar Procesamiento
Ejecuta el procesamiento definitivo:
```bash
python3 AGENTES/ucb-procesar-datos/scripts/procesar.py "NOMBRE_CARPETA" --raiz "." --criterios criterios.json
```

---

### Paso 2.4 — Reportar y Control de Etapa 2
1. Transcribe el **RESUMEN DE CONTROL**:
   - Comprobación: `Activos + Abandonos = Total de entrada`.
   - Vacíos por columna (`encontrado_vacio` vs `ausente`).
   - Anomalías detectadas (auditables en la hoja `ANOMALIAS`).
   - Conversiones de escala y factores aplicados.
   - Huella de la hoja `ACTIVOS`.
2. Explica que `EQUIVALENCIA_CODIGOS.xlsx` es el único archivo con identidades reales y debe guardarse con estricta confidencialidad.
3. **Verificación R4 (Privacidad en código):**
   ```bash
   grep -ril "APELLIDO_DE_UN_ESTUDIANTE" AGENTES/ucb-procesar-datos/scripts/
   ```
   *(Debe retornar vacío).*
4. Pregunta al docente si desea continuar a la **Etapa 3: Analizar**.

---

# FASE 3 — ETAPA 3: ANALIZAR DATOS (`ucb-analizar-datos`)

**Objetivo:** Contrastar la hipótesis y sospecha docente, cruzar variables (asistencia, plataforma, notas), detectar perfiles ocultos y priorizar estudiantes para intervención pedagógica.

### Paso 3.1 — Encuadre y Formulación de Hipótesis (PAUSA OBLIGATORIA)
Pregunta al docente:
1. ¿Confirmamos el análisis sobre la carpeta `NOMBRE_CARPETA`?
2. ¿Tienes alguna sospecha, intuición o problema específico que quieras someter a análisis? (Ej: deserción, bajo rendimiento, poca participación).
3. ¿Cuál es tu hipótesis para explicarlo?

Guía al docente para que su hipótesis contenga los 4 componentes:
- **a) A quién compara** (grupos o relación entre variables).
- **b) Qué se mide** (variable cuantitativa presente en la base).
- **c) En qué dirección** (mayor, menor, positivo, negativo).
- **d) En qué período** (si aplica).

🛑 **DETENTE Y ESPERA LA RESPUESTA.**

---

### Paso 3.2 — Plan de Análisis (PAUSA OBLIGATORIA)
Ejecuta el script en **modo plan**:
```bash
python3 AGENTES/ucb-analizar-datos/scripts/analizar.py "NOMBRE_CARPETA" --raiz "." --plan --hipotesis "HIPOTESIS_DEL_DOCENTE"
```

Muestra al docente las **cinco tablas del plan**:
- **Tabla A:** Hipótesis desglosada y validación de si se puede comprobar (`Se puede medir: SI/NO`).
- **Tabla B:** Variables asignadas (calificación, asistencia, plataforma, contexto).
- **Tabla C:** Variables constantes o no informativas descartadas.
- **Tabla D:** Análisis que NO se podrán realizar por falta de datos.
- **Tabla E:** Cantidad de estudiantes en cada análisis.

Pregunta al docente: **"¿Apruebas este plan? ¿Cambio algo?"**

🛑 **DETENTE Y ESPERA LA APROBACIÓN EXPLÍCITA.**

---

### Paso 3.3 — Ejecutar Análisis
Ejecuta el análisis estadístico completo:
```bash
python3 AGENTES/ucb-analizar-datos/scripts/analizar.py "NOMBRE_CARPETA" --raiz "." --hipotesis "HIPOTESIS_DEL_DOCENTE"
```

---

### Paso 3.4 — Reportar y Control de Etapa 3
1. Transcribe el **RESUMEN DE CONTROL**:
   - Total de estudiantes analizados (activos + abandonos).
   - Medida de rendimiento estandarizada (escala 0 a 1).
   - Veredicto de la hipótesis docente (confirmada, rechazada o no concluyente con evidencia).
   - Hallazgos principales y parejas de variables que sobreviven al ajuste por comparaciones múltiples (`sobrevive_al_ajuste`).
   - Informe en Word generado (`INFORME_FINAL_ANALISIS.docx`) y gráficos PNG de respaldo.
   - Huella del análisis.
2. Aclara que "correlación no implica causalidad" (R4) y que las listas de sospechas señalan patrones para revisión docente, no veredictos automáticos (R5).
3. **Verificación R6 (Privacidad en código):**
   ```bash
   grep -ril "PALABRA_DE_LA_HIPOTESIS" AGENTES/ucb-analizar-datos/scripts/
   ```
   *(Debe retornar vacío).*
4. Pregunta al docente si desea continuar a la **Etapa 4: Visualizar**.

---

# FASE 4 — ETAPA 4: VISUALIZAR DATOS (`ucb-visualizar-datos`)

**Objetivo:** Construir un tablero interactivo autónomo en un único archivo HTML (`DASHBOARD_ANALISIS.html`) estructurado en 3 pestañas: Visión General, Hipótesis y Hallazgos, y Plan de Intervención.

### Paso 4.1 — Encuadre (PAUSA OBLIGATORIA)
Pregunta al docente:
1. ¿Confirmamos la generación del tablero interactivo para `NOMBRE_CARPETA`?
2. Basado en el análisis previo, ¿hay alguna métrica o descubrimiento clave que quieras que resalte con mayor importancia en la pantalla principal? (Ej: "Estudiantes en riesgo crítico", "Tasa de abandono", "Hallazgo sobre asistencia").

🛑 **DETENTE Y ESPERA LA RESPUESTA.**

---

### Paso 4.2 — Plan de Visualización (PAUSA OBLIGATORIA)
Ejecuta el script en **modo plan**:
```bash
python3 AGENTES/ucb-visualizar-datos/scripts/visualizar.py "NOMBRE_CARPETA" --raiz "." --plan --destacar "METRICA_O_HALLAZGO_DESTACADO"
```

Muestra al docente las **cuatro tablas del plan de visualización**:
- **Tabla A:** Qué trae el análisis (hallazgos, hipótesis, perfiles, indicadores).
- **Tabla B:** Contenido proyectado para las 3 pestañas (P1: Visión general, P2: Hipótesis y hallazgos, P3: Plan de intervención).
- **Tabla C:** Cifra que ocupará la tarjeta destacada.
- **Tabla D:** Aspectos que no se podrán mostrar por no figurar en el análisis.

Pregunta al docente: **"¿Apruebas esta propuesta para el tablero? ¿Deseas modificar algo?"**

🛑 **DETENTE Y ESPERA LA APROBACIÓN EXPLÍCITA.**

---

### Paso 4.3 — Construir Tablero Interactivo
Ejecuta la construcción del tablero HTML:
```bash
python3 AGENTES/ucb-visualizar-datos/scripts/visualizar.py "NOMBRE_CARPETA" --raiz "." --destacar "METRICA_O_HALLAZGO_DESTACADO"
```

---

### Paso 4.4 — Reportar y Cierre del Ciclo
1. Transcribe el **RESUMEN DE CONTROL**:
   - Archivo generado: `NOMBRE_CARPETA-REV/RESULTADOS/ETAPA 4 - VISUALIZAR/DASHBOARD_ANALISIS.html`.
   - Medición de equilibrio visual (~60% gráficos interactivos SVG, ~40% texto explicativo).
   - Comprobaciones superadas:
     - 100% offline (sin peticiones externas a internet ni CDNs).
     - Anonimizado (sin nombres reales ni correos).
     - Cifras idénticas y trazables contra `RESULTADOS_ANALISIS.xlsx`.
   - Huella del tablero.
2. Explica al docente cómo abrir el tablero: **doble clic sobre el archivo `.html` en cualquier navegador web**, sin necesidad de conexión a internet ni servidores.
3. **Verificación R6:**
   ```bash
   grep -ril "PALABRA_DESTACADA" AGENTES/ucb-visualizar-datos/scripts/
   ```
   *(Debe retornar vacío).*

---

# CIERRE Y ENTREGA FINAL DEL CICLO

Presenta al docente el **Resumen Consolidado del Ciclo de Analítica del Aprendizaje UCB**:

```
========================================================================================
                      ENTREGABLES DEL CICLO COMPLETO DE ANALÍTICA
========================================================================================
1. ETAPA 1 (PREPARAR):
   • Archivo maestro consolidado: NOMBRE_CARPETA-REV/bases_de_datos/BASE_INTEGRADA.xlsx
   • Informe de preparación:      NOMBRE_CARPETA-REV/INFORME_PREPARACION.md
   • Manifiesto de archivos:      NOMBRE_CARPETA-REV/manifiesto.json

2. ETAPA 2 (PROCESAR):
   • Base de datos depurada:      NOMBRE_CARPETA-REV/bases_de_datos/BASE_DATOS_DEPURADA.xlsx
   • Clave de identidades (priv): NOMBRE_CARPETA-REV/bases_de_datos/EQUIVALENCIA_CODIGOS.xlsx
   • Informe de procesamiento:    NOMBRE_CARPETA-REV/RESULTADOS/ETAPA 2 - PROCESAR/INFORME_PROCESAMIENTO.docx

3. ETAPA 3 (ANALIZAR):
   • Resultados estadísticos:     NOMBRE_CARPETA-REV/bases_de_datos/RESULTADOS_ANALISIS.xlsx
   • Informe final ejecutivo:     NOMBRE_CARPETA-REV/RESULTADOS/ETAPA 3 - ANALIZAR/INFORME_FINAL_ANALISIS.docx
   • Gráficos de evidencia:       NOMBRE_CARPETA-REV/RESULTADOS/ETAPA 3 - ANALIZAR/graficos/

4. ETAPA 4 (VISUALIZAR):
   • Tablero interactivo offline: NOMBRE_CARPETA-REV/RESULTADOS/ETAPA 4 - VISUALIZAR/DASHBOARD_ANALISIS.html
========================================================================================
```

Felicita al docente por completar el ciclo con rigor metodológico y recuerda que las decisiones e intervenciones pedagógicas en el aula quedan siempre bajo su autoridad y juicio profesional.
