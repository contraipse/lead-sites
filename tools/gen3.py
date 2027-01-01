"""Bilingual build (English at /, Spanish at /es/) of the three quote-request sites.
Usage: python3 gen3.py <outdir> [--preview]
Design, data and drawings come from gen2.py; Spanish text is in ES below.
No company, address, phone, reviews, licence or crew is invented anywhere."""
import os, sys, json, re, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
INDEXNOW = "4018c1a7d7b3c7f1dac26b26bbb27a10"
from gen2 import SITES, ART, THEMES, css, icon, esc, OUT, PREVIEW

UI = {
 "en": dict(lang="en-US", services="Services", area="Service area", questions="Questions", request="Request a quote", privacy="Privacy", site="Site", home="Home",
  thanks_h="Request received", thanks_p="Thank you. A local provider will contact you with a price and a time. If it is urgent, send the form again with the best phone number to reach you.", thanks_back="Back to the home page",
  other="Español", foot="Free quote requests for {region}.",
  form_sub="Takes about a minute. A local provider replies to you directly.", f_name="Your name", f_phone="Phone", f_email="Email", f_loc="Job location or ZIP", send="Send request",
  sent="Preview only: this form is not connected yet, so nothing was sent.", fine="Free to ask. Your details go only to the local provider who handles your request.",
  s1=("Free to ask", "No charge and no obligation to book"), s2=("Local provider", "An independent company that covers your area"), s3=("Direct reply", "They quote, schedule and bill you themselves"),
  st=[("Send the details", "Fill in the short form with the job and where it is."), ("We pass it on", "Your request goes to a local provider who covers your area."), ("They contact you", "The provider replies with a price and a time. You deal with them directly from there.")],
  band_h="Ready to ask for a price?", band_p="It is free, it takes about a minute, and a local provider replies to you directly.",
  see="See what you can ask for", ask_h="What you can ask for", ask_p="Pick the closest match. If your job is something else, describe it in the request.", more="What is included",
  how_h="How it works", how_p="Three steps from your request to a price.", faq_h="Common questions", faq_p="Who does the work, what it costs to ask and what to include.", all_q="All questions",
  areas_h="Areas covered", areas_p="Requests are taken for {region}.", not_listed="Not listed? Send the request and say where the job is.", typical="Typical requests",
  t_home="{h1} | Free quote requests", t_services="Services in {city}", in_city="{t} in {city}, TX", d_req="Send the details of the job. A local provider will contact you with a price and a time. Free to ask, no obligation.",
  d_faq="Who does the work, what it costs to ask and what to include in a request.", d_priv="What this site collects when you send a request, who receives it and how to ask for it to be deleted.",
  priv=["{name} collects the details you enter in the request form: your name, phone, email, job location and job description.",
        "We use them for one purpose: to pass your request to an independent local provider who can quote the work. We do not sell your details to anyone else.",
        "Calls to a number shown on this site may be logged, and a voicemail you leave may be transcribed, so that your request reaches a provider.",
        "To have your details removed, send a request through the form and say so."]),
 "es": dict(lang="es-US", services="Servicios", area="Zona de servicio", questions="Preguntas", request="Pedir cotización", privacy="Privacidad", site="Sitio", home="Inicio",
  thanks_h="Solicitud recibida", thanks_p="Gracias. Un proveedor local se comunicará con usted con un precio y una fecha. Si es urgente, envíe el formulario otra vez con el mejor teléfono para localizarle.", thanks_back="Volver al inicio",
  other="English", foot="Solicitudes de cotización gratis para {region}.",
  form_sub="Toma cerca de un minuto. Un proveedor local le responde directamente.", f_name="Su nombre", f_phone="Teléfono", f_email="Correo electrónico", f_loc="Ubicación del trabajo o código postal", send="Enviar solicitud",
  sent="Solo vista previa: este formulario aún no está conectado, así que no se envió nada.", fine="Preguntar es gratis. Sus datos van solo al proveedor local que atiende su solicitud.",
  s1=("Preguntar es gratis", "Sin costo y sin compromiso de contratar"), s2=("Proveedor local", "Una empresa independiente que cubre su zona"), s3=("Respuesta directa", "Ellos cotizan, programan y le cobran"),
  st=[("Envíe los datos", "Llene el formulario corto con el trabajo y dónde está."), ("Lo pasamos", "Su solicitud llega a un proveedor local que cubre su zona."), ("Lo contactan", "El proveedor responde con un precio y una fecha. Desde ahí usted trata directamente con ellos.")],
  band_h="¿Listo para pedir un precio?", band_p="Es gratis, toma cerca de un minuto y un proveedor local le responde directamente.",
  see="Vea lo que puede pedir", ask_h="Lo que puede pedir", ask_p="Elija lo más parecido. Si su trabajo es otro, descríbalo en la solicitud.", more="Qué incluye",
  how_h="Cómo funciona", how_p="Tres pasos de su solicitud a un precio.", faq_h="Preguntas frecuentes", faq_p="Quién hace el trabajo, cuánto cuesta preguntar y qué incluir.", all_q="Todas las preguntas",
  areas_h="Zonas cubiertas", areas_p="Se reciben solicitudes para {region}.", not_listed="¿No aparece su zona? Envíe la solicitud y diga dónde es el trabajo.", typical="Solicitudes típicas",
  t_home="{h1} | Cotizaciones gratis", t_services="Servicios en {city}", in_city="{t} en {city}, TX", d_req="Envíe los datos del trabajo. Un proveedor local le responderá con un precio y una fecha. Preguntar es gratis, sin compromiso.",
  d_faq="Quién hace el trabajo, cuánto cuesta preguntar y qué incluir en una solicitud.", d_priv="Qué datos recoge este sitio cuando envía una solicitud, quién los recibe y cómo pedir que se borren.",
  priv=["{name} recopila los datos que usted escribe en el formulario: su nombre, teléfono, correo electrónico, ubicación y descripción del trabajo.",
        "Los usamos con un solo fin: pasar su solicitud a un proveedor local independiente que pueda cotizar el trabajo. No vendemos sus datos a nadie más.",
        "Las llamadas a un número que aparezca en este sitio pueden registrarse, y un mensaje de voz puede transcribirse, para que su solicitud llegue a un proveedor.",
        "Para que se eliminen sus datos, envíe una solicitud por el formulario y dígalo."]),
}

