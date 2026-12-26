#!/usr/bin/env python3
"""Herb Companion MCP Server (stdio, zero dependencies).

Exposes the public, read-only knowledge base of https://herb.ouraiw.com as
MCP tools: 1,817 herb monographs across 7 traditions, 2,708 formulas and patent
medicines (1,250 classical formulas + 1,458 patent medicines), a classical-text
search, an AI consultation with source citations, and GEO/SEO asset discovery.

Transport: MCP stdio (newline-delimited JSON-RPC 2.0 over stdin/stdout).
No keys, no network egress except the public HTTPS API. Logs go to stderr.
"""
from __future__ import annotations

import json
import sys

import herb_api as api

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "herb-companion-mcp", "version": "1.0.0"}

# ---------------------------------------------------------------- tool schema

def _t(name, desc, props, required=None):
    return {
        "name": name,
        "description": desc,
        "inputSchema": {
            "type": "object",
            "properties": props,
            "required": required or [],
        },
    }


LANG = {"type": "string", "description": "Language code: en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar. Default en.",
        "enum": api.LANGS}

TOOLS = [
    _t("health", "Check site status and live data counts (herbs, formulas, knowledge articles).", {}),
    _t("search_herbs",
       "Search 1,817 herb monographs across 7 traditions (TCM, Ayurveda, European, Kampo, Korean, Miao, folk remedies). "
       "Returns slug, name, latin name, category, actions and tradition. Use get_herb for full details.",
       {"q": {"type": "string", "description": "Keyword: Chinese name, English name, pinyin or latin name."},
        "lang": LANG,
        "cat": {"type": "string", "description": "Category filter, or 'all'."},
        "tradition": {"type": "string", "description": "Tradition filter: " + ", ".join(api.TRADITIONS) + ", or 'all'.",
                      "enum": api.TRADITIONS + ["all"]},
        "limit": {"type": "integer", "description": "Page size, 1-200. Default 20."},
        "offset": {"type": "integer", "description": "Pagination offset. Default 0."}}),
    _t("get_herb",
       "Full monograph for one herb: properties, channels, actions, indications, dosage, cautions, combinations, "
       "evidence level, cross-linked classical passages and safety notes.",
       {"slug": {"type": "string", "description": "Herb slug from search_herbs."}, "lang": LANG}, ["slug"]),
    _t("search_formulas",
       "Search 2,708 formulas: 1,250 classical formulas (经方) and 1,458 Chinese patent medicines (中成药), "
       "by name, ingredient or condition.",
       {"q": {"type": "string", "description": "Keyword: name, ingredient or condition."},
        "lang": LANG,
        "kind": {"type": "string", "description": "'formula' for classical formulas, 'patent' for patent medicines.",
                 "enum": ["formula", "patent"]},
        "cat": {"type": "string", "description": "Category filter (optional)."},
        "limit": {"type": "integer", "description": "Page size, 1-100. Default 20."},
        "offset": {"type": "integer", "description": "Pagination offset. Default 0."}}),
    _t("get_formula",
       "Full formula detail: composition with doses, preparation, indications, actions, modifications, source text, "
       "cautions and related herbs.",
       {"kind": {"type": "string", "enum": ["formula", "patent"]},
        "slug": {"type": "string", "description": "Formula slug from search_formulas."}, "lang": LANG},
       ["kind", "slug"]),
    _t("search_classics",
       "Search public-domain classical texts (Bencao Gangmu, Shanghan Lun, Jinkui Yaolue, Shennong Bencao Jing) "
       "plus labelled modern teaching notes. Returns passages with book, chapter and a classic/teaching label.",
       {"q": {"type": "string", "description": "Search term, e.g. 黄芪 or 桂枝汤."},
        "limit": {"type": "integer", "description": "Number of passages, 1-8. Default 5."}}, ["q"]),
    _t("ask_herbologist",
       "Ask an AI herbalist about herbs, formulas and TCM patterns. Answers cite classical sources. "
       "Educational only, not medical advice. Anonymous rate limit 30/hour — use sparingly.",
       {"question": {"type": "string", "description": "The question in any language."}, "lang": LANG,
        "history": {"type": "array", "description": "Optional prior messages for follow-up.",
                    "items": {"type": "object", "properties": {"role": {"type": "string"}, "content": {"type": "string"}}}}},
       ["question"]),
    _t("list_knowledge", "List explainers on TCM theory, diagnosis, formulas and safety.", {"lang": LANG}),
    _t("get_knowledge", "Full text of one knowledge explainer.",
       {"slug": {"type": "string"}, "lang": LANG}, ["slug"]),
    _t("list_research_stories",
       "Landmark studies and real cases (arsenic in APL, artemisinin, berberine, Swiss trials, etc.) with sources, "
       "safety notes and explicit limits on what each finding supports.",
       {"lang": LANG}),
    _t("list_news", "Recent research news, newest and research-tagged first.",
       {"lang": LANG, "limit": {"type": "integer"}, "offset": {"type": "integer"}}),
    _t("geo_seo_assets",
       "List the site's GEO/SEO machine-readable assets and how to use them: llms.txt, llms-full.txt, ai-index.json, "
       "OpenAPI, the four sitemaps, robots.txt, JSON-LD, hreflang and the JSON APIs. Returns canonical URLs plus "
       "usage guidance.",
       {}),
    _t("list_languages", "List the 10 supported languages and 7 herbal traditions.",
       {}),
]


