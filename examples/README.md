# MCP client configuration examples / MCP 客户端配置示例

Replace `/path/to/herb-companion-mcp` with the absolute path where you cloned this repo,
and use the Python executable available on your system (`python` / `python3`).

## Claude Desktop
Config file:
- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`

Use `claude-desktop.json` in this folder. Restart Claude Desktop afterwards.

## Cursor
Settings → MCP → Add new global MCP server, then paste the same JSON.

## WorkBuddy
Two options:
1. **Skill** (guided access, no config): copy `skill/herb-companion/` to `~/.workbuddy/skills/`.
2. **MCP**: add the server via the connector/menu; the stdio command is
   `python <repo>/mcp-server/server.py`.

## Verify / 验证
Run the server manually and confirm it doesn't print errors (it waits on stdin):
```bash
python mcp-server/server.py
```
Then ask your client to list tools — you should see 13 tools including `health` and `geo_seo_assets`.
