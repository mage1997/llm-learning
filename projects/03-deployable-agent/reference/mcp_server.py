"""MCP tools for the deployable agent. API verified against mcp 2.4.1 on 2026-12-24."""

from mcp.server import MCPServer

NOTES = {"n1": "RAG 必须引用出处。", "n2": "删除操作需要管理员。"}

mcp = MCPServer("notes")


@mcp.tool()
def search_notes(query: str) -> str:
    """Search notes by keyword."""
    hits = [f"{nid}:{text}" for nid, text in NOTES.items() if query.lower() in text.lower() or query.lower() in nid]
    return "；".join(hits) if hits else "没有找到笔记"


@mcp.tool()
def delete_note(note_id: str) -> str:
    """Delete a note. The HTTP layer must check admin role before calling this."""
    if note_id not in NOTES:
        return "笔记不存在"
    del NOTES[note_id]
    return f"已删除 {note_id}"
