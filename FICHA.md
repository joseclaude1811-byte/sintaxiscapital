# Ficha del proyecto: Sintaxis Capital

**Qué es:** web de divulgación en español sobre inteligencia artificial e inversión, para monetizar con Google AdSense.
**Creada:** 7 de diciembre de 2026.

## Dónde está cada cosa
| Qué | Dónde |
|---|---|
| Dominio | sintaxiscapital.com, comprado en **Arsys** (también tiene sintaxiscapital.es) |
| Código y contenido | GitHub: `joseclaude1811-byte/sintaxiscapital` (público) |
| Alojamiento | GitHub Pages, rama `main`, carpeta `/docs` |
| Vista previa en Claude | Artifact "Sintaxis Capital", carpeta *Webs AdSense / sintaxiscapital* |
| Instrucciones para Claude | `CLAUDE.md` en este repositorio |

## Configuración hecha
- **Arsys, Comportamiento del dominio:** "Gestión libre" (antes "Página de presentación", que bloqueaba los DNS).
- **DNS en Arsys:** 4 registros A `@` a 185.199.108.153, .109.153, .110.153 y .111.153; CNAME `www` a joseclaude1811-byte.github.io.
- **GitHub Pages:** dominio personalizado sintaxiscapital.com. Cuando la comprobación DNS salga en verde, marcar *Enforce HTTPS*.
- **Aviso legal y privacidad:** con los datos del titular (Jose Arenas Mesa).

## Contenido automático
- Tarea programada **"Sintaxis Capital: nuevo artículo"**: lunes y jueves a las 10:43 (hora de Madrid).
- **En pausa desde el 26-12-2026** (AdSense rechazó la web por «Contenido de poco valor»). Se prioriza mejorar lo publicado.
- Escribe un artículo nuevo siguiendo `CLAUDE.md`, lo publica y avisa con el enlace para revisarlo.

## Pendiente
1. Comprobar que sintaxiscapital.com carga y activar HTTPS.
2. Llegar a unos 15–25 artículos y entonces solicitar Google AdSense.
3. HECHO (7-12-2026): ID de editor pub-6836663577380326 puesto en `build/build.py` y en ads.txt. Cuando AdSense apruebe la web, crear bloques de anuncio y poner su data-ad-slot en `ad()`, o usar anuncios automáticos.
4. Activar en AdSense el aviso de consentimiento de cookies de Google ("Privacidad y mensajes") para la UE.
5. Más adelante: dar de alta la web en Google Search Console y enviar `sitemap.xml`.
