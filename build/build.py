import os, re, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import ARTICLES

OUT = os.path.join(os.path.dirname(__file__), "..", "docs")
DOMAIN = "https://sintaxiscapital.com"
MESES = ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]
ARTICLES.sort(key=lambda a: a["iso"], reverse=True)
for a in ARTICLES:
    y, m, d = a["iso"].split("-")
    a["date"] = f"{int(d)} de {MESES[int(m)-1]} de {y}"
    words = len(re.sub(r"<[^>]+>", " ", a["body"]).split())
    a["min"] = max(2, round(words / 200))
BY = {a["slug"]: a for a in ARTICLES}
def link(slug, fallback):
    return BY[slug] if slug in BY else ARTICLES[fallback % len(ARTICLES)]
LAST = max(a["iso"] for a in ARTICLES)

# ---------- covers: a market line read like a parse tree ----------
def cover(seed, label=True):
    s = seed
    def r():
        nonlocal s
        s = s * 16807 % 2147483647
        return s / 2147483647
    palettes = [("#2b1636", "#ff8fa3", "#8f7aa8"), ("#14233a", "#7fd1ff", "#5b7bb0"),
                ("#2a1a0f", "#ffb86b", "#b08a5b"), ("#0f2a22", "#6ff0b4", "#4f9a80")]
    bg, acc, sup = palettes[seed % 4]
    W, H = 800, 450
    v, pts = 0.45, []
    for i in range(40):
        v += (r() - 0.45) * 0.09
        v = min(0.9, max(0.1, v))
        pts.append((i / 39 * W, H - 30 - v * 230))
    line = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    g = [f'<rect width="{W}" height="{H}" fill="{bg}"/>',
         f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{acc}" stop-opacity=".45"/><stop offset="1" stop-color="{acc}" stop-opacity="0"/></linearGradient>'
         f'<radialGradient id="r{seed}" cx=".8" cy=".1" r=".9"><stop offset="0" stop-color="{sup}" stop-opacity=".55"/><stop offset="1" stop-color="{bg}" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#r{seed})"/>']
    for k in range(1, 6):
        g.append(f'<line x1="0" x2="{W}" y1="{k*75}" y2="{k*75}" stroke="{sup}" stroke-opacity=".18" stroke-dasharray="2 8"/>')
    g.append(f'<path d="{line} L{W} {H} L0 {H}Z" fill="url(#g{seed})"/>')
    g.append(f'<path d="{line}" fill="none" stroke="{acc}" stroke-width="4" stroke-linejoin="round"/>')
    root = (W * (0.3 + r() * 0.4), 52)
    kids = sorted([int(4 + r() * 32) for _ in range(4)])
    for k in kids:
        px, py = pts[k]
        mx, my = px * 0.6 + root[0] * 0.4, 130 + r() * 40
        g.append(f'<path d="M{root[0]:.0f} {root[1]} L{mx:.0f} {my:.0f} L{px:.0f} {py:.0f}" fill="none" stroke="{sup}" stroke-width="2" stroke-dasharray="5 6"/>')
        g.append(f'<circle cx="{mx:.0f}" cy="{my:.0f}" r="8" fill="{sup}"/>')
        g.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="9" fill="{bg}" stroke="{acc}" stroke-width="3"/>')
    g.append(f'<circle cx="{root[0]:.0f}" cy="{root[1]}" r="14" fill="{acc}"/>')
    g.append(f'<text x="40" y="{H-36}" font-family="Inter Tight,sans-serif" font-size="120" font-weight="600" fill="{acc}" fill-opacity=".14">{{ }}</text>')
    return f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" aria-hidden="true">{"".join(g)}</svg>'

# ---------- shared bits ----------
ADS_HEAD = """<!-- Google AdSense: cuando Google te dé tu ID de editor, sustituye ca-pub-XXXXXXXXXXXXXXXX y quita los comentarios de la línea siguiente.
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXXXXXXXXX" crossorigin="anonymous"></script>
-->"""