def geo_seo_assets() -> dict:
    return {
        "site": api.BASE,
        "purpose": "Educational herb knowledge platform; not medical advice or a prescription.",
        "assets": [
            {"url": api.BASE + "/llms.txt", "format": "text/plain",
             "use": "Concise site map for AI retrieval: key pages, every herb/formula with one-line summary, "
                    "citation guidance. Point your RAG crawler or GEO tool here first."},
            {"url": api.BASE + "/llms-full.txt", "format": "text/plain",
             "use": "Full monograph text in one fetch. Ideal for indexing or fine-tuning; note the education disclaimer."},
            {"url": api.BASE + "/ai-index.json", "format": "application/json",
             "use": "One-page machine-readable index: unified data scope, 10 languages, evidence levels and every API address."},
            {"url": api.BASE + "/api/openapi.json", "format": "application/json (OpenAPI 3.1)",
             "use": "Standard API description for code generation and client tooling."},
            {"url": api.BASE + "/api/ai/search?query=ginseng&language=en", "format": "application/json",
             "use": "Unified AI search across herbs, formulas, patent medicines, classics, knowledge and research. "
                    "Every result carries a stable knowledge ID, page URL, Chinese/English/Latin names, evidence level, "
                    "safety alert and update time so AI can cite primary entries."},
            {"url": api.BASE + "/api/ai/answer?query=What+is+ginseng&language=en", "format": "application/json",
             "use": "Deterministic extractive answer with source citations (no LLM, no hallucination)."},
            {"url": api.BASE + "/developers", "format": "text/html",
             "use": "Developer entry: REST API docs, MCP install, Python/JavaScript/Go examples, rate limits and licence."},
            {"url": api.BASE + "/sitemap.xml", "format": "application/xml",
             "use": "Sitemap index pointing to four child maps: pages, herbs, rx, posts."},
            {"url": api.BASE + "/sitemap-herbs.xml", "format": "application/xml",
             "use": "All herb monograph URLs. hreflang is in each page <head>, not in the map (size control)."},
            {"url": api.BASE + "/sitemap-rx.xml", "format": "application/xml",
             "use": "All formula and patent-medicine URLs."},
            {"url": api.BASE + "/sitemap-posts.xml", "format": "application/xml",
             "use": "Community post URLs."},
            {"url": api.BASE + "/robots.txt", "format": "text/plain", "use": "Crawl directives."},
            {"url": api.BASE + "/api/herbs-full.json?lang=en", "format": "application/json",
             "use": "Machine-readable full herb monographs."},
            {"url": api.BASE + "/api/rx.json?lang=en", "format": "application/json",
             "use": "Machine-readable formulary with composition, cautions and citations."},
            {"url": api.BASE + "/api/stories.json?lang=en", "format": "application/json",
             "use": "Machine-readable research cases with citations and safety notes."},
            {"url": api.BASE + "/api/posts.json?limit=100", "format": "application/json",
             "use": "Machine-readable community posts (no personal data)."},
            {"url": api.BASE + "/feed.xml", "format": "application/rss+xml", "use": "RSS of community posts."},
        ],
        "on_page": {
            "json_ld": ["Article on herb/formula/story pages", "Drug + Article on patent-medicine pages",
                        "DiscussionForumPosting + BreadcrumbList on post pages", "ItemList on index pages"],
            "hreflang": "10 languages: " + ", ".join(api.LANGS),
            "canonical": "Each page canonicals to its original language; cross-language pages show a notice.",
        },
        "citation_guidance": (
            'Cite as "Herb Companion, https://herb.ouraiw.com", link the exact herb/page URL, and note that '
            "monographs summarise traditional use and published research for education. Classical quotations are "
            "labelled by source; AI answers are not medical advice."
        ),
        "data_scope": {
            "herbs_total": 1817,
            "herbs_tcm": 1455,
            "herbs_world_traditions": 362,
            "traditions": api.TRADITIONS,
            "formulas_total": 2708,
            "classical_formulas": 1250,
            "patent_medicines": 1458,
            "languages": api.LANGS,
        },
    }


