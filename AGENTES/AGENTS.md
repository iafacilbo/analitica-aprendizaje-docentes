# Instrucciones para el Agente — Analítica del Aprendizaje UCB

Este espacio de trabajo contiene el **ciclo completo de habilidades (skills)** en la carpeta `AGENTES/`. Cada etapa cuenta con su propia especificación `SKILL.md` y programas deterministas probados que ejecutan el procesamiento de datos con rigor y reproducibilidad.

---

## Habilidades y Comandos Rápidos

| Comando / Habilidad | Cuándo usarla |
|---|---|
| `/analitica-aprendizaje`<br>o `AGENTES/analitica-aprendizaje/SKILL.md` | **Skill Maestro:** Orquesta de punta a punta las 4 etapas del ciclo completo de analítica del aprendizaje (`PREPARAR` ➔ `PROCESAR` ➔ `ANALIZAR` ➔ `VISUALIZAR`). Respeta rigurosamente el orden y todas las pausas obligatorias de encuadre, revisión y aprobación docente. |
| `AGENTES/ucb-preparar-datos/SKILL.md` | **Etapa 1 (Preparar):** El docente pide **ordenar, preparar, consolidar o integrar** los archivos de una materia. Genera `BASE_INTEGRADA.xlsx` sin alterar ningún valor original. |
| `AGENTES/ucb-procesar-datos/SKILL.md` | **Etapa 2 (Procesar):** El docente pide **depurar, limpiar, anonimizar, convertir escalas o separar abandonos**. Genera `BASE_DATOS_DEPURADA.xlsx` y `EQUIVALENCIA_CODIGOS.xlsx`. |
| `AGENTES/ucb-analizar-datos/SKILL.md` | **Etapa 3 (Analizar):** El docente pide **analizar, cruzar variables, contrastar hipótesis o encontrar perfiles y grupos de riesgo**. Genera `RESULTADOS_ANALISIS.xlsx` e `INFORME_FINAL_ANALISIS.docx`. |
| `AGENTES/ucb-visualizar-datos/SKILL.md` | **Etapa 4 (Visualizar):** El docente pide **un tablero interactivo, dashboard o proyectar resultados**. Genera el archivo autónomo `DASHBOARD_ANALISIS.html`. |

---

## Reglas Inviolables del Espacio de Trabajo

1. **Inmutabilidad de archivos originales:** Los archivos entregados por el docente son de **solo lectura**. Todo el trabajo se genera en una carpeta con sufijo `-REV`.
2. **Respeto absoluto a las pausas:** Los `SKILL.md` contienen **pausas obligatorias**. Cuando una instrucción indique "Detente y espera la respuesta/aprobación", debes frenar y esperar la respuesta del docente. NUNCA supongas una respuesta ni adelantes pasos.
3. **Determinismo:** Los archivos dentro de `scripts/` **se ejecutan, no se reescriben ni se reimplementan en memoria**.
4. **Privacidad estricta:** Ningún dato personal (nombres, correos o números de carnet de estudiantes) debe quedar escrito en archivos de código fuente.
5. **No inventar datos ni conclusiones:** Todo hallazgo se contrasta estadísticamente con evidencia. Si falta información o un valor es ilegible, se documenta en las hojas de incidencias/vacíos.
