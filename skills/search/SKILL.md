---
name: search
description: Search the web using Olostep and get structured results with scraped content
argument-hint: <query>
---

# Olostep Search

Search the live web and get a list of results with their URL, title and description.

## Instructions

When the user gives a search query (via `$ARGUMENTS` or in conversation):

1. Call `mcp__olostep__search_create` with the `query`.
2. Return the results with their titles, URLs and descriptions.
3. To limit the sources, set `options.include_domains` or `options.exclude_domains` (bare hosts like `nextjs.org`).
4. If the user needs the content of the results, set `options.scrape_options` to get each result page as markdown in the same call. Each scraped page costs extra credits.
5. If the user wants an answer rather than links, use `mcp__olostep__answer_create` (see `/olostep:answers`).
6. To find pages within one site, use `mcp__olostep__map_create` with the site URL and a `search_query`.

## Parameters
- **query**: What to search for (required)
- **options.limit**: Number of results, 1-25 (default 12)
- **options.include_domains** / **options.exclude_domains**: Only return, or never return, these domains
- **options.scrape_options**: `{"formats": ["markdown"]}` to also get each result page's content

## Examples

- `/olostep:search` `latest AI agent frameworks`: search the web
- `/olostep:search` `Next.js caching on nextjs.org`: search one site's pages
- `/olostep:search` `best Postgres hosting with page content`: results plus each page as markdown

## Tips
- Use specific, descriptive queries for the best results
- `mcp__olostep__search_get` reads a past search again for free
- Combine with `/olostep:scrape` to read one result in full
