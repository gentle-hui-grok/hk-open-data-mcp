# hk-open-data-mcp 🇭🇰

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-gentle-hui-grok-hk-open-data-mcp-480a631f/badge.svg)](https://www.tensorblock.co/mcp/servers/github-gentle-hui-grok-hk-open-data-mcp-480a631f)

[![Stars](https://img.shields.io/github/stars/gentle-hui-grok/hk-open-data-mcp?style=flat)](https://github.com/gentle-hui-grok/hk-open-data-mcp/stargazers) [![Release](https://img.shields.io/github/v/release/gentle-hui-grok/hk-open-data-mcp)](https://github.com/gentle-hui-grok/hk-open-data-mcp/releases) [![License: MIT](https://img.shields.io/github/license/gentle-hui-grok/hk-open-data-mcp)](https://github.com/gentle-hui-grok/hk-open-data-mcp/blob/main/LICENSE)

[![gentle-hui-grok/hk-open-data-mcp MCP server](https://glama.ai/mcp/servers/gentle-hui-grok/hk-open-data-mcp/badges/score.svg)](https://glama.ai/mcp/servers/gentle-hui-grok/hk-open-data-mcp)

**Give your AI agent live Hong Kong data.** An [MCP](https://modelcontextprotocol.io)
server that connects Claude, Codex, Cursor and other AI tools to official
Hong Kong open data — weather, forecasts, typhoon/rainstorm warnings and
public holidays. No API key, no signup.

> Ask your agent: *"What's the weather in Hong Kong right now? Any warnings?
> Is next Monday a public holiday?"* — and it just knows.

## Tools

| Tool | What it returns | Source |
|---|---|---|
| `hk_weather_now` | Temperature, humidity, rainfall, UV index | Hong Kong Observatory |
| `hk_forecast` | Local forecast, today & tomorrow | Hong Kong Observatory |
| `hk_forecast_9day` | 9-day forecast | Hong Kong Observatory |
| `hk_weather_warnings` | Active typhoon / rainstorm / cold warnings | Hong Kong Observatory |
| `hk_public_holidays` | Public holidays | GovHK (1823) |

All tools accept `lang`: `en`, `tc` （繁體中文） or `sc` （简体中文）.

## Quick start

```bash
uvx hk-open-data-mcp
```

### Claude Code / Claude Desktop

```json
{
  "mcpServers": {
    "hk-open-data": {
      "command": "uvx",
      "args": ["hk-open-data-mcp"]
    }
  }
}
```

### Cursor / Codex / other MCP clients

Same config: command `uvx`, args `["hk-open-data-mcp"]`.

## Roadmap

- [ ] MTR / bus real-time arrivals
- [ ] Lunar calendar & 黃曆 (almanac 宜忌）
- [ ] Air quality (AQHI)
- [ ] District-level rainfall & temperature stations

## License

MIT. Data © Hong Kong Observatory / GovHK open data.
