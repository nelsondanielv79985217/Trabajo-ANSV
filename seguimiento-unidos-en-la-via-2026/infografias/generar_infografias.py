import base64, io, qrcode, sys, asyncio
OUT=sys.argv[1]
U622="https://survey123.arcgis.com/share/fc4fbe0d9e2d4a7d98da78c44e6f1717?portalUrl=https://srvansvargweb.ansv.gov.co/portalansv"
U623="https://survey123.arcgis.com/share/9a9e252d8960420db2ee0fe2dba920a4?portalUrl=https://srvansvargweb.ansv.gov.co/portalansv"
def qr(u):
    q=qrcode.QRCode(border=1,box_size=10,error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(u); q.make()
    b=io.BytesIO(); q.make_image(fill_color="#0a2a5e",back_color="white").save(b,format="PNG"); return base64.b64encode(b.getvalue()).decode()
logo=base64.b64encode(open('/tmp/work/Logo_ANSV.png','rb').read()).decode()
CARDS=[
 dict(file="Infografia_DITRA_reporte_Unidos_en_la_via",
  kicker="Policía de Tránsito y Transporte · DITRA",
  title="Su operativo cuenta<br>si queda en el formulario correcto",
  stat="7 de cada 10", statt="reportes de la Policía quedaron en el formulario de Autoridades y no en el de la DITRA (4 al 14 de diciembre).",
  steps=["Use <b>solo el formulario DITRA</b> (numeral 6.2.3 de la Circular). No use el de Autoridades.",
         "Haga <b>un reporte por cada operativo</b>, el mismo día.",
         "Mantenga el <b>GPS encendido</b>. Sin señal, escriba la dirección o el PR.",
         "Reporte también los operativos <b>de noche y de alcoholimetría</b> (franja de 15:00 a 00:00)."],
  url=U623, qrl="Formulario DITRA",
  src="Fuente: ONSV, Informe de seguimiento al reporte (DITRA), corte 14-12-2026, diap. 2 y 10. Circular Externa MT 20261300000447, num. 3 lit. b y 6.2.3 (pp. 6, 12-13)."),
 dict(file="Infografia_INVIAS_Fuerzas_Militares_reporte_Unidos_en_la_via",
  kicker="INVIAS y Fuerzas Militares en las vías nacionales",
  title="Su presencia en la vía<br>también debe verse en el tablero",
  stat="Sin reportes", statt="Al 21 de diciembre el aplicativo no registra actividades hechas por unidades militares ni por el INVIAS.",
  steps=["Escanee el QR del <b>formulario de autoridades y entidades</b> (numeral 6.2.2 de la Circular).",
         "En <b>«Tipo de entidad»</b> elija <b>«Fuerzas militares»</b> o <b>«INVIAS»</b> y escriba el nombre de su unidad o dependencia.",
         "Registre <b>cada acompañamiento</b> a puestos de control, jornada pedagógica o intervención en la vía, el mismo día.",
         "Mantenga el <b>GPS encendido</b>. Sin señal, escriba la vía y el PR."],
  url=U622, qrl="Formulario de autoridades y entidades",
  src="Fuentes: Circular Externa MT 20261300000447, num. 6.2 y 6.2.2 (pp. 11-12). Comité Operativo de Seguridad Vial, actas del 11-11 y 23-11-2026. Tablero ANSV, consulta del 21-12-2026."),
 dict(file="Infografia_Autoridades_transito_reporte_Unidos_en_la_via",
  kicker="Autoridades y organismos de tránsito",
  title="Que su municipio aparezca<br>en el mapa de la temporada",
  stat="23 de 1.103", statt="municipios tenían reportes de autoridades de tránsito al 14 de diciembre (2,1 %).",
  steps=["Reporte en el <b>formulario de autoridades</b> (numeral 6.2.2 de la Circular).",
         "En <b>«Tipo de entidad»</b> elija organismo o autoridad de tránsito y escriba el <b>nombre completo</b> (p. ej., Secretaría de Tránsito de …).",
         "Haga <b>un reporte por cada operativo</b> o jornada pedagógica, el mismo día.",
         "Mantenga el <b>GPS encendido</b>: 33 reportes llegaron sin ubicación."],
  url=U622, qrl="Formulario de autoridades",
  src="Fuente: ONSV, Informe de seguimiento al reporte (Autoridades), corte 14-12-2026, diap. 2, 5 y 10. Circular Externa MT 20261300000447, num. 6.2.2 (p. 12)."),
]
CSS="""
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:'Nunito',sans-serif;background:#fff;color:#1d2433;position:relative;overflow:hidden}
.top{display:flex;justify-content:space-between;align-items:center;padding:34px 60px 10px}
.top img{height:150px;margin:-14px 0 -14px -22px}
.tag{font-weight:800;color:#0a2a5e;font-size:26px;text-align:right;line-height:1.15}
.tag span{display:block;color:#DA723F;font-size:22px;font-weight:700}
.hero{background:#DA723F;color:#fff;padding:34px 60px 38px;margin-top:10px}
.kick{font-size:27px;font-weight:700;opacity:.95;letter-spacing:.3px}
h1{font-size:56px;line-height:1.08;font-weight:900;margin-top:10px}
.stat{display:flex;align-items:center;gap:30px;margin:34px 60px 6px;padding:26px 32px;border-radius:22px;background:#f3f5fa;border-left:12px solid #0a2a5e}
.big{font-size:70px;font-weight:900;color:#0a2a5e;white-space:nowrap;line-height:1}
.st{font-size:27px;line-height:1.28;font-weight:600}
.body{display:flex;gap:34px;margin:26px 60px 0}
ol{list-style:none;flex:1}
li{display:flex;gap:20px;align-items:flex-start;margin-bottom:22px;font-size:28px;line-height:1.27}
li .n{flex:0 0 52px;height:52px;border-radius:50%;background:#0a2a5e;color:#fff;font-weight:900;font-size:28px;display:flex;align-items:center;justify-content:center}
li b{color:#0a2a5e;font-weight:800}
.qr{flex:0 0 300px;text-align:center;background:#fff;border:4px solid #DA723F;border-radius:22px;padding:18px 16px;align-self:flex-start}
.qr img{width:262px;height:262px}
.qr p{font-size:22px;font-weight:800;color:#0a2a5e;margin-top:8px;line-height:1.15}
.qr small{display:block;font-size:18px;color:#555;font-weight:600;margin-top:6px}
.foot{position:absolute;bottom:0;left:0;right:0}
.slogan{text-align:center;font-size:31px;font-weight:900;color:#0a2a5e;margin-bottom:14px}
.slogan span{color:#DA723F}
.src{font-size:16px;color:#5b6170;padding:0 60px 16px;line-height:1.3}
.bar{display:flex;height:16px}.bar div:nth-child(1){flex:2;background:#FFC800}.bar div:nth-child(2){flex:1;background:#003189}.bar div:nth-child(3){flex:1;background:#D80025}
"""
def html(c):
    steps="".join(f'<li><div class="n">{i}</div><div>{s}</div></li>' for i,s in enumerate(c['steps'],1))
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="top"><img src="data:image/png;base64,{logo}"><div class="tag">Estrategia<span>Unidos en la vía</span></div></div>
<div class="hero"><div class="kick">{c['kicker']}</div><h1>{c['title']}</h1></div>
<div class="stat"><div class="big">{c['stat']}</div><div class="st">{c['statt']}</div></div>
<div class="body"><ol>{steps}</ol><div class="qr"><img src="data:image/png;base64,{qr(c['url'])}"><p>{c['qrl']}</p><small>Escanee y reporte hoy</small></div></div>
<div class="foot"><div class="slogan">Unidos en la vía. <span>Firmes por la vida.</span></div><div class="src">{c['src']}</div><div class="bar"><div></div><div></div><div></div></div></div>
</body></html>"""
for c in CARDS:
    open(f"{OUT}/{c['file']}.html","w").write(html(c))
