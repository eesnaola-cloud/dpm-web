# -*- coding: utf-8 -*-
"""
Contenido del sitio de DPM, en español e inglés.

Todo el texto vive acá. build.py lo toma y genera el HTML de las dos
versiones, así nunca se desincronizan. Para cambiar un texto, editalo acá
y volvé a correr `python3 build.py`.
"""

SITE = {
    "domain": "https://dpmlabs.com",
    "brand": "DPM",
    "legal_name": "DPM Labs",
    "email": "charlemos@dpm-ar.com",
    "whatsapp": "https://wa.me/5491169169190",
    "whatsapp_display": "+54 9 11 6916 9190",
    "deck": "https://docs.google.com/presentation/d/1GUuw5KQbLqOA8fcsKjgXnoFevqScAbcm/preview",
    # Propiedad "dpmlabs.com" de Google Analytics 4, flujo "dpmlabs"
    "ga4": "G-BQ9NH7SFS4",
    # Token de verificación de Google Search Console (etiqueta HTML)
    "search_console": "",
    "city": "Buenos Aires",
    "country": "AR",
    "founded": "2013",
    "social": [
        ("Instagram", "https://www.instagram.com/dpm_labs/"),
        ("LinkedIn", "https://www.linkedin.com/company/dpm-ar/"),
        ("Behance", "https://www.behance.net/dpm_ar"),
    ],
}

# Las rutas de cada página en los dos idiomas. La clave es el id interno.
ROUTES = {
    "home":    {"es": "/",             "en": "/en/"},
    "servicios": {"es": "/servicios/", "en": "/en/services/"},
    "casos":   {"es": "/casos/",       "en": "/en/work/"},
    "contacto": {"es": "/contacto/",   "en": "/en/contact/"},
    "privacidad": {"es": "/privacidad/", "en": "/en/privacy/"},
}

# --- Interfaz -------------------------------------------------------------
UI = {
    "es": {
        "lang": "es-AR",
        "nav": [("servicios", "Servicios"), ("casos", "Casos"), ("contacto", "Contacto")],
        "nav_cta": "Charlemos",
        "lang_switch": "EN",
        "lang_switch_title": "View this page in English",
        "skip": "Ir al contenido",
        "menu": "Menú",
        "home_label": "Inicio",
        "footer_city": "Buenos Aires, Argentina",
        "footer_privacy": "Política de privacidad",
        "footer_rights": "Todos los derechos reservados.",
        "cta_title": "¿Cuándo empezamos?",
        "cta_text": "Hablemos de tu negocio.",
        "cta_wa": "Escribinos por WhatsApp",
        "deck_cta": "Ver el deck",
        "all_cases": "Ver todos los casos",
        "clients_eyebrow": "Nuestros clientes",
        "clients_title": "Marcas que confiaron en nosotros",
        "faq_title": "Preguntas frecuentes",
        "scroll": "Scroll",
    },
    "en": {
        "lang": "en",
        "nav": [("servicios", "Services"), ("casos", "Work"), ("contacto", "Contact")],
        "nav_cta": "Let's talk",
        "lang_switch": "ES",
        "lang_switch_title": "Ver esta página en español",
        "skip": "Skip to content",
        "menu": "Menu",
        "home_label": "Home",
        "footer_city": "Buenos Aires, Argentina",
        "footer_privacy": "Privacy policy",
        "footer_rights": "All rights reserved.",
        "cta_title": "Ready when you are",
        "cta_text": "Let's talk about your business.",
        "cta_wa": "Message us on WhatsApp",
        "deck_cta": "View the deck",
        "all_cases": "See all work",
        "clients_eyebrow": "Our clients",
        "clients_title": "Brands that trusted us",
        "faq_title": "Frequently asked questions",
        "scroll": "Scroll",
    },
}

# --- SEO por página --------------------------------------------------------
META = {
    "home": {
        "es": {
            "title": "DPM — Agencia de marketing digital en Buenos Aires",
            "desc": "Somos el departamento de marketing externo de marcas en Argentina y "
                    "Latinoamérica: branding, contenido, performance, influencers e IA. "
                    "+12 años construyendo marcas.",
        },
        "en": {
            "title": "DPM — Digital marketing agency in Buenos Aires",
            "desc": "We work as the external marketing department for brands across "
                    "Argentina and Latin America: branding, content, performance, "
                    "influencers and AI. 12+ years building brands.",
        },
    },
    "servicios": {
        "es": {
            "title": "Servicios — Branding, contenido, performance e IA | DPM",
            "desc": "Siete disciplinas integradas bajo el mismo techo: branding, comunicación, "
                    "influencers, estrategia, performance marketing, experiencia digital e "
                    "inteligencia artificial.",
        },
        "en": {
            "title": "Services — Branding, content, performance and AI | DPM",
            "desc": "Seven disciplines under one roof: branding, communication, influencers, "
                    "strategy, performance marketing, digital experience and artificial "
                    "intelligence.",
        },
    },
    "casos": {
        "es": {
            "title": "Casos de clientes — Resultados reales | DPM",
            "desc": "Frizzé, RTS Cruises, Bierhaus, Toribio Achával, Doiná, Brubank y más. "
                    "Campañas con IA, comunidades, performance y branding, con los números "
                    "de cada proyecto.",
        },
        "en": {
            "title": "Client work — Real results | DPM",
            "desc": "Frizzé, RTS Cruises, Bierhaus, Toribio Achával, Doiná, Brubank and more. "
                    "AI-produced campaigns, communities, performance and branding, with the "
                    "numbers behind each project.",
        },
    },
    "contacto": {
        "es": {
            "title": "Contacto — Hablemos de tu negocio | DPM",
            "desc": "Escribinos por WhatsApp o por mail y armamos una propuesta a medida "
                    "para tu marca. Agencia de marketing digital en Buenos Aires.",
        },
        "en": {
            "title": "Contact — Let's talk about your business | DPM",
            "desc": "Message us on WhatsApp or by email and we'll put together a proposal "
                    "for your brand. Digital marketing agency in Buenos Aires.",
        },
    },
    "privacidad": {
        "es": {
            "title": "Política de privacidad | DPM",
            "desc": "Cómo DPM trata los datos personales de quienes visitan el sitio y "
                    "se contactan con la agencia.",
        },
        "en": {
            "title": "Privacy policy | DPM",
            "desc": "How DPM handles the personal data of people who visit the site and "
                    "get in touch with the agency.",
        },
    },
}

