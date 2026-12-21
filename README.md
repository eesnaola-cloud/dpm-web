# Sitio web de DPM

Sitio estático de [dpmlabs.com](https://dpmlabs.com). Sin frameworks ni
dependencias: HTML, CSS y un archivo de JavaScript. Se publica solo con
GitHub Pages en cada push a `main`.

## Estructura

```
content.py        Todos los textos, en español e inglés
build.py          Genera el HTML a partir de content.py
assets/           CSS, JavaScript, tipografía e imágenes
index.html        Home (español)
servicios/        casos/  contacto/  privacidad/
en/               La misma estructura en inglés
robots.txt        Permite explícitamente a los crawlers de IA
llms.txt          Resumen del sitio para asistentes de IA
llms-full.txt     Todo el contenido en texto plano
sitemap.xml       Con alternates hreflang
CNAME             El dominio propio
```

## Cambiar un texto

1. Editá `content.py`.
2. Corré `python3 build.py`.
3. Commit y push. GitHub Pages publica en uno o dos minutos.

El HTML generado se commitea al repo a propósito: así GitHub Pages lo sirve
sin necesidad de un paso de build.

## Idiomas

El español vive en la raíz y el inglés bajo `/en/`. Las dos versiones se
generan del mismo archivo de contenido, así que no se pueden desincronizar.
Cada página declara `hreflang` hacia su equivalente en el otro idioma.

## SEO

- Title, meta description y canonical propios por página.
- Open Graph y Twitter Cards con imagen de 1200×630.
- Datos estructurados JSON-LD: `ProfessionalService`, `WebSite`,
  `BreadcrumbList`, `ItemList` de servicios y casos, y `FAQPage`.
- `sitemap.xml` con alternates por idioma.
- Tipografía auto-hospedada y precargada, imágenes en WebP con `srcset`,
  y `width`/`height` en todas para no mover el layout al cargar.

## Publicación

Settings → Pages → Source: `Deploy from a branch`, rama `main`, carpeta `/`.
El archivo `CNAME` ya apunta a dpmlabs.com.
