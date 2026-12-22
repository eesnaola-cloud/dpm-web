#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador del sitio de DPM.

Toma el contenido de content.py y escribe el HTML de las dos versiones
(español en la raíz, inglés en /en/), más sitemap.xml, robots.txt y los
archivos para que las IA puedan leer el sitio.

Uso:  python3 build.py
"""

import html
import json
import os
import shutil
from datetime import date

from content import (SITE, ROUTES, UI, META, HOME, STATS, SERVICES, CASES,
                     FEATURED, GRID, HOME_STRIP, TRAIL, CLIENTS, CONTACT, PRIVACY)

ROOT = os.path.dirname(os.path.abspath(__file__))
TODAY = date.today().isoformat()
LANGS = ("es", "en")

e = html.escape


def t(d, lang):
    """Devuelve el texto de un diccionario bilingüe."""
    return d[lang] if isinstance(d, dict) else d


def url(page, lang):
    return ROUTES[page][lang]


def abs_url(page, lang):
    return SITE["domain"] + ROUTES[page][lang]


def case_slug(key, lang):
    """El ancla de un caso dentro de la página de casos."""
    return key


# ---------------------------------------------------------------------------
# Fragmentos comunes
# ---------------------------------------------------------------------------

def head(page, lang, extra_ld=None, og_image="/assets/img/brand/og.jpg"):
    m = META[page][lang]
    ui = UI[lang]
    other = "en" if lang == "es" else "es"
    canonical = abs_url(page, lang)

    ld = [organization_ld(lang)]
    if page != "home":
        ld.append(breadcrumb_ld(page, lang))
    if extra_ld:
        ld.extend(extra_ld)

    verify = (f'\n<meta name="google-site-verification" content="{SITE["search_console"]}">'
              if SITE.get("search_console") else "")

    analytics = ""
    if SITE.get("ga4"):
        analytics = f"""
<script async src="https://www.googletagmanager.com/gtag/js?id={SITE['ga4']}"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', '{SITE['ga4']}');
</script>"""

    return f"""<!DOCTYPE html>
<html lang="{ui['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(m['title'])}</title>{verify}
<meta name="description" content="{e(m['desc'])}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="es" href="{abs_url(page, 'es')}">
<link rel="alternate" hreflang="en" href="{abs_url(page, 'en')}">
<link rel="alternate" hreflang="x-default" href="{abs_url(page, 'es')}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="author" content="{SITE['legal_name']}">
<meta name="theme-color" content="#000000">

<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE['brand']}">
<meta property="og:locale" content="{'es_AR' if lang == 'es' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if lang == 'es' else 'es_AR'}">
<meta property="og:title" content="{e(m['title'])}">
<meta property="og:description" content="{e(m['desc'])}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE['domain']}{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{SITE['brand']}">

<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(m['title'])}">
<meta name="twitter:description" content="{e(m['desc'])}">
<meta name="twitter:image" content="{SITE['domain']}{og_image}">

<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">

<link rel="preload" href="/assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
<script defer src="/assets/js/site.js"></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}</script>{analytics}
</head>
<body>
<a class="skip" href="#main">{e(ui['skip'])}</a>
"""


def organization_ld(lang):
    return {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": SITE["domain"] + "/#organization",
        "name": SITE["legal_name"],
        "alternateName": SITE["brand"],
        "url": SITE["domain"] + "/",
        "logo": SITE["domain"] + "/assets/img/brand/logo-white.svg",
        "image": SITE["domain"] + "/assets/img/brand/og.jpg",
        "description": META["home"][lang]["desc"],
        "foundingDate": SITE["founded"],
        "email": SITE["email"],
        "telephone": SITE["whatsapp_display"],
        "address": {
            "@type": "PostalAddress",
            "addressLocality": SITE["city"],
            "addressCountry": SITE["country"],
        },
        "areaServed": [
            {"@type": "Country", "name": "Argentina"},
            {"@type": "Country", "name": "Chile"},
            {"@type": "Country", "name": "Colombia"},
            {"@type": "Country", "name": "Uruguay"},
        ],
        "sameAs": [u for _, u in SITE["social"]],
        "knowsLanguage": ["es", "en"],
        "makesOffer": [
            {"@type": "Offer", "itemOffered": {
                "@type": "Service", "name": t(s["label"], lang),
                "description": t(s["short"], lang)}}
            for s in SERVICES
        ],
    }


def breadcrumb_ld(page, lang):
    ui = UI[lang]
    name = {k: v for k, v in ui["nav"]}.get(page) or META[page][lang]["title"].split(" —")[0].split(" |")[0]
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": ui["home_label"],
             "item": abs_url("home", lang)},
            {"@type": "ListItem", "position": 2, "name": name,
             "item": abs_url(page, lang)},
        ],
    }


def faq_ld(pairs):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in pairs
        ],
    }


def header(page, lang):
    ui = UI[lang]
    other = "en" if lang == "es" else "es"
    items = []
    for key, label in ui["nav"]:
        cur = ' aria-current="page"' if key == page else ""
        items.append(f'<a class="nav__link" href="{url(key, lang)}"{cur}>{e(label)}</a>')
    items.append(f'<a class="btn btn--primary btn--sm" href="{url("contacto", lang)}">{e(ui["nav_cta"])}</a>')
    items.append(f'<a class="nav__lang" href="{url(page, other)}" hreflang="{other}" '
                 f'title="{e(ui["lang_switch_title"])}">{ui["lang_switch"]}</a>')

    return f"""<header class="site-header">