# --- Home ------------------------------------------------------------------
HOME = {
    "es": {
        "h1_a": "Marcas que construyen",
        "h1_em": "presencia",
        "lead": "Estrategia, identidad y contenido para consolidar marcas en el ecosistema "
                "digital. Pensamos tan rápido como el mercado.",
        "pills": [
            ("Branding & Identidad", "navy"),
            ("Comunicación & Contenido", "blue"),
            ("IA & Automatización", "outline"),
            ("Creatividad", "indigo"),
            ("Producción", "light"),
        ],
        "cta_primary": "Hablemos de tu negocio",
        "cta_secondary": "Ver casos",
        "about_eyebrow": "Quiénes somos",
        "about_title": "El departamento de marketing que tu marca no tiene adentro",
        "about_body": [
            "DPM nació para resolver algo concreto: las marcas necesitan marketing que "
            "funcione, y armar un equipo interno que cubra todas las disciplinas es caro "
            "y lento.",
            "Funcionamos como tu departamento de marketing externo. Un solo equipo que "
            "piensa la estrategia, construye la identidad, produce el contenido, maneja "
            "la pauta y mide los resultados. Sin traspasos entre agencias ni versiones "
            "distintas de la misma marca.",
            "Trabajamos con consumo masivo, fintech, aviación, real estate, salud y "
            "educación, en Argentina, Chile, Colombia y Uruguay.",
        ],
        "services_eyebrow": "Qué hacemos",
        "services_title": "Siete disciplinas, un solo equipo",
        "services_cta": "Ver todos los servicios",
        "cases_eyebrow": "Casos",
        "cases_title": "Lo que hicimos para otras marcas",
        "why_eyebrow": "Por qué DPM",
        "why_title": "Por qué trabajar con nosotros",
        "why": [
            ("Un solo interlocutor",
             "Estrategia, creatividad, producción y pauta en el mismo equipo. No coordinás "
             "cuatro proveedores ni repetís el brief cuatro veces."),
            ("Velocidad real",
             "Incorporamos IA en la producción y en los procesos. Eso baja costos y acorta "
             "los tiempos de salida, sin resignar calidad."),
            ("Números, no impresiones",
             "Definimos los KPIs al arrancar y reportamos todos los meses: qué funcionó, "
             "qué no y qué hacemos el mes que viene."),
            ("Experiencia con PyMEs y corporaciones",
             "Más de doce años trabajando con negocios de todos los tamaños. Sabemos "
             "adaptar el equipo y el alcance al presupuesto real."),
        ],
    },
    "en": {
        "h1_a": "Brands that build",
        "h1_em": "presence",
        "lead": "Strategy, identity and content to establish brands in the digital "
                "ecosystem. We think as fast as the market moves.",
        "pills": [
            ("Branding & Identity", "navy"),
            ("Communication & Content", "blue"),
            ("AI & Automation", "outline"),
            ("Creative", "indigo"),
            ("Production", "light"),
        ],
        "cta_primary": "Let's talk about your business",
        "cta_secondary": "See our work",
        "about_eyebrow": "Who we are",
        "about_title": "The marketing department your brand doesn't have in-house",
        "about_body": [
            "DPM was built to solve something specific: brands need marketing that works, "
            "and building an in-house team that covers every discipline is slow and "
            "expensive.",
            "We work as your external marketing department. One team that sets the "
            "strategy, builds the identity, produces the content, runs the media and "
            "measures the results. No handoffs between agencies, no four different "
            "versions of the same brand.",
            "We work with consumer goods, fintech, aviation, real estate, healthcare and "
            "education, across Argentina, Chile, Colombia and Uruguay.",
        ],
        "services_eyebrow": "What we do",
        "services_title": "Seven disciplines, one team",
        "services_cta": "See all services",
        "cases_eyebrow": "Work",
        "cases_title": "What we built for other brands",
        "why_eyebrow": "Why DPM",
        "why_title": "Why work with us",
        "why": [
            ("One point of contact",
             "Strategy, creative, production and media in the same team. You don't "
             "coordinate four vendors or repeat the brief four times."),
            ("Genuine speed",
             "We build AI into production and into our processes. That cuts costs and "
             "shortens time to market without giving up quality."),
            ("Numbers, not impressions",
             "We set KPIs at the start and report every month: what worked, what didn't "
             "and what we're doing next."),
            ("Experience with SMBs and corporations",
             "Over twelve years working with businesses of every size. We know how to fit "
             "the team and the scope to a real budget."),
        ],
    },
}

STATS = [
    {"num": "+12", "es": "años construyendo marcas en el ecosistema digital",
     "en": "years building brands in the digital ecosystem"},
    {"num": "7", "es": "disciplinas integradas bajo el mismo techo",
     "en": "disciplines integrated under one roof"},
    {"num": "B2B + B2C", "es": "consumo masivo, fintech, aviación, real estate",
     "en": "consumer goods, fintech, aviation, real estate"},
]

