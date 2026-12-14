"""El armazon del tablero: estructura HTML, estilos y el cambio de pestañas.

Todo va dentro del mismo archivo, sin una sola peticion a la red. Es la unica forma
de garantizar que el tablero se abra con doble clic en la sala de reuniones donde el
wifi no funciona, que es exactamente el momento en el que hace falta.

Las tipografias son las del sistema por el mismo motivo: pedirlas a un servidor de
fuentes convertiria el tablero en dependiente de internet por un detalle estetico.
"""

CABECERA = """<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<style>
:root{{
  --ucb:{ucb}; --ucb2:{ucb2}; --teal:{teal}; --teal2:{teal2};
  --coral:{coral}; --gold:{gold}; --lav:{lav};
  --tinta:{tinta}; --papel:{papel}; --linea:{linea}; --gris:{gris};
}}
*{{box-sizing:border-box}}
body{{margin:0;background:#f2f0ea;color:var(--tinta);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  font-size:16px;line-height:1.5}}
.marco{{max-width:{ancho}px;margin:0 auto;padding:0 24px 64px}}

header.top{{background:var(--ucb);color:#fff;padding:26px 0 22px;margin-bottom:0}}
header.top .marco{{padding-bottom:0}}
.top .eyebrow{{font-size:12px;letter-spacing:.22em;text-transform:uppercase;
  color:#9fc0ea;margin:0 0 6px;font-weight:600}}
.top h1{{margin:0;font-size:30px;line-height:1.15;font-weight:800;letter-spacing:-.01em}}
.top .sub{{margin:8px 0 0;color:#c9dcf3;font-size:15px}}

nav.tabs{{background:var(--ucb2);position:sticky;top:0;z-index:20;
  box-shadow:0 2px 10px rgba(0,0,0,.14)}}
nav.tabs .marco{{padding:0 24px;display:flex;gap:0;flex-wrap:wrap}}
nav.tabs button{{background:none;border:0;color:#d6e6f7;font-size:16px;font-weight:700;
  padding:16px 22px;cursor:pointer;border-bottom:4px solid transparent;
  font-family:inherit;transition:.15s}}
nav.tabs button:hover{{color:#fff;background:rgba(255,255,255,.08)}}
nav.tabs button[aria-selected="true"]{{color:#fff;border-bottom-color:var(--teal2);
  background:rgba(255,255,255,.12)}}

.panel{{display:none;padding-top:28px}}
.panel[data-activo="si"]{{display:block}}
.intro{{background:#fff;border-left:5px solid var(--teal);border-radius:0 12px 12px 0;
  padding:16px 20px;margin:0 0 26px;font-size:16px;color:#3a3d44}}

h2.sec{{font-size:20px;margin:34px 0 14px;font-weight:800;letter-spacing:-.01em}}
h2.sec:first-of-type{{margin-top:6px}}

.kpis{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:0 0 24px}}
.kpi{{background:#fff;border:1px solid var(--linea);border-top:5px solid var(--ucb2);
  border-radius:12px;padding:18px 20px;box-shadow:0 6px 18px -12px rgba(0,0,0,.3)}}
.kpi .n{{font-size:40px;font-weight:800;line-height:1;letter-spacing:-.02em}}
.kpi .t{{font-size:13.5px;color:var(--gris);margin-top:8px;line-height:1.35}}

.hero{{background:linear-gradient(135deg,var(--ucb) 0%,#001f3f 100%);color:#fff;
  border-radius:16px;padding:30px 34px;margin:0 0 26px;display:flex;
  gap:30px;align-items:center;flex-wrap:wrap;
  box-shadow:0 14px 32px -18px rgba(0,31,63,.8)}}
.hero .cifra{{font-size:64px;font-weight:800;line-height:1;letter-spacing:-.03em;
  color:var(--teal2)}}
.hero .lado{{flex:1 1 300px}}
.hero .eti{{font-size:12px;letter-spacing:.2em;text-transform:uppercase;
  color:#9fc0ea;font-weight:700;margin-bottom:8px}}
.hero .txt{{font-size:17px;color:#dbe7f5;margin:0}}

.rejilla{{display:grid;grid-template-columns:repeat(2,1fr);gap:20px;margin:0 0 12px}}
.caja{{background:#fff;border:1px solid var(--linea);border-radius:12px;
  padding:20px 22px;box-shadow:0 6px 18px -14px rgba(0,0,0,.3)}}
.caja h3{{margin:0 0 14px;font-size:15px;font-weight:800;color:var(--ucb)}}

table.tabla{{width:100%;border-collapse:collapse;font-size:14.5px;background:#fff;
  border-radius:12px;overflow:hidden;box-shadow:0 6px 18px -14px rgba(0,0,0,.3)}}
table.tabla th{{background:var(--ucb);color:#fff;text-align:left;padding:11px 14px;
  font-size:12.5px;letter-spacing:.06em;text-transform:uppercase;font-weight:700}}
table.tabla td{{padding:11px 14px;border-bottom:1px solid #eee;vertical-align:middle}}
table.tabla tr:nth-child(even) td{{background:#faf9f6}}
.pill{{display:inline-block;padding:3px 11px;border-radius:20px;font-size:12px;
  font-weight:800;color:#fff;letter-spacing:.03em}}
.cod{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-weight:700}}

.marcador{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin:0 0 28px}}
.marcador .m{{border-radius:14px;padding:24px 22px;text-align:center;color:#fff;
  box-shadow:0 10px 26px -16px rgba(0,0,0,.5)}}
.marcador .m .n{{font-size:56px;font-weight:800;line-height:1}}
.marcador .m .t{{font-size:14px;font-weight:700;letter-spacing:.06em;
  text-transform:uppercase;margin-top:6px;opacity:.92}}

.tarjeta{{background:#fff;border:1px solid var(--linea);border-left:6px solid var(--gris);
  border-radius:12px;padding:20px 22px;margin:0 0 16px;
  box-shadow:0 6px 18px -14px rgba(0,0,0,.3)}}
.tarjeta .ver{{display:inline-block;font-size:12px;font-weight:800;letter-spacing:.08em;
  text-transform:uppercase;padding:4px 12px;border-radius:6px;color:#fff}}
.tarjeta h4{{margin:12px 0 6px;font-size:18px;line-height:1.3;font-weight:800}}
.tarjeta .llano{{font-size:15.5px;color:#3a3d44;margin:8px 0 0}}
.tarjeta .campos{{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;
  margin-top:14px}}
.tarjeta .campo{{background:#faf9f6;border-radius:9px;padding:12px 14px}}
.tarjeta .campo b{{display:block;font-size:11.5px;letter-spacing:.1em;
  text-transform:uppercase;color:var(--gris);margin-bottom:5px}}
details.detalle{{margin-top:12px;font-size:14px}}
details.detalle summary{{cursor:pointer;color:var(--ucb2);font-weight:700}}
details.detalle .cuerpo{{margin-top:8px;color:var(--gris);
  font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:12.5px}}

.aviso{{background:#fff8e8;border:1px dashed var(--gold);border-radius:12px;
  padding:16px 20px;margin:22px 0;font-size:15px;color:#5a4a20}}
.vacio{{background:#fff;border:1px dashed var(--linea);border-radius:12px;
  padding:26px;text-align:center;color:var(--gris);font-size:15.5px}}

.g-tit{{font-size:13px;font-weight:800;fill:#003366}}
.g-eti{{font-size:12.5px;fill:#3a3d44}}
.g-val{{font-size:13px;font-weight:800;fill:#0a0b0e}}
.g-tick{{font-size:11px;fill:#8a8d94}}
.g-eje{{font-size:12px;font-weight:700;fill:#5c5f66}}
.g-dona-num{{font-size:30px;font-weight:800;fill:#0a0b0e}}
.g-dona-txt{{font-size:12px;fill:#5c5f66}}
.g-semaforo{{font-size:26px;font-weight:800;fill:#0a0b0e}}
.g-alcance{{font-size:30px;font-weight:800;fill:#0a0b0e}}

footer.pie{{margin-top:44px;padding-top:20px;border-top:1px solid var(--linea);
  font-size:13px;color:var(--gris)}}

@media (max-width:900px){{
  .kpis{{grid-template-columns:repeat(2,1fr)}}
  .rejilla,.tarjeta .campos{{grid-template-columns:1fr}}
  .marcador{{grid-template-columns:1fr}}
  .hero .cifra{{font-size:48px}}
}}
@media print{{
  nav.tabs{{position:static}}
  .panel{{display:block!important;page-break-before:always}}
}}
</style>
</head>
<body>
<header class="top"><div class="marco">
  <p class="eyebrow">Analitica del Aprendizaje · Etapa 4 · Visualizar</p>
  <h1>{titulo}</h1>
  <p class="sub">{subtitulo}</p>
</div></header>

<nav class="tabs" role="tablist"><div class="marco">
  <button role="tab" aria-selected="true" aria-controls="p1" onclick="verPestana(1,this)">1 · Vision general</button>
  <button role="tab" aria-selected="false" aria-controls="p2" onclick="verPestana(2,this)">2 · Hipotesis y hallazgos</button>
  <button role="tab" aria-selected="false" aria-controls="p3" onclick="verPestana(3,this)">3 · Plan de intervencion</button>
</div></nav>

<div class="marco">
"""

PIE = """
<footer class="pie">
  {pie}
</footer>
</div>
<script>
function verPestana(n, boton){
  for (var i = 1; i <= 3; i++) {
    document.getElementById('p' + i).setAttribute('data-activo', i === n ? 'si' : 'no');
  }
  var botones = document.querySelectorAll('nav.tabs button');
  for (var j = 0; j < botones.length; j++) {
    botones[j].setAttribute('aria-selected', botones[j] === boton ? 'true' : 'false');
  }
  window.scrollTo(0, 0);
}
</script>
</body>
</html>
"""


def armar(config, titulo, subtitulo, paneles, pie):
    colores = config["colores"]
    cabecera = CABECERA.format(titulo=titulo, subtitulo=subtitulo,
                               ancho=config["ancho_tablero"], **colores)
    cuerpo = []
    for numero, contenido in enumerate(paneles, start=1):
        activo = "si" if numero == 1 else "no"
        cuerpo.append(f'<section class="panel" id="p{numero}" role="tabpanel" '
                      f'data-activo="{activo}">{contenido}</section>')
    return cabecera + "".join(cuerpo) + PIE.replace("{pie}", pie)
