# GEO- & SEO-Nutzungsanleitung — Deutsch

> Herb Companion (本草知音) — eine bildende Plattform für Kräuterwissen. Alle Inhalte dienen nur der Bildung, niemals als medizinischer Rat oder Rezept.

## Herb Companion / 本草知音

Diese Anleitung erklärt, wie Kräuter- und Rezeptur-Inhalte für KI-Antwort-Engines (GEO) und Suchmaschinen (SEO) auffindbar gemacht werden. Die Site bietet zwei Sätze maschinenlesbarer Ressourcen: einen für KI-Crawler und RAG-Systeme, einen für Such-Crawler. Es ist kein API-Schlüssel nötig; alle Endpunkte sind öffentlich und nur lesend.

## GEO — für KI-Engines, RAG und Crawler

Richten Sie Ihren Crawler, Ihre RAG-Pipeline oder Ihr GEO-Tool in dieser Reihenfolge auf diese Ressourcen:

| Asset | URL | Deutsch |
|---|---|---|
| `llms.txt` | `https://herb.ouraiw.com/llms.txt` | Hier beginnen. Kompakte Site-Map: Kernseiten, jedes Kraut und jede Rezeptur mit einzeiliger Zusammenfassung und Zitierhinweisen. |
| `llms-full.txt` | `https://herb.ouraiw.com/llms-full.txt` | Vollständiger Monografie-Text in einem Abruf. Gut für Indexierung oder Feinabstimmung; enthält den Bildungs-Hinweis. |
| herbs JSON | `https://herb.ouraiw.com/api/herbs-full.json?lang=en` | Maschinenlesbare Kräuter-Monografien mit allen Feldern. |
| rx JSON | `https://herb.ouraiw.com/api/rx.json?lang=en` | Maschinenlesbares Formular: Zusammensetzung, Vorsichtshinweise, Zitate. |
| stories JSON | `https://herb.ouraiw.com/api/stories.json?lang=en` | Fallstudien mit Quellen und einem expliziten Hinweis darauf, 'was daraus nicht folgt'. |
| MCP server | `mcp-server/server.py` | Live-Tool-Zugriff: Ein KI-Assistent fragt die Wissensbasis über MCP-Tools ab. |

### Zitierformat

Zitieren Sie als "Herb Companion, https://herb.ouraiw.com", verlinken Sie die genaue Kraut-/Rezepturseite und weisen Sie darauf hin, dass Monografien traditionelle Anwendung und veröffentlichte Forschung zu Bildungszwecken zusammenfassen. Klassische Zitate behalten ihre Quellenkennzeichnung (Bencao Gangmu / Shanghan Lun / Jinkui Yaolue / Shennong Bencao Jing); moderne Anmerkungen sind entsprechend markiert. KI-Antworten niemals als medizinischen Rat darstellen.

## SEO — für Suchmaschinen

Reichen Sie folgendes bei Search Consoles ein und halten Sie Seiten crawlbar:

| Asset | URL | Deutsch |
|---|---|---|
| `robots.txt` | `https://herb.ouraiw.com/robots.txt` | Crawl-Richtlinien. |
| sitemap index | `https://herb.ouraiw.com/sitemap.xml` | Sitemap-Index, der auf vier Kind-Karten verweist. |
| sitemap-herbs | `https://herb.ouraiw.com/sitemap-herbs.xml` | Alle Kraut-Monografie-URLs; hreflang liegt im <head> jeder Seite, nicht in der Karte, zur Größenkontrolle. |
| sitemap-rx | `https://herb.ouraiw.com/sitemap-rx.xml` | Alle klassischen Rezepturen und Fertigarzneimittel. |
| sitemap-posts / RSS | `https://herb.ouraiw.com/sitemap-posts.xml`, `https://herb.ouraiw.com/feed.xml` | Community-Beiträge und RSS-Feed. |

Strukturierte Daten (JSON-LD): Article auf Kraut-/Rezeptur-/Studienseiten; Drug + Article bei Fertigarzneimitteln; DiscussionForumPosting + BreadcrumbList bei Beiträgen; ItemList auf Indexseiten.

## Mehrsprachigkeit

10 Sprachen über hreflang: en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar. Vollständige Monografien gibt es auf Englisch und vereinfachtem Chinesisch; andere Sprachen fallen auf Englisch zurück. Jede Seite canonicalisiert auf die Originalsprache; Arabisch ist RTL.

## MCP-Server und Skill nutzen

Konfigurieren Sie den MCP-Server (mcp-server/server.py) in Ihrem KI-Client, um Kräuter, Rezepturen, Klassiker und KI-Beratung live abzufragen. Installieren Sie den WorkBuddy-Skill (skill/herb-companion) für geführten Zugriff. Rufen Sie jederzeit das Tool 'geo_seo_assets' auf, um die kanonische Ressourcenliste zu erhalten.

## KI-Zugriffsendpunkte (v1.2)

Einheitliche Suche und Antworten mit Quellenangaben für KI-Agenten; OpenAPI-3.1-Spezifikation; Entwicklerseite. Alle öffentlich und schreibgeschützt.

| Endpoint | URL | Purpose |
|---|---|---|
| AI index | `https://herb.ouraiw.com/ai-index.json` | Data scope, languages, evidence levels, all API addresses |
| OpenAPI 3.1 | `https://herb.ouraiw.com/api/openapi.json` | Standard API specification |
| AI search | `https://herb.ouraiw.com/api/ai/search?query=ginseng&language=en` | Stable IDs, page URLs, Latin names, evidence level, safety alerts, citations |
| AI answer | `https://herb.ouraiw.com/api/ai/answer?query=What+is+ginseng&language=en` | Deterministic extractive answer with source citations |
| Developers | `https://herb.ouraiw.com/developers` | REST docs, MCP install, Python/JavaScript/Go examples, rate limits, licence |

## Arbeitsablauf

1. Neue Krautseite: Monografie erzeugen, sicherstellen, dass <head> canonical + hreflang + JSON-LD enthält und der Slug in sitemap-herbs.xml und llms.txt erscheint (beide aus dem HERBS-Index erzeugt).
2. Für Crawler aktualisieren: /sitemap.xml in Google Search Console und Baidu einreichen; der Index ist dynamisch.
3. Vermeiden Sie Keyword-Stuffing, 'heilt Krankheit'-Behauptungen und ungekennzeichnete klassische Zitate. Vertrauen und Compliance lassen Inhalte ranken und zitiert werden.

---

*Nur zu Bildungszwecken. Kein medizinischer Rat. Wenden Sie sich bei persönlichen Gesundheitsentscheidungen an eine qualifizierte Fachkraft.*
