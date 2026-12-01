---
name: scrape
description: Scrape a single webpage and extract its content as markdown, HTML, JSON, or text using Olostep
argument-hint: <url> [format]
---

# Olostep Scrape

Read one web page as clean markdown. Olostep renders JavaScript and handles anti-bot protection.

## Instructions

When the user gives a URL (via `$ARGUMENTS` or in conversation):

1. Call `mcp__olostep__scrape_create` with `url_to_scrape`. Set `content: "inline"` to get the page text in the reply. Without it, the tool returns hosted links and sizes only.
2. Keep the default markdown unless the user wants another format.
3. If the page comes back empty or half loaded, retry with `wait_before_scraping: 3000`.
4. For a country's version of a page, set `country` (for example `GB`).
5. For specific fields instead of the whole page, use `mcp__olostep__extraction_run` (see `/olostep:extract-schema`).

## Parameters
- **url_to_scrape**: The page URL (required)
- **content**: `"inline"` to read the page text here; `max_chars` caps it (default 4,000, up to 20,000)
- **formats**: `markdown` (default), `html`, `text`, `json`, `raw_pdf` or `screenshot`. `json` needs `parser` or `llm_extract`
- **wait_before_scraping**: Milliseconds to wait for the page to load (0-60,000)
- **country**: Country code such as `US`, `GB` or `CA`
- **parser**: A parser for a known site, such as `{"id": "@olostep/amazon-product"}`

## Examples

- `/olostep:scrape` `https://example.com`: the page as markdown
- `/olostep:scrape` `https://example.com/pricing as html`: the page's HTML
- `/olostep:scrape` `https://amazon.com/dp/B0... with the amazon-product parser`: structured product data

## Tips
- Every result has a `retrieve_id`. `mcp__olostep__content_retrieve` reads the stored page again for free.
- Hosted links are public for about 7 days. Share them only with the user who asked.
- To save pages as files, suggest the Olostep CLI: `olostep scrape <url> --save <dir>`.
