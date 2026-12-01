---
name: crawl
description: Autonomously crawl an entire website starting from a URL, following links to discover and scrape pages
argument-hint: <start_url> [max_pages]
---

# Olostep Crawl

Crawl a site from a start URL, following links and scraping each page. Use it for a docs section, a blog or a knowledge base.

## Instructions

When the user wants to crawl a site (via `$ARGUMENTS` or in conversation):

1. Call `mcp__olostep__crawl_create` with `start_url` and `max_pages`. Use `max_pages: 10` unless the user says otherwise. `max_pages` also caps the cost.
2. To stay in one section, set `include_urls` (for example `["/docs/**"]`) and `exclude_urls`.
3. The crawl runs in the background, usually 1-10 minutes. Poll `mcp__olostep__crawl_get` until `status` is `completed`.
4. `mcp__olostep__crawl_pages` lists the crawled pages (`url` and `retrieve_id`). Read a page with `mcp__olostep__content_retrieve` and `content: "inline"`.
5. Summarize what was crawled and read individual pages only when needed.

## Parameters
- **start_url**: Where the crawl starts (required)
- **max_pages**: Most pages to crawl (required)
- **max_depth**: How many links deep to follow
- **include_urls** / **exclude_urls**: Path globs to follow or skip. Excludes win over includes
- **include_subdomain**: Also follow subdomains
- **scrape_options**: How each page is scraped, such as `{"formats": ["markdown"]}`

## Examples

- `/olostep:crawl` `https://docs.example.com`: crawl 10 pages of the docs
- `/olostep:crawl` `https://example.com/blog 50`: crawl up to 50 blog pages

## Tips
- Confirm with the user before crawling more than a few hundred pages
- Map the site first with `/olostep:map` to pick the right `include_urls`
- To save every page as files, suggest the Olostep CLI: `olostep crawl pages <crawl_id> --save <dir>`
- To read only one page, use `/olostep:scrape` instead
