import os, re, html, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from content import ARTICLES
from tools import TOOLS

OUT = os.path.join(os.path.dirname(__file__), "..", "docs")
DOMAIN = "https://sintaxiscapital.com"
MESES = ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]
ARTICLES.sort(key=lambda a: a["iso"], reverse=True)
for a in ARTICLES:
    y, m, d = a["iso"].split("-")
    a["date"] = f"{int(d)} de {MESES[int(m)-1]} de {y}"
    if a.get("act"):
        y, m, d = a["act"].split("-")
        a["act_date"] = f"{int(d)} de {MESES[int(m)-1]} de {y}"
    words = len(re.sub(r"<[^>]+>", " ", a["body"]).split())
    a["min"] = max(2, round(words / 200))
BY = {a["slug"]: a for a in ARTICLES}
def link(slug, fallback):
    return BY[slug] if slug in BY else ARTICLES[fallback % len(ARTICLES)]
LAST = max(a.get("act", a["iso"]) for a in ARTICLES)
# Tema prioritario del sitio: artículos marcados con "tema": "fondos-indexados"
IDX = [a for a in ARTICLES if a.get("tema") == "fondos-indexados"]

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
ADS_HEAD = """<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6836663577380326" crossorigin="anonymous"></script>"""

# Bloques de anuncio: pon aquí el data-ad-slot de cada bloque cuando AdSense apruebe la web.
# Mientras un hueco esté vacío no se dibuja nada (ni recuadro ni columna lateral).
AD_SLOTS = {"horizontal": "", "in-article": "", "vertical": ""}

def ad(kind="horizontal"):
    slot = AD_SLOTS[kind]
    if not slot:
        return ""
    return f"""<aside class="ad ad-{kind}" aria-label="Publicidad"><span>Publicidad</span>
<ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-6836663577380326" data-ad-slot="{slot}" data-ad-format="auto" data-full-width-responsive="true"></ins>
<script>(adsbygoogle = window.adsbygoogle || []).push({{}});</script></aside>"""

def side():
    block = ad("vertical")
    return f'<aside class="side">{block}</aside>' if block else ""

POST_G = "post-g" if AD_SLOTS["vertical"] else "post-g solo"

def sources(a):
    if not a.get("fuentes"):
        return ""
    items = "".join(f'<li><a href="{html.escape(u)}" rel="noopener">{html.escape(t)}</a></li>' for t, u in a["fuentes"])
    return f'<section class="src"><h2>Fuentes</h2><ul>{items}</ul><p>¿Has visto un error? <a href="../contacto.html">Avísanos</a> y lo corregimos. Así <a href="../como-trabajamos.html">elaboramos los artículos</a>.</p></section>'

def ld(a):
    data = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["dek"],
            "inLanguage": "es-ES", "datePublished": a["iso"], "dateModified": a.get("act", a["iso"]),
            "mainEntityOfPage": f"{DOMAIN}/articulos/{a['slug']}.html",
            "author": {"@type": "Organization", "name": "Sintaxis Capital", "url": f"{DOMAIN}/sobre-nosotros.html"},
            "publisher": {"@type": "Organization", "name": "Sintaxis Capital", "url": DOMAIN}}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"

def fecha(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} de {MESES[int(m)-1]} de {y}"

def ld_tool(t):
    data = {"@context": "https://schema.org", "@type": "WebApplication", "name": t["title"], "description": t["dek"],
            "url": f"{DOMAIN}/herramientas/{t['page']}.html", "inLanguage": "es-ES", "applicationCategory": "FinanceApplication",
            "operatingSystem": "Cualquiera", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
            "publisher": {"@type": "Organization", "name": "Sintaxis Capital", "url": DOMAIN}}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"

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
<a href="{root}todos-los-articulos.html">Artículos</a><a href="{root}herramientas/index.html">Calculadoras</a><a href="{root}articulos/trampas-bots-de-trading.html">Alertas</a><a href="{root}fondos-indexados.html">Fondos indexados</a><a href="{root}sobre-nosotros.html">Quiénes somos</a><a href="{root}contacto.html">Contacto</a>
</nav></div></header>
<main id="contenido">
"""

def foot(root, js=False):
    script = f'<script src="{root}calculadoras.js" defer></script>\n' if js else ""
    return f"""</main>
