# GEO 与 SEO 使用说明 — 简体中文

> 本草知音（Herb Companion）—— 教育性草药知识平台。所有内容仅用于学习，绝非医疗建议或处方。

## Herb Companion / 本草知音

本说明讲解如何让本草与方剂内容被 AI 应答引擎（GEO）和搜索引擎（SEO）发现。站点提供两套机器可读资产：一套面向 AI 爬虫与 RAG，一套面向搜索引擎爬虫。无需 API Key，所有接口公开且只读。

## GEO —— 面向 AI 引擎、RAG 与爬虫

请按以下顺序把爬虫、RAG 流程或 GEO 工具指向这些资产：

| Asset | URL | 简体中文 |
|---|---|---|
| `llms.txt` | `https://herb.ouraiw.com/llms.txt` | 从这里开始。精简站点地图：核心页面、每味药与每首方的摘要、引用规范。 |
| `llms-full.txt` | `https://herb.ouraiw.com/llms-full.txt` | 一次抓取即可获得全部专著纯文本，适合建索引或微调；含教育免责声明。 |
| herbs JSON | `https://herb.ouraiw.com/api/herbs-full.json?lang=en` | 机器可读的完整本草专著，字段齐全。 |
| rx JSON | `https://herb.ouraiw.com/api/rx.json?lang=en` | 机器可读方药库：组成、禁忌、引用。 |
| stories JSON | `https://herb.ouraiw.com/api/stories.json?lang=en` | 研究案例，含来源与明确的「不能推出什么」说明。 |
| MCP server | `mcp-server/server.py` | 实时工具接入：让 AI 助手以 MCP 工具方式查询知识库。 |

### 引用格式

引用为「本草知音，https://herb.ouraiw.com」，并链接到具体药/方页面，注明专著是对传统应用与已发表研究的学习性总结。经典引文保留出处标签（本草纲目 / 伤寒论 / 金匮要略 / 神农本草经），现代讲解明确标注。切勿把 AI 回答当作医疗建议。

## SEO —— 面向搜索引擎

提交以下内容到搜索控制台，并保持页面可抓取：

| Asset | URL | 简体中文 |
|---|---|---|
| `robots.txt` | `https://herb.ouraiw.com/robots.txt` | 抓取规则。 |
| sitemap index | `https://herb.ouraiw.com/sitemap.xml` | 站点地图索引，指向四张子图。 |
| sitemap-herbs | `https://herb.ouraiw.com/sitemap-herbs.xml` | 全部本草专著 URL；hreflang 放在各页 <head> 而非地图里，以控制体积。 |
| sitemap-rx | `https://herb.ouraiw.com/sitemap-rx.xml` | 全部经方与中成药。 |
| sitemap-posts / RSS | `https://herb.ouraiw.com/sitemap-posts.xml`, `https://herb.ouraiw.com/feed.xml` | 社区动态与 RSS 源。 |

结构化数据（JSON-LD）：药/方/研究页用 Article；中成药用 Drug + Article；动态页用 DiscussionForumPosting + BreadcrumbList；索引页用 ItemList。

## 多语言支持

通过 hreflang 支持 10 种语言：en、zh-CN、zh-TW、ja、ko、es、fr、de、ru、ar。英文与简体中文有完整专著，其他语言回退英文。每页 canonical 指向原文语言；阿拉伯语为从右到左。

## 使用 MCP 服务与 Skill

在 AI 客户端配置 MCP 服务（mcp-server/server.py），即可实时查询本草、方剂、典籍与 AI 咨询。安装 WorkBuddy Skill（skill/herb-companion）获得引导式访问。随时调用 'geo_seo_assets' 工具获取权威资产清单。

## AI 接入端点（v1.2）

面向 AI 智能体的统一检索与带引用回答接口、标准 OpenAPI 3.1 描述、开发者入口页。全部公开只读。

| Endpoint | URL | Purpose |
|---|---|---|
| AI index | `https://herb.ouraiw.com/ai-index.json` | Data scope, languages, evidence levels, all API addresses |
| OpenAPI 3.1 | `https://herb.ouraiw.com/api/openapi.json` | Standard API specification |
| AI search | `https://herb.ouraiw.com/api/ai/search?query=ginseng&language=en` | Stable IDs, page URLs, Latin names, evidence level, safety alerts, citations |
| AI answer | `https://herb.ouraiw.com/api/ai/answer?query=What+is+ginseng&language=en` | Deterministic extractive answer with source citations |
| Developers | `https://herb.ouraiw.com/developers` | REST docs, MCP install, Python/JavaScript/Go examples, rate limits, licence |

## 操作流程

1. 新增药页：生成专著，确认 <head> 含 canonical + hreflang + JSON-LD，且 slug 出现在 sitemap-herbs.xml 与 llms.txt（均由 HERBS 索引生成）。
2. 刷新抓取：在 Google Search Console 与百度站长平台提交 /sitemap.xml；索引为动态生成。
3. 避免关键词堆砌、「治愈疾病」式断言、无标注的经典引文。可信与合规才能让内容既排名又被引用。

---

*内容仅用于学习，不构成医疗建议。个人健康决策请咨询合格医师。*