<nav class="nav wrap" aria-label="{e(ui['menu'])}">
<a class="nav__logo" href="{url('home', lang)}" aria-label="{SITE['brand']} — {e(ui['home_label'])}">
<img src="/assets/img/brand/logo-white.svg" alt="{SITE['brand']}" width="96" height="24">
</a>
<button class="nav__toggle" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="{e(ui['menu'])}">
<span></span><span></span><span></span>
</button>
<div class="nav__links" id="nav-links">
{chr(10).join(items)}
</div>
</nav>
</header>
"""


def cta_block(lang):
    ui = UI[lang]
    return f"""<section class="cta">
<img class="cta__bolt" src="/assets/img/brand/bolt-white.svg" alt="" aria-hidden="true" width="290" height="360" loading="lazy">
<div class="wrap cta__inner">
<div style="flex:999 1 420px;min-width:0">
<h2>{e(ui['cta_title'])}</h2>
<p style="margin-top:20px">{e(ui['cta_text'])}</p>
</div>
<div class="cta__side">
<a class="btn btn--light" href="{SITE['whatsapp']}" target="_blank" rel="noopener">{e(ui['cta_wa'])}</a>
<a class="btn btn--ghost" href="mailto:{SITE['email']}">{SITE['email']}</a>
</div>
</div>
</section>
"""


def footer(lang):
    ui = UI[lang]
    links = "".join(
        f'<a href="{u}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in SITE["social"]
    )
    links += f'<a href="{url("privacidad", lang)}">{e(ui["footer_privacy"])}</a>'
    return f"""<footer class="site-footer">