# --- Servicios -------------------------------------------------------------
SERVICES = [
    {
        "num": "01", "slug": "branding", "slug_en": "branding", "tone": "blue",
        "label": {"es": "Branding & Identidad", "en": "Branding & Identity"},
        "headline": {"es": "Construimos marcas con identidad y propósito",
                     "en": "We build brands with identity and purpose"},
        "lead": {
            "es": "Desarrollamos estrategias e identidades visuales que expresan la esencia "
                  "de cada marca, construyen diferenciación y generan reconocimiento en sus "
                  "distintos puntos de contacto.",
            "en": "We develop strategies and visual identities that express what each brand "
                  "is about, build differentiation and create recognition across every "
                  "touchpoint.",
        },
        "short": {
            "es": "Estrategias e identidades visuales que expresan la esencia de cada marca "
                  "y generan reconocimiento en todos sus puntos de contacto.",
            "en": "Strategies and visual identities that express what each brand is about "
                  "and create recognition across every touchpoint.",
        },
        "cta": {"es": "Construyamos tu marca", "en": "Let's build your brand"},
        "bullets": {
            "es": ["Estrategia y posicionamiento de marca", "Identidad visual",
                   "Sistemas gráficos y lineamientos", "Brandbook",
                   "Aplicaciones y puntos de contacto"],
            "en": ["Brand strategy and positioning", "Visual identity",
                   "Graphic systems and guidelines", "Brand book",
                   "Applications and touchpoints"],
        },
        "case": "aerya",
        "faqs": {
            "es": [("¿Qué incluye un proyecto de branding?",
                    "Investigación y estrategia, identidad visual, brandbook y las "
                    "aplicaciones clave para arrancar. Lo ajustamos según si partís de cero "
                    "o estás refrescando una marca que ya existe."),
                   ("¿Cuánto tarda?",
                    "Un refresh puede resolverse en pocas semanas y una marca desde cero "
                    "lleva más. En la propuesta te pasamos un cronograma cerrado, con "
                    "entregas y fechas.")],
            "en": [("What does a branding project include?",
                    "Research and strategy, visual identity, a brand book and the key "
                    "applications you need to launch. We adjust the scope depending on "
                    "whether you're starting from scratch or refreshing an existing brand."),
                   ("How long does it take?",
                    "A refresh can be done in a few weeks; a brand from scratch takes "
                    "longer. The proposal includes a fixed timeline with deliverables and "
                    "dates.")],
        },
    },
    {
        "num": "02", "slug": "comunicacion", "slug_en": "communication", "tone": "navy",
        "label": {"es": "Comunicación & Contenido", "en": "Communication & Content"},
        "headline": {"es": "Ideas que conectan marcas con personas",
                     "en": "Ideas that connect brands with people"},
        "lead": {
            "es": "Diseñamos estrategias de comunicación y desarrollamos contenidos que "
                  "transforman los objetivos de las marcas en mensajes relevantes, "
                  "experiencias creativas y conversaciones con sus audiencias.",
            "en": "We design communication strategies and produce content that turns brand "
                  "objectives into relevant messages, creative experiences and real "
                  "conversations with audiences.",
        },
        "short": {
            "es": "Social media management, planificación de contenidos, campañas creativas "
                  "y producción audiovisual.",
            "en": "Social media management, content planning, creative campaigns and video "
                  "production.",
        },
        "cta": {"es": "Contanos tu idea", "en": "Tell us your idea"},
        "bullets": {
            "es": ["Estrategia de comunicación", "Social media management",
                   "Planificación de contenidos", "Campañas creativas",
                   "Producción audiovisual"],
            "en": ["Communication strategy", "Social media management",
                   "Content planning", "Creative campaigns", "Video production"],
        },
        "case": "bierhaus",
        "faqs": {
            "es": [("¿Cuántas publicaciones incluye por mes?",
                    "Depende del plan. Armamos packs según tus objetivos, tus canales y el "
                    "volumen de contenido que necesitás, y te lo detallamos en la propuesta."),
                   ("¿Tengo que aprobar todo lo que se publica?",
                    "Sí. Trabajamos con un calendario mensual que aprobás antes de publicar, "
                    "y siempre hay un canal directo para urgencias y cambios.")],
            "en": [("How many posts per month does it include?",
                    "It depends on the plan. We build packages around your objectives, your "
                    "channels and the volume of content you need, and spell it out in the "
                    "proposal."),
                   ("Do I have to approve everything that gets published?",
                    "Yes. We work with a monthly calendar that you approve before anything "
                    "goes live, plus a direct channel for urgent changes.")],
        },
    },
    {
        "num": "03", "slug": "influencers", "slug_en": "influencers", "tone": "indigo",
        "label": {"es": "Influencers & Amplificación", "en": "Influencers & Amplification"},
        "headline": {"es": "Amplificamos marcas a través de las personas",
                     "en": "We amplify brands through people"},
        "lead": {
            "es": "Conectamos marcas con creadores de contenido relevantes para desarrollar "
                  "campañas auténticas, generar conversación y ampliar el alcance de sus "
                  "mensajes.",
            "en": "We connect brands with the right creators to build authentic campaigns, "
                  "start conversations and extend the reach of their message.",
        },
        "short": {
            "es": "Scouting y selección de perfiles, gestión de creadores, UGC, "
                  "amplificación y PR.",
            "en": "Creator scouting and selection, talent management, UGC, amplification "
                  "and PR.",
        },
        "cta": {"es": "Armemos tu red de embajadores", "en": "Let's build your creator network"},
        "bullets": {
            "es": ["Scouting y selección de perfiles", "Gestión de creadores",
                   "Contenido generado por usuarios (UGC)", "Amplificación", "PR"],
            "en": ["Creator scouting and selection", "Talent management",
                   "User-generated content (UGC)", "Amplification", "PR"],
        },
        "case": "frizze-embajadores",
        "faqs": {
            "es": [("¿Cómo eligen los creadores?",
                    "Hacemos scouting a partir de la audiencia de la marca, no solo del "
                    "número de seguidores: miramos afinidad, tono, engagement real y "
                    "consistencia con los valores de la marca."),
                   ("¿El contenido queda para la marca?",
                    "Acordamos los derechos de uso en cada contrato, para que las piezas se "
                    "puedan reutilizar en redes propias y en pauta.")],
            "en": [("How do you choose creators?",
                    "We scout from the brand's audience, not just follower counts: we look "
                    "at affinity, tone, real engagement and consistency with the brand's "
                    "values."),
                   ("Does the brand keep the content?",
                    "We agree usage rights in every contract, so the assets can be reused on "
                    "owned channels and in paid media.")],
        },
    },
    {
        "num": "04", "slug": "estrategia", "slug_en": "strategy", "tone": "navy",
        "label": {"es": "Strategy & Go-to-Market", "en": "Strategy & Go-to-Market"},
        "headline": {"es": "Convertimos oportunidades en estrategias de crecimiento",
                     "en": "We turn opportunities into growth strategies"},
        "lead": {
            "es": "Acompañamos a las marcas en la definición de su posicionamiento y en el "
                  "diseño de estrategias para lanzar productos, ingresar a nuevos mercados "
                  "y alcanzar nuevas oportunidades de crecimiento.",
            "en": "We help brands define their positioning and design the strategy to launch "
                  "products, enter new markets and capture new growth.",
        },
        "short": {
            "es": "Research, workshops de descubrimiento, posicionamiento, planes de "
                  "marketing y roadmaps de lanzamiento.",
            "en": "Research, discovery workshops, positioning, marketing plans and launch "
                  "roadmaps.",
        },
        "cta": {"es": "Diseñemos tu estrategia", "en": "Let's design your strategy"},
        "bullets": {
            "es": ["Research y análisis de mercado", "Workshops de descubrimiento",
                   "Posicionamiento estratégico", "Desarrollo de planes de marketing",
                   "Estrategia de lanzamiento", "Roadmaps de implementación"],
            "en": ["Research and market analysis", "Discovery workshops",
                   "Strategic positioning", "Marketing plan development",
                   "Launch strategy", "Implementation roadmaps"],
        },
        "case": "brubank",
        "faqs": {
            "es": [("¿Cómo arranca un proyecto de estrategia?",
                    "Con research y un workshop de descubrimiento con tu equipo. De ahí "
                    "salen el posicionamiento, las audiencias y el plan, con un roadmap de "
                    "implementación."),
                   ("¿Sirve si ya tengo un plan de marketing?",
                    "Sí. En ese caso el trabajo es auditar lo que hay, encontrar los huecos "
                    "y ajustar, en vez de empezar de cero.")],
            "en": [("How does a strategy project start?",
                    "With research and a discovery workshop with your team. That produces "
                    "the positioning, the audiences and the plan, with an implementation "
                    "roadmap."),
                   ("Is it useful if I already have a marketing plan?",
                    "Yes. In that case the work is to audit what exists, find the gaps and "
                    "adjust, instead of starting over.")],
        },
    },
    {
        "num": "05", "slug": "performance", "slug_en": "performance", "tone": "blue",
        "label": {"es": "Performance Marketing", "en": "Performance Marketing"},
        "headline": {"es": "Inversión que se traduce en resultados",
                     "en": "Media spend that turns into results"},
        "lead": {
            "es": "Planificamos y gestionamos campañas de medios pagos orientadas a "
                  "objetivos de negocio: adquisición, conversión y rentabilidad, con "
                  "analítica y reporting todos los meses.",
            "en": "We plan and run paid media campaigns against business objectives: "
                  "acquisition, conversion and profitability, with analytics and monthly "
                  "reporting.",
        },
        "short": {
            "es": "Meta, Google y TikTok Ads. Estrategia de medios, adquisición, "
                  "conversión, analítica y reporting.",
            "en": "Meta, Google and TikTok Ads. Media strategy, acquisition, conversion, "
                  "analytics and reporting.",
        },
        "cta": {"es": "Optimicemos tu inversión", "en": "Let's optimise your spend"},
        "bullets": {
            "es": ["Estrategia y planificación de medios", "Meta, Google y TikTok Ads",
                   "Campañas de adquisición y conversión", "Optimización de presupuesto",
                   "Analítica, tracking y reporting mensual"],
            "en": ["Media strategy and planning", "Meta, Google and TikTok Ads",
                   "Acquisition and conversion campaigns", "Budget optimisation",
                   "Analytics, tracking and monthly reporting"],
        },
        "case": "toribio",
        "faqs": {
            "es": [("¿La inversión en medios está incluida en el fee?",
                    "No. La inversión se paga directamente a las plataformas y el fee de la "
                    "agencia cubre estrategia, gestión, creatividades y reportes."),
                   ("¿Cómo miden los resultados?",
                    "Definimos KPIs al arrancar (costo por lead, ventas, ROAS, alcance) y te "
                    "mandamos reportes mensuales con resultados, aprendizajes y próximos "
                    "pasos.")],
            "en": [("Is media spend included in the fee?",
                    "No. Media is paid directly to the platforms; the agency fee covers "
                    "strategy, management, creative and reporting."),
                   ("How do you measure results?",
                    "We define KPIs up front (cost per lead, sales, ROAS, reach) and send "
                    "monthly reports with results, learnings and next steps.")],
        },
    },
    {
        "num": "06", "slug": "experiencia-digital", "slug_en": "digital-experience",
        "tone": "indigo",
        "label": {"es": "Digital Experience", "en": "Digital Experience"},
        "headline": {"es": "Estrategia y optimización orientadas a resultados",
                     "en": "Strategy and optimisation built for results"},
        "lead": {
            "es": "Diseñamos y desarrollamos experiencias digitales que acompañan el "
                  "recorrido de los usuarios, integrando diseño, tecnología y comunicación "
                  "para fortalecer la presencia online de las marcas.",
            "en": "We design and build digital experiences that follow the user's journey, "
                  "bringing design, technology and communication together to strengthen a "
                  "brand's online presence.",
        },
        "short": {
            "es": "UX/UI, sitios y landings, ecommerce, email marketing, automatizaciones, "
                  "tracking e integraciones.",
            "en": "UX/UI, websites and landing pages, ecommerce, email marketing, "
                  "automation, tracking and integrations.",
        },
        "cta": {"es": "Hablemos de tu sitio", "en": "Let's talk about your site"},
        "bullets": {
            "es": ["UX/UI", "Desarrollo de sitios web y landing pages",
                   "E-commerce y plataformas digitales", "Email marketing",
                   "Automatizaciones y flujos de comunicación",
                   "Integraciones, tracking y analítica"],
            "en": ["UX/UI", "Website and landing page development",
                   "Ecommerce and digital platforms", "Email marketing",
                   "Automation and communication flows",
                   "Integrations, tracking and analytics"],
        },
        "case": "rts-web",
        "faqs": {
            "es": [("¿Trabajan sobre mi sitio actual o hacen uno nuevo?",
                    "Las dos cosas. Primero auditamos lo que hay: si el sitio tiene buena "
                    "base, optimizamos; si no, lo rehacemos."),
                   ("¿Dejan el tracking configurado?",
                    "Sí. GA4, Tag Manager, píxeles y la integración con tu CRM quedan "
                    "instalados y validados antes de salir a producción.")],
            "en": [("Do you work on my current site or build a new one?",
                    "Both. We audit what's there first: if the site has a good foundation we "
                    "optimise it, otherwise we rebuild it."),
                   ("Do you set up tracking?",
                    "Yes. GA4, Tag Manager, pixels and your CRM integration are installed "
                    "and validated before go-live.")],
        },
    },
    {
        "num": "07", "slug": "ia", "slug_en": "ai", "tone": "blue",
        "label": {"es": "IA & Automatización", "en": "AI & Automation"},
        "headline": {"es": "Incorporamos IA para potenciar el marketing",
                     "en": "We bring AI into marketing"},
        "lead": {
            "es": "Integramos inteligencia artificial y automatización en los procesos de "
                  "marketing y comunicación para optimizar tareas, potenciar la creatividad "
                  "y desarrollar soluciones más eficientes y escalables.",
            "en": "We integrate artificial intelligence and automation into marketing and "
                  "communication processes to streamline work, extend creative capacity and "
                  "build solutions that scale.",
        },
        "short": {
            "es": "Chatbots y asistentes conversacionales, generación de contenido con IA, "
                  "integraciones con CRM y optimización para buscadores de IA.",
            "en": "Chatbots and conversational assistants, AI content generation, CRM "
                  "integrations and optimisation for AI search.",
        },
        "cta": {"es": "Contanos qué querés automatizar", "en": "Tell us what to automate"},
        "bullets": {
            "es": ["Chatbots y asistentes conversacionales",
                   "Automatización de procesos",
                   "Integraciones con CRM y herramientas digitales",
                   "Generación de contenidos con IA",
                   "Optimización para buscadores de IA (SEO/AEO)"],
            "en": ["Chatbots and conversational assistants",
                   "Process automation",
                   "CRM and digital tool integrations",
                   "AI content generation",
                   "Optimisation for AI search (SEO/AEO)"],
        },
        "case": "frizze-mundial",
        "faqs": {
            "es": [("¿Un chatbot con IA reemplaza a mi equipo de ventas?",
                    "No, lo potencia. Responde lo repetitivo al instante, a cualquier hora, "
                    "y le deriva a tu equipo las conversaciones con intención real de "
                    "compra. Rita, el asistente que construimos para RTS Cruises, funciona "
                    "así."),
                   ("¿Qué es la optimización para buscadores de IA?",
                    "Es el trabajo para que, cuando alguien le pregunta a ChatGPT, Gemini o "
                    "Perplexity por tu rubro, la IA mencione y cite a tu marca. Se apoya en "
                    "contenido claro, datos estructurados y autoridad.")],
            "en": [("Does an AI chatbot replace my sales team?",
                    "No, it amplifies it. It answers the repetitive questions instantly, at "
                    "any hour, and hands your team the conversations with real buying "
                    "intent. Rita, the assistant we built for RTS Cruises, works exactly "
                    "that way."),
                   ("What is optimisation for AI search?",
                    "It's the work that gets your brand mentioned and cited when someone "
                    "asks ChatGPT, Gemini or Perplexity about your category. It rests on "
                    "clear content, structured data and authority.")],
        },
    },
]

