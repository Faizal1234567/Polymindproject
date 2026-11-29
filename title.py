# utils/title.py
from db import first_user_line, rename_conversation, get_conversation_title

def auto_title(conv_id):
    """
    Updates conversation title from first user message.
    Max 40 chars.
    """
    existing = (get_conversation_title(conv_id) or "").lower().strip()

    if existing not in ("new chat","untitled",""):
        return

    line = first_user_line(conv_id)
    if not line:
        return

    t = line.strip()
    t = t[:40] + ("…" if len(t) > 40 else "")
    rename_conversation(conv_id, t or "Untitled")
