# Sintaxis Capital — instrucciones para Claude

Web estática de divulgación sobre inteligencia artificial e inversión, en español de España, monetizada con Google AdSense. Se publica con GitHub Pages desde la carpeta `docs/` en la rama `main`, con el dominio sintaxiscapital.com (archivo `docs/CNAME`). Titular: Jose Arenas Mesa.

## Estructura
- `build/content.py`: lista `ARTICLES`, un diccionario por artículo. **Es la única fuente del contenido.**
- `build/build.py`: genera todo `docs/` (portada, artículos, archivo, páginas legales, sitemap, ads.txt). Ejecuta `python3 build/build.py` después de cualquier cambio.
- `docs/estilos.css`: estilos (se edita a mano, el generador no lo toca).
- `build/tools.py`: textos de las calculadoras (sección Herramientas, `docs/herramientas/`). Los formularios los genera `build.py`; los cálculos están en `docs/calculadoras.js` (a mano).
- Para incrustar una calculadora en un artículo, pon en su `body` `<!--calc:interes-compuesto-->`, `<!--calc:fire-->` o `<!--calc:comisiones-->` (calculadora completa) o `<!--calc-link:...-->` (recuadro con enlace). Úsalo cuando el artículo trate ese tema.
- Nunca edites a mano los `.html` de `docs/`: se sobrescriben al generar.

## Cómo añadir un artículo nuevo
1. Lee los títulos y slugs que ya hay en `build/content.py` y elige un tema que no repita ninguno.
2. Añade un diccionario al final de `ARTICLES` con estas claves:
   - `slug`: minúsculas, sin tildes, palabras separadas por guiones, único.
   - `cat`: una de: Cómo funciona, Debate, Alerta, Guía, Práctico, Mercados.
   - `title`: titular que despierte curiosidad pero honesto. Nada de promesas de dinero ni clickbait engañoso.
   - `dek`: subtítulo de una frase.
   - `iso`: fecha de publicación `AAAA-MM-DD` (la de hoy, hora de Madrid).
   - `seed`: un entero distinto de los ya usados (cambia la ilustración de portada).
   - `body`: HTML con `<p>`, `<h2>`, `<ul><li>`, `<strong>`, `<em>` y, al final, un `<div class="takeaway"><strong>En resumen:</strong> …</div>`. Para una petición de ejemplo usa `<p class="prompt">`.
3. Ejecuta `python3 build/build.py` y comprueba que no hay errores.
4. Haz commit (`Nuevo artículo: <título>`) y push a `main`.

## Normas editoriales (obligatorias)
- Entre 700 y 1.100 palabras, original, útil y con estructura clara: gancho inicial, 3–5 secciones con `<h2>`, cierre "En resumen".
- Antes de escribir, busca en la web para comprobar cualquier dato actual (cifras, normas, empresas, noticias). Si no puedes comprobar un dato, no lo pongas.
- Nunca recomiendes comprar o vender un valor concreto, ni prometas rentabilidades. No inventes citas, testimonios, estudios ni cifras.
- Temas evergreen preferentemente (conceptos, guías, alertas de fraude, historia de los mercados, herramientas), con alguno de actualidad comprobada.
- Tono cercano y claro, tuteando al lector, sin jerga sin explicar.
- No reproduzcas textos de otras webs: escribe siempre con tus propias palabras.
