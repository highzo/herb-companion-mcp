# AI endpoints — copy-paste examples / AI 接入示例

All endpoints are public, read-only, CORS-enabled and need no API key.
`/api/ai/*` is rate-limited to 60 requests/hour/IP (anonymous), max 30 results per query.
Educational reference only — not medical advice.

## 1. Unified search / 统一检索

```bash
curl "https://herb.ouraiw.com/api/ai/search?query=What%20is%20ginseng&language=en&types=herbs,formulas,research&include_sources=true&limit=5"
```

Response shape:

```json
{
  "query": "What is ginseng",
  "language": "en",
  "types": ["herbs", "formulas", "research"],
  "count": 5,
  "results": [
    {
      "id": "herb:ginseng",
      "type": "herb",
      "name_zh": "人参",
      "name_en": "Ginseng",
      "latin": "Panax ginseng",
      "url": "https://herb.ouraiw.com/en/herbs/ginseng",
      "evidence": "med",
      "evidence_label": "Limited human / strong laboratory research",
      "safety": null,
      "source": { "site": "Herb Companion", "url": "...", "citation": "Herb Companion — Ginseng, ..." }
    }
  ],
  "data_scope": { "herbs_total": 1817, "formulary_total": 2708 }
}
```

## 2. Grounded answer with citations / 带引用回答

```bash
curl "https://herb.ouraiw.com/api/ai/answer?query=What%20is%20ginseng&language=en"
```

Returns `answer`, `citations[]` (each with `id`, `url`, `evidence`), `safety_notices[]` and `disclaimer`.
Deterministic extractive output — no LLM call, no hallucinated facts.

## 3. Python

```python
import urllib.parse, urllib.request, json

def ai_search(q, lang="en", limit=5):
    qs = urllib.parse.urlencode({"query": q, "language": lang, "limit": limit})
    with urllib.request.urlopen("https://herb.ouraiw.com/api/ai/search?" + qs, timeout=20) as r:
        return json.load(r)

for item in ai_search("ginseng")["results"]:
    print(item["id"], item["evidence"], item["url"])
```

## 4. JavaScript (Node 18+ / browser)

```js
const qs = new URLSearchParams({ query: "ginseng", language: "en", limit: "5" });
const data = await fetch("https://herb.ouraiw.com/api/ai/search?" + qs).then(r => r.json());
data.results.forEach(r => console.log(r.id, r.evidence, r.url));
```

## 5. Go

```go
q := url.Values{"query": {"ginseng"}, "language": {"en"}, "limit": {"5"}}
resp, err := http.Get("https://herb.ouraiw.com/api/ai/search?" + q.Encode())
if err != nil { log.Fatal(err) }
defer resp.Body.Close()
var data struct {
    Results []struct{ ID, URL, Evidence string } `json:"results"`
}
json.NewDecoder(resp.Body).Decode(&data)
```

## 6. Machine-readable index / 机器可读索引

- `GET /ai-index.json` — data scope, languages, evidence levels, all API addresses
- `GET /api/openapi.json` — OpenAPI 3.1 specification
- `GET /llms.txt` / `GET /llms-full.txt` — site navigation / full monographs
- Developer page: https://herb.ouraiw.com/developers
