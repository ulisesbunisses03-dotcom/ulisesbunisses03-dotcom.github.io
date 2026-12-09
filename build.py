import os, datetime
BASE="https://ulisesbunisses03-dotcom.github.io"
OLD_BASES=["https://guiadecafeteras.pages.dev","https://guia-de-cafeteras.netlify.app"]
TODAY=datetime.date.today().isoformat()
AVISO="Como Afiliado de Amazon, obtengo ingresos por las compras adscritas que cumplen los requisitos aplicables."
import re
# Guías: cada carpeta guias/<slug>/index.html (las escriben las tareas). La portada y /guias/ se rellenan solas.
os.makedirs("guias",exist_ok=True)
guias=[d for d in os.listdir("guias") if os.path.isfile(os.path.join("guias",d,"index.html"))]
info=[]
for d in guias:
    p=os.path.join("guias",d,"index.html"); t=open(p,encoding="utf-8").read(); n=t
    for ob in OLD_BASES: n=n.replace(ob,BASE)
    if n!=t: open(p,"w",encoding="utf-8").write(n)
    h1=re.search(r"<h1[^>]*>(.*?)</h1>",n,re.S); ds=re.search(r'<meta name="description" content="([^"]*)"',n)
    fe=re.search(r'<meta name="fecha-publicacion" content="([^"]*)"',n)
    info.append((fe.group(1) if fe else "0000-00-00",d,re.sub("<[^>]+>","",h1.group(1)).strip() if h1 else d,ds.group(1) if ds else ""))
info.sort(reverse=True)
CARDS="".join(f'<article class="card"><h3><a href="/guias/{d}/">{h}</a></h3><p>{ds}</p><span class="tag">{"Nuevo" if i==0 else "Guía"}</span></article>\n' for i,(_,d,h,ds) in enumerate(info[:6]))
LISTA="".join(f'<li><a href="/guias/{d}/">{h}</a></li>\n' for _,d,h,ds in info)

def page(path,title,desc,body,canon=None):
    canon = canon or BASE+"/"+(path.replace("index.html","") if path!="index.html" else "")
    html=f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="p:domain_verify" content="38069ee810d3ab2242107132d4b31cad"/>
