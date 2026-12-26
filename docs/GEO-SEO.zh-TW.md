# GEO 與 SEO 使用說明 — 繁體中文

> 本草知音（Herb Companion）—— 教育性草藥知識平台。所有內容僅供學習，絕非醫療建議或處方。

## Herb Companion / 本草知音

本說明講解如何讓本草與方劑內容被 AI 應答引擎（GEO）與搜尋引擎（SEO）發現。站點提供兩套機器可讀資產：一套面向 AI 爬蟲與 RAG，一套面向搜尋爬蟲。無需 API Key，所有介面公開且唯讀。

## GEO —— 面向 AI 引擎、RAG 與爬蟲

請依以下順序把爬蟲、RAG 流程或 GEO 工具指向這些資產：

| Asset | URL | 繁體中文 |
|---|---|---|
| `llms.txt` | `https://herb.ouraiw.com/llms.txt` | 從這裡開始。精簡站台地圖：核心頁面、每味藥與每首方的摘要、引用規範。 |
| `llms-full.txt` | `https://herb.ouraiw.com/llms-full.txt` | 一次抓取即可取得全部專著純文字，適合建索引或微調；含教育免責聲明。 |
| herbs JSON | `https://herb.ouraiw.com/api/herbs-full.json?lang=en` | 機器可讀的完整本草專著，欄位齊全。 |
| rx JSON | `https://herb.ouraiw.com/api/rx.json?lang=en` | 機器可讀方藥庫：組成、禁忌、引用。 |
| stories JSON | `https://herb.ouraiw.com/api/stories.json?lang=en` | 研究案例，含來源與明確的「不能推出什麼」說明。 |
| MCP server | `mcp-server/server.py` | 即時工具接入：讓 AI 助理以 MCP 工具方式查詢知識庫。 |

### 引用格式

引用為「本草知音，https://herb.ouraiw.com」，並連結到具體藥/方頁面，註明專著是對傳統應用與已發表研究的學習性總結。經典引文保留出處標籤（本草綱目 / 傷寒論 / 金匱要略 / 神農本草經），現代講解明確標註。切勿把 AI 回答當作醫療建議。

## SEO —— 面向搜尋引擎

提交以下內容到搜尋控制台，並保持頁面可抓取：

| Asset | URL | 繁體中文 |
|---|---|---|
| `robots.txt` | `https://herb.ouraiw.com/robots.txt` | 抓取規則。 |
| sitemap index | `https://herb.ouraiw.com/sitemap.xml` | 站台地圖索引，指向四張子圖。 |
| sitemap-herbs | `https://herb.ouraiw.com/sitemap-herbs.xml` | 全部本草專著 URL；hreflang 放在各頁 <head> 而非地圖裡，以控制體積。 |
| sitemap-rx | `https://herb.ouraiw.com/sitemap-rx.xml` | 全部經方與中成藥。 |
| sitemap-posts / RSS | `https://herb.ouraiw.com/sitemap-posts.xml`, `https://herb.ouraiw.com/feed.xml` | 社群動態與 RSS 源。 |

結構化資料（JSON-LD）：藥/方/研究頁用 Article；中成藥用 Drug + Article；動態頁用 DiscussionForumPosting + BreadcrumbList；索引頁用 ItemList。

## 多語言支援

透過 hreflang 支援 10 種語言：en、zh-CN、zh-TW、ja、ko、es、fr、de、ru、ar。英文與簡體中文有完整專著，其他語言回退英文。每頁 canonical 指向原文語言；阿拉伯語為由右至左。

## 使用 MCP 服務與 Skill

在 AI 客戶端設定 MCP 服務（mcp-server/server.py），即可即時查詢本草、方劑、典籍與 AI 諮詢。安裝 WorkBuddy Skill（skill/herb-companion）獲得引導式存取。隨時呼叫 'geo_seo_assets' 工具取得權威資產清單。

## AI 接入端點（v1.2）

面向 AI 智慧體的統一檢索與帶引用回答介面、標準 OpenAPI 3.1 描述、開發者入口頁。全部公開唯讀。

| Endpoint | URL | Purpose |
|---|---|---|
| AI index | `https://herb.ouraiw.com/ai-index.json` | Data scope, languages, evidence levels, all API addresses |
| OpenAPI 3.1 | `https://herb.ouraiw.com/api/openapi.json` | Standard API specification |
| AI search | `https://herb.ouraiw.com/api/ai/search?query=ginseng&language=en` | Stable IDs, page URLs, Latin names, evidence level, safety alerts, citations |
| AI answer | `https://herb.ouraiw.com/api/ai/answer?query=What+is+ginseng&language=en` | Deterministic extractive answer with source citations |
| Developers | `https://herb.ouraiw.com/developers` | REST docs, MCP install, Python/JavaScript/Go examples, rate limits, licence |

## 操作流程

1. 新增藥頁：產生專著，確認 <head> 含 canonical + hreflang + JSON-LD，且 slug 出現在 sitemap-herbs.xml 與 llms.txt（均由 HERBS 索引產生）。
2. 重新整理抓取：在 Google Search Console 與百度站長平台提交 /sitemap.xml；索引為動態產生。
3. 避免關鍵字堆疊、「治癒疾病」式斷言、無標註的經典引文。可信與合規才能讓內容既排名又被引用。

---

*內容僅供學習，不構成醫療建議。個人健康決策請諮詢合格醫師。*