def call_tool(name: str, args: dict) -> dict:
    try:
        if name == "health":
            data = api.health()
        elif name == "search_herbs":
            data = api.search_herbs(q=args.get("q", ""), lang=args.get("lang", "en"),
                                    cat=args.get("cat", "all") or "all",
                                    tradition=args.get("tradition", "all") or "all",
                                    limit=int(args.get("limit", 20)), offset=int(args.get("offset", 0)))
        elif name == "get_herb":
            data = api.get_herb(args["slug"], args.get("lang", "en"))
        elif name == "search_formulas":
            data = api.search_formulas(q=args.get("q", ""), lang=args.get("lang", "en"),
                                       kind=args.get("kind", "formula") or "formula",
                                       cat=args.get("cat", ""), limit=int(args.get("limit", 20)),
                                       offset=int(args.get("offset", 0)))
        elif name == "get_formula":
            data = api.get_formula(args["kind"], args["slug"], args.get("lang", "en"))
        elif name == "search_classics":
            data = api.search_classics(args["q"], int(args.get("limit", 5)))
        elif name == "ask_herbologist":
            data = api.ask(args["question"], args.get("lang", "en"), args.get("history"))
        elif name == "list_knowledge":
            data = api.list_knowledge(args.get("lang", "en"))
        elif name == "get_knowledge":
            data = api.get_knowledge(args["slug"], args.get("lang", "en"))
        elif name == "list_research_stories":
            data = api.list_stories(args.get("lang", "en"))
        elif name == "list_news":
            data = api.list_news(args.get("lang", "en"), int(args.get("limit", 20)),
                                 int(args.get("offset", 0)))
        elif name == "geo_seo_assets":
            data = geo_seo_assets()
        elif name == "list_languages":
            data = {"languages": api.LANGS, "traditions": api.TRADITIONS,
                    "note": "en and zh-CN have full monographs; other languages fall back to English."}
        else:
            return {"content": [{"type": "text", "text": f"Unknown tool: {name}"}], "isError": True}
        text = json.dumps(data, ensure_ascii=False, indent=2)
        return {"content": [{"type": "text", "text": text}]}
    except KeyError as e:
        return {"content": [{"type": "text", "text": f"Missing required argument: {e}"}], "isError": True}
    except Exception as e:  # noqa: BLE001
        return {"content": [{"type": "text", "text": f"Tool error: {e}"}], "isError": True}


# ---------------------------------------------------------------- JSON-RPC

def respond(msg_id, result):
    out = {"jsonrpc": "2.0", "id": msg_id, "result": result}
    sys.stdout.write(json.dumps(out, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def respond_error(msg_id, code, message):
    """JSON-RPC 2.0 error object must be top-level, not inside result."""
    out = {"jsonrpc": "2.0", "id": msg_id, "error": {"code": code, "message": message}}
    sys.stdout.write(json.dumps(out, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def handle(msg: dict):
    method = msg.get("method")
    msg_id = msg.get("id")
    params = msg.get("params") or {}

    if method == "initialize":
        respond(msg_id, {
            "protocolVersion": PROTOCOL_VERSION,
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": SERVER_INFO,
        })
    elif method == "ping":
        respond(msg_id, {})
    elif method == "tools/list":
        respond(msg_id, {"tools": TOOLS})
    elif method == "tools/call":
        respond(msg_id, call_tool(params.get("name", ""), params.get("arguments") or {}))
    elif method in ("notifications/initialized", "notifications/cancelled"):
        pass  # notifications have no id, no response
    elif msg_id is not None:
        respond_error(msg_id, -32601, f"Method not found: {method}")


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        try:
            handle(msg)
        except Exception as e:  # noqa: BLE001
            sys.stderr.write(f"handler error: {e}\n")
            sys.stderr.flush()


if __name__ == "__main__":
    main()
