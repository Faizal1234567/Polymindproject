import os
import sqlite3
import bcrypt
from contextlib import contextmanager

DB_PATH = os.getenv("CHAT_DB_PATH", "chat_app.db")


# ============================================================
# ✅ CONNECTION
# ============================================================
@contextmanager
def db_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


# ============================================================
# ✅ INIT DB
# ============================================================
def init_db():
    with db_conn() as con:
        c = con.cursor()

        # Users
        c.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            pw_hash BLOB NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")

        # Conversations
        c.execute("""
        CREATE TABLE IF NOT EXISTS conversations(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
        )""")

        # Messages
        c.execute("""
        CREATE TABLE IF NOT EXISTS messages(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conv_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(conv_id) REFERENCES conversations(id) ON DELETE CASCADE
        )""")

        con.commit()


# ============================================================
# ✅ AUTH HELPERS
# ============================================================
def signup(email, password):
    """Create new user account"""
    try:
        pw_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        with db_conn() as con:
            con.execute(
                "INSERT INTO users(email, pw_hash) VALUES(?,?)",
                (email, pw_hash)
            )
            con.commit()
        return True, "✅ Account created."
    except sqlite3.IntegrityError:
        return False, "❌ Email already registered."


def get_user_by_email(email):
    """Return (id, email, pw_hash) or None"""
    with db_conn() as con:
        r = con.execute(
            "SELECT id, email, pw_hash FROM users WHERE email = ?",
            (email,)
        ).fetchone()
        return (r["id"], r["email"], r["pw_hash"]) if r else None


def check_password(password, pw_hash):
    """Verify password matches hash"""
    try:
        return bcrypt.checkpw(password.encode("utf-8"), pw_hash)
    except:
        return False


# ============================================================
# ✅ CONVERSATIONS
# ============================================================
def list_conversations(user_id):
    """Return list of conversations for user"""
    with db_conn() as con:
        rows = con.execute("""
            SELECT id, title, created_at
            FROM conversations
            WHERE user_id = ?
            ORDER BY created_at DESC, id DESC
        """, (user_id,)).fetchall()
        return [(r["id"], r["title"], r["created_at"]) for r in rows]


def create_conversation(user_id, title="New chat"):
    """Create a new conversation thread"""
    with db_conn() as con:
        cur = con.cursor()
        cur.execute(
            "INSERT INTO conversations(user_id, title) VALUES(?, ?)",
            (user_id, title)
        )
        con.commit()
        return cur.lastrowid


def delete_conversation(conv_id):
    """Delete conversation + messages"""
    with db_conn() as con:
        con.execute("DELETE FROM messages WHERE conv_id = ?", (conv_id,))
        con.execute("DELETE FROM conversations WHERE id = ?", (conv_id,))
        con.commit()


def rename_conversation(conv_id, title):
    with db_conn() as con:
        con.execute(
            "UPDATE conversations SET title = ? WHERE id = ?",
            (title.strip() or "Untitled", conv_id)
        )
        con.commit()


def get_conversation_title(conv_id):
    with db_conn() as con:
        r = con.execute(
            "SELECT title FROM conversations WHERE id = ?",
            (conv_id,)
        ).fetchone()
        return r["title"] if r else ""


# ============================================================
# ✅ MESSAGES
# ============================================================
def add_message(conv_id, role, content):
    """Store single message"""
    with db_conn() as con:
        con.execute(
            "INSERT INTO messages(conv_id, role, content) VALUES(?,?,?)",
            (conv_id, role, content)
        )
        con.commit()


def load_messages(conv_id):
    """Return ordered messages"""
    with db_conn() as con:
        rows = con.execute("""
            SELECT role, content, created_at
            FROM messages
            WHERE conv_id = ?
            ORDER BY id ASC
        """, (conv_id,)).fetchall()
        return [(r["role"], r["content"], r["created_at"]) for r in rows]


# ============================================================
# ✅ AUTO TITLE
# ============================================================
def first_user_line(conv_id):
    with db_conn() as con:
        r = con.execute("""
            SELECT content FROM messages
            WHERE conv_id = ? AND role='user'
            ORDER BY id ASC LIMIT 1
        """, (conv_id,)).fetchone()
        return r["content"].strip().split("\n")[0] if r else None


def auto_title(conv_id):
    """Auto-create title from first user message"""
    existing = get_conversation_title(conv_id).lower().strip()
    if existing not in ("new chat", "untitled", ""):
        return

    line = first_user_line(conv_id)
    if not line:
        return

    title = line.strip()[:40] + ("…" if len(line.strip()) > 40 else "")
    rename_conversation(conv_id, title or "Untitled")
