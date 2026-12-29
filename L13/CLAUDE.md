# Demo Shop QA project

Four agents test the local Demo Shop by the test cases and prepare a report for a human QA engineer. The agents prepare decisions; the human checks them and files bugs.

@qa-policy.md

## Pipeline
1. qa-collector: `python3 scripts/qa.py collect` → runtime/cases.json
2. qa-executor: runs every case in the browser → runtime/results.json, then `python3 scripts/qa.py check --stage run`
3. qa-reviewer: only flagged cases from `python3 scripts/qa.py flagged` → runtime/review.json, then `python3 scripts/qa.py check --stage final`
4. qa-coordinator: starts the roles in this order and builds the report with `python3 scripts/qa.py report` → runtime/report.html

## Files
- Input (read-only): test-cases.md, qa-policy.md, site/
- Written by agents: only files in runtime/
- Browser: the Playwright MCP server from .mcp.json; only qa-executor and qa-reviewer use it

The human starts the site before a run:
`python3 -m http.server 8013 --bind 127.0.0.1 --directory site`