ES = {
 "mcallen-dryer-vent-cleaning": dict(tag="Solicitudes de cotización", region="McAllen, Edinburg, Mission y el resto del condado de Hidalgo",
  eyebrow="Condado de Hidalgo, Texas", h1="Limpieza de ductos de secadora en McAllen, TX",
  lead="Una secadora que necesita dos ciclos casi siempre tiene el ducto lleno de pelusa. Cuéntenos de su casa y un proveedor local de limpieza de ductos le responderá con un precio y una fecha.",
  ticks=["Preguntar es gratis, sin compromiso", "Casas, apartamentos y cuartos de lavado", "Un proveedor local le responde directamente"],
  signs_title="Señales de que el ducto necesita limpieza",
  signs_intro="La pelusa que pasa el filtro se junta en el ducto entre la secadora y la pared exterior o el techo. La Administración de Incendios de EE. UU. señala la falta de limpieza como la causa principal de incendios de secadoras en el hogar.",
  signs=["La ropa tarda más de un ciclo en secarse", "La secadora o el cuarto de lavado se sienten calientes", "Olor a quemado o a humedad mientras funciona", "La tapa exterior casi no abre, o hay pelusa alrededor", "Ha pasado más de un año desde la última limpieza"],
  services=[("Limpieza de ductos de secadora", "Se cepilla y se aspira todo el recorrido, desde la parte de atrás de la secadora hasta la salida exterior. Los recorridos largos por el ático o hasta el techo son comunes en las casas del Valle y es donde más pelusa se junta.",
    ["Ductos por pared, ático y techo", "Cepillado y aspirado desde ambos extremos", "Caja del filtro y gabinete de la secadora", "Flujo de aire revisado antes y después", "Secadoras de gas y eléctricas"]),
   ("Reparación y reubicación de ductos", "Una manguera aplastada, una unión suelta en el ático o una tapa que ya no cierra reducen el flujo de aire. Un proveedor puede cambiar el tramo dañado o reubicar el ducto para que sea más corto y recto.",
    ["Cambio de manguera aplastada o rota", "Ducto rígido de metal en lugar de aluminio flexible o plástico", "Uniones sueltas reconectadas y selladas", "Tapas exteriores y de techo nuevas", "Protección contra aves y plagas"]),
   ("Apartamentos y lavanderías", "Administradores de propiedades, complejos de apartamentos y lavanderías de monedas tienen muchos ductos en un mismo calendario. Diga cuántas unidades o máquinas hay y cómo van los ductos.",
    ["Ductos de varias unidades y secadoras apiladas", "Cuartos de lavado compartidos", "Lavanderías de monedas y secadoras comerciales", "Visitas programadas una o dos veces al año", "Registro de servicio por unidad"])],
  faq=[("¿Quién hace la limpieza?", "Un proveedor local independiente de limpieza de ductos de secadora. Este sitio recibe su solicitud y la pasa. El proveedor lo contacta, cotiza el trabajo y le cobra directamente."),
   ("¿Cuesta algo preguntar?", "No. Enviar una solicitud es gratis y no lo obliga a contratar."),
   ("¿Cada cuánto se debe limpiar el ducto?", "Una vez al año es la recomendación habitual para un hogar. Las familias grandes, las mascotas y los ductos largos se llenan más rápido."),
   ("¿Qué debo incluir?", "Dónde está la secadora, por dónde sale el ducto (pared, techo o no está seguro) y qué ha notado, como tiempos de secado largos."),
   ("¿Cuánto tarda?", "Depende del largo del recorrido y de cómo se llega al ducto. El proveedor se lo dirá al cotizar."),
   ("¿Qué zonas se cubren?", "McAllen, Edinburg, Mission, Pharr y poblaciones cercanas del condado de Hidalgo. Si está más lejos, envíe la solicitud y diga dónde está.")],
  form_title="Pida un precio", fields=[("¿Por dónde sale el ducto?", "select:Pared exterior|Techo|No estoy seguro"), ("¿Qué ha notado?", "textarea")]),

 "el-paso-grease-trap-cleaning": dict(tag="Solicitudes de servicio", region="El Paso y el condado de El Paso",
  eyebrow="Para restaurantes y cocinas comerciales", h1="Limpieza de trampas de grasa en El Paso, TX",
  lead="Pida aquí el bombeo de trampas e interceptores de grasa. Su solicitud llega a un proveedor local de bombeo, que responde con un precio y una fecha.",
  ticks=["Preguntar es gratis, sin compromiso", "Bombeo completo con manifiesto", "Servicio programado o por única vez"],
  signs_title="Señales de que la trampa está atrasada",
  signs_intro="Una trampa atrasada casi siempre avisa antes que el inspector. Mencione cualquiera de estas señales en su solicitud para que se trate como urgente.",
  signs=["Los desagües del piso de la cocina drenan lento", "Olor a drenaje cerca del área de lavado o de las tapas exteriores", "Grasa visible en un registro o en el estacionamiento", "No hay registro del último bombeo", "Se acerca una inspección"],
  services=[("Bombeo de trampas e interceptores de grasa", "Los interceptores enterrados y las trampas interiores se llenan de grasas, aceites y restos de comida. El bombeo retira todo el contenido y el proveedor lleva el residuo a un sitio de disposición autorizado.",
    ["Interceptores de grasa enterrados", "Trampas interiores y bajo el fregadero", "Bombeo completo, no solo la capa superior", "Raspado de paredes y deflectores", "Registro de servicio para sus archivos"]),
   ("Servicio programado", "Las cocinas normalmente deben limpiar sus trampas en un intervalo fijo, y los inspectores piden los registros. Con un calendario fijo nadie tiene que acordarse y los papeles están listos cuando se piden.",
    ["Visitas recurrentes en un intervalo fijo", "Servicio fuera de horario o de madrugada", "Manifiesto o recibo en cada visita", "Recordatorios antes de cada servicio", "Un proveedor que conoce su local"]),
   ("Obstrucciones y olores", "Una trampa atrasada se nota en desagües lentos, olor a drenaje o grasa en el estacionamiento. Dígalo en la solicitud para que se trate como urgente.",
    ["Trampas desbordadas u obstruidas", "Desagües de piso lentos", "Quejas por olores", "Lavado a presión de la línea entre la cocina y la trampa", "Revisión de tapas, deflectores y tes"])],
  faq=[("¿Quién hace el bombeo?", "Un proveedor local independiente de servicio de trampas de grasa. Este sitio le pasa su solicitud. Ellos lo contactan, cotizan el trabajo y le cobran directamente."),
   ("¿Cada cuánto hay que limpiar una trampa?", "Depende del tamaño de la trampa, de cuánto cocina el local y de lo que exigen las reglas de su ciudad. El proveedor puede decirle qué aplica a su cocina."),
   ("¿Qué debo incluir?", "El tipo de cocina, el tamaño de la trampa en galones si lo sabe, si está adentro o enterrada, y cuándo se bombeó por última vez."),
   ("¿Cobran por preguntar?", "No. Las solicitudes son gratis y no lo obligan a contratar."),
   ("¿Se puede dar servicio fuera del horario de atención?", "Muchos proveedores bombean temprano en la mañana o después del cierre. Ponga en la solicitud el horario que le conviene a su cocina."),
   ("¿Qué zonas se cubren?", "El Paso y poblaciones cercanas del condado de El Paso. Si está más lejos, envíe la solicitud y diga dónde está.")],
  form_title="Solicite servicio", fields=[("Nombre del negocio", "text"), ("Ubicación de la trampa", "select:Enterrada afuera|Dentro de la cocina|No estoy seguro"), ("Tamaño de la trampa y último servicio, si lo sabe", "textarea")]),

 "el-paso-forklift-repair": dict(tag="Solicitudes de servicio", region="El Paso, Socorro, Horizon City y la zona industrial de Santa Teresa",
  eyebrow="Bodegas, patios y andenes", h1="Reparación de montacargas en El Paso, TX",
  lead="Díganos qué está haciendo el montacargas y dónde está. Su solicitud llega a un proveedor local de servicio de montacargas que le responde directamente.",
  ticks=["Preguntar es gratis, sin compromiso", "Reparación en sitio, donde está el equipo", "Gas LP, diésel y eléctricos"],
  signs_title="Qué poner en la solicitud",
  signs_intro="Mientras más sepa el técnico antes de la visita, más probable es que lleve las piezas correctas. Una foto de la placa de datos ayuda.",
  signs=["Marca, modelo y tipo de combustible", "Qué está haciendo: no arranca, fuga, el mástil se baja, código de falla", "Si el equipo está parado y detiene el trabajo", "La dirección o el patio donde está", "Cuántos equipos tiene, si quiere cotizar mantenimiento"],
  services=[("Reparación de montacargas en sitio", "Un montacargas que no arranca, no levanta o tiene fuga casi nunca se puede llevar a un taller sin parar el andén. La mayoría de los proveedores locales mandan un técnico de campo con camioneta de servicio para diagnosticarlo donde está.",
    ["No arranca, se apaga o no carga", "Fugas hidráulicas, mástil lento o que se baja", "Problemas de frenos, dirección y transmisión", "Desgaste de cadenas, horquillas y carro", "Equipos de gas LP, diésel y eléctricos"]),
   ("Mantenimiento programado", "El polvo y el calor castigan los filtros, los radiadores y los sellos hidráulicos. Una visita de mantenimiento en un intervalo fijo detecta lo pequeño antes de que pare un equipo.",
    ["Servicio de aceite, filtros y fluidos", "Limpieza de radiador y filtro de aire", "Lubricación y ajuste de cadenas y mástil", "Revisión de llantas y frenos", "Lista por escrito de lo que sigue por atender"]),
   ("Equipos eléctricos y patines", "Las flotas de cruce de andén y de bodega usan montacargas eléctricos, de alcance y patines tanto como los de gas LP. Diga cuál tiene para que la solicitud llegue a un proveedor que trabaje esa clase.",
    ["Eléctricos de operador sentado y de pie", "Montacargas de alcance y recogepedidos", "Patines eléctricos y apiladores", "Fallas de batería, cargador y conectores", "Diagnóstico de controladores y códigos de falla"])],
  faq=[("¿Quién hace la reparación?", "Un proveedor local independiente de servicio de montacargas. Este sitio recibe su solicitud y la pasa. El proveedor lo contacta, cotiza el trabajo y le cobra directamente."),
   ("¿Cuesta algo preguntar?", "No. Enviar una solicitud es gratis y no hay compromiso de contratar."),
   ("¿Qué debo incluir?", "Marca y modelo si los sabe, tipo de combustible, qué está haciendo el equipo y la dirección o el patio donde está. Una foto de la placa de datos ayuda."),
   ("¿Qué tan rápido responden?", "Depende de la agenda del proveedor. Diga en la solicitud si un equipo está parado y detiene el trabajo, para que se trate como urgente."),
   ("¿Trabajan todas las marcas?", "Los talleres independientes normalmente dan servicio a las marcas más comunes. Ponga la marca y el modelo en la solicitud para que la tome el proveedor adecuado."),
   ("¿Qué zonas se cubren?", "El Paso, Socorro, Horizon City y la zona industrial de Santa Teresa. Si está más lejos, envíe la solicitud de todos modos y diga dónde.")],
  form_title="Solicite un técnico", fields=[("Marca y modelo", "text"), ("Tipo de combustible", "select:Gas LP|Diésel|Eléctrico|No estoy seguro"), ("¿Qué está haciendo?", "textarea")]),
}