def ad(kind="horizontal"):
    return f"""<aside class="ad ad-{kind}" aria-label="Publicidad"><span>Publicidad</span>
<!-- Bloque AdSense ({kind}): pega aquí el código del bloque de anuncio, por ejemplo:
<ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-XXXXXXXXXXXXXXXX" data-ad-slot="0000000000" data-ad-format="auto" data-full-width-responsive="true"></ins>
<script>(adsbygoogle = window.adsbygoogle || []).push({{}});</script>
--></aside>"""

def head(title, desc, root, canon):
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{DOMAIN}/{canon}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:site_name" content="Sintaxis Capital">
<meta name="theme-color" content="#1a0f1f">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 30 30'%3E%3Crect width='30' height='30' rx='7' fill='%231a0f1f'/%3E%3Cpath d='M9 20l4-5 3 3 5-7' fill='none' stroke='%23ff8fa3' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;500;600;700&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{root}estilos.css">
{ADS_HEAD}
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="nav"><div class="nav-in">
<a class="logo" href="{root}index.html" aria-label="Sintaxis Capital, portada">
<svg width="30" height="30" viewBox="0 0 30 30" aria-hidden="true"><path d="M8 4 3 15l5 11M22 4l5 11-5 11" fill="none" stroke="#8f7aa8" stroke-width="2.4" stroke-linecap="round"/><path d="M9 20l4-5 3 3 5-7" fill="none" stroke="#ff8fa3" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>
<span>Sintaxis <b>Capital</b></span></a>
<nav class="links" aria-label="Secciones">
<a href="{root}todos-los-articulos.html">Artículos</a><a href="{root}articulos/trampas-bots-de-trading.html">Alertas</a><a href="{root}articulos/robo-advisors-que-son.html">Guías</a><a href="{root}sobre-nosotros.html">Quiénes somos</a><a href="{root}contacto.html">Contacto</a>
</nav></div></header>
<main id="contenido">
"""

def foot(root):
    return f"""</main>
<footer class="foot"><div class="wrap">
<div class="fcols">
<div><a class="logo" href="{root}index.html"><span>Sintaxis <b>Capital</b></span></a>
<p>Divulgación independiente sobre inteligencia artificial e inversión, explicada sin humo.</p></div>
<div><h4>Lo último</h4><ul>{"".join(f'<li><a href="{root}articulos/{a["slug"]}.html">{html.escape(a["title"])}</a></li>' for a in ARTICLES[:4])}<li><a href="{root}todos-los-articulos.html">Todos los artículos</a></li></ul></div>
<div><h4>Sintaxis Capital</h4><ul><li><a href="{root}sobre-nosotros.html">Quiénes somos</a></li><li><a href="{root}contacto.html">Contacto</a></li><li><a href="{root}privacidad.html">Privacidad y cookies</a></li><li><a href="{root}aviso-legal.html">Aviso legal</a></li></ul></div>
</div>
<p class="legal">El contenido de Sintaxis Capital es informativo y divulgativo. No constituye asesoramiento financiero ni una recomendación personalizada de inversión. Invertir conlleva riesgos, incluida la pérdida del capital. Las rentabilidades pasadas no garantizan rentabilidades futuras. © 2026 Sintaxis Capital.</p>
</div></footer>
</body>
</html>
"""

def card(a, root, big=False):
    return f"""<article class="card{' big' if big else ''}">
