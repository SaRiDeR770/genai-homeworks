"""Local read-only MCP server (stdio) for sessions.json."""
import json
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP

DATA_FILE = Path(__file__).resolve().parent / "sessions.json"
FIELDS = ("session_id", "title", "date", "start", "duration_minutes", "registration_required")

mcp = FastMCP("sessions")


@mcp.tool()
def get_session(session_id: str) -> dict[str, Any]:
    """Look up one session by its exact ID (for example "W101").

    If the session exists, returns found=true with session_id, title,
    date (YYYY-MM-DD), start (HH:MM), duration_minutes and registration_required.
    If it does not exist, returns found=false with the requested session_id and
    a message. In that case, do not guess any session details.
    """
    # Read the file on every call so that edits show up in the next response.
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    for session in data["sessions"]:
        if session["session_id"] == session_id:
            return {"found": True, **{field: session[field] for field in FIELDS}}
    return {
        "found": False,
        "session_id": session_id,
        "message": "No session with this ID in sessions.json",
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
