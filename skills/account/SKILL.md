---
name: account
description: Check Olostep credits, usage, API keys, plan and team from the conversation
argument-hint: <question about your account>
---

# Olostep Account

Check the user's Olostep credits, usage, API keys, plan and team from the conversation.

## Instructions

When the user asks about their Olostep account (via `$ARGUMENTS` or in conversation):

1. Read before acting. Use the read tools below and answer from their results. Never guess a balance, plan or date.
2. For anything not covered here (billing changes, monitors, parsers, research agents), call `mcp__olostep__read_skill` with `dashboard` and follow it.
3. Ask before any change. Tools that change the account run as soon as they are called; pass `preview: true` first to show what would happen.

## Read tools

| The user wants | Use |
| --- | --- |
| Credit balance, plan and expiry | `mcp__olostep__credits_balance` |
| Daily credit usage | `mcp__olostep__credits_history` (`start_date`, `end_date`, default last 30 days) |
| Recent API requests | `mcp__olostep__usage_requests` |
| Their API keys | `mcp__olostep__api_keys_list` (names and `key_id`, never key values) |
| Plan and subscription | `mcp__olostep__billing_subscription`, `mcp__olostep__billing_plans` |
| Invoices | `mcp__olostep__billing_invoices` |
| Team and members | `mcp__olostep__team_info`, `mcp__olostep__team_members` |
| Account details | `mcp__olostep__account_info` |

## Changes

- **New API key**: `mcp__olostep__api_keys_create` with `api_key_name`. The key value is shown on the API keys page (`mcp__olostep__api_keys_manage` gives the link), not in the conversation.
- **Cards, invoices or subscription**: `mcp__olostep__billing_portal` returns a secure link to manage them in the browser.
- **Revoking keys or cancelling a plan** may be switched off on the server (`destructive_disabled`). Then send the user to the dashboard: https://www.olostep.com/dashboard/api-keys

## Examples

- `/olostep:account` `How many credits do I have left?`
- `/olostep:account` `Show my usage this month`
- `/olostep:account` `Create an API key called staging`

## Tips
- Never ask for or repeat passwords, card details or key values
- Share the dashboard link when the user is better served by the page
- If something fails or is missing, `mcp__olostep__feedback` sends a note to the Olostep team