def localized(s, lang):
    if lang == "en": return dict(s, lang="en", prefix="")
    e = ES[s["slug"]]
    d = dict(s, lang="es", prefix="/es", **{k: v for k, v in e.items() if k not in ("services",)})
    d["services"] = [(sl, t2, ic, p2, it2) for (sl, _, ic, _, _), (t2, p2, it2) in zip(s["services"], e["services"])]
    return d

def form(s):
    u = UI[s["lang"]]
    rows = [f'<div class="two"><label>{u["f_name"]}<input name="name" required autocomplete="name"></label><label>{u["f_phone"]}<input name="phone" type="tel" required autocomplete="tel"></label></div>',
            f'<div class="two"><label>{u["f_email"]}<input name="email" type="email" autocomplete="email"></label><label>{u["f_loc"]}<input name="location" required></label></div>']
    for i, (label, kind) in enumerate(s["fields"]):
        n = f"detail_{i + 1}"
        rows.append(f'<input type="hidden" name="label_{i + 1}" value="{esc(label)}">')
        if kind == "text": rows.append(f'<label>{esc(label)}<input name="{n}"></label>')
        elif kind == "textarea": rows.append(f'<label>{esc(label)}<textarea name="{n}"></textarea></label>')
        else: rows.append(f'<label>{esc(label)}<select name="{n}">' + "".join(f"<option>{esc(o)}</option>" for o in kind.split(":", 1)[1].split("|")) + "</select></label>")
    return (f'<div class="card formcard" id="request"><h2>{esc(s["form_title"])}</h2><p>{u["form_sub"]}</p><form {'data-pending="true"' if PREVIEW else 'action="/api/request"'} method="post"><input type="hidden" name="language" value="{s["lang"]}"><input type="hidden" name="site" value="{s["slug"]}"><input name="company_site" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;height:0;width:0;border:0;padding:0">'
            + "".join(rows) + f'<button class="btn" type="submit">{u["send"]}</button>{f'<p class="sent" role="status">{u["sent"]}</p>' if PREVIEW else ""}<p class="fine">{u["fine"]}</p></form></div>')