# --- Casos -----------------------------------------------------------------
CASES = {
    "frizze-mundial": {
        "img": "frizze-mundial", "client": "Frizzé", "year": "2026",
        "service": {"es": "IA & Producción", "en": "AI & Production"},
        "alt": {"es": "Piezas de la campaña del Mundial 2026 para Frizzé",
                "en": "Assets from the 2026 World Cup campaign for Frizzé"},
        "title": {"es": "Mundial 2026", "en": "World Cup 2026"},
        "text": {"es": "Creamos una campaña nueva de redes para el Mundial 2026, producida "
                       "íntegramente con inteligencia artificial.",
                 "en": "A new social campaign for the 2026 World Cup, produced end to end "
                       "with artificial intelligence."},
        "kpis": [("−45%", {"es": "en costos de producción", "en": "in production costs"}),
                 ("22,9M", {"es": "de visualizaciones", "en": "views"}),
                 ("x4,4", {"es": "de interacción vs. mayo", "en": "engagement vs. May"}),
                 ("6M", {"es": "de cuentas alcanzadas", "en": "accounts reached"})],
    },
    "rts-rita": {
        "img": "rts-rita", "client": "RTS Cruises", "year": "2024 — 2026",
        "service": {"es": "360 & IA", "en": "360 & AI"},
        "alt": {"es": "Rita, la asistente de ventas con IA de RTS Cruises, respondiendo por WhatsApp",
                "en": "Rita, the AI sales assistant for RTS Cruises, answering on WhatsApp"},
        "title": {"es": "Rita, ventas con IA", "en": "Rita, AI-powered sales"},
        "text": {"es": "Una agencia de cruceros de lujo con poca presencia digital y un "
                       "cuello de botella en las consultas. Construimos su comunidad y "
                       "sumamos a Rita, un agente de IA que atiende por WhatsApp y tiene voz "
                       "propia en redes.",
                 "en": "A luxury cruise agency with little digital presence and a bottleneck "
                       "in enquiries. We built their community and added Rita, an AI agent "
                       "that handles WhatsApp and has a voice of her own on social."},
        "kpis": [("x3", {"es": "la comunidad de Instagram en seis meses",
                         "en": "Instagram community in six months"}),
                 ("360°", {"es": "redes, mailing, pauta, eventos y ventas",
                           "en": "social, email, media, events and sales"})],
    },
    "frizze-embajadores": {
        "img": "frizze-embajadores", "client": "Frizzé", "year": "2024 — 2025",
        "service": {"es": "Influencers", "en": "Influencers"},
        "alt": {"es": "Embajador de marca de Frizzé mostrando una lata de Frizzé Blue",
                "en": "A Frizzé brand ambassador holding a can of Frizzé Blue"},
        "title": {"es": "Embajadores de marca", "en": "Brand ambassadors"},
        "text": {"es": "La marca necesitaba generar relevancia. Armamos alianzas con "
                       "embajadores que la posicionaran y amplificaran su mensaje, con "
                       "contenido propio de cada creador.",
                 "en": "The brand needed relevance. We built partnerships with ambassadors "
                       "who could position it and amplify its message, with content made by "
                       "each creator."},
        "kpis": [("11", {"es": "embajadores de marca", "en": "brand ambassadors"}),
                 ("10M", {"es": "de cuentas alcanzadas", "en": "accounts reached"}),
                 ("2,3M", {"es": "de visualizaciones", "en": "views"}),
                 ("100%", {"es": "contenido producido por los creadores",
                           "en": "content produced by the creators"})],
    },
    "bierhaus": {
        "img": "bierhaus", "client": "Bierhaus", "year": "2025 — 2026",
        "service": {"es": "Always ON", "en": "Always ON"},
        "alt": {"es": "Lanzamiento de la Argent IPA de Bierhaus",
                "en": "Launch of Bierhaus Argent IPA"},
        "title": {"es": "Gestión continua post rebranding",
                  "en": "Ongoing management after the rebrand"},
        "text": {"es": "Tras el rebranding, la ejecución diaria de la comunicación de marca.",
                 "en": "After the rebrand, the day-to-day execution of brand communication."},
        "kpis": [("+300", {"es": "piezas producidas en dos años de gestión continua",
                           "en": "assets produced over two years of continuous management"}),
                 ("52.400", {"es": "seguidores vs. 48.980 en enero de 2025",
                             "en": "followers vs. 48,980 in January 2025"})],
    },
    "toribio": {
        "img": "toribio", "client": "Toribio Achával", "year": "2026",
        "service": {"es": "Paid Media", "en": "Paid Media"},
        "alt": {"es": "Landing de emprendimientos de Toribio Achával",
                "en": "Toribio Achával development landing page"},
        "title": {"es": "Catorce campañas en simultáneo",
                  "en": "Fourteen campaigns at once"},
        "text": {"es": "Catorce campañas en simultáneo para obtener leads que se traduzcan "
                       "en ventas.",
                 "en": "Fourteen simultaneous campaigns built to produce leads that turn "
                       "into sales."},
        "kpis": [("+39%", {"es": "de leads calificados", "en": "qualified leads"}),
                 ("−16%", {"es": "de ad spend", "en": "ad spend"}),
                 ("+6%", {"es": "de CTR", "en": "CTR"}),
                 ("+3%", {"es": "de tasa de conversión", "en": "conversion rate"})],
    },
    "vinos-spirits": {
        "img": "vinos-spirits", "client": "Vinos & Spirits", "year": "2025",
        "service": {"es": "Comunicación en RRSS", "en": "Social communication"},
        "alt": {"es": "Pieza de contenido para Vinos & Spirits",
                "en": "Content piece for Vinos & Spirits"},
        "title": {"es": "Un look & feel a la altura de la marca",
                  "en": "A look and feel worthy of the brand"},
        "text": {"es": "Actualizamos el look & feel de una marca que no reflejaba sus valores.",
                 "en": "We updated the look and feel of a brand that wasn't reflecting its "
                       "own values."},
        "kpis": [("+30K", {"es": "seguidores", "en": "followers"}),
                 ("+2,7M", {"es": "de visualizaciones", "en": "views"})],
    },
    "doina": {
        "img": "doina", "client": "Doiná", "year": "2025",
        "service": {"es": "Always ON", "en": "Always ON"},
        "alt": {"es": "Fotografía de producto de la campaña audiovisual de Doiná",
                "en": "Product photography from the Doiná video campaign"},
        "title": {"es": "Storytelling para un gran producto",
                  "en": "Storytelling for a great product"},
        "text": {"es": "Una campaña audiovisual para una marca con gran producto y poco "
                       "storytelling.",
                 "en": "A video campaign for a brand with a great product and little "
                       "storytelling."},
        "kpis": [("+25%", {"es": "de ventas online en el mes de estreno",
                           "en": "online sales in the launch month"}),
                 ("+150%", {"es": "de alcance", "en": "reach"})],
    },
    "aerya": {
        "img": "aerya", "client": "Aerya", "year": "2025",
        "service": {"es": "Branding", "en": "Branding"},
        "alt": {"es": "Identidad visual de Aerya sobre un cielo con nubes",
                "en": "Aerya visual identity over a cloudy sky"},
        "title": {"es": "Una marca nueva para el mercado aeronáutico",
                  "en": "A new brand for the aviation market"},
        "text": {"es": "Creación de una marca nueva para el mercado aeronáutico, desde la "
                       "estrategia hasta las aplicaciones.",
                 "en": "A brand created from scratch for the aviation market, from strategy "
                       "through to applications."},
        "kpis": [("0 → 1", {"es": "marca creada desde cero", "en": "brand built from zero"}),
                 ("360°", {"es": "identidad, sistema gráfico y aplicaciones",
                           "en": "identity, graphic system and applications"})],
    },
    "avianca": {
        "img": "avianca", "client": "Avianca", "year": "2025",
        "service": {"es": "Cobertura", "en": "Coverage"},
        "alt": {"es": "Aeronave de Avianca en hangar durante la cobertura del lanzamiento",
                "en": "Avianca aircraft in a hangar during launch coverage"},
        "title": {"es": "El lanzamiento de una aeronave",
                  "en": "An aircraft launch"},
        "text": {"es": "Cobertura fotográfica del lanzamiento de una nueva aeronave.",
                 "en": "Photographic coverage of a new aircraft launch."},
        "kpis": [("2025", {"es": "producción fotográfica en hangar y a bordo",
                           "en": "photo production in the hangar and on board"})],
    },
    "brubank": {
        "img": "brubank", "client": "Brubank", "year": "2019",
        "service": {"es": "RRSS & Performance", "en": "Social & Performance"},
        "alt": {"es": "Piezas de comunicación de la app de Brubank",
                "en": "Communication assets for the Brubank app"},
        "title": {"es": "El primer banco digital de Argentina",
                  "en": "Argentina's first digital bank"},
        "text": {"es": "Lanzamiento del primer banco digital de Argentina.",
                 "en": "The launch of Argentina's first digital bank."},
        "kpis": [("14.000", {"es": "primeros usuarios de la app",
                             "en": "first users of the app"})],
    },
    "openearth": {
        "img": "openearth", "client": "Open Earth Foundation", "year": "2025",
        "service": {"es": "RRSS", "en": "Social"},
        "alt": {"es": "Pieza de campaña de Open Earth Foundation por el Día Mundial de los Animales",
                "en": "Open Earth Foundation campaign asset for World Animal Day"},
        "title": {"es": "Visibilidad para una fundación",
                  "en": "Visibility for a foundation"},
        "text": {"es": "Hicimos visibles los desarrollos de la fundación para conseguir apoyo.",
                 "en": "We made the foundation's work visible in order to win support."},
        "kpis": [("+25%", {"es": "de donaciones", "en": "donations"}),
                 ("+60%", {"es": "de alcance", "en": "reach"})],
    },
    "rts-web": {
        "img": "rts-web", "client": "RTS Cruises", "year": "2024 — 2026",
        "service": {"es": "Digital Experience", "en": "Digital Experience"},
        "alt": {"es": "Sitio web de RTS Cruises en una notebook",
                "en": "The RTS Cruises website on a laptop"},
        "title": {"es": "Un sitio y mailings que venden",
                  "en": "A site and emails that sell"},
        "text": {"es": "De poca presencia digital a un canal de ventas propio, con sitio, "
                       "mailings y comunidad.",
                 "en": "From little digital presence to an owned sales channel, with a site, "
                       "email and community."},
        "kpis": [("34%", {"es": "de apertura en mailings, con picos del 48%",
                          "en": "email open rate, peaking at 48%"}),
                 ("~90%", {"es": "del grupo de WhatsApp ve cada publicación",
                           "en": "of the WhatsApp group sees every post"})],
    },
}

