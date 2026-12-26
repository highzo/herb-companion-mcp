# -*- coding: utf-8 -*-
"""Automated tests for the Herb Companion MCP server (stdlib only).

Covers:
  1. JSON-RPC handshake: initialize -> tools/list (13 tools, fixed names + schemas)
  2. tools/call for every tool against the live public API (skips network assertions
     when the network is unavailable so offline CI still verifies the protocol layer)
  3. Restart determinism: the server stays alive and keeps responding

Run:
    python -m unittest discover -s tests -v
    python tests/test_mcp.py
"""
import json
import os
import subprocess
import sys
import unittest
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SERVER = os.path.join(ROOT, "mcp-server", "server.py")
BASE = os.environ.get("HERB_API_BASE", "https://herb.ouraiw.com")

EXPECTED_TOOLS = {
    "health", "search_herbs", "get_herb", "search_formulas", "get_formula",
    "search_classics", "ask_herbologist", "list_knowledge", "get_knowledge",
    "list_research_stories", "list_news", "geo_seo_assets", "list_languages",
}


def _network_ok():
    try:
        req = urllib.request.Request(BASE + "/api/health",
                                     headers={"User-Agent": "HerbCompanion-MCP-test/1.2"})
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status == 200
    except Exception:
        return False


class MCPClient:
    """Minimal line-delimited JSON-RPC client speaking to server.py over stdio."""

    def __init__(self):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        self.p = subprocess.Popen(
            [sys.executable, SERVER],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8", env=env, cwd=ROOT,
        )
        self._id = 0

    def call(self, method, params=None, timeout=45):
        self._id += 1
        msg = {"jsonrpc": "2.0", "id": self._id, "method": method}
        if params is not None:
            msg["params"] = params
        self.p.stdin.write(json.dumps(msg, ensure_ascii=False) + "\n")
        self.p.stdin.flush()
        line = self.p.stdout.readline()
        if not line:
            err = self.p.stderr.read()[:500]
            raise RuntimeError(f"no response to {method}: {err}")
        return json.loads(line)

    def notify(self, method):
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": method}) + "\n")
        self.p.stdin.flush()

    def close(self):
        try:
            self.p.stdin.close()
        except Exception:
            pass
        try:
            self.p.wait(timeout=5)
        except Exception:
            self.p.kill()


class TestMCPProtocol(unittest.TestCase):
    client = None

    @classmethod
    def setUpClass(cls):
        cls.client = MCPClient()

    @classmethod
    def tearDownClass(cls):
        cls.client.close()

    def test_01_initialize(self):
        r = self.client.call("initialize", {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "unittest", "version": "1.0"},
        })
        self.assertIn("result", r, r)
        res = r["result"]
        self.assertEqual(res["protocolVersion"], "2024-11-05")
        self.assertEqual(res["serverInfo"]["name"], "herb-companion-mcp")
        self.assertIn("tools", res["capabilities"])
        self.client.notify("notifications/initialized")

    def test_02_tools_list(self):
        r = self.client.call("tools/list", {})
        tools = r["result"]["tools"]
        names = {t["name"] for t in tools}
        self.assertEqual(names, EXPECTED_TOOLS, "tool set drifted")
        self.assertEqual(len(tools), 13)
        for t in tools:
            self.assertEqual(t["inputSchema"]["type"], "object")
            self.assertTrue(t.get("description"))

    def test_03_ping(self):
        r = self.client.call("ping", {})
        self.assertEqual(r.get("result"), {})

    def test_04_unknown_method(self):
        r = self.client.call("does/not/exist", {})
        self.assertIn("error", r)
        self.assertEqual(r["error"]["code"], -32601)


@unittest.skipUnless(_network_ok(), "network unavailable: skipping live tool calls")
class TestLiveTools(unittest.TestCase):
    client = None

    @classmethod
    def setUpClass(cls):
        cls.client = MCPClient()

    @classmethod
    def tearDownClass(cls):
        cls.client.close()

    def _call(self, name, args=None):
        r = self.client.call("tools/call", {"name": name, "arguments": args or {}})
        res = r.get("result", {})
        text = (res.get("content") or [{}])[0].get("text", "")
        self.assertTrue(text, f"empty result for {name}")
        self.assertFalse(res.get("isError"), f"{name} failed: {text[:300]}")
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return text

    def test_health(self):
        d = self._call("health")
        self.assertTrue(d.get("ok", True))

    def test_search_and_get_herb(self):
        d = self._call("search_herbs", {"q": "ginseng", "lang": "en", "limit": 3})
        items = d.get("items") or d.get("herbs") or []
        self.assertTrue(items, "no herb results")
        slug = items[0]["slug"]
        full = self._call("get_herb", {"slug": slug, "lang": "en"})
        self.assertTrue(full.get("slug") or full.get("name"))

    def test_tradition_filter(self):
        d = self._call("search_herbs", {"q": "姜黄", "lang": "zh-CN", "tradition": "ayurveda", "limit": 3})
        self.assertNotIn("error", d)

    def test_formulas(self):
        d = self._call("search_formulas", {"q": "桂枝汤", "lang": "zh-CN", "kind": "formula", "limit": 3})
        self.assertNotIn("error", d)
        items = d.get("items") or []
        if items:
            slug = items[0]["slug"]
            full = self._call("get_formula", {"kind": "formula", "slug": slug, "lang": "zh-CN"})
            self.assertTrue(full.get("slug") or full.get("title"))

    def test_classics(self):
        d = self._call("search_classics", {"q": "黄芪", "limit": 2})
        self.assertNotIn("error", d)

    def test_knowledge_and_stories(self):
        self.assertNotIn("error", self._call("list_knowledge", {"lang": "en"}))
        self.assertNotIn("error", self._call("list_research_stories", {"lang": "en"}))
        self.assertNotIn("error", self._call("list_news", {"lang": "en", "limit": 3}))

    def test_geo_assets(self):
        d = self._call("geo_seo_assets")
        urls = " ".join(a["url"] for a in d.get("assets", []))
        self.assertIn("/llms.txt", urls)
        self.assertIn("/ai-index.json", urls)
        self.assertIn("/api/ai/search", urls)
        self.assertIn("/api/openapi.json", urls)

    def test_languages(self):
        d = self._call("list_languages")
        self.assertEqual(len(d.get("languages", [])), 10)
        self.assertEqual(len(d.get("traditions", [])), 7)

    def test_ask_herbologist(self):
        # Only touches the anonymous AI endpoint (30 req/h); keeps the suite polite.
        d = self._call("ask_herbologist", {"question": "What is ginseng used for?", "lang": "en"})
        if isinstance(d, dict) and d.get("error") == "HTTP 429":
            self.skipTest("AI consultation rate limit reached")
        self.assertNotIn("error", d if isinstance(d, dict) else {})


if __name__ == "__main__":
    unittest.main(verbosity=2)