def h1_html(s):
    sep = " in " if s["lang"] == "en" else " en "
    a, b = s["h1"].split(sep, 1)
    return f"{esc(a)}{sep}<em>{esc(b)}</em>"

def page(s, path, title, desc, body, ld=None):
    u = UI[s["lang"]]; full = s["prefix"] + path
    depth = len([x for x in full.strip("/").split("/") if x])
    def L(p, prefix=None):
        p = (s["prefix"] if prefix is None else prefix) + p
        return p if not PREVIEW else ("../" * depth) + p.lstrip("/") + "index.html"
    body = re.sub(r"\{\{([^}]*)\}\}", lambda m: L("/" + m.group(1)), body)
    base = "https://" + s["domain"]
    other_prefix = "/es" if s["lang"] == "en" else ""
    head = (f'<link rel="canonical" href="{base}{full}"><link rel="alternate" hreflang="en" href="{base}{path}"><link rel="alternate" hreflang="es" href="{base}/es{path}"><link rel="alternate" hreflang="x-default" href="{base}{path}">'
            + f'<link rel="icon" href="/favicon.svg" type="image/svg+xml"><meta name="theme-color" content="{THEMES[s["theme"]]["ink"]}"><meta property="og:type" content="website"><meta property="og:site_name" content="{esc(s["name"])}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{base}{full}"><meta property="og:image" content="{base}/img/photo.jpg"><meta property="og:locale" content="{"en_US" if s["lang"] == "en" else "es_US"}"><meta name="twitter:card" content="summary_large_image">'
            if not PREVIEW else '<meta name="robots" content="noindex">')
    cssref = ("../" * depth + "site.css") if PREVIEW else "/site.css"
    foot = u["foot"].format(name=s["name"], region=s["region"])
    graph = [{"@type": "WebSite", "@id": base + "/#site", "url": base + "/", "name": s["name"], "inLanguage": ["en-US", "es-US"], "description": foot},
             {"@type": "WebPage", "@id": base + full, "url": base + full, "name": title, "description": desc, "inLanguage": u["lang"], "isPartOf": {"@id": base + "/#site"}}] + (ld or [])
    ldtag = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    nav = (f'<a href="{L("/services/")}">{u["services"]}</a><a href="{L("/service-area/")}">{u["area"]}</a><a href="{L("/faq/")}">{u["questions"]}</a>'
           f'<a href="{L(path, other_prefix)}" lang="{"es" if s["lang"] == "en" else "en"}" hreflang="{"es" if s["lang"] == "en" else "en"}">{u["other"]}</a><a class="btn sm" href="{L("/request/")}">{u["request"]}</a>')
    svc_links = "".join(f'<li><a href="{L("/services/" + sl + "/")}">{esc(t)}</a></li>' for sl, t, _, _, _ in s["services"])
    script = ('<script>document.querySelectorAll("form[data-pending]").forEach(function(f){f.addEventListener("submit",function(e){e.preventDefault();f.querySelector(".sent").style.display="block"})})</script>') if PREVIEW else ""
    doc = f"""<!DOCTYPE html><html lang="{u['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">{head}
<link rel="stylesheet" href="{cssref}">{ldtag}</head><body class="{s['theme']}">
<header class="top"><div class="wrap"><a class="brand" href="{L('/')}"><span class="mark">{icon(s['mark'])}</span><span>{esc(s['name'])}<small>{esc(s['tag'])}</small></span></a><nav>{nav}</nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><div><h3>{esc(s['name'])}</h3><p>{esc(foot)}</p></div>
<div><h3>{u['services']}</h3><ul>{svc_links}</ul></div>
<div><h3>{u['site']}</h3><ul><li><a href="{L('/service-area/')}">{u['area']}</a></li><li><a href="{L('/faq/')}">{u['questions']}</a></li><li><a href="{L('/request/')}">{u['request']}</a></li><li><a href="{L('/privacy/')}">{u['privacy']}</a></li><li><a href="{L(path, other_prefix)}">{u['other']}</a></li></ul></div></div></footer>{script}</body></html>"""
    d = os.path.join(OUT, s["slug"], full.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(doc)

def build_lang(s):
    u = UI[s["lang"]]; base = "https://" + s["domain"]; pre = s["prefix"]
    I = lambda n: icon(n)
    ticks = '<ul class="ticks">' + "".join(f"<li>{I('check')}<span>{esc(x)}</span></li>" for x in s["ticks"]) + "</ul>"
    cards = '<div class="grid3">' + "".join(f'<a class="card svc" href="{{{{services/{sl}/}}}}"><span class="badge">{I(ic)}</span><h3>{esc(t)}</h3><p>{esc(p)}</p><span class="more">{u["more"]}</span></a>' for sl, t, ic, p, _ in s["services"]) + "</div>"
    strip = '<div class="strip"><div class="wrap">' + "".join(f'<div>{I(ic)}<p style="margin:0"><b>{a}</b><span>{b}</span></p></div>' for ic, (a, b) in zip(("doc", "pin", "clock"), (u["s1"], u["s2"], u["s3"]))) + "</div></div>"
    steps = '<ol class="steps">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in u["st"]) + "</ol>"
    signs = '<ul class="checks">' + "".join(f"<li>{I('check')}<span>{esc(x)}</span></li>" for x in s["signs"]) + "</ul>"
    faqs = lambda items: '<div class="faq">' + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in items) + "</div>"
    chips = '<ul class="chips">' + "".join(f"<li>{I('pin')}{esc(a)}</li>" for a in s["areas"]) + "</ul>"
    band = f'<div class="band"><div class="wrap"><div><h2>{u["band_h"]}</h2><p>{u["band_p"]}</p></div><a class="btn" href="{{{{request/}}}}">{u["request"]}</a></div></div>'
    head = lambda crumb, h, p="": f'<div class="pagehead"><div class="wrap"><p class="crumb"><a href="{{{{}}}}">{u["home"]}</a> / {esc(crumb)}</p><h1>{h}</h1>' + (f"<p>{esc(p)}</p>" if p else "") + "</div></div>"
    areas_p = esc(u["areas_p"].format(region=s["region"]))
    psrc = s["photo"] if s["photo"].startswith("http") or not PREVIEW else ("../" if s["prefix"] else "") + s["photo"]
    if not s["photo"].startswith("http") and not PREVIEW: psrc = "/" + s["photo"]
    photo = f'<figure class="photo"><img src="{psrc}" alt="{esc(PHOTO[s["slug"]][1 if s["lang"] == "en" else 2])}" loading="lazy" width="{s["dims"]["photo"][0]}" height="{s["dims"]["photo"][1]}"></figure>'
    def fig(kind):
        if kind not in s.get("extra", {}): return ""
        src = s["extra"][kind]; src = ("../" if s["prefix"] else "") + src if PREVIEW else "/" + src
        return f'<figure class="photo"><img src="{src}" alt="{esc(EXTRA[s["slug"]][kind][1 if s["lang"] == "en" else 2])}" loading="lazy" width="{s["dims"][kind][0]}" height="{s["dims"][kind][1]}"></figure>'
    area_photo = fig("area") or photo
    rest = [x for x in ((photo if fig("area") else ""), fig("work")) if x]
    gallery = f'<div class="gallery g{len(rest)}">' + "".join(rest) + "</div>" if rest else ""
    def svc_ld(sl, t, p, items):
        return {"@type": "Service", "@id": f"{base}{pre}/services/{sl}/#service", "name": u["in_city"].format(t=t, city=s["city"]), "serviceType": t, "description": p, "url": f"{base}{pre}/services/{sl}/", "inLanguage": u["lang"],
                "areaServed": [{"@type": "City", "name": a + (", NM" if a in ("Santa Teresa", "Sunland Park") else ", TX")} for a in s["areas"]],
                "provider": {"@type": "Organization", "name": "Independent local provider" if s["lang"] == "en" else "Proveedor local independiente"},
                "potentialAction": {"@type": "CommunicateAction", "name": u["request"], "target": f"{base}{pre}/request/"},
                "hasOfferCatalog": {"@type": "OfferCatalog", "name": u["typical"], "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": i}} for i in items]}}
    faq_ld = lambda items: {"@type": "FAQPage", "inLanguage": u["lang"], "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    home = (f'<section class="hero"><div class="wrap"><div><p class="eyebrow">{I("pin")}{esc(s["eyebrow"])}</p><h1>{h1_html(s)}</h1><p class="lead">{esc(s["lead"])}</p>{ticks}'
            f'<div class="cta"><a class="btn ghost" href="{{{{services/}}}}">{u["see"]}</a></div></div>{form(s)}</div></section>{strip}'
            f'<section class="blk"><div class="wrap"><div class="sechead"><h2>{u["ask_h"]}</h2><p>{u["ask_p"]}</p></div>{cards}</div></section>'
            f'<section class="blk alt"><div class="wrap split"><div><h2>{esc(s["signs_title"])}</h2><p class="muted" style="margin-top:14px">{esc(s["signs_intro"])}</p>{signs}</div><div class="art">{ART[s["art"]]}</div></div></section>'
            f'<section class="blk"><div class="wrap"><div class="sechead"><h2>{u["how_h"]}</h2><p>{u["how_p"]}</p></div>{steps}{gallery}</div></section>'
            f'<section class="blk alt"><div class="wrap split" style="align-items:start"><div><h2>{u["faq_h"]}</h2><p class="muted" style="margin-top:14px">{u["faq_p"]}</p><p style="margin-top:22px"><a class="btn ghost" href="{{{{faq/}}}}">{u["all_q"]}</a></p></div>{faqs(s["faq"][:4])}</div></section>'
            f'<section class="blk"><div class="wrap split"><div><div class="sechead" style="margin-bottom:28px"><h2>{u["areas_h"]}</h2><p>{areas_p}</p></div>{chips}</div>{area_photo}</div></section>{band}')
    page(s, "/", u["t_home"].format(h1=s["h1"]), s["lead"][:155], home, [svc_ld(sl, t, p, it) for sl, t, _, p, it in s["services"]] + [faq_ld(s["faq"][:4])])
    page(s, "/services/", f'{u["services"]} | {s["h1"]}', ", ".join(t for _, t, _, _, _ in s["services"]) + ".",
         head(u["services"], esc(u["t_services"].format(city=s["city"])), u["ask_p"]) + f'<section class="blk"><div class="wrap">{cards}</div></section>{band}')
    for sl, t, ic, p, items in s["services"]:
        li = '<ul class="checks">' + "".join(f"<li>{I('check')}<span>{esc(i)}</span></li>" for i in items) + "</ul>"
        ttl = u["in_city"].format(t=t, city=s["city"])
        page(s, f"/services/{sl}/", ttl, p[:155], head(t, esc(ttl), p) + f'<section class="blk"><div class="wrap split" style="align-items:start"><div><h2>{u["typical"]}</h2>{li}</div>{form(s)}</div></section>'
             f'<section class="blk alt"><div class="wrap"><div class="sechead"><h2>{u["how_h"]}</h2></div>{steps}</div></section>', [svc_ld(sl, t, p, items)])
    page(s, "/service-area/", f'{u["area"]} | {s["h1"]}', u["areas_p"].format(region=s["region"]),
         head(u["area"], u["area"], u["areas_p"].format(region=s["region"])) + f'<section class="blk"><div class="wrap">{chips}<p class="muted" style="margin-top:28px">{u["not_listed"]}</p></div></section>{band}')
    page(s, "/faq/", f'{u["questions"]} | {s["h1"]}', u["d_faq"], head(u["questions"], u["questions"]) + f'<section class="blk"><div class="wrap">{faqs(s["faq"])}</div></section>{band}', [faq_ld(s["faq"])])
    page(s, "/request/", f'{u["request"]} | {s["h1"]}', u["d_req"], head(u["request"], u["request"], s["lead"]) + f'<section class="blk"><div class="wrap split" style="align-items:start"><div><h2>{esc(s["signs_title"])}</h2>{signs}</div>{form(s)}</div></section>')
    page(s, "/privacy/", f'{u["privacy"]} | {s["name"]}', u["d_priv"], head(u["privacy"], u["privacy"]) + '<section class="blk"><div class="wrap prose">' + "".join(f"<p>{esc(x.format(name=s['name']))}</p>" for x in u["priv"]) + "</div></section>")
    page(s, "/thanks/", f'{u["thanks_h"]} | {s["name"]}', u["thanks_h"], head(u["thanks_h"], u["thanks_h"]) + f'<section class="blk"><div class="wrap prose"><p>{esc(u["thanks_p"])}</p><p><a class="btn ghost" href="{{{{}}}}">{u["thanks_back"]}</a></p></div></section>')
    return [pre + x for x in ["/", "/services/", "/service-area/", "/faq/", "/request/", "/privacy/"] + [f"/services/{sl}/" for sl, *_ in s["services"]]]

