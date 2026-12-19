# Herb Companion — MCP Server & WorkBuddy Skill

> 本草知音：一个多语言（10 语种）的教育性草药知识平台，线上运行于 **https://herb.ouraiw.com**。
> 本仓库把它公开、只读的知识库封装成 **MCP Server** 和 **WorkBuddy Skill**，让任何 AI 助手都能实时查询，
> 并附带多语言 GEO/SEO 使用说明。

**All content is educational only — never medical advice or a prescription. / 所有内容仅用于学习，绝非医疗建议或处方。**

## What's inside / 包含什么

| 组件 | 路径 | 说明 |
|---|---|---|
| **MCP Server** | `mcp-server/` | 零依赖（纯 Python 标准库）、stdio 传输，13 个工具，直连线上公开 API |
| **WorkBuddy Skill** | `skill/herb-companion/` | 引导式访问 + 安全红线 + GEO/SEO 工作流；已通过 skill-creator 校验 |
| **多语言 GEO/SEO 文档** | `docs/GEO-SEO.<lang>.md` | 10 语种：en / zh-CN / zh-TW / ja / ko / es / fr / de / ru / ar |
| **示例配置** | `examples/` | MCP 客户端接入示例 |

### Knowledge base / 知识库规模

- **1,817 味本草专著**，覆盖 7 大体系：中医、阿育吠陀、欧洲草药、汉方、韩医、苗医、民间土方
- **1,250 首方药**：经方（含原方条文与剂量折算）+ 中成药（《中国药典》成方制剂）
- **公版典籍检索**：本草纲目、伤寒论、金匮要略、神农本草经 + 标注的现代讲解
- **AI 咨询**：带典籍引用，匿名限流 30 次/小时
- **研究案例库**：可核查来源 + 安全边界

## Quick start / 快速开始

### 1. MCP Server（推荐）

零依赖，直接运行：

```bash
python mcp-server/server.py
```

在 MCP 客户端（Claude Desktop / Cursor / WorkBuddy 等）配置，见 `mcp-server/config.example.json`：

```json
{
  "mcpServers": {
    "herb-companion": {
      "command": "python",
      "args": ["/absolute/path/to/herb-companion-mcp/mcp-server/server.py"]
    }
  }
}
```

可用的 13 个工具：

`health` · `search_herbs` · `get_herb` · `search_formulas` · `get_formula` · `search_classics` ·
`ask_herbologist` · `list_knowledge` · `get_knowledge` · `list_research_stories` · `list_news` ·
`geo_seo_assets` · `list_languages`

示例对话：
- "查一下黄芪的性味归经和禁忌" → `search_herbs` + `get_herb`
- "桂枝汤的原方组成和煎服法" → `search_formulas` + `get_formula`
- "有哪些体系收录了姜黄？" → `search_herbs(q=姜黄)` 看 `tradition` 字段
- "怎么让我的草药页面被 ChatGPT 引用？" → `geo_seo_assets`

### 2. WorkBuddy Skill

把 `skill/herb-companion/` 复制到 `~/.workbuddy/skills/`（用户级）或项目 `.workbuddy/skills/`（团队级）。
触发后 Skill 会引导调用本知识库，并强制安全红线与引用规范。

无需 MCP 也能用脚本（同样零依赖）：

```bash
python skill/herb-companion/scripts/herb_api.py search_herbs 黄芪 zh-CN all all 5 0
python skill/herb-companion/scripts/herb_api.py search_classics 桂枝汤 5
```

### 3. GEO / SEO 文档

打开对应语言版本，例如 `docs/GEO-SEO.zh-CN.md` 或 `docs/GEO-SEO.en.md`。
文档说明两类资产：

- **GEO（给 AI）**：`llms.txt`、`llms-full.txt`、各类 JSON API、MCP Server，以及引用格式。
- **SEO（给搜索引擎）**：`robots.txt`、四张 sitemap、JSON-LD 结构化数据、hreflang/canonical。

## Languages / 语言

| 语言 | GEO/SEO 文档 |
|---|---|
| English | [GEO-SEO.en.md](docs/GEO-SEO.en.md) |
| 简体中文 | [GEO-SEO.zh-CN.md](docs/GEO-SEO.zh-CN.md) |
| 繁體中文 | [GEO-SEO.zh-TW.md](docs/GEO-SEO.zh-TW.md) |
| 日本語 | [GEO-SEO.ja.md](docs/GEO-SEO.ja.md) |
| 한국어 | [GEO-SEO.ko.md](docs/GEO-SEO.ko.md) |
| Español | [GEO-SEO.es.md](docs/GEO-SEO.es.md) |
| Français | [GEO-SEO.fr.md](docs/GEO-SEO.fr.md) |
| Deutsch | [GEO-SEO.de.md](docs/GEO-SEO.de.md) |
| Русский | [GEO-SEO.ru.md](docs/GEO-SEO.ru.md) |
| العربية | [GEO-SEO.ar.md](docs/GEO-SEO.ar.md) |

## Safety / 安全说明

Model-written safety text is unreliable, so the platform uses **deterministic rules** for toxic and
banned substances (附子先煎、雄黄含砷、关木通马兜铃酸、犀角禁贸替代、十八反十九畏 …). These warnings
override any generated text. Folk remedies are labelled neutrally ("traditional use recorded in CN/US/JP/IN,
limited evidence, not a substitute for care") — never "officially approved".

## License / 许可

MIT — see [LICENSE](LICENSE). Content from the knowledge base is for education; cite the source.

## Operator / 运营方

HIGHZO LLC / 浙江嗨做科技有限公司 · mark@highzo.com · https://herb.ouraiw.com
