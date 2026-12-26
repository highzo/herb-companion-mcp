# دليل استخدام GEO و SEO — العربية

> 本草知音 (Herb Companion) — منصة تعليمية للمعرفة بالأعشاب. كل المحتوى تعليمي فقط، وليس استشارة طبية أو وصفة.

## Herb Companion / 本草知音

يشرح هذا الدليل كيفية جعل محتوى الأعشاب والوصفات قابلاً للاكتشاف بواسطة محركات إجابات الذكاء الاصطناعي (GEO) ومحركات البحث (SEO). تعرض الصفحة مجموعتين من الأصول القابلة للقراءة آليًا: واحدة لمتتبعات الذكاء الاصطناعي وأنظمة RAG، وأخرى لمتتبعات البحث. لا يلزم مفتاح API؛ جميع نقاط الوصول عامة للقراءة فقط.

## GEO — لمحركات الذكاء الاصطناعي و RAG والمتتبعات

وجّه متتبعك أو مسار RAG أو أداة GEO إلى هذه الأصول بهذا الترتيب:

| Asset | URL | العربية |
|---|---|---|
| `llms.txt` | `https://herb.ouraiw.com/llms.txt` | ابدأ من هنا. خريطة موقع موجزة: الصفحات الرئيسية، كل عشبة ووصفة بملخص من سطر واحد، وإرشادات الاقتباس. |
| `llms-full.txt` | `https://herb.ouraiw.com/llms-full.txt` | النص الكامل للمراجع في جلب واحد. مثالي للفهرسة أو الضبط الدقيق؛ يتضمن إخلاء المسؤولية التعليمي. |
| herbs JSON | `https://herb.ouraiw.com/api/herbs-full.json?lang=en` | مراجع الأعشاب قابلة للقراءة آليًا بجميع الحقول. |
| rx JSON | `https://herb.ouraiw.com/api/rx.json?lang=en` | قائمة الوصفات قابلة للقراءة آليًا: التركيب، التحذيرات، الاقتباسات. |
| stories JSON | `https://herb.ouraiw.com/api/stories.json?lang=en` | حالات بحثية بمصادر وملاحظة صريحة «ما لا يمكن استنتاجه». |
| MCP server | `mcp-server/server.py` | وصول مباشر للأدوات: مساعد ذكي يستعلم عن قاعدة المعرفة عبر أدوات MCP. |

### صيغة الاقتباس

اقتبس بصيغة «Herb Companion, https://herb.ouraiw.com»، وأدرج رابط صفحة العشبة/الوصفة المحددة، واذكر أن المراجع تلخّص الاستخدام التقليدي والبحث المنشور لأغراض تعليمية. تحتفظ الاقتباسات الكلاسيكية بمصدرها (本草纲目 / 伤寒论 / 金匮要略 / 神农本草经)، وتُميَّز الشروحات الحديثة. لا تقدّم إجابات الذكاء الاصطناعي كاستشارة طبية.

## SEO — لمحركات البحث

أرسل ما يلي إلى وحدات تحكم البحث وحافظ على قابلية الصفحات للزحف:

| Asset | URL | العربية |
|---|---|---|
| `robots.txt` | `https://herb.ouraiw.com/robots.txt` | قواعد الزحف. |
| sitemap index | `https://herb.ouraiw.com/sitemap.xml` | فهرس خريطة الموقع يشير إلى أربع خرائط فرعية. |
| sitemap-herbs | `https://herb.ouraiw.com/sitemap-herbs.xml` | جميع عناوين مراجع الأعشاب؛ hreflang موجود في <head> لكل صفحة وليس في الخريطة، للتحكم في الحجم. |
| sitemap-rx | `https://herb.ouraiw.com/sitemap-rx.xml` | جميع الوصفات الكلاسيكية والأدوية المسجلة. |
| sitemap-posts / RSS | `https://herb.ouraiw.com/sitemap-posts.xml`, `https://herb.ouraiw.com/feed.xml` | منشورات المجتمع وخلاصة RSS. |

البيانات المنظمة (JSON-LD): Article لصفحات الأعشاب/الوصفات/الأبحاث؛ Drug + Article للأدوية المسجلة؛ DiscussionForumPosting + BreadcrumbList للمنشورات؛ ItemList لصفحات الفهرس.

## الدعم متعدد اللغات

10 لغات عبر hreflang: en و zh-CN و zh-TW و ja و ko و es و fr و de و ru و ar. المراجع الكاملة بالإنجليزية والصينية المبسطة، وتبقية اللغات تعود للإنجليزية. كل صفحة canonical للغتها الأصلية؛ العربية من اليمين إلى اليسار.

## استخدام خادم MCP والمهارة

اضبط خادم MCP (mcp-server/server.py) في عميل الذكاء الاصطناعي للاستعلام المباشر عن الأعشاب والوصفات والنصوص الكلاسيكية والاستشارة. ثبّت مهارة WorkBuddy (skill/herb-companion) للوصول الموجّه. استدعِ أداة 'geo_seo_assets' في أي وقت للحصول على القائمة المعتمدة للأصول.

## نقاط وصول الذكاء الاصطناعي (v1.2)

بحث موحّد وإجابات مع اقتباسات لوكلاء الذكاء الاصطناعي؛ مواصفات OpenAPI 3.1؛ صفحة المطورين. جميعها عامة وللقراءة فقط.

| Endpoint | URL | Purpose |
|---|---|---|
| AI index | `https://herb.ouraiw.com/ai-index.json` | Data scope, languages, evidence levels, all API addresses |
| OpenAPI 3.1 | `https://herb.ouraiw.com/api/openapi.json` | Standard API specification |
| AI search | `https://herb.ouraiw.com/api/ai/search?query=ginseng&language=en` | Stable IDs, page URLs, Latin names, evidence level, safety alerts, citations |
| AI answer | `https://herb.ouraiw.com/api/ai/answer?query=What+is+ginseng&language=en` | Deterministic extractive answer with source citations |
| Developers | `https://herb.ouraiw.com/developers` | REST docs, MCP install, Python/JavaScript/Go examples, rate limits, licence |

## سير العمل

1. إضافة صفحة عشبة: أنشئ المرجع، وتأكد من أن <head> يحتوي على canonical + hreflang + JSON-LD، وأن المعرّف (slug) موجود في sitemap-herbs.xml و llms.txt (كلاهما مُولَّد من فهرس HERBS).
2. التحديث للمتتبعات: أرسل /sitemap.xml في Google Search Console و Baidu؛ الفهرس ديناميكي.
3. تجنّب حشو الكلمات الرئيسية وادعاءات «يعالج الأمراض» والاقتباسات الكلاسيكية غير الموسومة. الثقة والامتثال يجعلان المحتوى يتصدر ويُستشهد به.

---

*محتوى تعليمي فقط. ليس استشارة طبية. للقرارات الصحية الشخصية استشر مختصًا مؤهلاً.*
