"""
Shared fixtures and configuration for plugin integrity tests.
"""
import os
import re
from pathlib import Path

import pytest

PLUGIN_ROOT = Path(__file__).parent.parent
SKILLS_DIR = PLUGIN_ROOT / "skills"

# Tool names served by Olostep's hosted MCP server (https://use.olostep.com/mcp).
# Refresh from its tools/list when the server adds or renames tools.
KNOWN_MCP_TOOLS = {
    "account_info",
    "affiliate_dashboard",
    "agents_get",
    "agents_list",
    "agents_request",
    "agents_run",
    "agents_run_get",
    "agents_runs",
    "answer_create",
    "answer_get",
    "api_keys_create",
    "api_keys_list",
    "api_keys_manage",
    "api_keys_revoke",
    "batch_create",
    "batch_export",
    "batch_export_status",
    "batch_get",
    "batch_items",
    "batch_list",
    "batch_update",
    "billing_auto_refill",
    "billing_auto_refill_update",
    "billing_cancel",
    "billing_checkout",
    "billing_cleanup_abandoned",
    "billing_invoices",
    "billing_payment_add",
    "billing_payment_default",
    "billing_payment_remove",
    "billing_pending_cancel",
    "billing_plans",
    "billing_portal",
    "billing_subscription",
    "billing_topups",
    "content_retrieve",
    "crawl_create",
    "crawl_get",
    "crawl_list",
    "crawl_pages",
    "credits_balance",
    "credits_history",
    "credits_reward_claim",
    "credits_rewards",
    "docs_search",
    "enrichment_extract",
    "enrichment_run",
    "extraction_run",
    "feedback",
    "integrations_config",
    "integrations_list",
    "integrations_request",
    "map_create",
    "monitors_create",
    "monitors_delete",
    "monitors_events",
    "monitors_get",
    "monitors_list",
    "monitors_logs",
    "monitors_pause",
    "monitors_planning",
    "monitors_resume",
    "monitors_run",
    "monitors_run_get",
    "monitors_share",
    "monitors_snapshot",
    "monitors_update",
    "read_skill",
    "scrape_create",
    "scrape_get",
    "search_create",
    "search_get",
    "support_contact",
    "support_resources",
    "team_domain_invite",
    "team_info",
    "team_invite",
    "team_invite_revoke",
    "team_invites",
    "team_member_role",
    "team_members",
    "team_rename",
    "team_switch",
    "team_switch_preflight",
    "usage_export",
    "usage_requests",
}

# Tool names from the old olostep-mcp server. Skills must not use them any more.
RETIRED_MCP_TOOLS = {
    "scrape_website",
    "search_web",
    "create_map",
    "create_crawl",
    "batch_scrape_urls",
    "get_batch_results",
    "get_crawl_results",
}

# Parameter names that were valid in old SDK versions but are now wrong
STALE_PARAMS = [
    "json_schema=",       # → json_format=
]

# MCP tool reference pattern (mcp__<server>__<tool>)
MCP_REF_PATTERN = re.compile(r"mcp__olostep__(\w+)")

# Bare tool names in backticks, as OpenClaw skills write them (`scrape_create`)
BACKTICK_TOOL_PATTERN = re.compile(r"`(\w+)`")

# Code block patterns
PYTHON_BLOCK_RE = re.compile(r"```python\n(.*?)```", re.DOTALL)
TS_BLOCK_RE = re.compile(r"```typescript\n(.*?)```", re.DOTALL)
JS_BLOCK_RE = re.compile(r"```(?:js|javascript)\n(.*?)```", re.DOTALL)


def all_skill_files():
    return sorted(SKILLS_DIR.glob("*/SKILL.md"))


@pytest.fixture(scope="session")
def api_key():
    key = os.getenv("OLOSTEP_API_KEY")
    if not key:
        pytest.skip("OLOSTEP_API_KEY not set — skipping live tests")
    return key
