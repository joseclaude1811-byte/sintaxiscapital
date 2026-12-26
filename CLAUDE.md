# Sintaxis Capital — instrucciones para Claude

Web estática de divulgación sobre inteligencia artificial e inversión, en español de España, monetizada con Google AdSense. Se publica con GitHub Pages desde la carpeta `docs/` en la rama `main`, con el dominio sintaxiscapital.com (archivo `docs/CNAME`). Titular: Jose Arenas Mesa.

## Estructura
- `build/content.py`: lista `ARTICLES`, un diccionario por artículo. **Es la única fuente del contenido.**
- `build/build.py`: genera todo `docs/` (portada, artículos, archivo, páginas legales, sitemap, ads.txt). Ejecuta `python3 build/build.py` después de cualquier cambio.
- `docs/estilos.css`: estilos (se edita a mano, el generador no lo toca).
- `build/tools.py`: textos de las calculadoras (sección Herramientas, `docs/herramientas/`). Los formularios los genera `build.py`; los cálculos están en `docs/calculadoras.js` (a mano).
- Para incrustar una calculadora en un artículo, pon en su `body` `<!--calc:interes-compuesto-->`, `<!--calc:fire-->` o `<!--calc:comisiones-->` (calculadora completa) o `<!--calc-link:...-->` (recuadro con enlace). Úsalo cuando el artículo trate ese tema.
- Cada calculadora admite en `build/tools.py` las claves opcionales `seo` (texto de la etiqueta `<title>`), `act` (última revisión) y `fuentes`. Los ejemplos numéricos de su `body` salen de la propia calculadora: si cambias el cálculo, recalcúlalos.
- Los tramos del ahorro del IRPF que usa la calculadora FIRE están en `AHORRO`, en `docs/calculadoras.js`. Compruébalos cada año en la web de la Agencia Tributaria.
- Nunca edites a mano los `.html` de `docs/`: se sobrescriben al generar.

## Enfoque prioritario: fondos indexados (desde diciembre de 2026)
Lo que más leen los visitantes son los artículos prácticos sobre invertir en fondos indexados, así que es el tema central del sitio.
- **Al menos 2 de cada 3 artículos nuevos** deben tratar sobre fondos indexados o inversión pasiva. Mira los últimos artículos de `ARTICLES`: si los dos más recientes ya son de fondos indexados, el siguiente puede ser de otro tema del sitio (IA e inversión, alertas de fraude…).
- Marca esos artículos con la clave `"tema": "fondos-indexados"` (justo debajo de `slug`). Así aparecen en la portada, en la página `docs/fondos-indexados.html` (enlazada desde el menú) y se recomiendan entre sí en «Sigue leyendo».
- Enfoque práctico y para inversores en España: trucos, pasos concretos, errores frecuentes, fiscalidad española. Enlaza a otros artículos del tema cuando venga a cuento (`<a href="otro-slug.html">`) e incrusta la calculadora que encaje (comisiones, interés compuesto, FIRE).
- Nunca recomiendes un fondo, gestora o plataforma concretos como "el mejor". Puedes citar ejemplos reales solo para ilustrar un concepto, con datos comprobados.
- Ideas de temas pendientes (táchalas de la lista al publicarlas):
  - ~~Traspasos entre fondos paso a paso: cómo se hacen y errores que evitar.~~ (publicado el 2026-12-17)
  - Cartera de fondos indexados para principiantes: uno, dos o tres fondos.
  - ~~Rebalancear la cartera: qué es, cuándo y cómo hacerlo con traspasos.~~ (publicado el 2026-12-21)
  - Qué hacer con tus fondos indexados cuando la bolsa cae.
  - ~~Fondos indexados y Hacienda: cómo tributan al reembolsar y el método FIFO.~~ (publicado el 2026-12-24)
  - Índices más usados explicados: MSCI World, MSCI ACWI, S&P 500, mercados emergentes.
  - Fondos indexados de renta fija: para qué sirven.
  - Clases de participación y mínimos de inversión: por qué el mismo fondo cuesta distinto.
  - Aportaciones periódicas automáticas: cómo programarlas y qué importe elegir.
  - Errores típicos del inversor indexado principiante.
  - Fondos indexados para los hijos: a nombre de quién y qué tener en cuenta.
  - Ponderación por capitalización: por qué tu fondo global pesa tanto en EE. UU.
  - Plan de pensiones indexado frente a fondo indexado: diferencias.

## Mejora tras el rechazo de AdSense (26-12-2026)
Google rechazó la web por «Contenido de poco valor». La publicación automática está en pausa por decisión de Jose: no la reactives ni publiques artículos nuevos sin que él lo pida. Prioridad: calidad de lo publicado, no cantidad.

## Cómo añadir un artículo nuevo
1. Lee los títulos y slugs que ya hay en `build/content.py` y elige un tema que no repita ninguno.
2. Añade un diccionario al final de `ARTICLES` con estas claves:
   - `slug`: minúsculas, sin tildes, palabras separadas por guiones, único.
   - `cat`: una de: Cómo funciona, Debate, Alerta, Guía, Práctico, Mercados.
   - `title`: titular que despierte curiosidad pero honesto. Nada de promesas de dinero ni clickbait engañoso.
   - `dek`: subtítulo de una frase.
   - `iso`: fecha de publicación `AAAA-MM-DD` (la de hoy, hora de Madrid).
   - `tema` (opcional): `"fondos-indexados"` si el artículo es de ese tema.
   - `seed`: un entero distinto de los ya usados (cambia la ilustración de portada).
   - `act` (opcional): fecha de la última revisión de fondo, `AAAA-MM-DD`.
   - `fuentes` (obligatorio): lista de pares `("texto", "https://…")` con las fuentes que has abierto y comprobado. Se muestran al final del artículo.
   - `body`: HTML con `<p>`, `<h2>`, `<ul><li>`, `<strong>`, `<em>` y, al final, un `<div class="takeaway"><strong>En resumen:</strong> …</div>`. Para una petición de ejemplo usa `<p class="prompt">`.
3. Ejecuta `python3 build/build.py` y comprueba que no hay errores.
4. Haz commit (`Nuevo artículo: <título>`) y push a `main`.

## Normas editoriales (obligatorias)
- Entre 700 y 1.100 palabras (sin contar tablas), original, útil y con estructura clara: gancho inicial, 3–5 secciones con `<h2>`, cierre "En resumen".
- Antes de escribir, busca en la web para comprobar cualquier dato actual (cifras, normas, empresas, noticias). Si no puedes comprobar un dato, no lo pongas.
- Enlaza en el propio texto la fuente de los datos clave, y usa fuentes primarias (CNMV, Agencia Tributaria, BOE, BCE, INE, estudio original).
- Aporta algo propio: una tabla, un ejemplo calculado o una comparación. Señala los cálculos propios y los ejemplos ficticios. Nunca inventes experiencia personal ni credenciales.
- `iso` es siempre la fecha real de publicación. No antedates artículos.
- Nunca recomiendes comprar o vender un valor concreto, ni prometas rentabilidades. No inventes citas, testimonios, estudios ni cifras.
- Temas evergreen preferentemente (conceptos, guías, alertas de fraude, historia de los mercados, herramientas), con alguno de actualidad comprobada.
- Tono cercano y claro, tuteando al lector, sin jerga sin explicar.
- No reproduzcas textos de otras webs: escribe siempre con tus propias palabras.
