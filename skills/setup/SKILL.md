---
name: setup
description: Connect Claude Code to Olostep by signing in with your Olostep account
disable-model-invocation: true
---

# Olostep Setup

The plugin connects Claude Code to Olostep's hosted MCP server (`https://use.olostep.com/mcp`). The user signs in with their Olostep account in the browser. There is no API key to copy.

## Steps

1. Ask the user to run `/mcp`, select **olostep** and choose **Authenticate**. A browser window opens.
2. In the browser, the user signs in to Olostep (or creates a free account, which includes 500 credits) and approves the connection.
3. Back in Claude Code, check the connection with `mcp__olostep__credits_balance` and tell the user their balance.
4. Suggest a first task: `/olostep:scrape https://example.com` or `/olostep:account How many credits do I have left?`

## Without the plugin

To add the server by hand:

```bash
claude mcp add --transport http olostep https://use.olostep.com/mcp
```

Then run `/mcp` and authenticate as above.

## API keys for code

The MCP server needs no key, but the user's own code (SDK or API calls) does. Create one with `/olostep:account Create an API key called <name>`, or at https://www.olostep.com/dashboard/api-keys

## Troubleshooting

- **401 or "authentication required"**: run `/mcp`, select **olostep** and authenticate again.
- **Wrong account**: in `/mcp`, clear the olostep authentication, then sign in with the right account.
- **writes_disabled**: the server refused a change for now. Read tools still work. Try again later or use the dashboard.

## Notes
- Documentation: https://docs.olostep.com
- Pricing and plans: https://www.olostep.com/pricing
