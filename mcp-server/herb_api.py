"""Herb Companion public API client.

Standard library only. All calls go to the read-only public endpoints of
https://herb.ouraiw.com. No credentials, no server access, no personal data.
"""
from __future__ import annotations

import json
import urllib.parse
import urllib.request
import urllib.error

BASE = "https://herb.ouraiw.com"
UA = "HerbCompanion-MCP/1.0 (+https://herb.ouraiw.com)"
TIMEOUT = 30

LANGS = ["en", "zh-CN", "zh-TW", "ja", "ko", "es", "fr", "de", "ru", "ar"]
TRADITIONS = ["tcm", "ayurveda", "european", "kampo", "korean", "miao", "folk"]


def _get(path: str, params: dict | None = None) -> dict:
    url = BASE + path
    if params:
        clean = {k: v for k, v in params.items() if v is not None and v != ""}
        if clean:
            url += "?" + urllib.parse.urlencode(clean)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {"error": f"HTTP {e.code}", "detail": e.read().decode("utf-8", "ignore")[:300]}
    except Exception as e:  # noqa: BLE001
        return {"error": "request_failed", "detail": str(e)[:300]}


def _post(path: str, payload: dict) -> dict:
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode("utf-8"),
        headers={"User-Agent": UA, "Accept": "application/json", "Content-Type": "application/json",
                 "Origin": BASE},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return {"error": f"HTTP {e.code}", "detail": e.read().decode("utf-8", "ignore")[:300]}
    except Exception as e:  # noqa: BLE001
        return {"error": "request_failed", "detail": str(e)[:300]}


def health() -> dict:
    return _get("/api/health")


def search_herbs(q="", lang="en", cat="all", tradition="all", limit=20, offset=0) -> dict:
    return _get("/api/herbs", {"q": q, "lang": lang, "cat": cat, "trad": tradition,
                               "limit": limit, "offset": offset})


def get_herb(slug: str, lang="en") -> dict:
    return _get("/api/herbs/" + urllib.parse.quote(slug, safe=""), {"lang": lang})


def search_formulas(q="", lang="en", kind="formula", cat="", limit=20, offset=0) -> dict:
    return _get("/api/rx", {"q": q, "lang": lang, "kind": kind, "cat": cat,
                            "limit": limit, "offset": offset})


def get_formula(kind: str, slug: str, lang="en") -> dict:
    return _get("/api/rx/" + urllib.parse.quote(kind, safe="") + "/" + urllib.parse.quote(slug, safe=""),
                {"lang": lang})


def search_classics(q: str, limit=5) -> dict:
    return _get("/api/classics", {"q": q, "limit": limit})


def list_knowledge(lang="en") -> dict:
    return _get("/api/knowledge", {"lang": lang})


def get_knowledge(slug: str, lang="en") -> dict:
    return _get("/api/knowledge/" + urllib.parse.quote(slug, safe=""), {"lang": lang})


def list_news(lang="en", limit=20, offset=0) -> dict:
    return _get("/api/news", {"lang": lang, "limit": limit, "offset": offset})


def list_stories(lang="en") -> dict:
    return _get("/api/stories.json", {"lang": lang})


def ask(question: str, lang="en", history=None) -> dict:
    """Non-streaming AI consultation with classical-source citations.
    Anonymous rate limit is 30 requests/hour/IP — use sparingly.
    """
    messages = []
    for h in (history or []):
        if h.get("role") in ("user", "assistant") and h.get("content"):
            messages.append({"role": h["role"], "content": str(h["content"])[:4000]})
    messages.append({"role": "user", "content": question[:4000]})
    return _post("/api/ai/chat", {"lang": lang, "messages": messages, "stream": False})


def i18n(lang="en") -> dict:
    return _get("/api/i18n", {"lang": lang})


def ai_search(query: str, lang="en", types="herbs,formulas,research", limit=12) -> dict:
    """Unified AI search with stable IDs, page URLs, evidence levels and safety alerts."""
    return _get("/api/ai/search", {"query": query, "language": lang, "types": types,
                                   "include_sources": "true", "limit": limit})


def ai_answer(query: str, lang="en") -> dict:
    """Grounded extractive answer with source citations. No LLM involved."""
    return _get("/api/ai/answer", {"query": query, "language": lang})


if __name__ == "__main__":
    import sys
    fn = sys.argv[1] if len(sys.argv) > 1 else "health"
    print(json.dumps(globals()[fn](*sys.argv[2:]), ensure_ascii=False, indent=2))