<div class="wrap site-footer__inner">
<div class="site-footer__brand">
<img src="/assets/img/brand/logo-white.svg" alt="{SITE['brand']}" width="80" height="20" loading="lazy">
<span>{e(ui['footer_city'])}</span>
</div>
<div class="site-footer__links">{links}</div>
</div>
<div class="wrap site-footer__legal">© {date.today().year} {SITE['legal_name']}. {e(ui['footer_rights'])}</div>
</footer>
</body>
</html>
"""


def picture(key, lang, sizes, cls="", lazy=True, w=1400, h=933):
    """Imagen de un caso, con su versión chica para pantallas angostas."""
    c = CASES[key]
    img = c["img"]
    alt = e(t(c["alt"], lang))
    loading = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high" decoding="async"'
    return (f'<img src="/assets/img/cases/{img}.webp" '
            f'srcset="/assets/img/cases/{img}-sm.webp 600w, /assets/img/cases/{img}.webp 1400w" '
            f'sizes="{sizes}" alt="{alt}" width="{w}" height="{h}" '
            f'{loading}{" class=" + chr(34) + cls + chr(34) if cls else ""}>')


def kpi_list(key, lang, limit=None):
    c = CASES[key]
    items = c["kpis"][:limit] if limit else c["kpis"]
    out = []
    for num, label in items:
        out.append(f'<div class="kpi"><div class="kpi__num">{e(num)}</div>'
                   f'<div class="kpi__label">{e(t(label, lang))}</div></div>')
    return '<div class="kpis">' + "".join(out) + "</div>"


# ---------------------------------------------------------------------------
# Páginas
# ---------------------------------------------------------------------------

def page_home(lang):
    ui, h = UI[lang], HOME[lang]

    trail_imgs = "".join(
        f'<img src="/assets/img/cases/{CASES[k]["img"]}-sm.webp" alt="" aria-hidden="true" '
        f'width="600" height="400" loading="lazy" decoding="async">' for k in TRAIL
    )

    pills = "".join(f'<span class="pill pill--{tone}">{e(label)}</span>'
                    for label, tone in h["pills"])

    strip = "".join(
        f'<figure style="margin:0">{picture(k, lang, "(max-width: 760px) 90vw, 30vw", w=600, h=360)}</figure>'
        for k in HOME_STRIP
    )

    stats = "".join(
        f'<div class="stat"><div class="stat__num">{e(s["num"])}</div>'
        f'<p class="stat__label">{e(s[lang])}</p></div>' for s in STATS
    )

    svc_cards = "".join(
        f'<a class="card card--flat card--{s["tone"]} card-link" href="{url("servicios", lang)}#{s["slug" if lang == "es" else "slug_en"]}">'
        f'<div class="card__body"><span class="card__ast" aria-hidden="true">&#10033;</span>'
        f'<div class="card__num">{s["num"]}</div>'
        f'<h3 class="card__title">{e(t(s["label"], lang))}</h3>'
        f'<p class="card__text">{e(t(s["short"], lang))}</p></div></a>'
        for s in SERVICES
    )

    feats = ""
    for i, k in enumerate(FEATURED):
        c = CASES[k]
        flip = " feature--flip" if i % 2 else ""
        feats += f"""<article class="feature{flip}">
<div class="feature__media">{picture(k, lang, "(max-width: 760px) 90vw, 46vw")}</div>
<div>
<span class="pill pill--blue">{e(c['client'])} · {e(t(c['service'], lang))}</span>
<h3 class="h3" style="margin-top:20px">{e(t(c['title'], lang))}</h3>
<p class="lead" style="margin-top:16px;font-size:17px">{e(t(c['text'], lang))}</p>
{kpi_list(k, lang, 2)}
</div>
</article>"""

    why = "".join(
        f'<div class="card"><div class="card__body">'
        f'<h3 class="card__title">{e(ti)}</h3><p class="card__text">{e(tx)}</p>'
        f'</div></div>' for ti, tx in h["why"]
    )

    logos = "".join(
        f'<div><img src="/assets/img/clients/{slug}.webp" alt="{e(name)}" '
        f'width="240" height="80" loading="lazy" decoding="async"></div>'
        for slug, name in CLIENTS
    )

    website_ld = {
        "@context": "https://schema.org", "@type": "WebSite",
        "@id": SITE["domain"] + "/#website",
        "url": SITE["domain"] + "/", "name": SITE["brand"],
        "inLanguage": ui["lang"],
        "publisher": {"@id": SITE["domain"] + "/#organization"},
    }

    return (head("home", lang, extra_ld=[website_ld]) + header("home", lang) + f"""
<main id="main">

<section class="hero" id="top">
<div class="hero__mesh" aria-hidden="true">
<span class="hero__blob hero__blob--1"></span><span class="hero__blob hero__blob--2"></span>
<span class="hero__blob hero__blob--3"></span><span class="hero__blob hero__blob--4"></span>
</div>
<div class="hero__grain" aria-hidden="true"></div>
<div class="hero__veil" aria-hidden="true"></div>
<div class="trail" aria-hidden="true">{trail_imgs}</div>
<div class="hero__mark">
<img class="hero__logo" src="/assets/img/brand/logo-white.svg" alt="{SITE['brand']}" width="250" height="63" fetchpriority="high">
</div>
<a class="hero__cue" href="#intro"><span>{e(ui['scroll'])}</span><i aria-hidden="true"></i></a>
</section>

<section class="wrap section" id="intro">
<h1 style="font-size:clamp(42px,7.2vw,100px);max-width:16ch">{e(h['h1_a'])} <em style="font-style:italic">{e(h['h1_em'])}</em></h1>
<p class="lead" style="margin-top:32px;max-width:54ch">{e(h['lead'])}</p>
<div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:36px">{pills}</div>
<div class="actions">
<a class="btn btn--light" href="{url('contacto', lang)}">{e(h['cta_primary'])}</a>
<a class="btn btn--ghost" href="{url('casos', lang)}">{e(h['cta_secondary'])}</a>
</div>
<div class="grid grid--3 strip" style="margin-top:clamp(48px,6vw,72px)">{strip}</div>
</section>

