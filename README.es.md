🇺🇸 [English](README.md) | 🇪🇸 Español

# Analítica del aprendizaje con agentes de IA para docentes

> *EN: A 4-stage, human-in-the-loop AI agent pipeline (Prepare → Process → Analyze → Visualize) that turns scattered course files into an anonymized dataset, a statistical report and an offline interactive dashboard for university teachers.*

**Un docente sin conocimientos de programación entrega los archivos sueltos de su materia y, conversando con un asistente de IA, obtiene una base depurada y anonimizada, un análisis con hipótesis contrastadas y un tablero interactivo que se abre con doble clic.**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![openpyxl](https://img.shields.io/badge/openpyxl-217346?style=flat-square) ![python-docx](https://img.shields.io/badge/python--docx-2B579A?style=flat-square) ![matplotlib](https://img.shields.io/badge/matplotlib-11557C?style=flat-square) ![Claude Code / Agent Skills](https://img.shields.io/badge/Claude%20Code%20%2F%20Agent%20Skills-D97757?style=flat-square&logo=anthropic&logoColor=white) ![HTML offline](https://img.shields.io/badge/HTML%20offline-E34F26?style=flat-square&logo=html5&logoColor=white) ![Licencia MIT](https://img.shields.io/badge/Licencia%20MIT-yellow?style=flat-square)

[![Demo en vivo](https://img.shields.io/badge/%E2%96%B6%20Demo%20en%20vivo-abrir%20el%20tablero-1fa98a?style=for-the-badge)](https://iafacilbo.github.io/analitica-aprendizaje-docentes/es/)

> 🔗 **Demo en vivo:** https://iafacilbo.github.io/analitica-aprendizaje-docentes/es/ (curso ficticio, datos 100 % sintéticos)

---

## Problema

Los docentes universitarios acumulan la información de un curso en archivos heterogéneos: lista oficial de matrícula, planillas de notas con escalas distintas, asistencia en CSV, exportaciones de Moodle, cuestionarios en línea. Integrarlos a mano es lento, propenso a errores y casi siempre expone datos personales de estudiantes. El resultado: la analítica del aprendizaje queda fuera del alcance del docente promedio, o se hace pegando datos reales en un chat de IA sin control.

## Solución

Un sistema de **5 skills de agente** (4 etapas + 1 orquestador maestro) diseñado para talleres de posgrado de la **Universidad Católica Boliviana (UCB)**. El modelo de lenguaje **conversa y pide aprobación**; los cálculos los hacen **programas Python deterministas y probados**, que el agente ejecuta pero nunca reescribe.

| Etapa | Skill | Qué hace | Entregable |
|---|---|---|---|
| 1 · Preparar | `ucb-preparar-datos` | Descubre, clasifica e integra archivos dispersos sin alterar ningún valor original | `BASE_INTEGRADA.xlsx` |
| 2 · Procesar | `ucb-procesar-datos` | Limpia tipos, unifica escalas, imputa vacíos, separa abandonos y **anonimiza** (códigos EST-xx) | `BASE_DATOS_DEPURADA.xlsx` |
| 3 · Analizar | `ucb-analizar-datos` | Indicadores, correlaciones, contraste de hipótesis, perfiles de estudiantes y hallazgos con evidencia | `RESULTADOS_ANALISIS.xlsx` + informe Word |
| 4 · Visualizar | `ucb-visualizar-datos` | Tablero de 3 pestañas (visión general, hipótesis y hallazgos, plan de intervención) en un único HTML sin internet | `DASHBOARD_ANALISIS.html` |
| Maestro | `analitica-aprendizaje` | Orquesta las 4 etapas en orden, con todas las pausas de aprobación docente | Ciclo completo |

### Principios de diseño

- **Pausas obligatorias:** el agente se detiene y espera la aprobación del docente antes de cada cambio.
- **Determinismo:** las cifras salen de `scripts/`; el LLM no calcula ni "completa" números.
- **Privacidad por diseño:** los originales son de solo lectura, el trabajo se genera en una carpeta `-REV` y los nombres se reemplazan por códigos antes del análisis.
- **Trazabilidad:** cada etapa produce un reporte de verificación e incidencias.

## Arquitectura

```mermaid
flowchart LR
    D["Docente<br/>(conversación)"] <--> M["Skill maestro<br/>/analitica-aprendizaje"]
    M --> E1["Etapa 1 · Preparar<br/>BASE_INTEGRADA.xlsx"]
    E1 -->|"aprobación"| E2["Etapa 2 · Procesar<br/>depura + anonimiza"]
    E2 -->|"aprobación"| E3["Etapa 3 · Analizar<br/>hipótesis + perfiles"]
    E3 -->|"aprobación"| E4["Etapa 4 · Visualizar<br/>DASHBOARD_ANALISIS.html"]
    subgraph Deterministas["Programas Python probados"]
        S1["scripts/ etapa 1"]
        S2["scripts/ etapa 2"]
        S3["scripts/ etapa 3"]
        S4["scripts/ etapa 4"]
    end
    E1 -.ejecuta.-> S1
    E2 -.ejecuta.-> S2
    E3 -.ejecuta.-> S3
    E4 -.ejecuta.-> S4
```

## Capturas

Tablero generado por la Etapa 4 con un **curso ficticio** (datos sintéticos de `ejemplos/`):

![Tablero de analítica — visión general](docs/capturas/tablero-vision-general.png)

**▶ [Abrir el tablero interactivo en vivo](https://iafacilbo.github.io/analitica-aprendizaje-docentes/es/)** (GitHub Pages, sin instalar nada). También puedes descargar el archivo autónomo: [`docs/demo/DASHBOARD_ANALISIS_ejemplo.html`](docs/demo/DASHBOARD_ANALISIS_ejemplo.html) y abrirlo con doble clic.

## Resultados

- Usado como material central de **dos talleres de posgrado en la UCB** (analítica del aprendizaje con agentes de IA, noviembre de 2026): los participantes prepararon registros académicos, los analizaron y construyeron tableros.
- El instalador ejecuta una **prueba de extremo a extremo** de las 4 etapas con datos sintéticos (Preparar → Procesar → Analizar → Visualizar) y verifica cada entregable.
- Tablero autónomo de ~34 KB que se abre sin internet ni servidor.

## Mi rol

Diseño pedagógico y técnico completo: definición de las etapas y pausas de control, especificación de cada `SKILL.md`, programas Python, casos prácticos de los talleres y generadores de datos de prueba.

## Cómo ejecutarlo

Requisitos: Python 3.10+ y un asistente compatible con skills/`AGENTS.md` (Claude Code, Google Antigravity u otro).

```bash
pip install openpyxl python-docx matplotlib
python3 AGENTES/instalar.py        # registra las skills y corre la prueba de extremo a extremo
```

Luego, en el chat del asistente:

```
/analitica-aprendizaje
```

Para probar solo el tablero con datos inventados:

```bash
python3 AGENTES/ucb-visualizar-datos/ejemplos/crear_resultados_de_prueba.py /tmp/demo
python3 AGENTES/ucb-visualizar-datos/scripts/visualizar.py CURSO-PRUEBA --raiz /tmp/demo
```

> **Datos:** este repositorio no contiene datos reales de estudiantes. Todos los nombres y cifras de `ejemplos/` y `docs/` son sintéticos.

## Autor

**Ivan Fabricio Pedraza Araujo** — IA aplicada a educación y automatización · [IA FACIL BOLIVIA](https://github.com/iafacilbo) · Docente de posgrado UCB.

Licencia: [MIT](LICENSE).