<footer class="foot"><div class="wrap">
<div class="fcols">
<div><a class="logo" href="{root}index.html"><span>Sintaxis <b>Capital</b></span></a>
<p>Divulgación independiente sobre inteligencia artificial e inversión, explicada sin humo.</p></div>
<div><h4>Lo último</h4><ul>{"".join(f'<li><a href="{root}articulos/{a["slug"]}.html">{html.escape(a["title"])}</a></li>' for a in ARTICLES[:4])}<li><a href="{root}todos-los-articulos.html">Todos los artículos</a></li></ul></div>
<div><h4>Sintaxis Capital</h4><ul><li><a href="{root}fondos-indexados.html">Guía de fondos indexados</a></li><li><a href="{root}herramientas/index.html">Calculadoras</a></li><li><a href="{root}sobre-nosotros.html">Quiénes somos</a></li><li><a href="{root}como-trabajamos.html">Cómo trabajamos</a></li><li><a href="{root}contacto.html">Contacto</a></li><li><a href="{root}privacidad.html">Privacidad y cookies</a></li><li><a href="{root}aviso-legal.html">Aviso legal</a></li></ul></div>
</div>
<p class="legal">El contenido de Sintaxis Capital es informativo y divulgativo. No constituye asesoramiento financiero ni una recomendación personalizada de inversión. Invertir conlleva riesgos, incluida la pérdida del capital. Las rentabilidades pasadas no garantizan rentabilidades futuras. © 2026 Sintaxis Capital.</p>
</div></footer>
{script}</body>
</html>
"""


# ---------- calculators ----------
TOOL = {t["slug"]: t for t in TOOLS}

def field(k, label, val, unit, step="1", mn="0", mx=None, hint=None):
    m = f' max="{mx}"' if mx else ""
    h = f'<small>{hint}</small>' if hint else ""
    return (f'<label class="f"><span>{label}</span><span class="in"><input type="number" inputmode="decimal" data-k="{k}" '
            f'value="{val}" step="{step}" min="{mn}"{m}><em>{unit}</em></span>{h}</label>')

def calc_widget(kind, root):
    t = TOOL[kind]
    note = "Simulación orientativa con rentabilidad constante, sin impuestos. No es asesoramiento financiero ni garantiza resultados."
    if kind == "interes-compuesto":
        form = ('<div class="fs">' + field("ini", "Capital inicial", 5000, "€", "100") + field("mes", "Aportación mensual", 200, "€", "10")
                + field("anos", "Años", 25, "años", "1", "1", "60") + '</div><p class="fl">Rentabilidad anual de cada escenario</p><div class="fs">'
                + field("r1", "Prudente", 2, "%", "0.1", "-20", "30") + field("r2", "Intermedio", 5, "%", "0.1", "-20", "30")
                + field("r3", "Optimista", 8, "%", "0.1", "-20", "30") + '</div><div class="fs">'
                + field("inf", "Inflación anual", 2, "%", "0.1", "-5", "20")
                + '<label class="chk"><input type="checkbox" data-k="real"> Mostrar resultados en euros de hoy</label></div>')
    elif kind == "fire":
        note = ("Simulación orientativa en euros de hoy y con rentabilidad constante. La estimación de impuestos usa la escala estatal y autonómica "
                "del ahorro y supone que no tienes otras rentas de ese tipo. No es asesoramiento financiero ni garantiza resultados.")
        form = ('<p class="fl">Tu vida cuando dejes de depender del trabajo</p><div class="fs">'
                + field("gasto", "Gasto anual deseado", 24000, "€", "500", hint="Lo que gastas al mes, por 12")
                + field("otros", "Otros ingresos al año", 0, "€", "500", hint="Alquiler, trabajo parcial… ya netos")
                + field("tasa", "Tasa de retirada", 4, "%", "0.1", "1", "10", "Más baja, más prudente") + '</div>'
                + '<p class="fl">Tu situación hoy</p><div class="fs">'
                + field("edad", "Edad actual", 35, "años", "1", "16", "90") + field("pat", "Patrimonio invertido", 20000, "€", "500")
                + field("mes", "Aportación mensual", 600, "€", "10") + '</div>'
                + '<p class="fl">Tu plan</p><div class="fs">'
                + field("rr", "Rentabilidad real anual", 4, "%", "0.1", "-5", "15", "Sin inflación ni comisiones")
                + field("anos", "Plazo que te gustaría", 20, "años", "1", "1", "60") + '</div>'
                + '<div class="fs"><label class="chk"><input type="checkbox" data-k="imp"> Sumar los impuestos al retirar (España)</label>'
                + field("gan", "Parte de lo retirado que es ganancia", 50, "%", "5", "0", "100", "Solo si marcas los impuestos") + '</div>')
    else:
        prods = [("Mi fondo actual", 1.5, 0, 0, 0), ("Alternativa", 0.2, 0, 0, 0), ("Tercera opción", 0.15, 0, 0, 2)]
        form = ('<div class="fs">' + field("ini", "Dinero ya invertido", 10000, "€", "100") + field("mes", "Aportación mensual", 200, "€", "10")
                + field("anos", "Años", 25, "años", "1", "1", "60") + field("rb", "Rentabilidad anual antes de costes", 6, "%", "0.1", "-20", "30") + '</div>'
                + '<p class="fl">Comisiones de cada opción <small>(valores de ejemplo: pon los de los productos que compares)</small></p><div class="prods">'
                + "".join(f'<fieldset class="prod" data-p="{i}"><legend><input type="text" data-k="n{i}" value="{n}" aria-label="Nombre de la opción {i+1}"></legend>'
                          + field(f"ter{i}", "Gastos corrientes (TER)", ter, "%/año", "0.01", "0", "10")
                          + field(f"pc{i}", "Custodia, asesor u otras", pc, "%/año", "0.01", "0", "10")
                          + field(f"fx{i}", "Cuota fija anual", fx, "€/año", "1")
                          + field(f"op{i}", "Comisión por cada compra", op, "€", "0.5")
                          + (field(f"sw{i}", "Coste único de cambiarte", 0, "€", "10") if i else "") + '</fieldset>'
                          for i, (n, ter, pc, fx, op) in enumerate(prods)) + '</div>'
                + '<div class="fs"><label class="chk"><input type="checkbox" data-k="c3"> Comparar una tercera opción</label>'
                + '<label class="chk"><input type="checkbox" data-k="real"> Resultados en euros de hoy</label>'
                + field("inf", "Inflación anual", 2, "%", "0.1", "-5", "20", "Solo para euros de hoy") + '</div>')
    return (f'<section class="calc" data-calc="{kind}" aria-label="{html.escape(t["title"])}">'
            f'<form class="calc-f" onsubmit="return false">{form}</form>'
            f'<div class="calc-out" aria-live="polite"><noscript>Activa JavaScript para usar la calculadora.</noscript></div>'
            f'<div class="calc-chart"></div><div class="calc-extra"></div><p class="calc-note">{note}</p></section>')

def calc_link(kind, root):
    t = TOOL[kind]
    return (f'<a class="calc-cta" href="{root}herramientas/{t["page"]}.html"><span>Calculadora gratuita</span>'
            f'{html.escape(t["cta"])}<em>Haz tus números</em></a>')

def embed(body, root):
    def full(m):
        k = m.group(1); t = TOOL[k]
        return (f'<div class="calc-embed"><p class="cat">Pruébalo tú</p><h3>{html.escape(t["title"])}</h3>'
                + calc_widget(k, root) + f'<p class="calc-more"><a href="{root}herramientas/{t["page"]}.html">Abrir la calculadora en su página, con la explicación completa</a></p></div>')
    body = re.sub(r"<!--calc:([a-z-]+)-->", full, body)
    return re.sub(r"<!--calc-link:([a-z-]+)-->", lambda m: calc_link(m.group(1), root), body)

def tool_card(t, root):
    return (f'<a class="teaser tool" href="{root}herramientas/{t["page"]}.html"><span class="cat">{html.escape(t["short"])}</span>'
            f'<span class="q">{html.escape(t["cta"])}</span><span class="go">Abrir la calculadora</span></a>')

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

{f'<div class="wrap">{ad("horizontal")}</div>' if AD_SLOTS["horizontal"] else ""}

<section class="wrap" id="indexados">
<h2 class="sec">Invertir en fondos indexados</h2>
<div class="grid">
{"".join(card(a, "") for a in IDX[:3])}
</div>
<p class="all"><a class="btn" href="fondos-indexados.html">Ver la guía completa de fondos indexados</a></p>
</section>

<section class="wrap teasers" aria-label="Preguntas que respondemos">
{"".join(f'<a class="teaser" href="articulos/{a["slug"]}.html"><span class="q">{q}</span><span class="go">Leer la respuesta</span></a>' for a, q in [
 (link("puede-una-ia-ganarle-al-mercado",1), "¿Puede una máquina ganar a los mejores gestores del mundo?"),
 (link("trampas-bots-de-trading",2), "¿Ese bot que viste en redes es una estafa?"),
 (link("burbuja-de-la-ia-senales",3), "¿Estamos repitiendo el error de las puntocom?")])}
</section>

<section class="wrap calcs-home" aria-label="Calculadoras">
<h2 class="sec">Calculadoras gratuitas</h2>
<div class="teasers">{"".join(tool_card(t, "") for t in TOOLS)}</div>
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
    has_calc = "<!--calc:" in body
    body = embed(body, "../")
    parts = body.split("</p>", 2)
    if len(parts) == 3:
        body = parts[0] + "</p>" + parts[1] + "</p>" + ad("in-article") + parts[2]
    same = [x for x in IDX if x is not a] if a in IDX else []
    related = (same + [x for x in ARTICLES if x is not a and x not in same])[:3]
    nxt = ARTICLES[(i + 1) % len(ARTICLES)]
    p = head(f"{a['title']} | Sintaxis Capital", a["dek"], "../", f"articulos/{a['slug']}.html")
    p += f"""
{ld(a)}
<article class="post">
<header class="post-h wrap-narrow">
<p class="cat">{html.escape(a['cat'])}</p>
<h1>{html.escape(a['title'])}</h1>
<p class="dek big">{html.escape(a['dek'])}</p>
<p class="meta"><a href="../como-trabajamos.html">Redacción Sintaxis Capital</a> · Publicado el <time datetime="{a['iso']}">{a['date']}</time>{f' · Actualizado el <time datetime="{a["act"]}">{a["act_date"]}</time>' if a.get("act") else ""} · {a['min']} min de lectura</p>
</header>
<div class="post-cover wrap">{cover(a['seed'])}</div>
<div class="{POST_G} wrap">
<div class="prose">{body}
{sources(a)}
<p class="disc">Este artículo es divulgativo y no constituye asesoramiento financiero. Antes de invertir, valora tu situación personal y, si lo necesitas, consulta con un profesional autorizado.</p>
<a class="next" href="{nxt['slug']}.html"><span>Siguiente lectura</span>{html.escape(nxt['title'])}</a>
</div>
{side()}
</div>
</article>
<section class="wrap more"><h2 class="sec">Sigue leyendo</h2><div class="grid">{"".join(card(x, "../") for x in related)}</div></section>
"""
    p += foot("../", has_calc)
    write(f"articulos/{a['slug']}.html", p)

# ---------- tools ----------
os.makedirs(os.path.join(OUT, "herramientas"), exist_ok=True)
for t in TOOLS:
    others = [x for x in TOOLS if x is not t]
    faq = "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(r)}</p>" for q, r in t["faq"])
    rel = [x for x in ARTICLES if f'herramientas/{t["page"]}' in x["body"] or f'calc:{t["slug"]}' in x["body"] or f'calc-link:{t["slug"]}' in x["body"]][:3]
    p = head(t.get("seo", f"{t['title']} | Sintaxis Capital"), t["dek"], "../", f"herramientas/{t['page']}.html")
    p += f"""
{ld_tool(t)}
<article class="post tool-page">
<header class="post-h wrap-narrow">
<p class="cat"><a href="index.html">Calculadoras</a></p>
<h1>{html.escape(t['title'])}</h1>
<p class="dek big">{html.escape(t['dek'])}</p>
{f'<p class="meta">Gratis y sin registro · Actualizada el <time datetime="{t["act"]}">{fecha(t["act"])}</time></p>' if t.get("act") else ""}
</header>
<div class="wrap calc-wrap">{calc_widget(t['slug'], "../")}</div>
<div class="{POST_G} wrap">
<div class="prose">
{ad("in-article")}
{t['body'].strip()}
<h2>Preguntas frecuentes</h2>
<div class="faq">{faq}</div>
{sources(t)}
<p class="disc">Esta calculadora es una herramienta divulgativa y no constituye asesoramiento financiero. Los resultados son estimaciones basadas en los datos que introduces y en una rentabilidad constante que en la realidad no existe.</p>
</div>
{side()}
</div>
</article>
<section class="wrap more"><h2 class="sec">Más calculadoras</h2><div class="teasers">{"".join(tool_card(x, "../") for x in others)}</div></section>
{('<section class="wrap more"><h2 class="sec">Artículos relacionados</h2><div class="grid">' + "".join(card(x, "../") for x in rel) + '</div></section>') if rel else ""}
"""
    p += foot("../", True)
    write(f"herramientas/{t['page']}.html", p)

hub = head("Calculadoras financieras gratuitas | Sintaxis Capital",
           "Calculadoras gratuitas de interés compuesto, independencia financiera (FIRE) y comisiones de fondos y brókers, explicadas con claridad.",
           "../", "herramientas/index.html")
hub += f"""<article class="post"><header class="post-h wrap-narrow"><p class="cat">Herramientas</p><h1>Calculadoras financieras gratuitas</h1>
<p class="dek big">Haz tus propios números antes de tomar una decisión. Nuestras calculadoras funcionan en tu navegador, no piden datos personales y te explican qué calculan y qué no.</p></header>
<section class="wrap" style="margin-top:36px"><div class="teasers">{"".join(tool_card(t, "../") for t in TOOLS)}</div></section>
<div class="wrap-narrow prose">
<h2>Para qué sirven</h2>
<p>Una buena calculadora no te dice qué tienes que hacer, pero te ayuda a entender las consecuencias de cada decisión: empezar antes o después, aportar un poco más cada mes, elegir un producto más caro o más barato. Ver esas diferencias en euros suele ser más convincente que cualquier explicación.</p>
<ul>
<li><a href="{TOOL['interes-compuesto']['page']}.html"><strong>Interés compuesto con escenarios</strong></a>: cuánto podría crecer tu dinero con aportaciones periódicas en un escenario prudente, uno intermedio y uno optimista, también en euros de hoy.</li>
<li><a href="{TOOL['fire']['page']}.html"><strong>Calculadora FIRE</strong></a>: qué patrimonio necesitarías para vivir de tus inversiones, a qué edad llegarías y cuánto deberías ahorrar al mes, con o sin impuestos.</li>
<li><a href="{TOOL['comisiones']['page']}.html"><strong>Ahorro en comisiones</strong></a>: cuánto podrías ahorrar al pasar de un fondo caro a otro más barato y cuándo compensa el cambio.</li>
</ul>
<h2>Lo que debes saber antes de usarlas</h2>
<p>Todas las simulaciones suponen una rentabilidad constante, algo que no ocurre en la vida real: los mercados suben y bajan, y hay años con pérdidas. Salvo que lo indiquen, no incluyen impuestos, y no son una recomendación para invertir en ningún producto. Úsalas para entender órdenes de magnitud y comparar alternativas, y comprueba siempre los datos de los productos en sus documentos oficiales.</p>
</div></article>"""
hub += foot("../")
write("herramientas/index.html", hub)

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
<ul><li><strong>Independencia:</strong> no recomendamos comprar ni vender valores concretos.</li><li><strong>Rigor:</strong> cada artículo termina con sus fuentes enlazadas, y corregimos los errores cuando los detectamos.</li><li><strong>Transparencia:</strong> el sitio se financia con publicidad, claramente identificada como tal. También contamos <a href="como-trabajamos.html">cómo usamos la inteligencia artificial</a> para escribir.</li></ul>
<h2>Quién está detrás</h2>
<p>El titular y responsable del sitio es Jose Arenas Mesa. Sus datos de contacto están en el <a href="aviso-legal.html">aviso legal</a>.</p>
<p>¿Tienes una pregunta o una propuesta de tema? <a href="contacto.html">Escríbenos</a>.</p>
""")