<section class="wrap section" id="nosotros">
<span class="eyebrow">{e(h['about_eyebrow'])}</span>
<h2 class="h2" style="max-width:20ch">{e(h['about_title'])}</h2>
<div class="grid grid--2" style="margin-top:36px;gap:clamp(20px,3vw,44px)">
<div>{"".join(f'<p class="lead" style="margin-top:18px;font-size:17px">{e(p)}</p>' for p in h['about_body'][:2])}</div>
<div>{"".join(f'<p class="lead" style="margin-top:18px;font-size:17px">{e(p)}</p>' for p in h['about_body'][2:])}</div>
</div>
<div class="stats" style="margin-top:clamp(40px,5vw,60px)">{stats}</div>
</section>

<section class="wrap section" id="servicios">
<span class="eyebrow">{e(h['services_eyebrow'])}</span>
<h2 class="h2" style="max-width:18ch">{e(h['services_title'])}</h2>
<div class="grid grid--3" style="margin-top:40px">{svc_cards}</div>
<div class="actions"><a class="btn btn--ghost" href="{url('servicios', lang)}">{e(h['services_cta'])}</a></div>
</section>

<section class="wrap section" id="casos">
<span class="eyebrow">{e(h['cases_eyebrow'])}</span>
<h2 class="h2" style="max-width:18ch">{e(h['cases_title'])}</h2>
<div style="margin-top:28px">{feats}</div>
<div class="actions"><a class="btn btn--ghost" href="{url('casos', lang)}">{e(ui['all_cases'])}</a></div>
</section>

<section class="wrap section">
<span class="eyebrow">{e(h['why_eyebrow'])}</span>
<h2 class="h2" style="max-width:16ch">{e(h['why_title'])}</h2>
<div class="grid grid--2" style="margin-top:40px">{why}</div>
</section>

<section class="wrap section">
<span class="eyebrow">{e(ui['clients_eyebrow'])}</span>
<h2 class="h2" style="margin-bottom:40px;max-width:18ch">{e(ui['clients_title'])}</h2>
<div class="logos">{logos}</div>
</section>

</main>
""" + cta_block(lang) + footer(lang))


def page_servicios(lang):
    ui = UI[lang]
    key_slug = "slug" if lang == "es" else "slug_en"

    tabs, panels, all_faqs = [], [], []
    for i, s in enumerate(SERVICES):
        slug = s[key_slug]
        sel = "true" if i == 0 else "false"
        tabs.append(f'<button class="tab" role="tab" id="tab-{slug}" data-slug="{slug}" '
                    f'aria-controls="panel-{slug}" aria-selected="{sel}" '
                    f'tabindex="{0 if i == 0 else -1}" type="button">{s["num"]} · {e(t(s["label"], lang))}</button>')

        ck = s["case"]
        c = CASES[ck]
        bullets = "".join(f"<li>{e(b)}</li>" for b in t(s["bullets"], lang))
        faqs = "".join(
            f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>'
            for q, a in t(s["faqs"], lang)
        )
        all_faqs.extend(t(s["faqs"], lang))

        panels.append(f"""<div class="panel" role="tabpanel" id="panel-{slug}" aria-labelledby="tab-{slug}"{"" if i == 0 else " hidden"} tabindex="0">
