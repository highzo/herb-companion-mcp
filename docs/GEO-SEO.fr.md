# Guide d'utilisation GEO et SEO — Français

> Herb Companion (本草知音) — plateforme éducative de connaissances sur les plantes. Tout le contenu est uniquement pédagogique, jamais un avis médical ni une ordonnance.

## Herb Companion / 本草知音

Ce guide explique comment rendre le contenu sur les plantes et les formules détectable par les moteurs de réponse IA (GEO) et les moteurs de recherche (SEO). Le site expose deux ensembles de ressources lisibles par machine : un pour les robots IA et les systèmes RAG, un pour les robots de recherche. Aucune clé API n'est requise ; tous les points d'accès sont publics et en lecture seule.

## GEO — pour les moteurs IA, le RAG et les robots

Orientez votre robot, pipeline RAG ou outil GEO vers ces ressources, dans cet ordre :

| Asset | URL | Français |
|---|---|---|
| `llms.txt` | `https://herb.ouraiw.com/llms.txt` | Commencez ici. Plan du site concis : pages clés, chaque plante et formule avec un résumé d'une ligne, et règles de citation. |
| `llms-full.txt` | `https://herb.ouraiw.com/llms-full.txt` | Texte intégral des monographies en une seule récupération. Idéal pour l'indexation ou le réglage fin ; inclut l'avertissement éducatif. |
| herbs JSON | `https://herb.ouraiw.com/api/herbs-full.json?lang=en` | Monographies de plantes lisibles par machine avec tous les champs. |
| rx JSON | `https://herb.ouraiw.com/api/rx.json?lang=en` | Formulaire lisible par machine : composition, précautions, citations. |
| stories JSON | `https://herb.ouraiw.com/api/stories.json?lang=en` | Études de cas avec sources et une note explicite sur 'ce que cela ne prouve pas'. |
| MCP server | `mcp-server/server.py` | Accès aux outils en direct : un assistant IA interroge la base comme outils MCP. |

### Format de citation

Citez "Herb Companion, https://herb.ouraiw.com", liez la page exacte de la plante/formule et indiquez que les monographies résument les usages traditionnels et la recherche publiée à des fins pédagogiques. Les citations classiques conservent leur étiquette de source (Bencao Gangmu / Shanghan Lun / Jinkui Yaolue / Shennong Bencao Jing) ; les notes modernes sont étiquetées comme telles. Ne présentez jamais les réponses IA comme un avis médical.

## SEO — pour les moteurs de recherche

Soumettez ceci aux consoles de recherche et gardez les pages accessibles aux robots :

| Asset | URL | Français |
|---|---|---|
| `robots.txt` | `https://herb.ouraiw.com/robots.txt` | Directives d'exploration. |
| sitemap index | `https://herb.ouraiw.com/sitemap.xml` | Index de sitemap pointant vers quatre cartes enfants. |
| sitemap-herbs | `https://herb.ouraiw.com/sitemap-herbs.xml` | Toutes les URL de monographies ; hreflang est dans le <head> de chaque page, pas dans la carte, pour limiter la taille. |
| sitemap-rx | `https://herb.ouraiw.com/sitemap-rx.xml` | Toutes les formules classiques et médicaments brevetés. |
| sitemap-posts / RSS | `https://herb.ouraiw.com/sitemap-posts.xml`, `https://herb.ouraiw.com/feed.xml` | Publications de la communauté et flux RSS. |

Données structurées (JSON-LD) : Article sur les pages plante/formule/étude ; Drug + Article sur les médicaments brevetés ; DiscussionForumPosting + BreadcrumbList sur les publications ; ItemList sur les pages d'index.

## Prise en charge multilingue

10 langues via hreflang : en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar. Les monographies complètes existent en anglais et en chinois simplifié ; les autres langues reviennent à l'anglais. Chaque page a un canonical vers sa langue d'origine ; l'arabe est RTL.

## Utilisation du serveur MCP et de la Skill

Configurez le serveur MCP (mcp-server/server.py) dans votre client IA pour interroger en direct plantes, formules, textes classiques et conseil IA. Installez la Skill WorkBuddy (skill/herb-companion) pour un accès guidé. Appelez l'outil 'geo_seo_assets' à tout moment pour obtenir la liste canonique des ressources.

## Points d'accès IA (v1.2)

Recherche unifiée et réponses avec citations pour agents IA ; spécification OpenAPI 3.1 ; page développeurs. Tous publics et en lecture seule.

| Endpoint | URL | Purpose |
|---|---|---|
| AI index | `https://herb.ouraiw.com/ai-index.json` | Data scope, languages, evidence levels, all API addresses |
| OpenAPI 3.1 | `https://herb.ouraiw.com/api/openapi.json` | Standard API specification |
| AI search | `https://herb.ouraiw.com/api/ai/search?query=ginseng&language=en` | Stable IDs, page URLs, Latin names, evidence level, safety alerts, citations |
| AI answer | `https://herb.ouraiw.com/api/ai/answer?query=What+is+ginseng&language=en` | Deterministic extractive answer with source citations |
| Developers | `https://herb.ouraiw.com/developers` | REST docs, MCP install, Python/JavaScript/Go examples, rate limits, licence |

## Flux de travail

1. Ajouter une page : générez la monographie, vérifiez que <head> contient canonical + hreflang + JSON-LD et que le slug figure dans sitemap-herbs.xml et llms.txt (tous deux générés depuis l'index HERBS).
2. Rafraîchir pour les robots : soumettez /sitemap.xml dans Google Search Console et Baidu ; l'index est dynamique.
3. Évitez le bourrage de mots-clés, les affirmations de 'guérison' et les citations classiques non étiquetées. Confiance et conformité font qu'un contenu se classe et est cité.

---

*Contenu uniquement éducatif. Pas un avis médical. Consultez un professionnel qualifié pour toute décision de santé.*
