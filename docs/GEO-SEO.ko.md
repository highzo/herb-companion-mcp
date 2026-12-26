# GEO & SEO 사용 가이드 — 한국어

> 본초지음(Herb Companion) — 교육용 허브 지식 플랫폼. 모든 내용은 학습용이며 의료 조언이나 처방이 아닙니다.

## Herb Companion / 本草知音

이 가이드는 허브와 처방 콘텐츠를 AI 응답 엔진(GEO)과 검색 엔진(SEO)이 발견할 수 있도록 하는 방법을 설명합니다. 사이트는 AI 크롤러/RAG용과 검색 크롤러용, 두 세트의 기계 판독 가능 자산을 제공합니다. API 키는 필요 없으며 모든 엔드포인트는 공개 읽기 전용입니다.

## GEO —— AI 엔진, RAG, 크롤러용

다음 순서로 크롤러, RAG 파이프라인, GEO 도구를 these 자산에 연결하세요:

| Asset | URL | 한국어 |
|---|---|---|
| `llms.txt` | `https://herb.ouraiw.com/llms.txt` | 여기서 시작. 간결한 사이트 맵: 핵심 페이지, 모든 허브·처방의 한 줄 요약, 인용 가이드. |
| `llms-full.txt` | `https://herb.ouraiw.com/llms-full.txt` | 한 번의 가져오기로 전체 모노그래프 원문. 인덱싱이나 파인튜닝에 적합하며 교육 면책 조항 포함. |
| herbs JSON | `https://herb.ouraiw.com/api/herbs-full.json?lang=en` | 모든 필드를 갖춘 기계 판독 가능한 허브 모노그래프. |
| rx JSON | `https://herb.ouraiw.com/api/rx.json?lang=en` | 기계 판독 가능한 처방집: 구성, 주의사항, 인용. |
| stories JSON | `https://herb.ouraiw.com/api/stories.json?lang=en` | 연구 사례: 출처와 '무엇을 뒷받침하지 않는가'에 대한 명시. |
| MCP server | `mcp-server/server.py` | 실시간 도구 연동: AI 어시스턴트가 MCP 도구로 지식 베이스를 조회. |

### 인용 형식

"Herb Companion, https://herb.ouraiw.com"으로 인용하고 해당 허브/처방 페이지로 링크하며, 모노그래프는 교육을 위해 전통적 사용과 발표된 연구를 요약한 것임을 밝히세요. 고전 인용은 출처 라벨(본초강목/상한론/금궤요략/신농본초경)을 유지하고 현대 해설은 별도 표기합니다. AI 답변을 의료 조언으로 제시하지 마세요.

## SEO —— 검색 엔진용

다음을 검색 콘솔에 제출하고 페이지가 크롤 가능하도록 유지하세요:

| Asset | URL | 한국어 |
|---|---|---|
| `robots.txt` | `https://herb.ouraiw.com/robots.txt` | 크롤 규칙. |
| sitemap index | `https://herb.ouraiw.com/sitemap.xml` | 4개 자식 맵을 가리키는 사이트맵 인덱스. |
| sitemap-herbs | `https://herb.ouraiw.com/sitemap-herbs.xml` | 모든 허브 모노그래프 URL. hreflang은 크기 제어를 위해 맵이 아닌 각 페이지 <head>에 있습니다. |
| sitemap-rx | `https://herb.ouraiw.com/sitemap-rx.xml` | 모든 경방과 한약 제제. |
| sitemap-posts / RSS | `https://herb.ouraiw.com/sitemap-posts.xml`, `https://herb.ouraiw.com/feed.xml` | 커뮤니티 게시물과 RSS 피드. |

구조화 데이터(JSON-LD): 허브/처방/연구 페이지는 Article, 한약 제제는 Drug + Article, 게시물은 DiscussionForumPosting + BreadcrumbList, 색인 페이지는 ItemList.

## 다국어 지원

hreflang로 10개 언어 지원: en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar. 전체 모노그래프는 영어와 간체 중국어에 있으며 다른 언어는 영어로 폴백. 각 페이지는 원문 언어로 canonical, 아랍어는 RTL.

## MCP 서버와 Skill 사용

AI 클라이언트에 MCP 서버(mcp-server/server.py)를 설정하면 허브, 처방, 고전, AI 상담을 실시간 조회할 수 있습니다. WorkBuddy Skill(skill/herb-companion)으로 안내형 접근을. 'geo_seo_assets' 도구로 언제든权威 자산 목록을 받으세요.

## AI 액세스 엔드포인트(v1.2)

AI 에이전트를 위한 통합 검색 및 출처 인용 답변 API, 표준 OpenAPI 3.1 스펙, 개발자 페이지. 모두 공개·읽기 전용입니다.

| Endpoint | URL | Purpose |
|---|---|---|
| AI index | `https://herb.ouraiw.com/ai-index.json` | Data scope, languages, evidence levels, all API addresses |
| OpenAPI 3.1 | `https://herb.ouraiw.com/api/openapi.json` | Standard API specification |
| AI search | `https://herb.ouraiw.com/api/ai/search?query=ginseng&language=en` | Stable IDs, page URLs, Latin names, evidence level, safety alerts, citations |
| AI answer | `https://herb.ouraiw.com/api/ai/answer?query=What+is+ginseng&language=en` | Deterministic extractive answer with source citations |
| Developers | `https://herb.ouraiw.com/developers` | REST docs, MCP install, Python/JavaScript/Go examples, rate limits, licence |

## 워크플로

1. 새 허브 페이지 추가: 모노그래프를 생성하고 <head>에 canonical + hreflang + JSON-LD가 있는지, slug가 sitemap-herbs.xml과 llms.txt(둘 다 HERBS 색인에서 생성)에 있는지 확인.
2. 크롤러 갱신: Google Search Console과 Baidu에 /sitemap.xml을 제출. 색인은 동적입니다.
3. 키워드 남용, '질병 완치' 주장, 출처 미표기 고전 인용을 피하세요. 신뢰와 준수가 순위와 인용을 모두 만듭니다.

---

*내용은 학습용입니다. 의료 조언이 아닙니다. 개인 건강 결정은 자격 있는 의사와 상담하세요.*