<a href="{root}articulos/{a['slug']}.html" class="cover">{cover(a['seed'])}</a>
<div class="card-tx"><p class="cat">{html.escape(a['cat'])}</p>
<h3><a href="{root}articulos/{a['slug']}.html">{html.escape(a['title'])}</a></h3>
<p class="dek">{html.escape(a['dek'])}</p>
<p class="meta">{a['min']} min de lectura</p></div></article>"""

def write(path, s):
    with open(os.path.join(OUT, path), "w", encoding="utf-8") as f:
        f.write(s)

# ---------- home ----------
feat, rest = ARTICLES[0], ARTICLES[1:]
home = head("Sintaxis Capital · La IA y tu dinero, explicadas sin humo",
            "Artículos sobre inteligencia artificial e inversión: cómo funciona, qué promete, qué esconde y cómo protegerte. Divulgación clara y sin humo.",
            "", "")
home += f"""
<section class="hero"><div class="wrap hero-g">
<div class="hero-tx">
<p class="kick">La IA y tu dinero, explicadas sin humo</p>
<h1>Las máquinas ya invierten miles de millones. <span>¿Sabes cómo piensan?</span></h1>
<p class="lede">Bots que prometen hacerte rico, fondos que dicen usar inteligencia artificial y una posible burbuja que divide a los expertos. Aquí te contamos lo que hay detrás, con datos y en lenguaje claro.</p>
<a class="btn" href="articulos/{feat['slug']}.html">Empieza por aquí</a>
</div>
<a class="hero-pic" href="articulos/{feat['slug']}.html" aria-label="{html.escape(feat['title'])}">{cover(feat['seed'])}
<span class="hero-cap"><em>{html.escape(feat['cat'])}</em>{html.escape(feat['title'])}</span></a>
</div></section>

<div class="wrap">{ad('horizontal')}</div>

<section class="wrap teasers" aria-label="Preguntas que respondemos">
{"".join(f'<a class="teaser" href="articulos/{a["slug"]}.html"><span class="q">{q}</span><span class="go">Leer la respuesta</span></a>' for a, q in [
 (link("puede-una-ia-ganarle-al-mercado",1), "¿Puede una máquina ganar a los mejores gestores del mundo?"),
 (link("trampas-bots-de-trading",2), "¿Ese bot que viste en redes es una estafa?"),
 (link("burbuja-de-la-ia-senales",3), "¿Estamos repitiendo el error de las puntocom?")])}
</section>

<section class="wrap" id="ultimos">
<h2 class="sec">Últimos artículos</h2>
<div class="grid">
{"".join(card(a, "", i % 4 == 0) for i, a in enumerate(rest[:5]))}
</div>
{ad('horizontal')}
<div class="grid">
{"".join(card(a, "") for a in rest[5:11])}
</div>
<p class="all"><a class="btn" href="todos-los-articulos.html">Ver todos los artículos</a></p>
</section>

<section class="band-rose"><div class="wrap promise">
<h2>Sin promesas de dinero fácil</h2>
<p>En Sintaxis Capital no vendemos cursos milagro ni señales de trading. Explicamos cómo se usa la inteligencia artificial en las finanzas, qué funciona, qué no y cómo evitar los engaños, para que decidas con más información.</p>
<a class="btn dark" href="sobre-nosotros.html">Conoce el proyecto</a>
</div></section>
"""
home += foot("")
write("index.html", home)

# ---------- articles ----------
for i, a in enumerate(ARTICLES):
    body = a["body"].strip()
    parts = body.split("</p>", 2)
    if len(parts) == 3:
        body = parts[0] + "</p>" + parts[1] + "</p>" + ad("in-article") + parts[2]
    related = [x for x in ARTICLES if x is not a][:3]
    nxt = ARTICLES[(i + 1) % len(ARTICLES)]
    p = head(f"{a['title']} | Sintaxis Capital", a["dek"], "../", f"articulos/{a['slug']}.html")
    p += f"""
