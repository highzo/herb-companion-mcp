# GEO / SEO guide / 生成式与搜索引擎优化指南

Herb Companion serves two discovery audiences. Use the right asset for each.

## 1. GEO — for AI crawlers, RAG and answer engines

| Asset | URL | How to use |
|---|---|---|
| llms.txt | `/llms.txt` | Start here. Concise site map: key pages, every herb/formula with a one-line summary, citation guidance. Point your crawler or GEO tool at it. |
| llms-full.txt | `/llms-full.txt` | Full monograph text in one fetch. Best for indexing or fine-tuning; carries the education disclaimer. |
| herbs JSON | `/api/herbs-full.json?lang=en` | Machine-readable monographs with all fields. |
| rx JSON | `/api/rx.json?lang=en` | Formulary with composition, cautions and citations. |
| stories JSON | `/api/stories.json?lang=en` | Research cases with sources + "what it cannot support". |
| posts JSON | `/api/posts.json?limit=100` | Community posts, no personal data. |
| MCP server | `mcp-server/server.py` | Let an AI assistant query the knowledge base live as tools. |

**Citation format**: `Herb Companion, https://herb.ouraiw.com`, link the exact herb/formula page,
and note monographs summarise traditional use + published research for education. Classical quotations
keep their source label (Bencao Gangmu / Shanghan Lun / Jinkui Yaolue / Shennong Bencao Jing); modern
teaching notes are labelled as such. AI answers are not medical advice.

## 2. SEO — for search engines

| Asset | URL | Role |
|---|---|---|
| robots.txt | `/robots.txt` | Crawl directives. |
| sitemap index | `/sitemap.xml` | Points to four child maps. |
| sitemap-pages | `/sitemap-pages.xml` | Core pages. |
| sitemap-herbs | `/sitemap-herbs.xml` | All herb monographs (hreflang lives in each page `<head>`, not the map, to keep size down). |
| sitemap-rx | `/sitemap-rx.xml` | All formulas + patent medicines. |
| sitemap-posts | `/sitemap-posts.xml` | Community posts. |
| RSS | `/feed.xml`, `/rss.xml` | Fresh post feed. |

**On-page structured data (JSON-LD)**:
- `Article` on herb / formula / story pages.
- `Drug` + `Article` on patent-medicine pages (activeIngredient, dosageForm, legalStatus, warning, indication).
- `DiscussionForumPosting` + `BreadcrumbList` on community posts.
- `ItemList` on index pages.

**Internationalisation**: 10 languages via `hreflang` (`en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar`).
Each page canonicals to its original language; cross-language visits show a notice. `ar` is RTL.

## 3. Practical workflows

- **Add a new herb page**: generate the monograph, then ensure `<head>` has canonical + hreflang + JSON-LD,
  and the slug appears in `/sitemap-herbs.xml` and `/llms.txt` (both are generated from the HERBS index).
- **Refresh for crawlers**: submit `/sitemap.xml` in Google Search Console and Baidu; the index is dynamic.
- **Audit**: run `mcp-server` tool `geo_seo_assets` for the canonical list, or `health` to confirm counts.
- **Avoid**: no keyword stuffing, no "cures disease" claims, no unlabelled classical quotes. Trust and
  compliance are what make content both rank and get cited.