<div class="grid grid--2" style="gap:clamp(24px,4vw,56px);align-items:start">
<div>
<span class="pill pill--{s['tone']}">{s['num']} · {e(t(s['label'], lang))}</span>
<h2 class="h2" style="margin-top:22px;max-width:18ch">{e(t(s['headline'], lang))}</h2>
<p class="lead" style="margin-top:22px">{e(t(s['lead'], lang))}</p>
<ul class="bullets">{bullets}</ul>
<div class="actions"><a class="btn btn--primary" href="{url('contacto', lang)}">{e(t(s['cta'], lang))}</a></div>
</div>
<div>
<div class="card" style="overflow:hidden">
<div class="card__media">{picture(ck, lang, "(max-width: 760px) 90vw, 44vw")}</div>
<div class="card__body">
<div class="card__num">{e(c['client'])} · {e(c['year'])}</div>
<h3 class="card__title">{e(t(c['title'], lang))}</h3>
{kpi_list(ck, lang)}
<a class="btn btn--ghost btn--sm" style="margin-top:26px" href="{url('casos', lang)}#{ck}">{e(ui['all_cases'])}</a>
</div>
</div>
</div>
</div>
<div style="margin-top:clamp(44px,6vw,72px);max-width:860px">
<h3 class="h3">{e(ui['faq_title'])}</h3>
<div style="margin-top:20px">{faqs}</div>
</div>
</div>""")

    services_ld = {
        "@context": "https://schema.org", "@type": "ItemList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1,
             "item": {"@type": "Service", "name": t(s["label"], lang),
                      "description": t(s["lead"], lang),
                      "provider": {"@id": SITE["domain"] + "/#organization"},
                      "url": abs_url("servicios", lang) + "#" + s[key_slug]}}
            for i, s in enumerate(SERVICES)
        ],
    }

    return (head("servicios", lang, extra_ld=[services_ld, faq_ld(all_faqs)])
            + header("servicios", lang) + f"""
<main id="main">
<section class="page-head">
<div class="hero__mesh" aria-hidden="true">
<span class="hero__blob hero__blob--1"></span><span class="hero__blob hero__blob--3"></span>
</div>
<div class="hero__veil" aria-hidden="true"></div>
<div class="wrap page-head__inner">
<span class="eyebrow">{e(HOME[lang]['services_eyebrow'])}</span>
<h1>{e(HOME[lang]['services_title'])}</h1>
<p class="lead">{e(META['servicios'][lang]['desc'])}</p>
</div>
</section>

<section class="wrap section">
<div class="tabs" role="tablist" aria-label="{e(HOME[lang]['services_eyebrow'])}">{"".join(tabs)}</div>
{"".join(panels)}
</section>
</main>
""" + cta_block(lang) + footer(lang))


def page_casos(lang):
    ui = UI[lang]

    feats = ""
    for i, k in enumerate(FEATURED):
        c = CASES[k]
        flip = " feature--flip" if i % 2 else ""
        feats += f"""<article class="feature{flip}" id="{k}">
<div class="feature__media">{picture(k, lang, "(max-width: 760px) 90vw, 46vw")}</div>
<div>
<span class="pill pill--blue">{e(c['client'])} · {e(t(c['service'], lang))} · {e(c['year'])}</span>
<h2 class="h3" style="margin-top:20px">{e(t(c['title'], lang))}</h2>
<p class="lead" style="margin-top:16px;font-size:17px">{e(t(c['text'], lang))}</p>
{kpi_list(k, lang)}
</div>
</article>"""

    cards = ""
    for k in GRID:
        c = CASES[k]
        num, label = c["kpis"][0]
        cards += f"""<article class="card" id="{k}">
<div class="card__media">{picture(k, lang, "(max-width: 560px) 90vw, (max-width: 1000px) 45vw, 30vw", w=600, h=375)}</div>
<div class="card__body">
<div class="card__num">{e(c['client'])} · {e(t(c['service'], lang))}</div>
<h3 class="card__title">{e(t(c['title'], lang))}</h3>
<p class="card__text">{e(t(c['text'], lang))}</p>
<div class="kpis" style="margin-top:20px"><div class="kpi">
<div class="kpi__num">{e(num)}</div><div class="kpi__label">{e(t(label, lang))}</div>
</div></div>
</div>
</article>"""

    cases_ld = {
        "@context": "https://schema.org", "@type": "ItemList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1,
             "item": {"@type": "CreativeWork",
                      "name": f"{CASES[k]['client']} — {t(CASES[k]['title'], lang)}",
                      "description": t(CASES[k]["text"], lang),
                      "image": SITE["domain"] + f"/assets/img/cases/{CASES[k]['img']}.webp",
                      "creator": {"@id": SITE["domain"] + "/#organization"},
                      "url": abs_url("casos", lang) + "#" + k}}
            for i, k in enumerate(FEATURED + GRID)
        ],
    }

    return (head("casos", lang, extra_ld=[cases_ld]) + header("casos", lang) + f"""