<article class="post">
<header class="post-h wrap-narrow">
<p class="cat">{html.escape(a['cat'])}</p>
<h1>{html.escape(a['title'])}</h1>
<p class="dek big">{html.escape(a['dek'])}</p>
<p class="meta">Redacción Sintaxis Capital · <time datetime="{a['iso']}">{a['date']}</time> · {a['min']} min de lectura</p>
</header>
<div class="post-cover wrap">{cover(a['seed'])}</div>
<div class="post-g wrap">
<div class="prose">{body}
<p class="disc">Este artículo es divulgativo y no constituye asesoramiento financiero. Antes de invertir, valora tu situación personal y, si lo necesitas, consulta con un profesional autorizado.</p>
<a class="next" href="{nxt['slug']}.html"><span>Siguiente lectura</span>{html.escape(nxt['title'])}</a>
</div>
<aside class="side">{ad('vertical')}</aside>
</div>
</article>
<section class="wrap more"><h2 class="sec">Sigue leyendo</h2><div class="grid">{"".join(card(x, "../") for x in related)}</div></section>
"""
    p += foot("../")
    write(f"articulos/{a['slug']}.html", p)

# ---------- static pages ----------
def page(fname, title, desc, inner):
    s = head(f"{title} | Sintaxis Capital", desc, "", fname)
    s += f'<article class="post"><header class="post-h wrap-narrow"><h1>{title}</h1></header><div class="wrap-narrow prose">{inner}</div></article>'
    s += foot("")
    write(fname, s)

page("sobre-nosotros.html", "Quiénes somos", "Qué es Sintaxis Capital y por qué escribimos sobre inteligencia artificial e inversión.", """
<p class="dek big">Sintaxis Capital nace con una idea sencilla: la inteligencia artificial está cambiando la forma en que se invierte el dinero, y casi nadie lo explica con claridad.</p>
<p>Entre los anuncios de bots milagrosos y los informes técnicos que solo entienden los especialistas hay un enorme vacío. Queremos llenarlo con artículos rigurosos, escritos en lenguaje llano, que te ayuden a entender qué hay detrás de cada promesa.</p>
<h2>Qué encontrarás aquí</h2>
<ul><li>Explicaciones de cómo funcionan los modelos de IA aplicados a los mercados.</li><li>Guías prácticas sobre herramientas como los robo-advisors o los asistentes de IA.</li><li>Alertas sobre fraudes y prácticas engañosas.</li><li>Análisis de las grandes tendencias del mercado relacionadas con la inteligencia artificial.</li></ul>
<h2>Nuestros principios</h2>
<ul><li><strong>Independencia:</strong> no recomendamos comprar ni vender valores concretos.</li><li><strong>Rigor:</strong> citamos fuentes reconocidas y corregimos los errores cuando los detectamos.</li><li><strong>Transparencia:</strong> el sitio se financia con publicidad, claramente identificada como tal.</li></ul>
<p>¿Tienes una pregunta o una propuesta de tema? <a href="contacto.html">Escríbenos</a>.</p>
""")

page("contacto.html", "Contacto", "Cómo contactar con Sintaxis Capital.", """
<p class="dek big">Nos encanta recibir preguntas, sugerencias de temas y correcciones.</p>
<p>Escríbenos a <strong>joseclaude1811@gmail.com</strong> y te responderemos lo antes posible.</p>
<p>Ten en cuenta que no podemos ofrecer asesoramiento financiero personalizado ni opinar sobre si debes comprar o vender un producto concreto.</p>
<h2>Para medios y colaboraciones</h2>
<p>Si quieres proponer una colaboración o citar alguno de nuestros artículos, usa la misma dirección indicando "Colaboración" en el asunto.</p>
""")

page("privacidad.html", "Política de privacidad y cookies", "Cómo trata Sintaxis Capital tus datos y qué cookies utiliza, incluidas las de Google AdSense.", """
<p><em>Última actualización: 7 de diciembre de 2026.</em></p>
<h2>Responsable</h2>
<p>El responsable del tratamiento es Jose Arenas Mesa, NIF 76740033G, con domicilio en Calle Cristóbal Colón 14, 18101 Granada (España), titular de sintaxiscapital.com. Contacto: joseclaude1811@gmail.com.</p>
<h2>Datos que tratamos</h2>
<p>Este sitio no requiere registro. Si nos escribes por correo electrónico, trataremos tu dirección y tu mensaje únicamente para responderte, y no los cederemos a terceros salvo obligación legal.</p>
<h2>Publicidad y cookies de terceros</h2>
<p>Este sitio utiliza Google AdSense para mostrar anuncios. Google y sus socios utilizan cookies para mostrar anuncios basados en tus visitas anteriores a este y a otros sitios web. El uso de cookies publicitarias permite a Google y a sus socios mostrarte anuncios según tu navegación.</p>
<p>Puedes desactivar la publicidad personalizada en la <a href="https://adssettings.google.com" rel="noopener">configuración de anuncios de Google</a>. Para más información, consulta <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">cómo utiliza Google los datos de los sitios que usan sus servicios</a>.</p>
<p>Al visitar el sitio desde el Espacio Económico Europeo o el Reino Unido se te pedirá tu consentimiento antes de instalar cookies no necesarias. Puedes cambiar tu elección en cualquier momento desde el enlace de preferencias de privacidad.</p>
<h2>Tus derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a joseclaude1811@gmail.com. También puedes presentar una reclamación ante la Agencia Española de Protección de Datos (aepd.es).</p>
""")

page("aviso-legal.html", "Aviso legal", "Condiciones de uso y aviso legal de Sintaxis Capital.", """
<h2>Titular del sitio</h2>
<p>En cumplimiento de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico, se informa de que el sitio web sintaxiscapital.com (Sintaxis Capital) es titularidad de:</p>
<ul><li><strong>Titular:</strong> Jose Arenas Mesa</li><li><strong>NIF:</strong> 76740033G</li><li><strong>Domicilio:</strong> Calle Cristóbal Colón 14, 18101 Granada (España)</li><li><strong>Correo electrónico:</strong> joseclaude1811@gmail.com</li></ul>
<h2>Naturaleza del contenido</h2>
<p>Los contenidos de este sitio tienen carácter exclusivamente informativo y divulgativo. No constituyen asesoramiento financiero, fiscal ni jurídico, ni una recomendación personalizada de inversión. Sintaxis Capital no es una entidad autorizada para prestar servicios de inversión.</p>
<p>Invertir conlleva riesgos, incluida la pérdida parcial o total del capital. Las rentabilidades pasadas no garantizan rentabilidades futuras.</p>
<h2>Propiedad intelectual</h2>
<p>Los textos y gráficos de este sitio son propiedad de Sintaxis Capital salvo que se indique lo contrario. Puedes citarlos brevemente enlazando a la fuente original.</p>
<h2>Enlaces externos</h2>
<p>Este sitio puede contener enlaces a webs de terceros de cuyo contenido no somos responsables.</p>
""")

arch = head("Todos los artículos | Sintaxis Capital", "Archivo completo de artículos de Sintaxis Capital sobre inteligencia artificial e inversión.", "", "todos-los-articulos.html")
arch += f'<section class="wrap" style="padding-top:48px"><h1 class="sec" style="font-size:clamp(34px,5vw,56px)">Todos los artículos</h1><div class="grid">{"".join(card(a, "") for a in ARTICLES)}</div></section>'
arch += foot("")
write("todos-los-articulos.html", arch)

# ---------- SEO / AdSense files ----------
write("ads.txt", "# Sustituye pub-XXXXXXXXXXXXXXXX por tu ID de editor de AdSense\ngoogle.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
urls = ["", "todos-los-articulos.html", "sobre-nosotros.html", "contacto.html", "privacidad.html", "aviso-legal.html"] + [f"articulos/{a['slug']}.html" for a in ARTICLES]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{DOMAIN}/{u}</loc><lastmod>{LAST}</lastmod></url>\n" for u in urls) + "</urlset>\n")
print("ok")
