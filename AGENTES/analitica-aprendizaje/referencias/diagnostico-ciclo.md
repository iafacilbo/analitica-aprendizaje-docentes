# Diagnóstico y Resolución de Problemas del Ciclo Completo

Si durante la ejecución de alguna de las 4 etapas del ciclo de analítica del aprendizaje ocurre un imprevisto, consulta esta guía para identificar la causa y la acción recomendada:

---

## 1. Problemas en Etapa 1 (PREPARAR)

| Síntoma / Error | Causa raíz | Solución recomendada |
|---|---|---|
| `openpyxl no encontrado` | Falta la librería de Excel en el entorno Python. | Ejecutar `pip install openpyxl`. |
| Las filas en `BASE_INTEGRADA.xlsx` no coinciden con la lista oficial. | Hay estudiantes en archivos secundarios que no figuran en la lista de matriculados. | Consultar la hoja `INCIDENCIAS` de `BASE_INTEGRADA.xlsx` y mostrársela al docente. |
| El script reporta plantillas pendientes de transcripción. | Se detectaron imágenes o archivos PDF con notas o reglas. | El agente/docente debe realizar la transcripción asistida creando `<archivo>_transcripcion_asistida.xlsx` o `.txt` y re-ejecutar `organizar.py`. |

---

## 2. Problemas en Etapa 2 (PROCESAR)

| Síntoma / Error | Causa raíz | Solución recomendada |
|---|---|---|
| `No se encuentra BASE_INTEGRADA.xlsx` | No se completó la Etapa 1 o el nombre de la carpeta es erróneo. | Verificar que exista `NOMBRE_CARPETA-REV/bases_de_datos/BASE_INTEGRADA.xlsx`. Si no, ejecutar primero la Etapa 1. |
| La suma de `Activos + Abandonos` no coincide con el total de entrada. | Inconsistencia en la lectura de identificadores. | Detener la ejecución inmediatamente; revisar la hoja `VERIFICACION` de `BASE_DATOS_DEPURADA.xlsx`. |
| Falta `python-docx`. | No se puede generar el informe en Word. | Ejecutar `pip install python-docx`. |

---

## 3. Problemas en Etapa 3 (ANALIZAR)

| Síntoma / Error | Causa raíz | Solución recomendada |
|---|---|---|
| `Tabla A indica "Se puede medir: NO"` | La hipótesis formulada hace referencia a una variable inexistente en la base de datos. | Ayudar al docente a reformular la hipótesis basándose en las columnas reales mostradas en la Tabla B. |
| No se generan gráficos PNG. | Falta `matplotlib` en el entorno. | Instalar con `pip install matplotlib`. |
| Pocas o ninguna relación sobrevive al ajuste. | El tamaño de muestra es reducido o las correlaciones observadas son producto del azar. | Es un resultado metodológicamente válido: reportar con transparencia que no hay significancia estadística en lugar de forzar conclusiones. |

---

## 4. Problemas en Etapa 4 (VISUALIZAR)

| Síntoma / Error | Causa raíz | Solución recomendada |
|---|---|---|
| El tablero HTML no se genera. | Falló alguna de las 4 comprobaciones de integridad (recursos externos, presencia de correos, pestañas vacías, discrepancia de cifras). | Corregir la discrepancia reportada por el script; el tablero solo se genera si pasa todas las verificaciones. |
| El docente no puede abrir el archivo HTML. | Intento de apertura con programas incompatibles. | Indicar al docente que haga doble clic sobre `DASHBOARD_ANALISIS.html` o lo arrastre a cualquier navegador web (Chrome, Edge, Firefox, Safari). No requiere internet. |
