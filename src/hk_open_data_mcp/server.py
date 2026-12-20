"""Hong Kong Open Data MCP server.

Gives AI agents (Claude, Codex, Cursor, ...) live Hong Kong public data:
weather, forecast, warnings and public holidays, from official HKO / GovHK
open-data APIs. No API key required.
"""
from __future__ import annotations

import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("hk-open-data")

HKO = "https://data.weather.gov.hk/weatherAPI/opendata/weather.php"
HOLIDAYS = "https://www.1823.gov.hk/common/ical/en.json"


async def _get(url: str, params: dict | None = None) -> dict:
    async with httpx.AsyncClient(timeout=15) as client:
        r = await client.get(url, params=params)
        r.raise_for_status()
        return r.json()


@mcp.tool()
async def hk_weather_now(lang: str = "en") -> dict:
    """Current Hong Kong weather: temperature, humidity, rainfall, UV index.

    lang: 'en', 'tc' (Traditional Chinese) or 'sc'.
    """
    return await _get(HKO, {"dataType": "rhrread", "lang": lang})


@mcp.tool()
async def hk_forecast(lang: str = "en") -> dict:
    """Hong Kong local weather forecast for today/tomorrow (HKO)."""
    return await _get(HKO, {"dataType": "flw", "lang": lang})


@mcp.tool()
async def hk_forecast_9day(lang: str = "en") -> dict:
    """Hong Kong 9-day weather forecast (HKO)."""
    return await _get(HKO, {"dataType": "fnd", "lang": lang})


@mcp.tool()
async def hk_weather_warnings(lang: str = "en") -> dict:
    """Active Hong Kong weather warnings (typhoon, rainstorm, cold, etc.)."""
    return await _get(HKO, {"dataType": "warnsum", "lang": lang})


@mcp.tool()
async def hk_public_holidays() -> dict:
    """Hong Kong public holidays (GovHK 1823 open data)."""
    return await _get(HOLIDAYS)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
