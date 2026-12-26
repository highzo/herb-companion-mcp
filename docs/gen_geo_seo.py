# -*- coding: utf-8 -*-
"""Generate the multilingual GEO/SEO usage guide (10 languages).
Run: python docs/gen_geo_seo.py
Output: docs/GEO-SEO.<lang>.md
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://herb.ouraiw.com"

# Each language supplies the prose; shared URLs/structure are filled by the template.
T = {
"en": {
 "lang_name": "English", "title": "GEO & SEO Usage Guide",
 "disc": "Herb Companion (本草知音) — an educational herb knowledge platform. All content is for education only, never medical advice or a prescription.",
 "intro": "This guide explains how to make herb and formula content discoverable to AI answer engines (GEO) and search engines (SEO). The site exposes two sets of machine-readable assets: one for AI crawlers and RAG systems, one for search crawlers. No API key is required; all endpoints are public and read-only.",
 "geo": "GEO — for AI engines, RAG and crawlers",
 "geo_intro": "Point your crawler, RAG pipeline or GEO tool at these assets, in this order:",
 "a1": "Start here. Concise site map: key pages, every herb and formula with a one-line summary, and citation guidance.",
 "a2": "Full monograph text in one fetch. Best for indexing or fine-tuning; includes the education disclaimer.",
 "a3": "Machine-readable herb monographs with all fields.",
 "a4": "Machine-readable formulary: composition, cautions, citations.",
 "a5": "Research cases with sources and an explicit 'what it cannot support' note.",
 "a6": "Live tool access: let an AI assistant query the knowledge base as MCP tools.",
 "cite": "Citation format",
 "cite_body": 'Cite as "Herb Companion, https://herb.ouraiw.com", link the exact herb/formula page, and state that monographs summarise traditional use and published research for education. Classical quotations keep their source label (Bencao Gangmu / Shanghan Lun / Jinkui Yaolue / Shennong Bencao Jing); modern teaching notes are labelled as such. Never present AI answers as medical advice.',
 "seo": "SEO — for search engines",
 "seo_intro": "Submit these to search consoles and keep pages crawlable:",
 "s1": "Crawl directives.",
 "s2": "Sitemap index pointing to four child maps.",
 "s3": "All herb monograph URLs; hreflang lives in each page <head>, not the map, to control file size.",
 "s4": "All classical formulas and patent medicines.",
 "s5": "Community posts and RSS feed.",
 "struct": "Structured data (JSON-LD): Article on herb/formula/story pages; Drug + Article on patent medicines; DiscussionForumPosting + BreadcrumbList on posts; ItemList on index pages.",
 "i18n_t": "Multilingual support",
 "i18n": "10 languages via hreflang: en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar. Full monographs exist in English and Simplified Chinese; other languages fall back to English content. Each page canonicals to its original language; Arabic is RTL.",
 "mcp_t": "Using the MCP server and Skill",
 "mcp": "Configure the MCP server (mcp-server/server.py) in your AI client to query herbs, formulas, classical texts and AI consultation live. Install the WorkBuddy Skill (skill/herb-companion) for guided access. Call the 'geo_seo_assets' tool to get the canonical asset list at any time.",
 "work": "Workflow",
 "w1": "Add a new herb page: generate the monograph, ensure <head> has canonical + hreflang + JSON-LD, and the slug appears in sitemap-herbs.xml and llms.txt (both generated from the HERBS index).",
 "w2": "Refresh for crawlers: submit /sitemap.xml in Google Search Console and Baidu; the index is dynamic.",
 "w3": "Avoid keyword stuffing, 'cures disease' claims, and unlabelled classical quotes. Trust and compliance make content both rank and get cited.",
 "foot": "Educational content only. Not medical advice. Consult a qualified practitioner for personal health decisions.",
},
"zh-CN": {
 "lang_name": "简体中文", "title": "GEO 与 SEO 使用说明",
 "disc": "本草知音（Herb Companion）—— 教育性草药知识平台。所有内容仅用于学习，绝非医疗建议或处方。",
 "intro": "本说明讲解如何让本草与方剂内容被 AI 应答引擎（GEO）和搜索引擎（SEO）发现。站点提供两套机器可读资产：一套面向 AI 爬虫与 RAG，一套面向搜索引擎爬虫。无需 API Key，所有接口公开且只读。",
 "geo": "GEO —— 面向 AI 引擎、RAG 与爬虫",
 "geo_intro": "请按以下顺序把爬虫、RAG 流程或 GEO 工具指向这些资产：",
 "a1": "从这里开始。精简站点地图：核心页面、每味药与每首方的摘要、引用规范。",
 "a2": "一次抓取即可获得全部专著纯文本，适合建索引或微调；含教育免责声明。",
 "a3": "机器可读的完整本草专著，字段齐全。",
 "a4": "机器可读方药库：组成、禁忌、引用。",
 "a5": "研究案例，含来源与明确的「不能推出什么」说明。",
 "a6": "实时工具接入：让 AI 助手以 MCP 工具方式查询知识库。",
 "cite": "引用格式",
 "cite_body": '引用为「本草知音，https://herb.ouraiw.com」，并链接到具体药/方页面，注明专著是对传统应用与已发表研究的学习性总结。经典引文保留出处标签（本草纲目 / 伤寒论 / 金匮要略 / 神农本草经），现代讲解明确标注。切勿把 AI 回答当作医疗建议。',
 "seo": "SEO —— 面向搜索引擎",
 "seo_intro": "提交以下内容到搜索控制台，并保持页面可抓取：",
 "s1": "抓取规则。",
 "s2": "站点地图索引，指向四张子图。",
 "s3": "全部本草专著 URL；hreflang 放在各页 <head> 而非地图里，以控制体积。",
 "s4": "全部经方与中成药。",
 "s5": "社区动态与 RSS 源。",
 "struct": "结构化数据（JSON-LD）：药/方/研究页用 Article；中成药用 Drug + Article；动态页用 DiscussionForumPosting + BreadcrumbList；索引页用 ItemList。",
 "i18n_t": "多语言支持",
 "i18n": "通过 hreflang 支持 10 种语言：en、zh-CN、zh-TW、ja、ko、es、fr、de、ru、ar。英文与简体中文有完整专著，其他语言回退英文。每页 canonical 指向原文语言；阿拉伯语为从右到左。",
 "mcp_t": "使用 MCP 服务与 Skill",
 "mcp": "在 AI 客户端配置 MCP 服务（mcp-server/server.py），即可实时查询本草、方剂、典籍与 AI 咨询。安装 WorkBuddy Skill（skill/herb-companion）获得引导式访问。随时调用 'geo_seo_assets' 工具获取权威资产清单。",
 "work": "操作流程",
 "w1": "新增药页：生成专著，确认 <head> 含 canonical + hreflang + JSON-LD，且 slug 出现在 sitemap-herbs.xml 与 llms.txt（均由 HERBS 索引生成）。",
 "w2": "刷新抓取：在 Google Search Console 与百度站长平台提交 /sitemap.xml；索引为动态生成。",
 "w3": "避免关键词堆砌、「治愈疾病」式断言、无标注的经典引文。可信与合规才能让内容既排名又被引用。",
 "foot": "内容仅用于学习，不构成医疗建议。个人健康决策请咨询合格医师。",
},
"zh-TW": {
 "lang_name": "繁體中文", "title": "GEO 與 SEO 使用說明",
 "disc": "本草知音（Herb Companion）—— 教育性草藥知識平台。所有內容僅供學習，絕非醫療建議或處方。",
 "intro": "本說明講解如何讓本草與方劑內容被 AI 應答引擎（GEO）與搜尋引擎（SEO）發現。站點提供兩套機器可讀資產：一套面向 AI 爬蟲與 RAG，一套面向搜尋爬蟲。無需 API Key，所有介面公開且唯讀。",
 "geo": "GEO —— 面向 AI 引擎、RAG 與爬蟲",
 "geo_intro": "請依以下順序把爬蟲、RAG 流程或 GEO 工具指向這些資產：",
 "a1": "從這裡開始。精簡站台地圖：核心頁面、每味藥與每首方的摘要、引用規範。",
 "a2": "一次抓取即可取得全部專著純文字，適合建索引或微調；含教育免責聲明。",
 "a3": "機器可讀的完整本草專著，欄位齊全。",
 "a4": "機器可讀方藥庫：組成、禁忌、引用。",
 "a5": "研究案例，含來源與明確的「不能推出什麼」說明。",
 "a6": "即時工具接入：讓 AI 助理以 MCP 工具方式查詢知識庫。",
 "cite": "引用格式",
 "cite_body": '引用為「本草知音，https://herb.ouraiw.com」，並連結到具體藥/方頁面，註明專著是對傳統應用與已發表研究的學習性總結。經典引文保留出處標籤（本草綱目 / 傷寒論 / 金匱要略 / 神農本草經），現代講解明確標註。切勿把 AI 回答當作醫療建議。',
 "seo": "SEO —— 面向搜尋引擎",
 "seo_intro": "提交以下內容到搜尋控制台，並保持頁面可抓取：",
 "s1": "抓取規則。",
 "s2": "站台地圖索引，指向四張子圖。",
 "s3": "全部本草專著 URL；hreflang 放在各頁 <head> 而非地圖裡，以控制體積。",
 "s4": "全部經方與中成藥。",
 "s5": "社群動態與 RSS 源。",
 "struct": "結構化資料（JSON-LD）：藥/方/研究頁用 Article；中成藥用 Drug + Article；動態頁用 DiscussionForumPosting + BreadcrumbList；索引頁用 ItemList。",
 "i18n_t": "多語言支援",
 "i18n": "透過 hreflang 支援 10 種語言：en、zh-CN、zh-TW、ja、ko、es、fr、de、ru、ar。英文與簡體中文有完整專著，其他語言回退英文。每頁 canonical 指向原文語言；阿拉伯語為由右至左。",
 "mcp_t": "使用 MCP 服務與 Skill",
 "mcp": "在 AI 客戶端設定 MCP 服務（mcp-server/server.py），即可即時查詢本草、方劑、典籍與 AI 諮詢。安裝 WorkBuddy Skill（skill/herb-companion）獲得引導式存取。隨時呼叫 'geo_seo_assets' 工具取得權威資產清單。",
 "work": "操作流程",
 "w1": "新增藥頁：產生專著，確認 <head> 含 canonical + hreflang + JSON-LD，且 slug 出現在 sitemap-herbs.xml 與 llms.txt（均由 HERBS 索引產生）。",
 "w2": "重新整理抓取：在 Google Search Console 與百度站長平台提交 /sitemap.xml；索引為動態產生。",
 "w3": "避免關鍵字堆疊、「治癒疾病」式斷言、無標註的經典引文。可信與合規才能讓內容既排名又被引用。",
 "foot": "內容僅供學習，不構成醫療建議。個人健康決策請諮詢合格醫師。",
},
"ja": {
 "lang_name": "日本語", "title": "GEO & SEO 利用ガイド",
 "disc": "本草知音（Herb Companion）—— 教育目的のハーブ知識プラットフォーム。すべての内容は学習用であり、医療助言や処方ではありません。",
 "intro": "このガイドは、ハーブと方剤のコンテンツを AI 応答エンジン（GEO）と検索エンジン（SEO）に発見可能にする方法を説明します。サイトは AI クローラー/RAG 向けと検索クローラー向けの2種類の機械可読アセットを公開しています。API キーは不要で、すべてのエンドポイントは公開・読み取り専用です。",
 "geo": "GEO —— AI エンジン、RAG、クローラー向け",
 "geo_intro": "次の順序でクローラー、RAG パイプライン、GEO ツールをこれらのアセットに向けてください：",
 "a1": "まずここから。簡潔なサイトマップ：主要ページ、全ハーブ・方剤の一行要約、引用ガイド。",
 "a2": "一度の取得で全モノグラフ本文。インデックスや微調整に最適。教育上の免責事項を含みます。",
 "a3": "全フィールドを含む機械可読のハーブモノグラフ。",
 "a4": "機械可読の処方集：構成、注意事項、引用。",
 "a5": "研究事例：出典と「何を裏付けないか」の明示。",
 "a6": "リアルタイムツール連携：AI アシスタントが MCP ツールとして知識ベースを照会。",
 "cite": "引用形式",
 "cite_body": '「Herb Companion, https://herb.ouraiw.com」として引用し、該当するハーブ/方剤ページへリンクし、モノグラフは教育のために伝統的使用と発表済み研究を要約したものであることを明記してください。古典引用は出典ラベル（本草綱目 / 傷寒論 / 金匱要略 / 神農本草経）を保持し、現代の解説はその旨を表示します。AI 回答を医療助言として提示しないでください。',
 "seo": "SEO —— 検索エンジン向け",
 "seo_intro": "以下を検索コンソールに送信し、ページがクロール可能であることを維持してください：",
 "s1": "クロール規則。",
 "s2": "4つの子マップを指すサイトマップ索引。",
 "s3": "全ハーブモノグラフの URL。hreflang はサイズ制御のためマップではなく各ページの <head> にあります。",
 "s4": "すべての経方と漢方製剤。",
 "s5": "コミュニティ投稿と RSS フィード。",
 "struct": "構造化データ（JSON-LD）：ハーブ/方剤/研究ページは Article、漢方製剤は Drug + Article、投稿は DiscussionForumPosting + BreadcrumbList、索引ページは ItemList。",
 "i18n_t": "多言語対応",
 "i18n": "hreflang で10言語に対応：en、zh-CN、zh-TW、ja、ko、es、fr、de、ru、ar。完全なモノグラフは英語と簡体字中国語にあり、他の言語は英語にフォールバック。各ページは原文言語へ canonical、アラビア語は RTL。",
 "mcp_t": "MCP サーバーと Skill の利用",
 "mcp": "AI クライアントに MCP サーバー（mcp-server/server.py）を設定すると、ハーブ、方剤、古典、AI 相談をリアルタイム照会できます。WorkBuddy Skill（skill/herb-companion）でガイド付きアクセスを。'geo_seo_assets' ツールで常に最新のアセット一覧を取得できます。",
 "work": "ワークフロー",
 "w1": "新しいハーブページを追加：モノグラフを生成し、<head> に canonical + hreflang + JSON-LD があること、slug が sitemap-herbs.xml と llms.txt（ともに HERBS 索引から生成）に含まれることを確認。",
 "w2": "クローラー用に更新：Google Search Console と Baidu に /sitemap.xml を送信。索引は動的です。",
 "w3": "キーワード詰め込み、「病気を治す」主張、出典未記載の古典引用は避けてください。信頼とコンプライアンスがランクと引用の両方を生みます。",
 "foot": "内容は学習のみ。医療助言ではありません。個人の健康判断は資格ある医師にご相談ください。",
},
"ko": {
 "lang_name": "한국어", "title": "GEO & SEO 사용 가이드",
 "disc": "본초지음(Herb Companion) — 교육용 허브 지식 플랫폼. 모든 내용은 학습용이며 의료 조언이나 처방이 아닙니다.",
 "intro": "이 가이드는 허브와 처방 콘텐츠를 AI 응답 엔진(GEO)과 검색 엔진(SEO)이 발견할 수 있도록 하는 방법을 설명합니다. 사이트는 AI 크롤러/RAG용과 검색 크롤러용, 두 세트의 기계 판독 가능 자산을 제공합니다. API 키는 필요 없으며 모든 엔드포인트는 공개 읽기 전용입니다.",
 "geo": "GEO —— AI 엔진, RAG, 크롤러용",
 "geo_intro": "다음 순서로 크롤러, RAG 파이프라인, GEO 도구를 these 자산에 연결하세요:",
 "a1": "여기서 시작. 간결한 사이트 맵: 핵심 페이지, 모든 허브·처방의 한 줄 요약, 인용 가이드.",
 "a2": "한 번의 가져오기로 전체 모노그래프 원문. 인덱싱이나 파인튜닝에 적합하며 교육 면책 조항 포함.",
 "a3": "모든 필드를 갖춘 기계 판독 가능한 허브 모노그래프.",
 "a4": "기계 판독 가능한 처방집: 구성, 주의사항, 인용.",
 "a5": "연구 사례: 출처와 '무엇을 뒷받침하지 않는가'에 대한 명시.",
 "a6": "실시간 도구 연동: AI 어시스턴트가 MCP 도구로 지식 베이스를 조회.",
 "cite": "인용 형식",
 "cite_body": '"Herb Companion, https://herb.ouraiw.com"으로 인용하고 해당 허브/처방 페이지로 링크하며, 모노그래프는 교육을 위해 전통적 사용과 발표된 연구를 요약한 것임을 밝히세요. 고전 인용은 출처 라벨(본초강목/상한론/금궤요략/신농본초경)을 유지하고 현대 해설은 별도 표기합니다. AI 답변을 의료 조언으로 제시하지 마세요.',
 "seo": "SEO —— 검색 엔진용",
 "seo_intro": "다음을 검색 콘솔에 제출하고 페이지가 크롤 가능하도록 유지하세요:",
 "s1": "크롤 규칙.",
 "s2": "4개 자식 맵을 가리키는 사이트맵 인덱스.",
 "s3": "모든 허브 모노그래프 URL. hreflang은 크기 제어를 위해 맵이 아닌 각 페이지 <head>에 있습니다.",
 "s4": "모든 경방과 한약 제제.",
 "s5": "커뮤니티 게시물과 RSS 피드.",
 "struct": "구조화 데이터(JSON-LD): 허브/처방/연구 페이지는 Article, 한약 제제는 Drug + Article, 게시물은 DiscussionForumPosting + BreadcrumbList, 색인 페이지는 ItemList.",
 "i18n_t": "다국어 지원",
 "i18n": "hreflang로 10개 언어 지원: en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar. 전체 모노그래프는 영어와 간체 중국어에 있으며 다른 언어는 영어로 폴백. 각 페이지는 원문 언어로 canonical, 아랍어는 RTL.",
 "mcp_t": "MCP 서버와 Skill 사용",
 "mcp": "AI 클라이언트에 MCP 서버(mcp-server/server.py)를 설정하면 허브, 처방, 고전, AI 상담을 실시간 조회할 수 있습니다. WorkBuddy Skill(skill/herb-companion)으로 안내형 접근을. 'geo_seo_assets' 도구로 언제든权威 자산 목록을 받으세요.",
 "work": "워크플로",
 "w1": "새 허브 페이지 추가: 모노그래프를 생성하고 <head>에 canonical + hreflang + JSON-LD가 있는지, slug가 sitemap-herbs.xml과 llms.txt(둘 다 HERBS 색인에서 생성)에 있는지 확인.",
 "w2": "크롤러 갱신: Google Search Console과 Baidu에 /sitemap.xml을 제출. 색인은 동적입니다.",
 "w3": "키워드 남용, '질병 완치' 주장, 출처 미표기 고전 인용을 피하세요. 신뢰와 준수가 순위와 인용을 모두 만듭니다.",
 "foot": "내용은 학습용입니다. 의료 조언이 아닙니다. 개인 건강 결정은 자격 있는 의사와 상담하세요.",
},
"es": {
 "lang_name": "Español", "title": "Guía de uso de GEO y SEO",
 "disc": "Herb Companion (本草知音) — plataforma educativa de conocimiento sobre hierbas. Todo el contenido es solo educativo, nunca consejo médico ni receta.",
 "intro": "Esta guía explica cómo hacer que el contenido sobre hierbas y fórmulas sea detectable por motores de respuesta de IA (GEO) y motores de búsqueda (SEO). El sitio ofrece dos conjuntos de recursos legibles por máquina: uno para rastreadores de IA y sistemas RAG, otro para rastreadores de búsqueda. No se necesita clave API; todos los endpoints son públicos y de solo lectura.",
 "geo": "GEO — para motores de IA, RAG y rastreadores",
 "geo_intro": "Dirija su rastreador, pipeline RAG o herramienta GEO a estos recursos, en este orden:",
 "a1": "Empiece aquí. Mapa del sitio conciso: páginas clave, cada hierba y fórmula con un resumen de una línea y guías de cita.",
 "a2": "Texto completo de las monografías en una sola descarga. Ideal para indexar o ajustar; incluye el aviso educativo.",
 "a3": "Monografías de hierbas legibles por máquina con todos los campos.",
 "a4": "Formulario legible por máquina: composición, precauciones y citas.",
 "a5": "Casos de investigación con fuentes y una nota explícita de 'qué no puede respaldar'.",
 "a6": "Acceso a herramientas en vivo: un asistente de IA consulta la base de conocimiento como herramientas MCP.",
 "cite": "Formato de cita",
 "cite_body": 'Cite como "Herb Companion, https://herb.ouraiw.com", enlace la página exacta de la hierba/fórmula e indique que las monografías resumen usos tradicionales e investigación publicada con fines educativos. Las citas clásicas conservan su etiqueta de fuente (Bencao Gangmu / Shanghan Lun / Jinkui Yaolue / Shennong Bencao Jing); las notas modernas se etiquetan como tales. Nunca presente las respuestas de IA como consejo médico.',
 "seo": "SEO — para motores de búsqueda",
 "seo_intro": "Envíe estos a las consolas de búsqueda y mantenga las páginas rastreables:",
 "s1": "Directivas de rastreo.",
 "s2": "Índice de sitemap que apunta a cuatro mapas hijos.",
 "s3": "Todas las URL de monografías; hreflang está en el <head> de cada página, no en el mapa, para controlar el tamaño.",
 "s4": "Todas las fórmulas clásicas y medicamentos patentados.",
 "s5": "Publicaciones de la comunidad y feed RSS.",
 "struct": "Datos estructurados (JSON-LD): Article en páginas de hierba/fórmula/investigación; Drug + Article en medicamentos patentados; DiscussionForumPosting + BreadcrumbList en publicaciones; ItemList en páginas de índice.",
 "i18n_t": "Soporte multilingüe",
 "i18n": "10 idiomas vía hreflang: en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar. Las monografías completas están en inglés y chino simplificado; los demás idiomas recurren al inglés. Cada página canonicaliza a su idioma original; el árabe es RTL.",
 "mcp_t": "Uso del servidor MCP y la Skill",
 "mcp": "Configure el servidor MCP (mcp-server/server.py) en su cliente de IA para consultar en vivo hierbas, fórmulas, textos clásicos y asesoría IA. Instale la Skill de WorkBuddy (skill/herb-companion) para acceso guiado. Llame a la herramienta 'geo_seo_assets' cuando quiera para obtener la lista canónica de recursos.",
 "work": "Flujo de trabajo",
 "w1": "Añadir una página: genere la monografía, asegure que <head> tenga canonical + hreflang + JSON-LD y que el slug aparezca en sitemap-herbs.xml y llms.txt (ambos generados desde el índice HERBS).",
 "w2": "Actualizar para rastreadores: envíe /sitemap.xml en Google Search Console y Baidu; el índice es dinámico.",
 "w3": "Evite relleno de palabras clave, afirmaciones de 'curar enfermedades' y citas clásicas sin etiquetar. La confianza y el cumplimiento hacen que el contenido posicione y se cite.",
 "foot": "Contenido solo educativo. No es consejo médico. Consulte a un profesional cualificado para decisiones de salud personal.",
},
"fr": {
 "lang_name": "Français", "title": "Guide d'utilisation GEO et SEO",
 "disc": "Herb Companion (本草知音) — plateforme éducative de connaissances sur les plantes. Tout le contenu est uniquement pédagogique, jamais un avis médical ni une ordonnance.",
 "intro": "Ce guide explique comment rendre le contenu sur les plantes et les formules détectable par les moteurs de réponse IA (GEO) et les moteurs de recherche (SEO). Le site expose deux ensembles de ressources lisibles par machine : un pour les robots IA et les systèmes RAG, un pour les robots de recherche. Aucune clé API n'est requise ; tous les points d'accès sont publics et en lecture seule.",
 "geo": "GEO — pour les moteurs IA, le RAG et les robots",
 "geo_intro": "Orientez votre robot, pipeline RAG ou outil GEO vers ces ressources, dans cet ordre :",
 "a1": "Commencez ici. Plan du site concis : pages clés, chaque plante et formule avec un résumé d'une ligne, et règles de citation.",
 "a2": "Texte intégral des monographies en une seule récupération. Idéal pour l'indexation ou le réglage fin ; inclut l'avertissement éducatif.",
 "a3": "Monographies de plantes lisibles par machine avec tous les champs.",
 "a4": "Formulaire lisible par machine : composition, précautions, citations.",
 "a5": "Études de cas avec sources et une note explicite sur 'ce que cela ne prouve pas'.",
 "a6": "Accès aux outils en direct : un assistant IA interroge la base comme outils MCP.",
 "cite": "Format de citation",
 "cite_body": 'Citez "Herb Companion, https://herb.ouraiw.com", liez la page exacte de la plante/formule et indiquez que les monographies résument les usages traditionnels et la recherche publiée à des fins pédagogiques. Les citations classiques conservent leur étiquette de source (Bencao Gangmu / Shanghan Lun / Jinkui Yaolue / Shennong Bencao Jing) ; les notes modernes sont étiquetées comme telles. Ne présentez jamais les réponses IA comme un avis médical.',
 "seo": "SEO — pour les moteurs de recherche",
 "seo_intro": "Soumettez ceci aux consoles de recherche et gardez les pages accessibles aux robots :",
 "s1": "Directives d'exploration.",
 "s2": "Index de sitemap pointant vers quatre cartes enfants.",
 "s3": "Toutes les URL de monographies ; hreflang est dans le <head> de chaque page, pas dans la carte, pour limiter la taille.",
 "s4": "Toutes les formules classiques et médicaments brevetés.",
 "s5": "Publications de la communauté et flux RSS.",
 "struct": "Données structurées (JSON-LD) : Article sur les pages plante/formule/étude ; Drug + Article sur les médicaments brevetés ; DiscussionForumPosting + BreadcrumbList sur les publications ; ItemList sur les pages d'index.",
 "i18n_t": "Prise en charge multilingue",
 "i18n": "10 langues via hreflang : en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar. Les monographies complètes existent en anglais et en chinois simplifié ; les autres langues reviennent à l'anglais. Chaque page a un canonical vers sa langue d'origine ; l'arabe est RTL.",
 "mcp_t": "Utilisation du serveur MCP et de la Skill",
 "mcp": "Configurez le serveur MCP (mcp-server/server.py) dans votre client IA pour interroger en direct plantes, formules, textes classiques et conseil IA. Installez la Skill WorkBuddy (skill/herb-companion) pour un accès guidé. Appelez l'outil 'geo_seo_assets' à tout moment pour obtenir la liste canonique des ressources.",
 "work": "Flux de travail",
 "w1": "Ajouter une page : générez la monographie, vérifiez que <head> contient canonical + hreflang + JSON-LD et que le slug figure dans sitemap-herbs.xml et llms.txt (tous deux générés depuis l'index HERBS).",
 "w2": "Rafraîchir pour les robots : soumettez /sitemap.xml dans Google Search Console et Baidu ; l'index est dynamique.",
 "w3": "Évitez le bourrage de mots-clés, les affirmations de 'guérison' et les citations classiques non étiquetées. Confiance et conformité font qu'un contenu se classe et est cité.",
 "foot": "Contenu uniquement éducatif. Pas un avis médical. Consultez un professionnel qualifié pour toute décision de santé.",
},
"de": {
 "lang_name": "Deutsch", "title": "GEO- & SEO-Nutzungsanleitung",
 "disc": "Herb Companion (本草知音) — eine bildende Plattform für Kräuterwissen. Alle Inhalte dienen nur der Bildung, niemals als medizinischer Rat oder Rezept.",
 "intro": "Diese Anleitung erklärt, wie Kräuter- und Rezeptur-Inhalte für KI-Antwort-Engines (GEO) und Suchmaschinen (SEO) auffindbar gemacht werden. Die Site bietet zwei Sätze maschinenlesbarer Ressourcen: einen für KI-Crawler und RAG-Systeme, einen für Such-Crawler. Es ist kein API-Schlüssel nötig; alle Endpunkte sind öffentlich und nur lesend.",
 "geo": "GEO — für KI-Engines, RAG und Crawler",
 "geo_intro": "Richten Sie Ihren Crawler, Ihre RAG-Pipeline oder Ihr GEO-Tool in dieser Reihenfolge auf diese Ressourcen:",
 "a1": "Hier beginnen. Kompakte Site-Map: Kernseiten, jedes Kraut und jede Rezeptur mit einzeiliger Zusammenfassung und Zitierhinweisen.",
 "a2": "Vollständiger Monografie-Text in einem Abruf. Gut für Indexierung oder Feinabstimmung; enthält den Bildungs-Hinweis.",
 "a3": "Maschinenlesbare Kräuter-Monografien mit allen Feldern.",
 "a4": "Maschinenlesbares Formular: Zusammensetzung, Vorsichtshinweise, Zitate.",
 "a5": "Fallstudien mit Quellen und einem expliziten Hinweis darauf, 'was daraus nicht folgt'.",
 "a6": "Live-Tool-Zugriff: Ein KI-Assistent fragt die Wissensbasis über MCP-Tools ab.",
 "cite": "Zitierformat",
 "cite_body": 'Zitieren Sie als "Herb Companion, https://herb.ouraiw.com", verlinken Sie die genaue Kraut-/Rezepturseite und weisen Sie darauf hin, dass Monografien traditionelle Anwendung und veröffentlichte Forschung zu Bildungszwecken zusammenfassen. Klassische Zitate behalten ihre Quellenkennzeichnung (Bencao Gangmu / Shanghan Lun / Jinkui Yaolue / Shennong Bencao Jing); moderne Anmerkungen sind entsprechend markiert. KI-Antworten niemals als medizinischen Rat darstellen.',
 "seo": "SEO — für Suchmaschinen",
 "seo_intro": "Reichen Sie folgendes bei Search Consoles ein und halten Sie Seiten crawlbar:",
 "s1": "Crawl-Richtlinien.",
 "s2": "Sitemap-Index, der auf vier Kind-Karten verweist.",
 "s3": "Alle Kraut-Monografie-URLs; hreflang liegt im <head> jeder Seite, nicht in der Karte, zur Größenkontrolle.",
 "s4": "Alle klassischen Rezepturen und Fertigarzneimittel.",
 "s5": "Community-Beiträge und RSS-Feed.",
 "struct": "Strukturierte Daten (JSON-LD): Article auf Kraut-/Rezeptur-/Studienseiten; Drug + Article bei Fertigarzneimitteln; DiscussionForumPosting + BreadcrumbList bei Beiträgen; ItemList auf Indexseiten.",
 "i18n_t": "Mehrsprachigkeit",
 "i18n": "10 Sprachen über hreflang: en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar. Vollständige Monografien gibt es auf Englisch und vereinfachtem Chinesisch; andere Sprachen fallen auf Englisch zurück. Jede Seite canonicalisiert auf die Originalsprache; Arabisch ist RTL.",
 "mcp_t": "MCP-Server und Skill nutzen",
 "mcp": "Konfigurieren Sie den MCP-Server (mcp-server/server.py) in Ihrem KI-Client, um Kräuter, Rezepturen, Klassiker und KI-Beratung live abzufragen. Installieren Sie den WorkBuddy-Skill (skill/herb-companion) für geführten Zugriff. Rufen Sie jederzeit das Tool 'geo_seo_assets' auf, um die kanonische Ressourcenliste zu erhalten.",
 "work": "Arbeitsablauf",
 "w1": "Neue Krautseite: Monografie erzeugen, sicherstellen, dass <head> canonical + hreflang + JSON-LD enthält und der Slug in sitemap-herbs.xml und llms.txt erscheint (beide aus dem HERBS-Index erzeugt).",
 "w2": "Für Crawler aktualisieren: /sitemap.xml in Google Search Console und Baidu einreichen; der Index ist dynamisch.",
 "w3": "Vermeiden Sie Keyword-Stuffing, 'heilt Krankheit'-Behauptungen und ungekennzeichnete klassische Zitate. Vertrauen und Compliance lassen Inhalte ranken und zitiert werden.",
 "foot": "Nur zu Bildungszwecken. Kein medizinischer Rat. Wenden Sie sich bei persönlichen Gesundheitsentscheidungen an eine qualifizierte Fachkraft.",
},
"ru": {
 "lang_name": "Русский", "title": "Руководство по GEO и SEO",
 "disc": "Herb Companion (本草知音) — образовательная платформа о травах. Весь материал носит исключительно обучающий характер, никогда не является медицинским советом или рецептом.",
 "intro": "Это руководство объясняет, как сделать материалы о травах и рецептурах обнаруживыми для ИИ-поисковиков (GEO) и поисковых систем (SEO). Сайт предоставляет два набора машинночитаемых ресурсов: один для ИИ-краулеров и систем RAG, другой для поисковых краулеров. API-ключ не требуется; все эндпоинты открыты и доступны только для чтения.",
 "geo": "GEO — для ИИ-движков, RAG и краулеров",
 "geo_intro": "Направьте краулер, конвейер RAG или инструмент GEO на эти ресурсы в следующем порядке:",
 "a1": "Начните здесь. Компактная карта сайта: ключевые страницы, каждая трава и рецептура с однострочным резюме и правилами цитирования.",
 "a2": "Полный текст монографий одним запросом. Идеально для индексации или тонкой настройки; содержит образовательную оговорку.",
 "a3": "Машинночитаемые монографии трав со всеми полями.",
 "a4": "Машинночитаемый рецептурарий: состав, предостережения, цитаты.",
 "a5": "Исследования с источниками и явной пометкой 'что это не подтверждает'.",
 "a6": "Доступ к инструментам в реальном времени: ИИ-ассистент запрашивает базу через инструменты MCP.",
 "cite": "Формат цитирования",
 "cite_body": 'Цитируйте как "Herb Companion, https://herb.ouraiw.com", дайте ссылку на точную страницу травы/рецептуры и укажите, что монографии обобщают традиционное применение и опубликованные исследования в образовательных целях. Классические цитаты сохраняют метку источника (Бэньцао Ганму / Шаньхань Лунь / Цзиньгуй Яолуэ / Шэньнун Бэньцао Цзин); современные заметки помечены как таковые. Никогда не представляйте ответы ИИ как медицинский совет.',
 "seo": "SEO — для поисковых систем",
 "seo_intro": "Отправьте это в поисковые консоли и поддерживайте доступность страниц для краулеров:",
 "s1": "Правила обхода.",
 "s2": "Индекс карты сайта с четырьмя дочерними картами.",
 "s3": "Все URL монографий; hreflang находится в <head> каждой страницы, не в карте, для контроля размера.",
 "s4": "Все классические рецептуры и патентованные препараты.",
 "s5": "Сообщения сообщества и RSS-лента.",
 "struct": "Структурированные данные (JSON-LD): Article на страницах трав/рецептур/исследований; Drug + Article для патентованных препаратов; DiscussionForumPosting + BreadcrumbList для сообщений; ItemList на страницах-индексах.",
 "i18n_t": "Многоязычная поддержка",
 "i18n": "10 языков через hreflang: en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar. Полные монографии на английском и упрощённом китайском; остальные языки возвращаются к английскому. Каждая страница канонизирует на исходный язык; арабский — RTL.",
 "mcp_t": "Использование MCP-сервера и Skill",
 "mcp": "Настройте MCP-сервер (mcp-server/server.py) в ИИ-клиенте, чтобы запрашивать травы, рецептуры, классические тексты и ИИ-консультации в реальном времени. Установите WorkBuddy Skill (skill/herb-companion) для управляемого доступа. Вызывайте инструмент 'geo_seo_assets' в любой момент, чтобы получить канонический список ресурсов.",
 "work": "Рабочий процесс",
 "w1": "Добавить страницу травы: создайте монографию, убедитесь, что <head> содержит canonical + hreflang + JSON-LD и слаг есть в sitemap-herbs.xml и llms.txt (оба создаются из индекса HERBS).",
 "w2": "Обновить для краулеров: отправьте /sitemap.xml в Google Search Console и Baidu; индекс динамический.",
 "w3": "Избегайте переспама ключевыми словами, утверждений 'лечит болезнь' и немаркированных классических цитат. Доверие и соответствие позволяют контенту ранжироваться и цитироваться.",
 "foot": "Только образовательный материал. Не медицинский совет. По личным вопросам здоровья обратитесь к квалифицированному специалисту.",
},
"ar": {
 "lang_name": "العربية", "title": "دليل استخدام GEO و SEO",
 "disc": "本草知音 (Herb Companion) — منصة تعليمية للمعرفة بالأعشاب. كل المحتوى تعليمي فقط، وليس استشارة طبية أو وصفة.",
 "intro": "يشرح هذا الدليل كيفية جعل محتوى الأعشاب والوصفات قابلاً للاكتشاف بواسطة محركات إجابات الذكاء الاصطناعي (GEO) ومحركات البحث (SEO). تعرض الصفحة مجموعتين من الأصول القابلة للقراءة آليًا: واحدة لمتتبعات الذكاء الاصطناعي وأنظمة RAG، وأخرى لمتتبعات البحث. لا يلزم مفتاح API؛ جميع نقاط الوصول عامة للقراءة فقط.",
 "geo": "GEO — لمحركات الذكاء الاصطناعي و RAG والمتتبعات",
 "geo_intro": "وجّه متتبعك أو مسار RAG أو أداة GEO إلى هذه الأصول بهذا الترتيب:",
 "a1": "ابدأ من هنا. خريطة موقع موجزة: الصفحات الرئيسية، كل عشبة ووصفة بملخص من سطر واحد، وإرشادات الاقتباس.",
 "a2": "النص الكامل للمراجع في جلب واحد. مثالي للفهرسة أو الضبط الدقيق؛ يتضمن إخلاء المسؤولية التعليمي.",
 "a3": "مراجع الأعشاب قابلة للقراءة آليًا بجميع الحقول.",
 "a4": "قائمة الوصفات قابلة للقراءة آليًا: التركيب، التحذيرات، الاقتباسات.",
 "a5": "حالات بحثية بمصادر وملاحظة صريحة «ما لا يمكن استنتاجه».",
 "a6": "وصول مباشر للأدوات: مساعد ذكي يستعلم عن قاعدة المعرفة عبر أدوات MCP.",
 "cite": "صيغة الاقتباس",
 "cite_body": 'اقتبس بصيغة «Herb Companion, https://herb.ouraiw.com»، وأدرج رابط صفحة العشبة/الوصفة المحددة، واذكر أن المراجع تلخّص الاستخدام التقليدي والبحث المنشور لأغراض تعليمية. تحتفظ الاقتباسات الكلاسيكية بمصدرها (本草纲目 / 伤寒论 / 金匮要略 / 神农本草经)، وتُميَّز الشروحات الحديثة. لا تقدّم إجابات الذكاء الاصطناعي كاستشارة طبية.',
 "seo": "SEO — لمحركات البحث",
 "seo_intro": "أرسل ما يلي إلى وحدات تحكم البحث وحافظ على قابلية الصفحات للزحف:",
 "s1": "قواعد الزحف.",
 "s2": "فهرس خريطة الموقع يشير إلى أربع خرائط فرعية.",
 "s3": "جميع عناوين مراجع الأعشاب؛ hreflang موجود في <head> لكل صفحة وليس في الخريطة، للتحكم في الحجم.",
 "s4": "جميع الوصفات الكلاسيكية والأدوية المسجلة.",
 "s5": "منشورات المجتمع وخلاصة RSS.",
 "struct": "البيانات المنظمة (JSON-LD): Article لصفحات الأعشاب/الوصفات/الأبحاث؛ Drug + Article للأدوية المسجلة؛ DiscussionForumPosting + BreadcrumbList للمنشورات؛ ItemList لصفحات الفهرس.",
 "i18n_t": "الدعم متعدد اللغات",
 "i18n": "10 لغات عبر hreflang: en و zh-CN و zh-TW و ja و ko و es و fr و de و ru و ar. المراجع الكاملة بالإنجليزية والصينية المبسطة، وتبقية اللغات تعود للإنجليزية. كل صفحة canonical للغتها الأصلية؛ العربية من اليمين إلى اليسار.",
 "mcp_t": "استخدام خادم MCP والمهارة",
 "mcp": "اضبط خادم MCP (mcp-server/server.py) في عميل الذكاء الاصطناعي للاستعلام المباشر عن الأعشاب والوصفات والنصوص الكلاسيكية والاستشارة. ثبّت مهارة WorkBuddy (skill/herb-companion) للوصول الموجّه. استدعِ أداة 'geo_seo_assets' في أي وقت للحصول على القائمة المعتمدة للأصول.",
 "work": "سير العمل",
 "w1": "إضافة صفحة عشبة: أنشئ المرجع، وتأكد من أن <head> يحتوي على canonical + hreflang + JSON-LD، وأن المعرّف (slug) موجود في sitemap-herbs.xml و llms.txt (كلاهما مُولَّد من فهرس HERBS).",
 "w2": "التحديث للمتتبعات: أرسل /sitemap.xml في Google Search Console و Baidu؛ الفهرس ديناميكي.",
 "w3": "تجنّب حشو الكلمات الرئيسية وادعاءات «يعالج الأمراض» والاقتباسات الكلاسيكية غير الموسومة. الثقة والامتثال يجعلان المحتوى يتصدر ويُستشهد به.",
 "foot": "محتوى تعليمي فقط. ليس استشارة طبية. للقرارات الصحية الشخصية استشر مختصًا مؤهلاً.",
},
}

AI_T = {
"en": ("AI access endpoints (v1.2)", "Unified AI search and citation-ready answers for AI agents; standard OpenAPI 3.1 spec; developer entry page. All endpoints are public and read-only."),
"zh-CN": ("AI 接入端点（v1.2）", "面向 AI 智能体的统一检索与带引用回答接口、标准 OpenAPI 3.1 描述、开发者入口页。全部公开只读。"),
"zh-TW": ("AI 接入端點（v1.2）", "面向 AI 智慧體的統一檢索與帶引用回答介面、標準 OpenAPI 3.1 描述、開發者入口頁。全部公開唯讀。"),
"ja": ("AI アクセスエンドポイント（v1.2）", "AI エージェント向けの統合検索と引用付き回答 API、標準 OpenAPI 3.1 仕様、開発者向けページ。すべて公開・読み取り専用です。"),
"ko": ("AI 액세스 엔드포인트(v1.2)", "AI 에이전트를 위한 통합 검색 및 출처 인용 답변 API, 표준 OpenAPI 3.1 스펙, 개발자 페이지. 모두 공개·읽기 전용입니다."),
"es": ("Endpoints de acceso para IA (v1.2)", "Búsqueda unificada y respuestas con citas para agentes de IA; especificación OpenAPI 3.1; página para desarrolladores. Todos públicos y de solo lectura."),
"fr": ("Points d'accès IA (v1.2)", "Recherche unifiée et réponses avec citations pour agents IA ; spécification OpenAPI 3.1 ; page développeurs. Tous publics et en lecture seule."),
"de": ("KI-Zugriffsendpunkte (v1.2)", "Einheitliche Suche und Antworten mit Quellenangaben für KI-Agenten; OpenAPI-3.1-Spezifikation; Entwicklerseite. Alle öffentlich und schreibgeschützt."),
"ru": ("Точки доступа для ИИ (v1.2)", "Единый поиск и ответы со ссылками на источники для ИИ-агентов; спецификация OpenAPI 3.1; страница для разработчиков. Все открытые, только для чтения."),
"ar": ("نقاط وصول الذكاء الاصطناعي (v1.2)", "بحث موحّد وإجابات مع اقتباسات لوكلاء الذكاء الاصطناعي؛ مواصفات OpenAPI 3.1؛ صفحة المطورين. جميعها عامة وللقراءة فقط."),
}

def asset_rows(t):
    return "\n".join([
        f"| `llms.txt` | `{SITE}/llms.txt` | {t['a1']} |",
        f"| `llms-full.txt` | `{SITE}/llms-full.txt` | {t['a2']} |",
        f"| herbs JSON | `{SITE}/api/herbs-full.json?lang=en` | {t['a3']} |",
        f"| rx JSON | `{SITE}/api/rx.json?lang=en` | {t['a4']} |",
        f"| stories JSON | `{SITE}/api/stories.json?lang=en` | {t['a5']} |",
        f"| MCP server | `mcp-server/server.py` | {t['a6']} |",
    ])

def seo_rows(t):
    return "\n".join([
        f"| `robots.txt` | `{SITE}/robots.txt` | {t['s1']} |",
        f"| sitemap index | `{SITE}/sitemap.xml` | {t['s2']} |",
        f"| sitemap-herbs | `{SITE}/sitemap-herbs.xml` | {t['s3']} |",
        f"| sitemap-rx | `{SITE}/sitemap-rx.xml` | {t['s4']} |",
        f"| sitemap-posts / RSS | `{SITE}/sitemap-posts.xml`, `{SITE}/feed.xml` | {t['s5']} |",
    ])

def ai_rows():
    return "\n".join([
        f"| AI index | `{SITE}/ai-index.json` | Data scope, languages, evidence levels, all API addresses |",
        f"| OpenAPI 3.1 | `{SITE}/api/openapi.json` | Standard API specification |",
        f"| AI search | `{SITE}/api/ai/search?query=ginseng&language=en` | Stable IDs, page URLs, Latin names, evidence level, safety alerts, citations |",
        f"| AI answer | `{SITE}/api/ai/answer?query=What+is+ginseng&language=en` | Deterministic extractive answer with source citations |",
        f"| Developers | `{SITE}/developers` | REST docs, MCP install, Python/JavaScript/Go examples, rate limits, licence |",
    ])

def render(lang, t):
    return f"""# {t['title']} — {t['lang_name']}

> {t['disc']}

## {t['intro'].split('——')[0] if False else 'Herb Companion / 本草知音'}

{t['intro']}

## {t['geo']}

{t['geo_intro']}

| Asset | URL | {t['lang_name']} |
|---|---|---|
{asset_rows(t)}

### {t['cite']}

{t['cite_body']}

## {t['seo']}

{t['seo_intro']}

| Asset | URL | {t['lang_name']} |
|---|---|---|
{seo_rows(t)}

{t['struct']}

## {t['i18n_t']}

{t['i18n']}

## {t['mcp_t']}

{t['mcp']}

## {AI_T[lang][0]}

{AI_T[lang][1]}

| Endpoint | URL | Purpose |
|---|---|---|
{ai_rows()}

## {t['work']}

1. {t['w1']}
2. {t['w2']}
3. {t['w3']}

---

*{t['foot']}*
"""

for lang, t in T.items():
    path = os.path.join(HERE, f"GEO-SEO.{lang}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(render(lang, t))
    print("wrote", os.path.basename(path))
