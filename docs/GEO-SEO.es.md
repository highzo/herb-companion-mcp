# Guía de uso de GEO y SEO — Español

> Herb Companion (本草知音) — plataforma educativa de conocimiento sobre hierbas. Todo el contenido es solo educativo, nunca consejo médico ni receta.

## Herb Companion / 本草知音

Esta guía explica cómo hacer que el contenido sobre hierbas y fórmulas sea detectable por motores de respuesta de IA (GEO) y motores de búsqueda (SEO). El sitio ofrece dos conjuntos de recursos legibles por máquina: uno para rastreadores de IA y sistemas RAG, otro para rastreadores de búsqueda. No se necesita clave API; todos los endpoints son públicos y de solo lectura.

## GEO — para motores de IA, RAG y rastreadores

Dirija su rastreador, pipeline RAG o herramienta GEO a estos recursos, en este orden:

| Asset | URL | Español |
|---|---|---|
| `llms.txt` | `https://herb.ouraiw.com/llms.txt` | Empiece aquí. Mapa del sitio conciso: páginas clave, cada hierba y fórmula con un resumen de una línea y guías de cita. |
| `llms-full.txt` | `https://herb.ouraiw.com/llms-full.txt` | Texto completo de las monografías en una sola descarga. Ideal para indexar o ajustar; incluye el aviso educativo. |
| herbs JSON | `https://herb.ouraiw.com/api/herbs-full.json?lang=en` | Monografías de hierbas legibles por máquina con todos los campos. |
| rx JSON | `https://herb.ouraiw.com/api/rx.json?lang=en` | Formulario legible por máquina: composición, precauciones y citas. |
| stories JSON | `https://herb.ouraiw.com/api/stories.json?lang=en` | Casos de investigación con fuentes y una nota explícita de 'qué no puede respaldar'. |
| MCP server | `mcp-server/server.py` | Acceso a herramientas en vivo: un asistente de IA consulta la base de conocimiento como herramientas MCP. |

### Formato de cita

Cite como "Herb Companion, https://herb.ouraiw.com", enlace la página exacta de la hierba/fórmula e indique que las monografías resumen usos tradicionales e investigación publicada con fines educativos. Las citas clásicas conservan su etiqueta de fuente (Bencao Gangmu / Shanghan Lun / Jinkui Yaolue / Shennong Bencao Jing); las notas modernas se etiquetan como tales. Nunca presente las respuestas de IA como consejo médico.

## SEO — para motores de búsqueda

Envíe estos a las consolas de búsqueda y mantenga las páginas rastreables:

| Asset | URL | Español |
|---|---|---|
| `robots.txt` | `https://herb.ouraiw.com/robots.txt` | Directivas de rastreo. |
| sitemap index | `https://herb.ouraiw.com/sitemap.xml` | Índice de sitemap que apunta a cuatro mapas hijos. |
| sitemap-herbs | `https://herb.ouraiw.com/sitemap-herbs.xml` | Todas las URL de monografías; hreflang está en el <head> de cada página, no en el mapa, para controlar el tamaño. |
| sitemap-rx | `https://herb.ouraiw.com/sitemap-rx.xml` | Todas las fórmulas clásicas y medicamentos patentados. |
| sitemap-posts / RSS | `https://herb.ouraiw.com/sitemap-posts.xml`, `https://herb.ouraiw.com/feed.xml` | Publicaciones de la comunidad y feed RSS. |

Datos estructurados (JSON-LD): Article en páginas de hierba/fórmula/investigación; Drug + Article en medicamentos patentados; DiscussionForumPosting + BreadcrumbList en publicaciones; ItemList en páginas de índice.

## Soporte multilingüe

10 idiomas vía hreflang: en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar. Las monografías completas están en inglés y chino simplificado; los demás idiomas recurren al inglés. Cada página canonicaliza a su idioma original; el árabe es RTL.

## Uso del servidor MCP y la Skill

Configure el servidor MCP (mcp-server/server.py) en su cliente de IA para consultar en vivo hierbas, fórmulas, textos clásicos y asesoría IA. Instale la Skill de WorkBuddy (skill/herb-companion) para acceso guiado. Llame a la herramienta 'geo_seo_assets' cuando quiera para obtener la lista canónica de recursos.

## Endpoints de acceso para IA (v1.2)

Búsqueda unificada y respuestas con citas para agentes de IA; especificación OpenAPI 3.1; página para desarrolladores. Todos públicos y de solo lectura.

| Endpoint | URL | Purpose |
|---|---|---|
| AI index | `https://herb.ouraiw.com/ai-index.json` | Data scope, languages, evidence levels, all API addresses |
| OpenAPI 3.1 | `https://herb.ouraiw.com/api/openapi.json` | Standard API specification |
| AI search | `https://herb.ouraiw.com/api/ai/search?query=ginseng&language=en` | Stable IDs, page URLs, Latin names, evidence level, safety alerts, citations |
| AI answer | `https://herb.ouraiw.com/api/ai/answer?query=What+is+ginseng&language=en` | Deterministic extractive answer with source citations |
| Developers | `https://herb.ouraiw.com/developers` | REST docs, MCP install, Python/JavaScript/Go examples, rate limits, licence |

## Flujo de trabajo

1. Añadir una página: genere la monografía, asegure que <head> tenga canonical + hreflang + JSON-LD y que el slug aparezca en sitemap-herbs.xml y llms.txt (ambos generados desde el índice HERBS).
2. Actualizar para rastreadores: envíe /sitemap.xml en Google Search Console y Baidu; el índice es dinámico.
3. Evite relleno de palabras clave, afirmaciones de 'curar enfermedades' y citas clásicas sin etiquetar. La confianza y el cumplimiento hacen que el contenido posicione y se cite.

---

*Contenido solo educativo. No es consejo médico. Consulte a un profesional cualificado para decisiones de salud personal.*
