# Public API contract / 公开 API 契约

Base: `https://herb.ouraiw.com` — read-only, no key, no personal data. Browser-style User-Agent recommended.

## Languages & enums
- `lang`: `en, zh-CN, zh-TW, ja, ko, es, fr, de, ru, ar` (default `en`; en/zh-CN have full text, others fall back to English).
- `tradition` / `trad`: `tcm, ayurveda, european, kampo, korean, miao, folk` or `all`.
- `kind`: `formula` (classical 经方) or `patent` (中成药).

## Endpoints

### GET /api/health
`{"ok":true,"ts":...,"herbs":1817,"articles":10}`

### GET /api/herbs
Params: `lang, q, cat, trad, offset, limit` (limit 1–200, default 60).
Returns `{"count":int,"items":[{slug,name,pinyin,latin,cat,actions,tradition,tradition_name}],"traditions":[{key,name}]}`.
Use `q` for Chinese name, English name, pinyin or latin name.

### GET /api/herbs/{slug}
Returns `{herb, localized, pairs, name, cat_label, evidence, classics}`.
`herb` holds all bilingual fields: `name, nature, meridians, actions, indications, dosage, cautions,
pairs, research, evidence, alias, latin, pinyin, slug, cat` plus `tradition`. `classics` are cross-linked
passages with `book/chapter/text/label/classic`.

### GET /api/rx
Params: `lang, kind, cat, q, offset, limit` (limit 1–100, default 40).
Returns `{"kind,count,offset,limit,cats,items:[{kind,slug,cat,cat_key,zh,en,pinyin,title,alias,actions,otc,form,summary,conds}]}`.

### GET /api/rx/{kind}/{slug}
Returns composition with doses, preparation, indications, actions, modifications, source text, cautions,
`herb_items` (linked herbs with slug+name). Doses are quoted as recorded in the source, not instructions.

### GET /api/classics
Params: `q, limit` (1–8). Returns `{"query,count,items:[{book,chapter,name,text,classic,label,score}]}`.
`classic:true` = original text (本草纲目/伤寒论/金匮要略/神农本草经); `classic:false` = labelled teaching notes.

### POST /api/ai/chat
Body: `{"lang":"en","messages":[{"role":"user","content":"..."}],"stream":false}`.
Returns `{"reply":"...","refs":[...]}`. Anonymous limit 30/hour/IP. Educational only.

### GET /api/knowledge , /api/knowledge/{slug}
List / full explainer on TCM theory, diagnosis, formulas, safety.

### GET /api/stories.json?lang=en
Research cases with sources and safety notes.

### GET /api/news?lang=en&limit=30&offset=0
Research news. Returns `{"items":[...],"count":int}`.

### GET /api/i18n?lang=en
`{"lang,strings,langs,labels,roles,role_keys}` — UI strings.

### GEO/SEO assets
`/robots.txt`, `/sitemap.xml` (index), `/sitemap-{pages,herbs,rx,posts}.xml`, `/llms.txt`,
`/llms-full.txt`, `/api/herbs-full.json`, `/api/rx.json`, `/api/stories.json`, `/api/posts.json`, `/feed.xml`.
See `geo-seo.md`.

## Script CLI (stdlib only)
```
python scripts/herb_api.py <fn> [args...]
```
Functions and positional args:
- `health`
- `search_herbs <q> <lang> <cat> <tradition> <limit> <offset>`
- `get_herb <slug> <lang>`
- `search_formulas <q> <lang> <kind> <cat> <limit> <offset>`
- `get_formula <kind> <slug> <lang>`
- `search_classics <q> <limit>`
- `ask <question> <lang>`
- `list_knowledge <lang>` / `get_knowledge <slug> <lang>`
- `list_stories <lang>` / `list_news <lang> <limit> <offset>` / `i18n <lang>`