<main id="main">
<section class="page-head">
<div class="hero__mesh" aria-hidden="true">
<span class="hero__blob hero__blob--2"></span><span class="hero__blob hero__blob--3"></span>
</div>
<div class="hero__veil" aria-hidden="true"></div>
<div class="wrap page-head__inner">
<span class="eyebrow">{e(HOME[lang]['cases_eyebrow'])}</span>
<h1>{e(HOME[lang]['cases_title'])}</h1>
<p class="lead">{e(META['casos'][lang]['desc'])}</p>
</div>
</section>

<section class="wrap section">{feats}</section>

<section class="wrap section" style="padding-top:0">
<div class="grid grid--3">{cards}</div>
<div class="actions">
<a class="btn btn--primary" href="{SITE['deck']}" target="_blank" rel="noopener">{e(ui['deck_cta'])}</a>
</div>
</section>
</main>
""" + cta_block(lang) + footer(lang))


def page_contacto(lang):
    ui, c = UI[lang], CONTACT[lang]
    wa, mail, where = c["blocks"]

    return (head("contacto", lang) + header("contacto", lang) + f"""
<main id="main">
<section class="page-head">
<div class="hero__mesh" aria-hidden="true">
<span class="hero__blob hero__blob--1"></span><span class="hero__blob hero__blob--4"></span>
</div>
<div class="hero__veil" aria-hidden="true"></div>
<div class="wrap page-head__inner">
<h1>{e(c['h1'])}</h1>
<p class="lead">{e(c['lead'])}</p>
</div>
</section>

<section class="wrap section">
<div class="grid grid--3">

<a class="card card--flat card--blue card-link" href="{SITE['whatsapp']}" target="_blank" rel="noopener">
<div class="card__body"><span class="card__ast" aria-hidden="true">&#10033;</span>
<h2 class="card__title">{e(wa[0])}</h2>
<p class="card__text">{e(wa[1])}</p>
<p class="card__text" style="margin-top:20px;font-weight:600;color:#fff">{e(SITE['whatsapp_display'])}</p>
</div></a>

<a class="card card--flat card--navy card-link" href="mailto:{SITE['email']}">
<div class="card__body"><span class="card__ast" aria-hidden="true">&#10033;</span>
<h2 class="card__title">{e(mail[0])}</h2>
<p class="card__text">{e(mail[1])}</p>
<p class="card__text" style="margin-top:20px;font-weight:600;color:#fff">{SITE['email']}</p>
</div></a>

<div class="card card--flat card--indigo">
<div class="card__body"><span class="card__ast" aria-hidden="true">&#10033;</span>
<h2 class="card__title">{e(where[0])}</h2>
<p class="card__text">{e(where[1])}</p>
</div></div>

</div>

<div class="card" style="margin-top:clamp(28px,4vw,44px)">
<div class="card__body" style="display:flex;flex-wrap:wrap;gap:24px 40px;align-items:center">
<div style="flex:999 1 340px;min-width:0">
<h2 class="h3">{e(c['deck_title'])}</h2>
<p class="card__text" style="margin-top:12px">{e(c['deck_text'])}</p>
</div>
<a class="btn btn--primary" href="{SITE['deck']}" target="_blank" rel="noopener">{e(ui['deck_cta'])}</a>
</div>
</div>
</section>
</main>
""" + footer(lang))


def page_privacidad(lang):
    p = PRIVACY[lang]
    body = ""
    for title, paras in p["sections"]:
        body += f"<h2>{e(title)}</h2>" + "".join(f"<p>{e(x)}</p>" for x in paras)

    return (head("privacidad", lang) + header("privacidad", lang) + f"""
<main id="main">
<section class="wrap section">
<h1 class="h2">{e(p['h1'])}</h1>
<p class="lead" style="margin-top:16px;font-size:15px;color:var(--ink-faint)">{e(p['updated'])}</p>
<div class="prose" style="margin-top:48px">{body}</div>
</section>
</main>
""" + footer(lang))


def page_404():
    ui = UI["es"]
    return f"""<!DOCTYPE html>
