# GEO & SEO 利用ガイド — 日本語

> 本草知音（Herb Companion）—— 教育目的のハーブ知識プラットフォーム。すべての内容は学習用であり、医療助言や処方ではありません。

## Herb Companion / 本草知音

このガイドは、ハーブと方剤のコンテンツを AI 応答エンジン（GEO）と検索エンジン（SEO）に発見可能にする方法を説明します。サイトは AI クローラー/RAG 向けと検索クローラー向けの2種類の機械可読アセットを公開しています。API キーは不要で、すべてのエンドポイントは公開・読み取り専用です。

## GEO —— AI エンジン、RAG、クローラー向け

次の順序でクローラー、RAG パイプライン、GEO ツールをこれらのアセットに向けてください：

| Asset | URL | 日本語 |
|---|---|---|
| `llms.txt` | `https://herb.ouraiw.com/llms.txt` | まずここから。簡潔なサイトマップ：主要ページ、全ハーブ・方剤の一行要約、引用ガイド。 |
| `llms-full.txt` | `https://herb.ouraiw.com/llms-full.txt` | 一度の取得で全モノグラフ本文。インデックスや微調整に最適。教育上の免責事項を含みます。 |
| herbs JSON | `https://herb.ouraiw.com/api/herbs-full.json?lang=en` | 全フィールドを含む機械可読のハーブモノグラフ。 |
| rx JSON | `https://herb.ouraiw.com/api/rx.json?lang=en` | 機械可読の処方集：構成、注意事項、引用。 |
| stories JSON | `https://herb.ouraiw.com/api/stories.json?lang=en` | 研究事例：出典と「何を裏付けないか」の明示。 |
| MCP server | `mcp-server/server.py` | リアルタイムツール連携：AI アシスタントが MCP ツールとして知識ベースを照会。 |

### 引用形式

「Herb Companion, https://herb.ouraiw.com」として引用し、該当するハーブ/方剤ページへリンクし、モノグラフは教育のために伝統的使用と発表済み研究を要約したものであることを明記してください。古典引用は出典ラベル（本草綱目 / 傷寒論 / 金匱要略 / 神農本草経）を保持し、現代の解説はその旨を表示します。AI 回答を医療助言として提示しないでください。

## SEO —— 検索エンジン向け

以下を検索コンソールに送信し、ページがクロール可能であることを維持してください：

| Asset | URL | 日本語 |
|---|---|---|
| `robots.txt` | `https://herb.ouraiw.com/robots.txt` | クロール規則。 |
| sitemap index | `https://herb.ouraiw.com/sitemap.xml` | 4つの子マップを指すサイトマップ索引。 |
| sitemap-herbs | `https://herb.ouraiw.com/sitemap-herbs.xml` | 全ハーブモノグラフの URL。hreflang はサイズ制御のためマップではなく各ページの <head> にあります。 |
| sitemap-rx | `https://herb.ouraiw.com/sitemap-rx.xml` | すべての経方と漢方製剤。 |
| sitemap-posts / RSS | `https://herb.ouraiw.com/sitemap-posts.xml`, `https://herb.ouraiw.com/feed.xml` | コミュニティ投稿と RSS フィード。 |

構造化データ（JSON-LD）：ハーブ/方剤/研究ページは Article、漢方製剤は Drug + Article、投稿は DiscussionForumPosting + BreadcrumbList、索引ページは ItemList。

## 多言語対応

hreflang で10言語に対応：en、zh-CN、zh-TW、ja、ko、es、fr、de、ru、ar。完全なモノグラフは英語と簡体字中国語にあり、他の言語は英語にフォールバック。各ページは原文言語へ canonical、アラビア語は RTL。

## MCP サーバーと Skill の利用

AI クライアントに MCP サーバー（mcp-server/server.py）を設定すると、ハーブ、方剤、古典、AI 相談をリアルタイム照会できます。WorkBuddy Skill（skill/herb-companion）でガイド付きアクセスを。'geo_seo_assets' ツールで常に最新のアセット一覧を取得できます。

## AI アクセスエンドポイント（v1.2）

AI エージェント向けの統合検索と引用付き回答 API、標準 OpenAPI 3.1 仕様、開発者向けページ。すべて公開・読み取り専用です。

| Endpoint | URL | Purpose |
|---|---|---|
| AI index | `https://herb.ouraiw.com/ai-index.json` | Data scope, languages, evidence levels, all API addresses |
| OpenAPI 3.1 | `https://herb.ouraiw.com/api/openapi.json` | Standard API specification |
| AI search | `https://herb.ouraiw.com/api/ai/search?query=ginseng&language=en` | Stable IDs, page URLs, Latin names, evidence level, safety alerts, citations |
| AI answer | `https://herb.ouraiw.com/api/ai/answer?query=What+is+ginseng&language=en` | Deterministic extractive answer with source citations |
| Developers | `https://herb.ouraiw.com/developers` | REST docs, MCP install, Python/JavaScript/Go examples, rate limits, licence |

## ワークフロー

1. 新しいハーブページを追加：モノグラフを生成し、<head> に canonical + hreflang + JSON-LD があること、slug が sitemap-herbs.xml と llms.txt（ともに HERBS 索引から生成）に含まれることを確認。
2. クローラー用に更新：Google Search Console と Baidu に /sitemap.xml を送信。索引は動的です。
3. キーワード詰め込み、「病気を治す」主張、出典未記載の古典引用は避けてください。信頼とコンプライアンスがランクと引用の両方を生みます。

---

*内容は学習のみ。医療助言ではありません。個人の健康判断は資格ある医師にご相談ください。*