page("como-trabajamos.html", "Cómo trabajamos", "Cómo se escriben los artículos de Sintaxis Capital, qué papel tiene la inteligencia artificial y cómo se corrigen los errores.", """
<p class="dek big">Escribimos sobre dinero, así que tienes derecho a saber de dónde sale lo que lees.</p>
<h2>Usamos inteligencia artificial</h2>
<p>Los artículos y las calculadoras se elaboran con la ayuda de un asistente de IA, tanto para buscar información como para redactar. Lo decimos porque estas herramientas pueden equivocarse, como explicamos en <a href="articulos/por-que-los-chatbots-se-inventan-datos.html">por qué los chatbots se inventan datos</a>. El responsable de lo que se publica es el titular del sitio, no la herramienta.</p>
<h2>De dónde salen los datos</h2>
<ul><li><strong>Fuentes primarias siempre que se puede:</strong> CNMV, Agencia Tributaria, BOE, Banco de España, BCE, INE o el estudio original.</li><li><strong>Enlazadas al final de cada artículo,</strong> para que puedas comprobarlas tú.</li><li><strong>Cálculos propios, señalados como tales:</strong> indicamos la rentabilidad, el plazo y lo que no se tiene en cuenta.</li><li><strong>Ejemplos inventados, también señalados:</strong> cuando un fondo o una persona son ficticios, lo decimos.</li></ul>
<h2>Fechas y correcciones</h2>
<p>Cada artículo muestra cuándo se publicó y cuándo se actualizó. Las normas fiscales y los datos de mercado cambian, así que mira la fecha antes de usar una cifra. Si ves un error, <a href="contacto.html">escríbenos</a>: lo corregimos y actualizamos la fecha.</p>
<h2>Lo que no hacemos</h2>
<ul><li>No recomendamos comprar ni vender productos concretos, ni damos asesoramiento personalizado.</li><li>No cobramos por hablar bien de una entidad. Si algún día publicamos contenido patrocinado, lo verás indicado.</li><li>No prometemos rentabilidades.</li></ul>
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

idx = head("Fondos indexados: guía para empezar y trucos para hacerlo mejor | Sintaxis Capital",
           "Todo lo que publicamos sobre fondos indexados: qué son, en qué se diferencian de los ETF, cómo aportar, cuánto cuestan y cómo evitar errores. En lenguaje claro.",
           "", "fondos-indexados.html")
idx += f"""<article class="post"><header class="post-h wrap-narrow"><p class="cat">Guía</p><h1>Fondos indexados, explicados sin humo</h1>
<p class="dek big">La forma más sencilla y barata de invertir a largo plazo para muchas personas. Aquí reunimos todo lo que hemos publicado sobre ellos, para que entiendas cómo funcionan antes de dar el paso.</p></header>
<div class="wrap-narrow prose">
<p>Un fondo indexado no intenta adivinar qué empresas lo harán mejor: copia un índice entero, como el de las grandes empresas de todo el mundo, y lo hace con comisiones bajas. Esa idea tan simple tiene muchos detalles prácticos que conviene conocer: la fiscalidad de los traspasos en España, el efecto de las comisiones a lo largo de décadas o qué hacer si tienes una cantidad grande para invertir.</p>
<p>Estos artículos te ayudan a entenderlos. Ninguno es una recomendación de comprar un fondo concreto: el objetivo es que sepas qué mirar y qué preguntar.</p>
</div>
<section class="wrap" style="margin-top:36px"><h2 class="sec">Todos los artículos sobre fondos indexados</h2><div class="grid">{"".join(card(a, "") for a in IDX)}</div></section>
<section class="wrap more"><h2 class="sec">Haz tus números</h2><div class="teasers">{"".join(tool_card(t, "") for t in TOOLS)}</div></section>
</article>"""
idx += foot("")
write("fondos-indexados.html", idx)

arch = head("Todos los artículos | Sintaxis Capital", "Archivo completo de artículos de Sintaxis Capital sobre inteligencia artificial e inversión.", "", "todos-los-articulos.html")
arch += f'<section class="wrap" style="padding-top:48px"><h1 class="sec" style="font-size:clamp(34px,5vw,56px)">Todos los artículos</h1><div class="grid">{"".join(card(a, "") for a in ARTICLES)}</div></section>'
arch += foot("")
write("todos-los-articulos.html", arch)

# ---------- SEO / AdSense files ----------
write("ads.txt", "google.com, pub-6836663577380326, DIRECT, f08c47fec0942fa0\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
urls = ["", "fondos-indexados.html", "todos-los-articulos.html", "herramientas/index.html"] + [f"herramientas/{t['page']}.html" for t in TOOLS] + [ "sobre-nosotros.html", "como-trabajamos.html", "contacto.html", "privacidad.html", "aviso-legal.html"] + [f"articulos/{a['slug']}.html" for a in ARTICLES]
MOD = {f"articulos/{a['slug']}.html": a.get("act", a["iso"]) for a in ARTICLES}
MOD.update({f"herramientas/{t['page']}.html": t["act"] for t in TOOLS if t.get("act")})
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{DOMAIN}/{u}</loc><lastmod>{MOD.get(u, LAST)}</lastmod></url>\n" for u in urls) + "</urlset>\n")
print("ok")
