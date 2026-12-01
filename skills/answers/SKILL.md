---
name: answers
description: Get AI-powered answers with citations and sources from the web using Olostep
argument-hint: <question>
---

# Olostep Answers

Research a question on the live web and get an answer with its sources, optionally as JSON in the shape you want.

## Instructions

When the user asks a question to answer from the web (via `$ARGUMENTS` or in conversation):

1. Call `mcp__olostep__answer_create` with the question as `task`.
2. For structured output, pass `json_schema`: an object whose keys are the fields you want, with empty values, such as `{"ceo": "", "founded": ""}`.
3. The answer is in `result.json_content` (a JSON string) with its sources. Present the answer and cite the sources.
4. Fields the web could not confirm come back as `NOT_FOUND`. Say so instead of guessing.

## Parameters
- **task**: The question or research task (required)
- **json_schema**: The shape of the answer, such as `{"name": "", "price": "", "features": []}`

## Examples

- `/olostep:answers` `Who is the CEO of Stripe and when was it founded?`
- `/olostep:answers` `What does the Vercel Pro plan cost per month?`
- `/olostep:answers` `Latest stable version of Next.js` with `{"version": "", "release_date": ""}`

## Tips
- Use `json_schema` when the answer goes into code or a table
- For a list of items on one page (a price table, latest posts), scrape that page instead
- `mcp__olostep__answer_get` reads a past answer again for free
- Combine with `/olostep:scrape` to read a cited source in full
