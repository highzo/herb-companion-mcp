---
name: herb-companion
description: Access the Herb Companion (本草知音) public knowledge base — 1,817 herb monographs across 7 medicine traditions (TCM, Ayurveda, European, Kampo, Korean, Miao, folk remedies), 2,708 formulas and patent medicines (1,250 classical formulas + 1,458 patent medicines), a public-domain classical-text search, an AI herbalist with source citations, and a unified AI search/answer API with citations. Also provides GEO/SEO asset guidance for AI crawlers and search engines. Use when the user asks about a herb (properties, dosage, indications, safety), a formula, a TCM pattern or symptom, classical text passages, or how to make herb/medical content discoverable to AI and search engines. All content is educational, never medical advice.
agent_created: true
version: 1.1.0
---

# Herb Companion / 本草知音

## Overview / 概述

Herb Companion is a multilingual (10-language) educational herb knowledge platform at
`https://herb.ouraiw.com`. This skill gives you two ways to reach its **read-only public API**:

1. **MCP tools** (preferred) — if the `herb-companion` MCP server is configured, call its tools directly
   (`search_herbs`, `get_herb`, `search_formulas`, `get_formula`, `search_classics`, `ask_herbologist`,
   `geo_seo_assets`, …).
2. **Python script** (fallback) — run `scripts/herb_api.py <function> [args...]` with only the standard library.

No API key is needed. Only public HTTPS endpoints are used. `/api/ai/chat` is anonymous-rate-limited
to 30 requests/hour/IP, so use it sparingly and prefer the structured endpoints for lookups.

## Safety rules (MANDATORY) / 安全红线（必须遵守）

- All output is **educational**, never a diagnosis, prescription, or dosing instruction for a real person.
- Always surface the source's **evidence level** and **cautions**; do not upgrade "traditional use" to "clinically proven".
- For toxic or banned substances (e.g. 附子, 马钱子, 朱砂, 雄黄, 关木通, 犀角, 虎骨), the platform's
  deterministic safety notes override any model-written text. Never soften those warnings.
- Classical quotations must keep their source label (本草纲目 / 伤寒论 / 金匮要略 / 神农本草经 / 讲解).
- If asked for personal medical advice, decline and point to a qualified practitioner.

## When to use / 何时使用

- "What is 黄芪 / Astragalus used for?" → `search_herbs` then `get_herb`.
- "Which herbs for insomnia across traditions?" → `search_herbs` with keywords, note tradition field.
- "Show the original text of 桂枝汤" → `search_formulas` then `get_formula`; or `search_classics`.
- "Verify this herb citation" → `search_classics` with the herb name.
- "How do I get my herb content indexed by ChatGPT / Google?" → `geo_seo_assets` + `references/geo-seo.md`.

## Workflow / 工作流

### 1. Identify intent
- Herb lookup → structured API. Formula lookup → structured API.
- Open-ended TCM question → `ask_herbologist` (cites sources), then verify key claims with `search_classics`.
- Discoverability / GEO / SEO → `geo_seo_assets` tool and the multi-language docs in the repository `docs/`.

### 2. Choose language
Pass `lang` from: `en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar`. Full monographs exist in `en` and
`zh-CN`; other languages fall back to English content. Default `en`.

### 3. Call the API
With MCP tools, call them directly. Without MCP, use the script:

```bash
python scripts/herb_api.py search_herbs 黄芪 zh-CN all all 5 0
python scripts/herb_api.py get_herb astragalus zh-CN
python scripts/herb_api.py search_formulas 桂枝汤 zh-CN formula "" 5 0
python scripts/herb_api.py search_classics 桂枝汤 5
python scripts/herb_api.py ask "黄芪和桂枝汤有什么区别" zh-CN
python scripts/herb_api.py geo_seo_assets   # via server.py tool, see references
```

Script functions mirror the MCP tools; see `references/api.md` for exact signatures and return fields.

### 4. Answer faithfully
- Quote the returned `actions`, `indications`, `cautions`, `evidence` fields; keep the tradition label.
- For formulas, preserve composition and doses **as recorded** and state they are historical, not instructions.
- Add the educational disclaimer. Cite the page URL: `https://herb.ouraiw.com/{lang}/herbs/{slug}`.

## GEO / SEO tasks / 生成式与搜索引擎优化

When the user asks how to make content discoverable to AI engines (GEO) or search engines (SEO):

1. Call `geo_seo_assets` (or read `references/geo-seo.md`) for the canonical asset list.
2. Explain the two audiences: **llms.txt / llms-full.txt + JSON APIs** for AI crawlers and RAG;
   **sitemaps + robots.txt + JSON-LD + hreflang + canonical** for search engines.
3. Provide the ready-to-use multi-language docs from `docs/` (zh-CN, en, ja, ko, es, fr, de, ru, ar).
4. Stress the citation format and the "educational, not medical advice" framing, which improves trust
   and avoids misattribution.

## Bundled resources / 附带资源

- `scripts/herb_api.py` — zero-dependency API client (functions mirror MCP tools).
- `references/api.md` — full API contract: endpoints, params, return fields, rate limits.
- `references/geo-seo.md` — GEO/SEO asset guide and citation rules.
- `references/traditions.md` — the 7 traditions and how each describes herbs (avoid forcing TCM terms).
