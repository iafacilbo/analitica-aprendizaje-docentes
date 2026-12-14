"""Instalador y autodiagnostico maestro del ciclo de analitica del aprendizaje UCB.

Se ejecuta UNA vez despues de copiar la carpeta AGENTES/ al espacio de trabajo:

    python3 AGENTES/instalar.py

Comprueba el entorno, verifica que las 4 etapas y el skill maestro estan completos,
ejecuta una prueba completa de punta a punta (Etapa 1 -> 2 -> 3 -> 4) sobre una
materia inventada y deja anunciado el comando maestro `/analitica-aprendizaje` y
todas las habilidades en el AGENTS.md de la raiz.

No toca ningun archivo del docente.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent          # .../AGENTES
RAIZ_ESPACIO = AQUI.parent                      # Raiz del espacio de trabajo

VERSION_MINIMA = (3, 8)
OK, FALLO, AVISO = "  [OK]   ", "  [FALLO]", "  [AVISO]"

ANUNCIO_MAESTRO = """
## Ciclo Completo de Analítica del Aprendizaje UCB

| Comando / Habilidad | Cuándo usarla |
|---|---|
| `/analitica-aprendizaje` o `AGENTES/analitica-aprendizaje/SKILL.md` | **Skill Maestro:** Orquesta de punta a punta las 4 etapas del ciclo de analítica del aprendizaje (PREPARAR ➔ PROCESAR ➔ ANALIZAR ➔ VISUALIZAR). Respeta rigurosamente las pausas de encuadre, aprobación y control de cada etapa. |
| `AGENTES/ucb-preparar-datos/SKILL.md` | **Etapa 1 (Preparar):** Ordenar, consolidar e integrar archivos sueltos en `BASE_INTEGRADA.xlsx` sin alterar valores. |
| `AGENTES/ucb-procesar-datos/SKILL.md` | **Etapa 2 (Procesar):** Depurar, anonimizar, alinear escalas y separar abandonos en `BASE_DATOS_DEPURADA.xlsx`. |
| `AGENTES/ucb-analizar-datos/SKILL.md` | **Etapa 3 (Analizar):** Contrastar hipótesis, cruzar variables, perfiles y generar `RESULTADOS_ANALISIS.xlsx` e informe Word. |
| `AGENTES/ucb-visualizar-datos/SKILL.md` | **Etapa 4 (Visualizar):** Construir el tablero interactivo offline `DASHBOARD_ANALISIS.html` en 3 pestañas. |
"""


def titulo(texto):
    print(f"\n{texto}\n" + "-" * len(texto))


# --------------------------------------------------------------------- Entorno
def comprobar_python():
    actual = ".".join(str(n) for n in sys.version_info[:3])
    if sys.version_info < VERSION_MINIMA:
        minima = ".".join(str(n) for n in VERSION_MINIMA)
        print(f"{FALLO} Python {actual}: se necesita {minima} o superior.")
        return False
    print(f"{OK} Python {actual}")
    return True


def comprobar_dependencias():
    faltan = []
    try:
        import openpyxl
        print(f"{OK} openpyxl {openpyxl.__version__} (lectura y escritura de planillas Excel)")
    except ImportError:
        print(f"{FALLO} falta openpyxl")
        faltan.append("openpyxl")

    try:
        import docx
        print(f"{OK} python-docx {docx.__version__} (generacion de informes en Word)")
    except ImportError:
        print(f"{FALLO} falta python-docx")
        faltan.append("python-docx")

    try:
        import matplotlib
        print(f"{OK} matplotlib {matplotlib.__version__} (graficos estadisticos)")
    except ImportError:
        print(f"{FALLO} falta matplotlib")
        faltan.append("matplotlib")

    if faltan:
        print(f"\nInstalalas ejecutando:\n  {Path(sys.executable).name} -m pip install {' '.join(faltan)}")
        return False
    return True


# ------------------------------------------------------------------ Integridad
def comprobar_archivos():
    habilidades = [
        ("Skill Maestro", AQUI / "analitica-aprendizaje" / "SKILL.md"),
        ("Etapa 1: Preparar", AQUI / "ucb-preparar-datos" / "scripts" / "organizar.py"),
        ("Etapa 2: Procesar", AQUI / "ucb-procesar-datos" / "scripts" / "procesar.py"),
        ("Etapa 3: Analizar", AQUI / "ucb-analizar-datos" / "scripts" / "analizar.py"),
        ("Etapa 4: Visualizar", AQUI / "ucb-visualizar-datos" / "scripts" / "visualizar.py"),
    ]
    faltan = []
    for nombre, ruta in habilidades:
        if not ruta.exists():
            print(f"{FALLO} falta componente de {nombre}: {ruta.relative_to(AQUI)}")
            faltan.append(ruta)
        else:
            print(f"{OK} {nombre} detectada y completa")

    return len(faltan) == 0


# ----------------------------------------------------------- Autodiagnostico E2E
def prueba_ciclo_completo():
    """Ejecuta las 4 etapas en orden estricto sobre una materia inventada."""
    with tempfile.TemporaryDirectory(prefix="ucb_ciclo_maestro_") as temporal:
        banco = Path(temporal)
        materia_nombre = "MATERIA SIS-12026"
        carpeta_rev = banco / f"{materia_nombre}-REV"

        # 1. Generar materia inventada
        gen1 = AQUI / "ucb-preparar-datos" / "ejemplos" / "crear_materia_de_prueba.py"
        hecho = subprocess.run([sys.executable, str(gen1), str(banco)],
                               capture_output=True, text=True)
        if hecho.returncode != 0:
            print(f"{FALLO} no se pudo crear la materia de prueba: {hecho.stderr[:300]}")
            return False

        # --- FASE 1: PREPARAR ---
        organizar = AQUI / "ucb-preparar-datos" / "scripts" / "organizar.py"
        hecho1 = subprocess.run([sys.executable, str(organizar), materia_nombre, "--raiz", str(banco)],
                                capture_output=True, text=True)
        if hecho1.returncode != 0:
            print(f"{FALLO} Etapa 1 fallo: {hecho1.stderr[:400]}")
            return False
        base_int = carpeta_rev / "bases_de_datos" / "BASE_INTEGRADA.xlsx"
        if not base_int.exists():
            print(f"{FALLO} Etapa 1 no genero BASE_INTEGRADA.xlsx")
            return False
        print(f"{OK} Fase 1 (PREPARAR) completada -> BASE_INTEGRADA.xlsx generada")

        # --- FASE 2: PROCESAR ---
        procesar = AQUI / "ucb-procesar-datos" / "scripts" / "procesar.py"
        hecho2 = subprocess.run([sys.executable, str(procesar), materia_nombre, "--raiz", str(banco)],
                                capture_output=True, text=True)
        if hecho2.returncode != 0:
            print(f"{FALLO} Etapa 2 fallo: {hecho2.stderr[:400]}")
            return False
        base_dep = carpeta_rev / "bases_de_datos" / "BASE_DATOS_DEPURADA.xlsx"
        equiv = carpeta_rev / "bases_de_datos" / "EQUIVALENCIA_CODIGOS.xlsx"
        if not (base_dep.exists() and equiv.exists()):
            print(f"{FALLO} Etapa 2 no genero BASE_DATOS_DEPURADA.xlsx o EQUIVALENCIA_CODIGOS.xlsx")
            return False
        print(f"{OK} Fase 2 (PROCESAR) completada -> BASE_DATOS_DEPURADA.xlsx y codigos generados")

        # --- FASE 3: ANALIZAR ---
        analizar = AQUI / "ucb-analizar-datos" / "scripts" / "analizar.py"
        hipotesis = "los estudiantes con menor asistencia obtienen notas mas bajas"
        hecho3 = subprocess.run([sys.executable, str(analizar), materia_nombre, "--raiz", str(banco),
                                 "--hipotesis", hipotesis],
                                capture_output=True, text=True)
        if hecho3.returncode != 0:
            print(f"{FALLO} Etapa 3 fallo: {hecho3.stderr[:400]}")
            return False
        res_analisis = carpeta_rev / "bases_de_datos" / "RESULTADOS_ANALISIS.xlsx"
        informe_word = carpeta_rev / "RESULTADOS" / "ETAPA 3 - ANALIZAR" / "INFORME_FINAL_ANALISIS.docx"
        if not (res_analisis.exists() and informe_word.exists()):
            print(f"{FALLO} Etapa 3 no genero RESULTADOS_ANALISIS.xlsx o INFORME_FINAL_ANALISIS.docx")
            return False
        print(f"{OK} Fase 3 (ANALIZAR) completada -> RESULTADOS_ANALISIS.xlsx e informe Word generados")

        # --- FASE 4: VISUALIZAR ---
        visualizar = AQUI / "ucb-visualizar-datos" / "scripts" / "visualizar.py"
        hecho4 = subprocess.run([sys.executable, str(visualizar), materia_nombre, "--raiz", str(banco),
                                 "--destacar", "Asistencia y Rendimiento"],
                                capture_output=True, text=True)
        if hecho4.returncode != 0:
            print(f"{FALLO} Etapa 4 fallo: {hecho4.stderr[:400]}")
            return False
        tablero = carpeta_rev / "RESULTADOS" / "ETAPA 4 - VISUALIZAR" / "DASHBOARD_ANALISIS.html"
        if not tablero.exists():
            print(f"{FALLO} Etapa 4 no genero DASHBOARD_ANALISIS.html")
            return False

        html_content = tablero.read_text(encoding="utf-8")
        if 'id="p1"' not in html_content or 'id="p2"' not in html_content or 'id="p3"' not in html_content:
            print(f"{FALLO} Tablero HTML incompleto")
            return False
        print(f"{OK} Fase 4 (VISUALIZAR) completada -> DASHBOARD_ANALISIS.html interactivo generado")

        return True


# ------------------------------------------------------------------ AGENTS.md
def instalar_agents_md():
    destino = RAIZ_ESPACIO / "AGENTS.md"
    origen = AQUI / "AGENTS.md"

    if origen.exists() and not destino.exists():
        shutil.copy2(origen, destino)
        print(f"{OK} AGENTS.md instalado en la raiz del espacio de trabajo")
        return

    actual = destino.read_text(encoding="utf-8", errors="ignore") if destino.exists() else ""
    if "analitica-aprendizaje" in actual:
        print(f"{OK} AGENTS.md ya incluye el registro maestro")
        return

    with open(destino, "a" if destino.exists() else "w", encoding="utf-8") as f:
        f.write("\n" + ANUNCIO_MAESTRO)
    print(f"{OK} AGENTS.md actualizado con el comando /analitica-aprendizaje")


def main():
    print("=" * 72)
    print(" INSTALACION MAESTRA — Ciclo Completo de Analitica del Aprendizaje UCB")
    print("=" * 72)
    print(f"\nEspacio de trabajo detectado: {RAIZ_ESPACIO}")

    titulo("1. Comprobacion de Entorno y Librerias")
    if not (comprobar_python() and comprobar_dependencias()):
        print("\nCorrige las dependencias faltantes y vuelve a ejecutar.")
        sys.exit(1)

    titulo("2. Integridad de los Componentes")
    if not comprobar_archivos():
        print("\nFaltan componentes en AGENTES/. Vuelve a descomprimir el paquete.")
        sys.exit(1)

    titulo("3. Autodiagnostico de Extremo a Extremo (Etapas 1, 2, 3 y 4)")
    print("  (Prueba automatica con un curso simulado; se borra sola al finalizar)")
    if not prueba_ciclo_completo():
        print("\nLa prueba de integracion no paso. Revisa los mensajes anteriores.")
        sys.exit(1)

    titulo("4. Configuracion de AGENTS.md")
    instalar_agents_md()

    print("\n" + "=" * 72)
    print(" ¡SISTEMA MAESTRO INSTALADO Y VERIFICADO CON EXITO!")
    print("=" * 72)
    print("""
Para usar el ciclo completo con una materia real:

  1. Coloca la carpeta con los archivos de tu materia en este espacio de trabajo.
  2. Abre el chat con tu asistente de IA y escribe:

         /analitica-aprendizaje

     o bien:

         Quiero realizar el ciclo de analitica de aprendizaje de mi materia.

  3. El asistente te guiara paso a paso por las 4 etapas, consultandote en cada
     pausa obligatoria antes de realizar cualquier cambio.
""")


if __name__ == "__main__":
    main()