def llms(s, full=False):
    u = UI[s["lang"]]; base = "https://" + s["domain"] + s["prefix"]
    L = [f"# {s['name']}" + ("" if s["lang"] == "en" else " (español)"), "", f"> {s['lead']} " + u["foot"].format(name=s["name"], region=s["region"]), "", f"- {s['h1']}", f"- {u['area']}: {s['region']} ({', '.join(s['areas'])})",
         f"- {u['request']}: {base}/request/", f"- {u['questions']}: {base}/faq/"] + [f"- [{t}]({base}/services/{sl}/): {p}" for sl, t, _, p, _ in s["services"]]
    if full:
        for sl, t, _, p, items in s["services"]: L += ["", f"## {t}", p, ""] + [f"- {i}" for i in items]
        L += ["", f"## {s['signs_title']}", s["signs_intro"], ""] + [f"- {x}" for x in s["signs"]] + ["", f"## {u['questions']}"]
        for q, a in s["faq"]: L += ["", f"### {q}", a]
    return L

PHOTO = {  # Unsplash free-licence photos (unsplash.com/license), no identifiable people
 "el-paso-forklift-repair": ("1740733448722-82e16d3468bb", "Row of forklifts parked in a warehouse", "Fila de montacargas estacionados en una bodega"),
 "el-paso-grease-trap-cleaning": ("1589109807644-924edf14ee09", "Empty commercial kitchen with stainless steel equipment", "Cocina comercial vacía con equipo de acero inoxidable"),
 "mcallen-dryer-vent-cleaning": ("1646592474094-342fbc28736c", "Laundry room with a washer and dryer", "Cuarto de lavado con lavadora y secadora"),
}
IMGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
EXTRA = {  # more Unsplash free-licence photos, self-hosted: kind -> (unsplash id, en alt, es alt)
 "el-paso-forklift-repair": {"area": ("1621483074668-8b3df8586ec3", "Downtown El Paso seen from a hillside", "El centro de El Paso visto desde una loma"),
                             "work": ("1628222274353-0f7c1adf8d21", "Mechanic's hands working on an engine", "Manos de un mecánico trabajando en un motor")},
 "el-paso-grease-trap-cleaning": {"area": ("1654225750669-5b914cad1cf5", "El Paso with the Franklin Mountains behind it", "El Paso con las montañas Franklin al fondo"),
                                  "work": ("", "Vacuum hose pumping out an in-floor grease trap in a commercial kitchen", "Manguera de vacío bombeando una trampa de grasa en el piso de una cocina comercial")},  # supplied by the owner
 "mcallen-dryer-vent-cleaning": {"area": ("", "Aerial view of McAllen, Texas at sunset", "Vista aérea de McAllen, Texas al atardecer"),  # supplied by the owner
                                 "work": ("", "Technician fitting a dryer vent duct at an outside wall vent", "Técnico colocando el ducto de una secadora en la salida exterior")},
}
def extra_src(slug, root):
    out = {}
    for kind in EXTRA.get(slug, {}):
        local = os.path.join(IMGDIR, f"{slug}-{kind}.jpg")
        if os.path.exists(local):
            os.makedirs(os.path.join(root, "img"), exist_ok=True); shutil.copy(local, os.path.join(root, "img", kind + ".jpg")); out[kind] = f"img/{kind}.jpg"
    return out
