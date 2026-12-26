# GEO & SEO Usage Guide — English

> Herb Companion (本草知音) — an educational herb knowledge platform. All content is for education only, never medical advice or a prescription.

## Herb Companion / 本草知音

This guide explains how to make herb and formula content discoverable to AI answer engines (GEO) and search engines (SEO). The site exposes two sets of machine-readable assets: one for AI crawlers and RAG systems, one for search crawlers. No API key is required; all endpoints are public and read-only.

## GEO — for AI engines, RAG and crawlers

Point your crawler, RAG pipeline or GEO tool at these assets, in this order:

| Asset | URL | English |
|---|---|---|
| `llms.txt` | `https://herb.ouraiw.com/llms.txt` | Start here. Concise site map: key pages, every herb and formula with a one-line summary, and citation guidance. |
| `llms-full.txt` | `https://herb.ouraiw.com/llms-full.txt` | Full monograph text in one fetch. Best for indexing or fine-tuning; includes the education disclaimer. |
| herbs JSON | `https://herb.ouraiw.com/api/herbs-full.json?lang=en` | Machine-readable herb monographs with all fields. |
| rx JSON | `https://herb.ouraiw.com/api/rx.json?lang=en` | Machine-readable formulary: composition, cautions, citations. |
| stories JSON | `https://herb.ouraiw.com/api/stories.json?lang=en` | Research cases with sources and an explicit 'what it cannot support' note. |
| MCP server | `mcp-server/server.py` | Live tool access: let an AI assistant query the knowledge base as MCP tools. |

### Citation format

Cite as "Herb Companion, https://herb.ouraiw.com", link the exact herb/formula page, and state that monographs summarise traditional use and published research for education. Classical quotations keep their source label (Bencao Gangmu / Shanghan Lun / Jinkui Yaolue / Shennong Bencao Jing); modern teaching notes are labelled as such. Never present AI answers as medical advice.

## SEO — for search engines

Submit these to search consoles and keep pages crawlable:

| Asset | URL | English |
|---|---|---|
| `robots.txt` | `https://herb.ouraiw.com/robots.txt` | Crawl directives. |
| sitemap index | `https://herb.ouraiw.com/sitemap.xml` | Sitemap index pointing to four child maps. |
| sitemap-herbs | `https://herb.ouraiw.com/sitemap-herbs.xml` | All herb monograph URLs; hreflang lives in each page <head>, not the map, to control file size. |
| sitemap-rx | `https://herb.ouraiw.com/sitemap-rx.xml` | All classical formulas and patent medicines. |
| sitemap-posts / RSS | `https://herb.ouraiw.com/sitemap-posts.xml`, `https://herb.ouraiw.com/feed.xml` | Community posts and RSS feed. |

Structured data (JSON-LD): Article on herb/formula/story pages; Drug + Article on patent medicines; DiscussionForumPosting + BreadcrumbList on posts; ItemList on index pages.

## Multilingual support

10 languages via hreflang: en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar. Full monographs exist in English and Simplified Chinese; other languages fall back to English content. Each page canonicals to its original language; Arabic is RTL.

## Using the MCP server and Skill

Configure the MCP server (mcp-server/server.py) in your AI client to query herbs, formulas, classical texts and AI consultation live. Install the WorkBuddy Skill (skill/herb-companion) for guided access. Call the 'geo_seo_assets' tool to get the canonical asset list at any time.

## AI access endpoints (v1.2)

Unified AI search and citation-ready answers for AI agents; standard OpenAPI 3.1 spec; developer entry page. All endpoints are public and read-only.

| Endpoint | URL | Purpose |
|---|---|---|
| AI index | `https://herb.ouraiw.com/ai-index.json` | Data scope, languages, evidence levels, all API addresses |
| OpenAPI 3.1 | `https://herb.ouraiw.com/api/openapi.json` | Standard API specification |
| AI search | `https://herb.ouraiw.com/api/ai/search?query=ginseng&language=en` | Stable IDs, page URLs, Latin names, evidence level, safety alerts, citations |
| AI answer | `https://herb.ouraiw.com/api/ai/answer?query=What+is+ginseng&language=en` | Deterministic extractive answer with source citations |
| Developers | `https://herb.ouraiw.com/developers` | REST docs, MCP install, Python/JavaScript/Go examples, rate limits, licence |

## Workflow

1. Add a new herb page: generate the monograph, ensure <head> has canonical + hreflang + JSON-LD, and the slug appears in sitemap-herbs.xml and llms.txt (both generated from the HERBS index).
2. Refresh for crawlers: submit /sitemap.xml in Google Search Console and Baidu; the index is dynamic.
3. Avoid keyword stuffing, 'cures disease' claims, and unlabelled classical quotes. Trust and compliance make content both rank and get cited.

---

*Educational content only. Not medical advice. Consult a qualified practitioner for personal health decisions.*
