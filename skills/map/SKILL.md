---
name: map
description: Discover and list all URLs on a website for site analysis and planning
argument-hint: <website_url>
---

# Olostep Map

List a site's URLs without their content. Use it to plan what to scrape, find a section, or feed a batch.

## Instructions

When the user wants a site's URLs (via `$ARGUMENTS` or in conversation):

1. Call `mcp__olostep__map_create` with the site `url`.
2. To find specific pages, set `search_query` (for example `pricing` or `api reference`). Results are ranked by it.
3. To narrow by path, set `include_urls` or `exclude_urls` globs such as `/blog/**`.
4. The tool returns the total count and the first URLs (`limit`, default 100, up to 1,000). Don't try to list a whole large site here.
5. Present the URLs grouped by section.

## Parameters
- **url**: The site URL (required)
- **search_query**: Rank URLs by this query
- **include_urls** / **exclude_urls**: Path globs to keep or skip, such as `/docs/**`
- **top_n**: Most URLs to find
- **limit**: How many of the found URLs to return here (default 100, up to 1,000)
- **include_subdomain**: Also list subdomains

## Examples

- `/olostep:map` `https://example.com`: list the site's URLs
- `/olostep:map` `https://docs.example.com authentication`: find the auth pages in a docs site
- `/olostep:map` `https://example.com /blog/**`: only blog URLs

## Tips
- Map before a crawl to see the site's structure
- Feed the URLs into `/olostep:batch` to scrape them
- For the full list of a large site, suggest the Olostep CLI: `olostep map <url> --save <dir>`
