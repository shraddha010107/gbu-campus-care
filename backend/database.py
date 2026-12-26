import json
import sqlite3
from pathlib import Path
from importlib import import_module

bcrypt = import_module("bcrypt")

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "gbu_care.db"
USERS_JSON = BASE_DIR / "users.json"
COMPLAINTS_JSON = BASE_DIR / "complaints.json"


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def hash_password(plain: str) -> str:
    return bcrypt.hashpw(plain.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))


def _is_bcrypt_hash(value: str) -> bool:
    return value.startswith(("$2a$", "$2b$", "$2y$"))


def init_db():
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                email TEXT PRIMARY KEY,
                password TEXT NOT NULL,
                name TEXT NOT NULL,
                initials TEXT,
                role TEXT NOT NULL,
                hostelGender TEXT,
                department TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS complaints (
                id TEXT PRIMARY KEY,
                data TEXT NOT NULL
            )
        """)
        conn.commit()

        # One-time auto-import from users.json if table is empty
        user_count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        if user_count == 0 and USERS_JSON.exists():
            users = json.loads(USERS_JSON.read_text(encoding="utf-8"))
            for u in users:
                pw = u["password"]
                hashed_pw = pw if _is_bcrypt_hash(pw) else hash_password(pw)
                conn.execute(
                    """
                    INSERT OR IGNORE INTO users
                    (email, password, name, initials, role, hostelGender, department)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        u["email"],
                        hashed_pw,
                        u["name"],
                        u.get("initials"),
                        u["role"],
                        u.get("hostelGender"),
                        u.get("department"),
                    ),
                )
        else:
            # Automatically hash any existing plain-text passwords in gbu_care.db
            rows = conn.execute("SELECT email, password FROM users").fetchall()
            for r in rows:
                if not _is_bcrypt_hash(r["password"]):
                    conn.execute(
                        "UPDATE users SET password = ? WHERE email = ?",
                        (hash_password(r["password"]), r["email"]),
                    )

        # One-time auto-import from complaints.json if table is empty
        comp_count = conn.execute("SELECT COUNT(*) FROM complaints").fetchone()[0]
        if comp_count == 0 and COMPLAINTS_JSON.exists():
            complaints = json.loads(COMPLAINTS_JSON.read_text(encoding="utf-8"))
            for c in complaints:
                conn.execute(
                    "INSERT OR IGNORE INTO complaints (id, data) VALUES (?, ?)",
                    (c["id"], json.dumps(c)),
                )

        conn.commit()