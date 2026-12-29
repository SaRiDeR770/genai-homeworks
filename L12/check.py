"""L12 homework tester.

Starts server.py as a local MCP server (stdio), acts as the MCP client and checks:
  1. tools/list contains get_session
  2. W101 is found and its start time equals the value in sessions.json
  3. W999 is not found (found = false)

Usage:
  python check.py before    -> writes report_before.txt
  python check.py after     -> writes report_after.txt  (after editing sessions.json)
"""
import asyncio
import datetime
import importlib.metadata
import json
import sys
import tempfile
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

HERE = Path(__file__).resolve().parent
SERVER = HERE / "server.py"
DATA = HERE / "sessions.json"
TIMEOUT_S = 30

lines = []


def out(text=""):
    print(text)
    lines.append(text)


def start_in_file(session_id):
    """Expected value: read straight from sessions.json, not from the server."""
    data = json.loads(DATA.read_text(encoding="utf-8"))
    for s in data.get("sessions", []):
        if s.get("session_id") == session_id:
            return s.get("start")
    return None


def to_dict(result):
    """Get the tool reply as a dict: structured content first, then a JSON text block."""
    sc = getattr(result, "structuredContent", None)
    if isinstance(sc, dict):
        if set(sc) == {"result"} and isinstance(sc["result"], dict):
            return sc["result"]
        return sc
    for block in result.content:
        if getattr(block, "type", "") == "text":
            return json.loads(block.text)
    raise ValueError("the tool reply has no JSON")


async def run_checks(errlog):
    ok = True
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER)], cwd=str(HERE))
    async with stdio_client(params, errlog=errlog) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = [t.name for t in (await session.list_tools()).tools]
            if "get_session" in tools:
                out(f"[OK] tools/list: {', '.join(tools)}")
            else:
                out(f"[FAIL] tools/list: get_session not found (tools: {tools})")
                return False
            if len(tools) > 1:
                out(f"[WARN] extra tools besides get_session: {tools}")

            for sid in ("W101", "W999"):
                result = await session.call_tool("get_session", {"session_id": sid})
                reply = to_dict(result)
                lines.append(f"       MCP reply {sid}: {json.dumps(reply, ensure_ascii=False)}")
                found = reply.get("found")
                if sid == "W101":
                    expected = start_in_file("W101")
                    if found is True and reply.get("start") == expected:
                        out(f"[OK] W101: found=true, start={reply.get('start')} (sessions.json: {expected})")
                    else:
                        ok = False
                        out(f"[FAIL] W101: found={found}, start={reply.get('start')}, expected start={expected}")
                else:
                    if found is False:
                        out("[OK] W999: found=false")
                    else:
                        ok = False
                        out(f"[FAIL] W999: expected found=false, got {reply}")
    return ok


def main():
    label = sys.argv[1] if len(sys.argv) > 1 else "run"
    out(f"L12 MCP check · {label} · {datetime.datetime.now():%Y-%m-%d %H:%M:%S}")
    out(f"Python {sys.version.split()[0]} · mcp {importlib.metadata.version('mcp')}")
    out(f"Client: check.py · Server: server.py (stdio) · Source: sessions.json")
    out()
    if not SERVER.exists():
        out("[FAIL] server.py not found next to check.py. Create it with AI first (AI_PROMPT.txt).")
        ok = False
    else:
        errlog = tempfile.TemporaryFile(mode="w+")  # server stderr: shown only if something fails
        try:
            ok = asyncio.run(asyncio.wait_for(run_checks(errlog), TIMEOUT_S))
        except Exception as e:  # show the real error instead of a traceback wall
            ok = False
            out(f"[FAIL] could not complete the MCP exchange: {type(e).__name__}: {e}")
        if not ok:
            errlog.seek(0)
            tail = errlog.read().strip().splitlines()[-8:]
            if tail:
                out("Server stderr (last lines):")
                for t in tail:
                    out("  " + t)
        errlog.close()
    out()
    out("RESULT: all checks passed" if ok else "RESULT: some checks failed")
    report = HERE / f"report_{label}.txt"
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Report saved: {report.name}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
