import sqlite3,os,bcrypt
from pathlib import Path
DB=Path(__file__).parent/'lifemirror.db'
def conn():
 c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;return c
def init():
 with conn() as c:
  c.execute('CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,email TEXT UNIQUE NOT NULL,name TEXT NOT NULL,password BLOB NOT NULL,reminder TEXT DEFAULT "21:00")')
  c.execute('CREATE TABLE IF NOT EXISTS entries(id INTEGER PRIMARY KEY,user_id INTEGER NOT NULL,day TEXT NOT NULL,body TEXT NOT NULL,FOREIGN KEY(user_id) REFERENCES users(id))')
  c.execute("""
    CREATE TABLE IF NOT EXISTS chat_messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        role TEXT NOT NULL CHECK(role IN ('user', 'assistant')),
        content TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
""")
def register(email,name,password):
 email=email.strip().lower()
 if not email or not name.strip() or len(password)<8: return None
 try:
  with conn() as c:
   cur=c.execute('INSERT INTO users(email,name,password) VALUES(?,?,?)',(email,name.strip(),bcrypt.hashpw(password.encode(),bcrypt.gensalt())))
   return cur.lastrowid
 except sqlite3.IntegrityError:return None
def login(email,password):
 with conn() as c:r=c.execute('SELECT * FROM users WHERE email=?',(email.strip().lower(),)).fetchone()
 return dict(r) if r and bcrypt.checkpw(password.encode(),r['password']) else None
def add(uid,day,body):
 with conn() as c:c.execute('INSERT INTO entries(user_id,day,body) VALUES(?,?,?)',(uid,day,body))
def entries(uid):
 with conn() as c:return [dict(r) for r in c.execute('SELECT id,day,body FROM entries WHERE user_id=? ORDER BY day DESC,id DESC',(uid,))]
def delete(uid,eid):
 with conn() as c:c.execute('DELETE FROM entries WHERE user_id=? AND id=?',(uid,eid))
def reminder(uid,time):
 with conn() as c:c.execute('UPDATE users SET reminder=? WHERE id=?',(time,uid))
def get_user(uid):
 with conn() as c:r=c.execute('SELECT id,email,name,reminder FROM users WHERE id=?',(uid,)).fetchone()
 return dict(r) if r else None

# ============================================================
# CHAT HISTORY DATABASE FUNCTIONS
# ============================================================

def save_chat_message(user_id, role, content):
    """Save a user or assistant message to SQLite."""

    if role not in ("user", "assistant"):
        raise ValueError("Invalid chat role")

    with conn() as c:
        c.execute(
            """
            INSERT INTO chat_messages (user_id, role, content)
            VALUES (?, ?, ?)
            """,
            (user_id, role, content)
        )


def get_chat_history(user_id):
    """Retrieve chat messages belonging to one user."""

    with conn() as c:
        rows = c.execute(
            """
            SELECT id, role, content, created_at
            FROM chat_messages
            WHERE user_id = ?
            ORDER BY id ASC
            """,
            (user_id,)
        ).fetchall()

    return [
        {
            "id": row["id"],
            "role": row["role"],
            "content": row["content"],
            "created_at": row["created_at"]
        }
        for row in rows
    ]


def clear_chat_history(user_id):
    """Delete all chat messages belonging to one user."""

    with conn() as c:
        c.execute(
            """
            DELETE FROM chat_messages
            WHERE user_id = ?
            """,
            (user_id,)
        )

# ============================================================
# UPDATE DIARY ENTRY
# ============================================================

def update_diary_entry(user_id, entry_id, new_text):

    if not new_text.strip():
        return False

    with conn() as c:
        cursor = c.execute(
            """
            UPDATE entries
            SET body = ?
            WHERE id = ? AND user_id = ?
            """,
            (
                new_text.strip(),
                entry_id,
                user_id
            )
        )

        return cursor.rowcount > 0
