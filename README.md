# Olostep Plugin for Claude Code

Turn any website into clean, LLM-ready markdown or structured data, and manage your Olostep account, directly from Claude Code. The plugin connects to Olostep's hosted MCP server: sign in with your Olostep account, no API key to paste.

## Features

- **Scrape** — Extract content from any webpage as markdown, HTML, JSON, or text
- **Search** — Search the web and get structured results
- **Crawl** — Autonomously discover and scrape entire websites
- **Map** — Discover all URLs on a site for analysis
- **Batch** — Scrape up to 100,000 URLs in parallel
- **AI Answers** — Get AI-powered answers with citations and sources
- **Account** — Check credits, usage, API keys, plan and team from the chat

All with automatic JavaScript rendering, anti-bot handling, and proxy rotation built in.

## Installation

### One-Click Install (Claude Code)

Run in Claude Code:

```
/install-plugin olostep
```

### Manual Install

```bash
claude plugin add olostep/olostep-claude-code-plugin
```

## Setup

After installing, sign in once:

1. Run `/mcp`, select **olostep** and choose **Authenticate**
2. Sign in to Olostep in the browser (new accounts get 500 free credits) and approve the connection
3. Start scraping! `/olostep:setup` walks you through these steps if you get stuck

## Available Commands

| Command | Description |
|---------|-------------|
| `/olostep:setup` | Sign in to Olostep and check the connection |
| `/olostep:scrape` | Extract content from a single webpage |
| `/olostep:search` | Search the web for information |
| `/olostep:crawl` | Crawl an entire website from a start URL |
| `/olostep:map` | Discover all URLs on a website |
| `/olostep:batch` | Batch scrape up to 100,000 URLs |
| `/olostep:answers` | Get AI-powered answers with citations |
| `/olostep:account` | Check credits, usage, API keys, plan and team |

## Usage Examples

### Scrape a webpage
```
/olostep:scrape https://example.com
```

### Search the web
```
/olostep:search latest AI frameworks 2026
```

### Crawl a documentation site
```
/olostep:crawl https://docs.example.com 50
```

### Map a website's structure
```
/olostep:map https://example.com
```

### Batch scrape multiple URLs
```
/olostep:batch https://example.com/page1, https://example.com/page2, https://example.com/page3
```

### Get AI-powered answers
```
/olostep:answers What are the pricing plans for [product]?
```

### Check your credits
```
/olostep:account How many credits do I have left?
```

## MCP Tools

You can also use Olostep's tools directly in conversation. Ask Claude to scrape a URL, search the web, check your credits or create an API key. The hosted server (`https://use.olostep.com/mcp`) has tools for most of the Olostep dashboard. The main ones:

| Tool | Description |
|------|-------------|
| `scrape_create` | Scrape one URL (markdown, HTML, text, JSON, screenshot) |
| `search_create` | Search the web: URL, title and description per result, optionally with page content |
| `answer_create` | AI-powered answers with sources, optionally as JSON |
| `extraction_run` | Extract structured fields from one page |
| `map_create` | List a site's URLs |
| `crawl_create` | Crawl a website from a start URL |
| `batch_create` | Scrape a list of URLs in one background job |
| `content_retrieve` | Read a page already scraped, crawled or batched (no credits) |
| `credits_balance` | Your credit balance, plan and expiry |
| `credits_history` | Daily credit usage |
| `api_keys_list` / `api_keys_create` | List or create API keys |
| `docs_search` | Search the Olostep docs and pricing pages |

## Configuration

The plugin's `.mcp.json` adds the hosted server:

```json
{
  "mcpServers": {
    "olostep": {
      "type": "http",
      "url": "https://use.olostep.com/mcp"
    }
  }
}
```

No API key or environment variable is needed. To switch accounts, clear the olostep authentication in `/mcp` and sign in again. Your own code still uses an API key: create one with `/olostep:account` or in the [dashboard](https://www.olostep.com/dashboard/api-keys).

## Pricing

- **Free tier**: 500 free credits
- Sign up at [olostep.com/auth](https://olostep.com/auth)
- See full pricing at [olostep.com/pricing](https://olostep.com/pricing)

## Links

- [Olostep Website](https://olostep.com)
- [API Documentation](https://docs.olostep.com)
- [Sign up](https://olostep.com/auth)
- [Hosted MCP server](https://use.olostep.com/mcp)
- [GitHub](https://github.com/olostep)

## License

MIT License — see [LICENSE](LICENSE) for details.
