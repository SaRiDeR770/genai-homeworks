# L12 · MCP: Local Server for a Session Directory

**Tool:** Claude Code (Code tab in the Claude desktop app, macOS, local), Opus 5.6, effort Medium
**Date:** 29 December 2026
**Stack:** Python 3.14.4, MCP Python SDK 1.30.0 (`mcp>=1.10,<2`), stdio transport

The homework package from the lesson was not available, so the directory, the tester and the AI prompt were prepared from slides 41–42. All data is synthetic.

## Files

| File | What it is |
|---|---|
| [server.py](server.py) | MCP server written by Claude Code from [AI_PROMPT.txt](AI_PROMPT.txt). One tool: `get_session(session_id)` |
| [sessions.json](sessions.json) | Source: session directory. Final W101 start: 20:00 |
| [check.py](check.py) | Tester: an MCP client that starts `server.py` and checks three cases |
| [AI_PROMPT.txt](AI_PROMPT.txt) | Request sent to Claude Code |
| [requirements.txt](requirements.txt) | MCP SDK version |
| [report_before.txt](report_before.txt) | Tester report before editing the file |
| [report_after.txt](report_after.txt) | Tester report after editing the file |
| [agent_run.png](agent_run.png) | Claude Code screenshot (middle panel) |

## How it works

```
check.py (MCP client) --stdio--> server.py (MCP server) --reads--> sessions.json
   1. tools/list                  get_session
   2. tools/call get_session      reads the file on every call
   3. reply: found=true + facts, or found=false
```

- **Client:** `check.py`. It starts `server.py` as a child process and talks to it over stdin/stdout (no network port).
- **Server:** `server.py`. Read-only, one tool. No LLM inside: a plain file read.
- **Source:** `sessions.json`. The server reads it on every call, so an edit shows up in the next response.
- **Expected value** in the tester is read from `sessions.json`, not from the server.

## Results

| Check | Before | After editing W101 start |
|---|---|---|
| tools/list | `get_session` | `get_session` |
| W101 | found=true, start=18:30 | found=true, start=20:00 |
| W999 | found=false | found=false |

**What changed:** only `"start"` of W101 in `sessions.json` (18:30 → 20:00). `server.py` was not changed, and the next run returned 20:00.

Notes:
- The first manual edit removed a comma in `sessions.json`. The server could not parse the file, and the tester reported FAIL on W101. After the JSON was fixed, all checks passed.
- Claude Code also checked the server itself in a temporary environment outside the project and did not run `check.py`, as asked.

![Claude Code: server.py created and checked](agent_run.png)

## How to run

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python check.py before
# edit W101 "start" in sessions.json
python check.py after
```

## What I learned

- An MCP server is a thin layer over a source: here a file, in real projects a service API. A simple read needs no model.
- "Not found" is a result. The server returns `found=false` and does not invent a time.
- A tester for an MCP server works like an API test: tool catalog, found case, not-found case, and a data change visible in the next reply.
- A broken source makes the call fail, and the tester shows it as FAIL instead of a wrong answer.