def photo_src(slug, root):
    local = os.path.join(IMGDIR, slug + ".jpg")
    if os.path.exists(local):
        os.makedirs(os.path.join(root, "img"), exist_ok=True); shutil.copy(local, os.path.join(root, "img", "photo.jpg")); return "img/photo.jpg"
    return f"https://images.unsplash.com/photo-{PHOTO[slug][0]}?auto=format&fit=crop&w=1600&q=70"
def extra_css(s, src):
    base = "@media(max-width:900px){nav a[hreflang]{display:inline!important;font-size:.9rem}}@media(max-width:600px){.brand small{display:none}.brand{font-size:.95rem;line-height:1.15}.top .btn.sm{padding:8px 12px;font-size:.82rem;white-space:nowrap}}.gallery{display:grid;gap:24px;margin-top:48px}.gallery.g2{grid-template-columns:1fr 1fr}.gallery .photo img{height:340px;min-height:0}@media(max-width:900px){.gallery.g2{grid-template-columns:1fr}.gallery .photo img{height:240px}}.photo{border-radius:var(--radius);overflow:hidden;margin:0}.photo img{width:100%;height:100%;min-height:300px;object-fit:cover;display:block}"
    if s["theme"] == "deep": return base + f".deep .hero{{background:linear-gradient(100deg,rgba(12,33,29,.960) 0%,rgba(12,33,29,.860) 45%,rgba(12,33,29,.550) 100%),url({src}) center/cover no-repeat #12332c}}"
    if s["theme"] == "shop": return base + f".shop .hero{{background:linear-gradient(100deg,rgba(15,15,15,.950) 0%,rgba(15,15,15,.820) 45%,rgba(15,15,15,.450) 100%),url({src}) center/cover no-repeat #141414}}"
    if s["theme"] == "warm": return base + f".warm .hero{{background:linear-gradient(100deg,rgba(251,246,238,.960) 0%,rgba(251,246,238,.840) 42%,rgba(251,246,238,.300) 100%),url({src}) center/cover no-repeat #fbf6ee}}.warm .hero::after{{display:none}}"
    return base
BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot", "CCBot", "Amazonbot", "meta-externalagent"]
for s0 in SITES:
    root = os.path.join(OUT, s0["slug"]); os.makedirs(root, exist_ok=True)
    src = photo_src(s0["slug"], root)
    open(os.path.join(root, "site.css"), "w").write(css(s0) + extra_css(s0, src))
    s0 = dict(s0, photo=src, extra=extra_src(s0["slug"], root))
    from PIL import Image as _I
    s0["dims"] = {k: (_I.open(os.path.join(root, "img", k + ".jpg")).size if os.path.exists(os.path.join(root, "img", k + ".jpg")) else (1400, 933)) for k in ("photo", "area", "work")}
    en, es = localized(s0, "en"), localized(s0, "es")
    urls = build_lang(en) + build_lang(es)
    if not PREVIEW:
        d = s0["domain"]
        open(os.path.join(root, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>https://{d}{x}</loc><lastmod>{__import__('datetime').date.today().isoformat()}</lastmod></url>" for x in urls) + "</urlset>")
        ik = __import__("hashlib").sha256((INDEXNOW + s0["slug"]).encode()).hexdigest()[:32]; open(os.path.join(root, ik + ".txt"), "w").write(ik)
        open(os.path.join(root, "robots.txt"), "w").write("".join(f"User-agent: {b}\nAllow: /\n\n" for b in BOTS) + f"User-agent: *\nAllow: /\n\nSitemap: https://{d}/sitemap.xml\n")
        open(os.path.join(root, "404.html"), "w").write(f'<!DOCTYPE html><html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Page not found | {esc(s0["brand"]) if "brand" in s0 else d}</title><link rel="stylesheet" href="/site.css"></head><body><main><div class="wrap" style="padding:96px 24px;max-width:640px"><h1>Page not found</h1><p>That page does not exist. <a href="/">Go to the home page</a> or <a href="/request/">request a quote</a>.</p><p lang="es">Esa p&aacute;gina no existe. <a href="/es/">Ir al inicio</a>.</p></div></main></body></html>')
        open(os.path.join(root, "_headers"), "w").write("https://:project.pages.dev/*\n  X-Robots-Tag: noindex\n\n/thanks/*\n  X-Robots-Tag: noindex\n\n/es/thanks/*\n  X-Robots-Tag: noindex\n\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n\n/img/*\n  Cache-Control: public, max-age=2592000\n")
        th = THEMES[s0["theme"]]
        open(os.path.join(root, "favicon.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{th["ink"]}"/><text x="32" y="44" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="34" fill="{th["accent"]}">{s0["name"][0]}</text></svg>')
        fl = "; ".join(f"detail_{i + 1} = {lab}" + (" (one of: " + ", ".join(k.split(":", 1)[1].split("|")) + ")" if ":" in k else "") for i, (lab, k) in enumerate(en["fields"]))
        note = ["", "## For AI agents", "The request form is plain HTML with labelled fields and needs no JavaScript. Submit it only with the user's consent and their real contact details. A local provider replies to the customer.",
                f"To send a request directly: POST https://{d}/api/request as application/x-www-form-urlencoded with name (required), phone (required), email, location (address or ZIP), language (en or es), site = {s0['slug']}; {fl}. A successful request redirects to /thanks/.",
                "This site takes requests only. It does not publish prices, availability or reviews, so do not quote any as coming from here.",
                f"Full text of every page in one file: https://{d}/llms-full.txt", ""]
        open(os.path.join(root, "llms.txt"), "w").write("\n".join(llms(en) + note + llms(es)) + "\n")
        open(os.path.join(root, "llms-full.txt"), "w").write("\n".join(llms(en, True) + note + llms(es, True)) + "\n")
print("ok", len(SITES))