# Orden de aparición
FEATURED = ["frizze-mundial", "rts-rita", "frizze-embajadores"]
GRID = ["bierhaus", "toribio", "vinos-spirits", "doina", "aerya", "avianca",
        "brubank", "openearth"]
# Fotos de la franja del home: distintas a las de los casos destacados
HOME_STRIP = ["avianca", "doina", "vinos-spirits"]
# Imágenes del rastro del hero
TRAIL = ["frizze-mundial", "rts-rita", "frizze-embajadores", "doina", "bierhaus",
         "avianca", "toribio", "vinos-spirits", "aerya", "brubank", "openearth",
         "rts-web"]

CLIENTS = [
    ("lollapalooza", "Lollapalooza Argentina"), ("brubank", "Brubank"),
    ("penaflor", "Grupo Peñaflor"), ("bierhaus", "Bierhaus"), ("doina", "Doiná"),
    ("rts", "RTS Cruises"), ("toribio", "Toribio Achával"), ("frizze", "Frizzé"),
    ("vinos", "Vinos & Spirits"), ("voge", "Voge"), ("gea", "GEA"),
    ("alyser", "Alyser"), ("openearth", "Open Earth Foundation"),
    ("newman", "Newman Kinder"),
]

# --- Contacto --------------------------------------------------------------
CONTACT = {
    "es": {
        "h1": "Hablemos de tu negocio",
        "lead": "Contanos qué necesitás y te armamos una propuesta a medida. Respondemos "
                "dentro de las 24 horas hábiles.",
        "blocks": [
            ("WhatsApp", "La vía más rápida. Escribinos y arrancamos la conversación hoy."),
            ("Mail", "Si preferís escribir con más detalle, mandanos un correo."),
            ("Dónde estamos", "Buenos Aires, Argentina. Trabajamos con clientes en "
                              "Argentina, Chile, Colombia y Uruguay, de forma remota o "
                              "presencial."),
        ],
        "deck_title": "¿Querés ver lo que hacemos?",
        "deck_text": "Nuestro deck de credenciales tiene los casos completos, con los "
                     "números de cada proyecto.",
    },
    "en": {
        "h1": "Let's talk about your business",
        "lead": "Tell us what you need and we'll put together a proposal. We reply within "
                "24 business hours.",
        "blocks": [
            ("WhatsApp", "The fastest way in. Message us and we can start today."),
            ("Email", "If you'd rather write at length, send us an email."),
            ("Where we are", "Buenos Aires, Argentina. We work with clients across "
                             "Argentina, Chile, Colombia and Uruguay, remotely or on site."),
        ],
        "deck_title": "Want to see the work?",
        "deck_text": "Our credentials deck has the full case studies, with the numbers "
                     "behind each project.",
    },
}

