# Changelog

## 1.1.0 (2026-11-30)

### Changed

- The plugin now connects to Olostep's hosted MCP server, `https://use.olostep.com/mcp`, instead of running `olostep-mcp` locally with an API key. Users sign in with their Olostep account in the browser (`/mcp` → olostep → Authenticate); `OLOSTEP_API_KEY` is no longer needed for the MCP tools.
- Skills use the hosted server's tool names: `scrape_create`, `search_create`, `answer_create`, `map_create`, `crawl_create` with `crawl_get` and `crawl_pages`, `batch_create` with `batch_get` and `batch_items`, and `content_retrieve` to read stored pages. Scrape and retrieve return links by default; skills pass `content: "inline"` when they need the page text.
- `/olostep:setup` walks through sign-in instead of asking for an API key.
- The integrate skill's REST example for answers sends `json_format` (the API field) instead of `json`. Its MCP section points to the hosted server, and its migration notes no longer name other providers.

### Added

- `/olostep:account`: check credits, daily usage, API keys, plan and team, and create API keys, from the chat.
- An integrity test that fails if a skill uses a retired tool name from the old server.

## 1.0.1 (2026-11-22)

### Fixed

- Skills now use the tools the current MCP server exposes (`scrape_website`, `search_web`, `answers`, `batch_scrape_urls`, `get_batch_results`, `create_crawl`, `get_crawl_results`, `create_map`). The search, research, docs-to-code, migrate-code and integrate skills referenced `google_search`, `get_website_urls` and `get_webpage_content`, which the server no longer lists.
- The search skill documents the real `search_web` parameters (`limit`, `include_domains`, `exclude_domains`, `scrape_results`) instead of `country`; the crawl skill drops `follow_links`, which `create_crawl` doesn't accept.
- Batch limit corrected to 100,000 URLs per batch (README, plugin description, batch and integrate skills).
- `KNOWN_MCP_TOOLS` in the integrity tests matches the live server, so stale tool names are caught again.

## 1.0.0 (2026-02-17)

### Initial Release

- **Plugin structure** with `.claude-plugin/plugin.json` manifest
- **MCP server integration** via `olostep-mcp` npm package
- **7 skills (slash commands)**:
  - `/olostep:setup` — Configure API key
  - `/olostep:scrape` — Scrape single webpage
  - `/olostep:search` — Web search with structured results
  - `/olostep:crawl` — Autonomous website crawling
  - `/olostep:map` — Website URL discovery
  - `/olostep:batch` — Batch scrape up to 10k URLs
  - `/olostep:answers` — AI-powered answers with citations