<html lang="es-AR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Página no encontrada — {SITE['brand']}</title>
<meta name="robots" content="noindex, follow">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/css/site.css">
<script async src="https://www.googletagmanager.com/gtag/js?id={SITE['ga4']}"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', '{SITE['ga4']}');
// Registra qué URL vieja cayó acá, para armar las redirecciones.
gtag('event', 'page_not_found', {{ 'pagina_rota': location.pathname, 'vino_de': document.referrer }});
</script>
</head>
<body>
{header('home', 'es')}
<main id="main" class="wrap section" style="min-height:52vh;display:flex;flex-direction:column;justify-content:center">
<p class="eyebrow">Error 404</p>
<h1 class="h2" style="max-width:16ch">Esta página no existe</h1>
<p class="lead" style="margin-top:20px;max-width:46ch">Puede que la hayamos movido o que el enlace esté mal escrito. <span lang="en">The page you were looking for isn't here.</span></p>
<div class="actions">
<a class="btn btn--light" href="/">Volver al inicio</a>
<a class="btn btn--ghost" href="/casos/">Ver casos</a>
</div>
</main>
{footer('es')}
"""


# ---------------------------------------------------------------------------
# Archivos para buscadores e IA
# ---------------------------------------------------------------------------

AI_BOTS = [
    # Buscadores e índices de IA que queremos que nos lean y nos citen
    "GPTBot", "OAI-SearchBot", "ChatGPT-User",
    "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai",
    "PerplexityBot", "Perplexity-User",
    "Google-Extended", "GoogleOther",
    "Applebot", "Applebot-Extended",
    "Amazonbot", "Bytespider", "CCBot", "cohere-ai", "Diffbot",
    "meta-externalagent", "MistralAI-User", "DuckAssistBot", "YouBot",
    "Timpibot", "omgili", "ImagesiftBot",
]


def robots_txt():
    lines = [
        "# robots.txt — dpmlabs.com",
        "# Buscadores tradicionales: acceso completo.",
        "",
        "User-agent: *",
        "Allow: /",
        "",
        "# Asistentes y buscadores de IA: los dejamos entrar a propósito,",
        "# para que puedan leer, resumir y citar el sitio.",
        "",
    ]
    for bot in AI_BOTS:
        lines += [f"User-agent: {bot}", "Allow: /", ""]
    lines += [
        f"Sitemap: {SITE['domain']}/sitemap.xml",
        "",
    ]
    return "\n".join(lines)


def sitemap_xml():
    pages = ["home", "servicios", "casos", "contacto", "privacidad"]
    prio = {"home": "1.0", "servicios": "0.9", "casos": "0.9",
            "contacto": "0.7", "privacidad": "0.3"}
    freq = {"home": "monthly", "servicios": "monthly", "casos": "monthly",
            "contacto": "yearly", "privacidad": "yearly"}

    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in pages:
        for lang in LANGS:
            out.append("<url>")
            out.append(f"<loc>{abs_url(p, lang)}</loc>")
            for alt in LANGS:
                out.append(f'<xhtml:link rel="alternate" hreflang="{alt}" href="{abs_url(p, alt)}"/>')
            out.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{abs_url(p, "es")}"/>')
            out.append(f"<lastmod>{TODAY}</lastmod>")
            out.append(f"<changefreq>{freq[p]}</changefreq>")
            out.append(f"<priority>{prio[p]}</priority>")
            out.append("</url>")
    out.append("</urlset>")
    return "\n".join(out)


def llms_txt():
    """Resumen del sitio en Markdown, el formato que proponen para que las IA lo lean."""
    s = [f"# {SITE['legal_name']} ({SITE['brand']})", "",
         f"> {META['home']['es']['desc']}", "",
         f"{SITE['brand']} es una agencia de marketing digital con base en "
         f"{SITE['city']}, Argentina, fundada en {SITE['founded']}. Funciona como el "
         "departamento de marketing externo de sus clientes: un solo equipo que cubre "
         "estrategia, identidad, contenido, medios pagos, experiencia digital e "
         "inteligencia artificial. Trabaja con marcas de consumo masivo, fintech, "
         "aviación, real estate, salud y educación en Argentina, Chile, Colombia y "
         "Uruguay.", "",
         "## Contacto", "",
         f"- WhatsApp: {SITE['whatsapp_display']} ({SITE['whatsapp']})",
         f"- Mail: {SITE['email']}",
         f"- Ubicación: {SITE['city']}, Argentina",
         ""]

    s += ["## Servicios", ""]
    for sv in SERVICES:
        s.append(f"- [{t(sv['label'], 'es')}]({abs_url('servicios', 'es')}#{sv['slug']}): "
                 f"{t(sv['short'], 'es')}")
    s.append("")

    s += ["## Casos", ""]
    for k in FEATURED + GRID:
        c = CASES[k]
        kpis = ", ".join(f"{n} {t(l, 'es')}" for n, l in c["kpis"])
        s.append(f"- **{c['client']} — {t(c['title'], 'es')}** ({c['year']}): "
                 f"{t(c['text'], 'es')} Resultados: {kpis}.")
    s.append("")

    s += ["## Clientes", "",
          ", ".join(n for _, n in CLIENTS) + ".", ""]

    s += ["## Páginas", ""]
    for p in ["home", "servicios", "casos", "contacto"]:
        s.append(f"- [{META[p]['es']['title']}]({abs_url(p, 'es')}): {META[p]['es']['desc']}")
    s.append("")
    s += ["## English", "",
          f"An English version of every page is available under {SITE['domain']}/en/.",
          f"- [{META['home']['en']['title']}]({abs_url('home', 'en')})",
          f"- [{META['servicios']['en']['title']}]({abs_url('servicios', 'en')})",
          f"- [{META['casos']['en']['title']}]({abs_url('casos', 'en')})",
          f"- [{META['contacto']['en']['title']}]({abs_url('contacto', 'en')})",
          ""]
    return "\n".join(s)


def llms_full_txt():
    """Todo el contenido del sitio en texto plano, para que una IA lo lea de una."""
    s = [llms_txt(), "", "---", "", "# Contenido completo", ""]

    for lang in LANGS:
        h = HOME[lang]
        s += [f"## {'Español' if lang == 'es' else 'English'}", "",
              f"### {h['h1_a']} {h['h1_em']}", "", h["lead"], "",
              f"### {h['about_title']}", ""]
        s += [p + "\n" for p in h["about_body"]]
        s += [f"### {h['why_title']}", ""]
        for ti, tx in h["why"]:
            s.append(f"**{ti}.** {tx}")
        s.append("")
        s += ["### " + ("Servicios" if lang == "es" else "Services"), ""]
        for sv in SERVICES:
            s += [f"#### {sv['num']} — {t(sv['label'], lang)}: {t(sv['headline'], lang)}",
                  "", t(sv["lead"], lang), ""]
            for b in t(sv["bullets"], lang):
                s.append(f"- {b}")
            s.append("")
            for q, a in t(sv["faqs"], lang):
                s += [f"**{q}**", a, ""]
        s += ["### " + ("Casos" if lang == "es" else "Work"), ""]
        for k in FEATURED + GRID:
            c = CASES[k]
            kpis = "; ".join(f"{n}: {t(l, lang)}" for n, l in c["kpis"])
            s += [f"#### {c['client']} — {t(c['title'], lang)} ({c['year']})",
                  "", t(c["text"], lang), "", kpis, ""]
    return "\n".join(s)


def webmanifest():
    return json.dumps({
        "name": SITE["legal_name"],
        "short_name": SITE["brand"],
        "start_url": "/",
        "display": "standalone",
        "background_color": "#000000",
        "theme_color": "#000000",
        "icons": [
            {"src": "/assets/img/brand/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/assets/img/brand/icon-512.png", "sizes": "512x512", "type": "image/png"},
        ],
    }, ensure_ascii=False, indent=2)


# ---------------------------------------------------------------------------
# Escritura
# ---------------------------------------------------------------------------

BUILDERS = {
    "home": page_home,
    "servicios": page_servicios,
    "casos": page_casos,
    "contacto": page_contacto,
    "privacidad": page_privacidad,
}


def write(path, text):
    full = os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    return full


def main():
    written = []
    for page, builder in BUILDERS.items():
        for lang in LANGS:
            route = url(page, lang)
            written.append(write(route + "index.html", builder(lang)))

    written.append(write("/404.html", page_404()))
    written.append(write("/robots.txt", robots_txt()))
    written.append(write("/sitemap.xml", sitemap_xml()))
    written.append(write("/llms.txt", llms_txt()))
    written.append(write("/llms-full.txt", llms_full_txt()))
    written.append(write("/site.webmanifest", webmanifest()))
    written.append(write("/CNAME", "dpmlabs.com\n"))
    written.append(write("/.nojekyll", ""))

    print(f"{len(written)} archivos generados:")
    for w in written:
        print("  " + os.path.relpath(w, ROOT))


if __name__ == "__main__":
    main()