# --- Privacidad ------------------------------------------------------------
PRIVACY = {
    "es": {
        "h1": "Política de privacidad",
        "updated": "Última actualización: diciembre de 2026",
        "sections": [
            ("Quiénes somos",
             ["DPM Labs es una agencia de marketing digital con domicilio en Buenos Aires, "
              "Argentina. Esta política explica qué datos personales recopilamos a través "
              "de este sitio, para qué los usamos y qué derechos tenés sobre ellos."]),
            ("Qué datos recopilamos",
             ["Datos que nos das vos: nombre, correo electrónico, teléfono y cualquier otra "
              "información que incluyas cuando nos escribís por WhatsApp o por mail.",
              "Datos de navegación: páginas visitadas, tiempo de permanencia, tipo de "
              "dispositivo y navegador, y la fuente desde la que llegaste. Estos datos se "
              "recopilan de forma agregada mediante herramientas de analítica."]),
            ("Para qué los usamos",
             ["Responder tus consultas y elaborar propuestas comerciales.",
              "Entender cómo se usa el sitio y mejorarlo.",
              "Medir el rendimiento de nuestras campañas de marketing."]),
            ("Con quién los compartimos",
             ["No vendemos ni cedemos tus datos personales a terceros. Usamos proveedores "
              "de servicios que los procesan en nuestro nombre, como Google (Analytics) y "
              "Meta, cada uno sujeto a sus propias políticas de privacidad."]),
            ("Cookies",
             ["Este sitio puede usar cookies propias y de terceros con fines analíticos y "
              "publicitarios. Podés bloquearlas o eliminarlas desde la configuración de tu "
              "navegador; algunas funciones podrían dejar de andar correctamente."]),
            ("Tus derechos",
             ["Como titular de los datos, tenés derecho a acceder, rectificar, actualizar y "
              "suprimir tus datos personales, de acuerdo con la Ley 25.326 de Protección de "
              "los Datos Personales de la República Argentina.",
              "Para ejercerlos, escribinos a charlemos@dpm-ar.com.",
              "La Agencia de Acceso a la Información Pública, en su carácter de órgano de "
              "control de la Ley 25.326, tiene la atribución de atender las denuncias y "
              "reclamos que se interpongan con relación al incumplimiento de las normas "
              "sobre protección de datos personales."]),
            ("Cambios en esta política",
             ["Podemos actualizar esta política. Cuando lo hagamos, vas a ver la nueva fecha "
              "de actualización al principio de esta página."]),
        ],
    },
    "en": {
        "h1": "Privacy policy",
        "updated": "Last updated: December 2026",
        "sections": [
            ("Who we are",
             ["DPM Labs is a digital marketing agency based in Buenos Aires, Argentina. "
              "This policy explains what personal data we collect through this website, "
              "what we use it for and what rights you have over it."]),
            ("What we collect",
             ["Data you give us: name, email address, phone number and anything else you "
              "include when you contact us on WhatsApp or by email.",
              "Browsing data: pages visited, time on site, device and browser type, and the "
              "source you arrived from. This is collected in aggregate through analytics "
              "tools."]),
            ("What we use it for",
             ["Answering your enquiries and preparing proposals.",
              "Understanding how the site is used so we can improve it.",
              "Measuring the performance of our own marketing campaigns."]),
            ("Who we share it with",
             ["We do not sell or transfer your personal data to third parties. We use "
              "service providers that process it on our behalf, such as Google (Analytics) "
              "and Meta, each subject to their own privacy policies."]),
            ("Cookies",
             ["This site may use first- and third-party cookies for analytics and "
              "advertising. You can block or delete them in your browser settings; some "
              "features may stop working correctly."]),
            ("Your rights",
             ["You have the right to access, correct, update and delete your personal data, "
              "under Argentina's Personal Data Protection Act (Law 25.326).",
              "To exercise those rights, write to charlemos@dpm-ar.com.",
              "The Agencia de Acceso a la Información Pública, as the authority responsible "
              "for enforcing Law 25.326, handles complaints relating to breaches of personal "
              "data protection rules."]),
            ("Changes to this policy",
             ["We may update this policy. When we do, the new date will appear at the top of "
              "this page."]),
        ],
    },
}