<link rel="stylesheet" href="/styles.css">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
</head>
<body>
<div class="aviso-top">{AVISO} <a href="/aviso-afiliados/">Más información</a></div>
<header class="site-header"><div class="wrap">
<a class="logo" href="/"><img src="/favicon.svg" alt="" width="28" height="28"> Guía de Cafeteras</a>
<nav><a href="/guias/">Guías</a><a href="/como-trabajamos/">Cómo trabajamos</a></nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer class="site-footer"><div class="wrap">
<p>{AVISO}</p>
<p><a href="/aviso-legal/">Aviso legal</a> · <a href="/privacidad/">Privacidad</a> · <a href="/cookies/">Cookies</a> · <a href="/aviso-afiliados/">Aviso de afiliados</a> · <a href="/enlaces/">Enlaces</a></p>
<p>© 2026 Guía de Cafeteras</p>
</div></footer>
<div id="cookie-banner" class="cookie-banner" hidden>
<p>Usamos solo lo necesario para que la web funcione. Si algún día añadimos medición de visitas con cookies, te pediremos permiso aquí. <a href="/cookies/">Política de cookies</a></p>
<div><button type="button" data-consent="no">Rechazar</button><button type="button" data-consent="si">Aceptar</button></div>
</div>
<script src="/consent.js" defer></script>
</body>
</html>"""
    os.makedirs(os.path.dirname(path) or ".",exist_ok=True)
    open(path,"w",encoding="utf-8").write(html)

page("index.html","Guía de Cafeteras: qué cafetera comprar en 2027",
"Comparativas y guías de compra de cafeteras superautomáticas, espresso y de cápsulas, con datos claros y pros y contras honestos.",
f"""<section class="hero">
<h1>Encuentra la cafetera que de verdad te conviene</h1>
<p>Comparamos cafeteras superautomáticas, espresso y de cápsulas con datos del fabricante, opiniones de compradores resumidas con honestidad y cuentas claras de lo que cuesta cada taza.</p>
<a class="btn" href="/guias/">Ver las guías</a>
</section>
<section>
<h2>Empieza por aquí</h2>
<div class="cards">
{CARDS}<article class="card"><h3>¿Cápsulas o superautomática?</h3><p>Lo que pagas al año por tu café con cada sistema, y cuándo se paga sola una superautomática.</p><span class="tag">Próximamente</span></article>
<article class="card"><h3>Superautomáticas por menos de 300 €</h3><p>Las opciones de entrada con mejor relación calidad-precio, y para quién es cada una.</p><span class="tag">Próximamente</span></article>
<article class="card"><h3>Qué cafetera según cuántos sois en casa</h3><p>Una, dos o cuatro personas: capacidad, limpieza y gasto en café.</p><span class="tag">Próximamente</span></article>
</div>
</section>
<section class="honesto">
<h2>Cómo trabajamos</h2>
<p>No decimos que hemos probado una máquina si no la hemos probado. Cuando no la hemos usado, lo decimos y nos basamos en especificaciones oficiales, pruebas publicadas por otros (con enlace) y lo que cuentan los compradores. <a href="/como-trabajamos/">Lee nuestro método</a>.</p>
</section>""")

page("guias/index.html","Guías y comparativas de cafeteras | Guía de Cafeteras",
"Todas nuestras comparativas y guías de compra de cafeteras, molinillos y accesorios de café.",
f"""<h1>Guías y comparativas</h1>
<p>Comparativas honestas para elegir bien. Publicamos guías nuevas cada semana.</p>
<ul class="lista-guias" id="lista-guias">
{LISTA}</ul>""")

page("como-trabajamos/index.html","Cómo trabajamos | Guía de Cafeteras",
"Nuestro método para comparar cafeteras: datos oficiales, opiniones resumidas con honestidad y sin pruebas inventadas.",
"""<h1>Cómo trabajamos</h1>
<p>Esta web compara cafeteras para ayudarte a elegir. Queremos que puedas fiarte de lo que lees, así que estas son nuestras reglas:</p>
<ul>
<li><strong>No inventamos pruebas.</strong> Si no hemos usado una cafetera, no decimos que la hemos probado.</li>
<li><strong>Datos con fuente.</strong> Usamos especificaciones del fabricante y análisis publicados por terceros, siempre enlazados.</li>
<li><strong>Opiniones de compradores resumidas con honestidad.</strong> Contamos lo bueno y lo malo que se repite, no solo lo bueno.</li>
<li><strong>Precios en directo.</strong> No escribimos precios a mano porque cambian cada día. Pulsa el enlace para ver el precio actual en Amazon.</li>
<li><strong>Ganamos una comisión.</strong> Si compras desde nuestros enlaces, Amazon nos paga una comisión. A ti no te cuesta nada más y no cambia lo que recomendamos.</li>
</ul>""")

page("aviso-afiliados/index.html","Aviso de afiliados | Guía de Cafeteras",
"Información sobre nuestra participación en el Programa de Afiliados de Amazon.",
f"""<h1>Aviso de afiliados</h1>
<p><strong>{AVISO}</strong></p>
<p>Guía de Cafeteras participa en el Programa de Afiliados de Amazon EU, un programa de publicidad para afiliados diseñado para ofrecer a sitios web un modo de obtener comisiones por publicidad, publicitando e incluyendo enlaces a Amazon.es.</p>
<p>Cuando pulsas un enlace a Amazon y compras, podemos recibir una comisión. El precio para ti es el mismo. Las comisiones nos permiten mantener la web y no influyen en nuestras recomendaciones.</p>""")

page("aviso-legal/index.html","Aviso legal | Guía de Cafeteras","Aviso legal de Guía de Cafeteras.",
"""<h1>Aviso legal</h1>
<p>En cumplimiento de la Ley 34/2002, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), se informa de los datos del titular de esta web:</p>
<ul>
<li><strong>Titular:</strong> Ulises Durán Anguita</li>
<li><strong>NIF:</strong> 20094759G</li>
<li><strong>Domicilio:</strong> Cortijo del Gitano, 112, 23740 Andújar (Jaén), España</li>
<li><strong>Correo de contacto:</strong> ulisesbunisses03@gmail.com</li>
</ul>
<h2>Objeto</h2>
<p>Esta web ofrece guías y comparativas de cafeteras con fines informativos. Incluye enlaces de afiliado a Amazon.es.</p>
<h2>Responsabilidad</h2>
<p>Revisamos la información con cuidado, pero los precios, la disponibilidad y las características pueden cambiar. Comprueba siempre los datos en la página del vendedor antes de comprar.</p>
<h2>Propiedad intelectual</h2>
<p>Los textos y diseños de esta web son propios. Las marcas citadas pertenecen a sus respectivos dueños.</p>""")

page("privacidad/index.html","Política de privacidad | Guía de Cafeteras","Cómo tratamos tus datos en Guía de Cafeteras.",
"""<h1>Política de privacidad</h1>
<p><strong>Responsable:</strong> Ulises Durán Anguita (NIF 20094759G). Contacto: ulisesbunisses03@gmail.com.</p>
<h2>Qué datos recogemos</h2>
<p>Esta web no tiene formularios ni registro, así que no recogemos datos personales tuyos de forma directa.</p>
<p>Si en el futuro añadimos una lista de correo o medición de visitas, lo indicaremos aquí antes de empezar, con su finalidad, base legal y plazo de conservación.</p>
<h2>Enlaces a Amazon</h2>
<p>Al pulsar un enlace a Amazon.es sales de esta web. Desde ese momento se aplica la política de privacidad de Amazon.</p>
<h2>Tus derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo al correo de contacto. También puedes reclamar ante la Agencia Española de Protección de Datos (aepd.es).</p>""")

page("cookies/index.html","Política de cookies | Guía de Cafeteras","Qué cookies usa Guía de Cafeteras.",
"""<h1>Política de cookies</h1>
<p>Ahora mismo esta web no usa cookies de análisis ni de publicidad. Solo guarda en tu navegador tu respuesta al aviso de cookies, para no volver a preguntarte.</p>
<p>Si añadimos medición de visitas con cookies, solo se activará si pulsas «Aceptar» en el aviso. Podrás cambiar tu decisión borrando los datos de esta web en tu navegador.</p>
<p>Al pulsar un enlace a Amazon.es, Amazon puede usar sus propias cookies según su política.</p>""")

page("enlaces/index.html","Enlaces | Guía de Cafeteras","Todo lo de Guía de Cafeteras en un sitio.",
"""<h1>Guía de Cafeteras</h1>
<p>Lo que has visto en redes, aquí al completo.</p>
<div class="enlaces">
<a class="btn" href="/guias/">Todas las guías</a>
<a class="btn btn-sec" href="/como-trabajamos/">Cómo elegimos</a>
</div>""")

page("404.html","Página no encontrada | Guía de Cafeteras","Página no encontrada.",
"""<h1>Esta página no existe</h1><p><a href="/">Vuelve al inicio</a> o mira <a href="/guias/">todas las guías</a>.</p>""",canon=BASE+"/")

urls=["","guias/","como-trabajamos/","aviso-afiliados/","aviso-legal/","privacidad/","cookies/","enlaces/"]+[f"guias/{d}/" for _,d,h,ds in info]
open("sitemap.xml","w",encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}/{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls)+"</urlset>\n")
open("robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
