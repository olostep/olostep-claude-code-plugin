---
name: batch
description: Scrape up to 100,000 URLs in a single batch operation using Olostep
argument-hint: <url1,url2,...>
---

# Olostep Batch Scrape

Scrape a list of URLs you already have in one background job. A batch takes up to 100,000 URLs.

## Instructions

When the user wants to scrape many URLs (via `$ARGUMENTS` or in conversation):

1. Collect the URLs. Give each a `custom_id` when the user needs to match results back to rows.
2. Call `mcp__olostep__batch_create` with `items`: `[{"url": "...", "custom_id": "..."}]`. One call takes up to 10,000 URLs. For up to 100,000 URLs in one batch, use the Olostep API, SDK or CLI.
3. The batch runs in the background, usually 5-8 minutes. Poll `mcp__olostep__batch_get` until `status` is `completed`.
4. `mcp__olostep__batch_items` lists the results (`custom_id`, `url`, `retrieve_id`). Read a page with `mcp__olostep__content_retrieve` and `content: "inline"`.
5. Summarize counts and show a few items. Don't read every item into the conversation.

## Parameters
- **items**: `[{url, custom_id?}]` (required)
- **country**: Country code for every page, such as `US`
- **parser**: A parser applied to every page, such as `{"id": "@olostep/amazon-product"}`

## Examples

- `/olostep:batch` `https://example.com/a, https://example.com/b`: scrape two URLs
- Map a site with `/olostep:map`, then batch the URLs it found

## Tips
- Confirm with the user before batching more than a few hundred URLs
- `mcp__olostep__batch_export` gives one download link for the whole batch
- To save every page as files, suggest the Olostep CLI: `olostep batch items <batch_id> --save <dir>`
