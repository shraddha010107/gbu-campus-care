import os
import json
import shutil
import uuid  # type: ignore[import-not-found]
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, Request  # type: ignore[import-not-found]
from fastapi.middleware.cors import CORSMiddleware  # type: ignore[import-not-found]
from fastapi.staticfiles import StaticFiles  # type: ignore[import-not-found]

from database import get_conn, init_db, verify_password

app = FastAPI(title="GBU CARE Backend")

allowed_origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Creates gbu_care.db and auto-imports users.json & complaints.json once
init_db()


@app.get("/")
def root():
    return {"message": "GBU CARE backend is running with SQLite!"}


@app.get("/api/complaints")
def get_complaints():
    with get_conn() as conn:
        rows = conn.execute("SELECT data FROM complaints").fetchall()
    # Reverse so newest inserted complaints appear first
    return [json.loads(r["data"]) for r in reversed(rows)]


@app.post("/api/complaints")
def create_complaint(complaint: dict):
    with get_conn() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO complaints (id, data) VALUES (?, ?)",
            (complaint["id"], json.dumps(complaint)),
        )
        conn.commit()
    return complaint


@app.put("/api/complaints/{complaint_id}")
def update_complaint(complaint_id: str, updated_data: dict):
    with get_conn() as conn:
        row = conn.execute(
            "SELECT data FROM complaints WHERE id = ?", (complaint_id,)
        ).fetchone()
        if not row:
            return {"error": "Complaint not found"}
        complaint = json.loads(row["data"])
        complaint.update(updated_data)
        conn.execute(
            "UPDATE complaints SET data = ? WHERE id = ?",
            (json.dumps(complaint), complaint_id),
        )
        conn.commit()
    return complaint


@app.delete("/api/complaints/{complaint_id}")
def delete_complaint(complaint_id: str):
    with get_conn() as conn:
        cur = conn.execute(
            "DELETE FROM complaints WHERE id = ?", (complaint_id,)
        )
        conn.commit()
    if cur.rowcount == 0:
        return {"error": "Complaint not found"}
    return {"deleted": complaint_id}


@app.post("/api/login")
def login(creds: dict):
    email = creds.get("email", "").strip().lower()
    password = creds.get("password", "")
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM users WHERE LOWER(email) = ?",
            (email,),
        ).fetchone()
    if not row or not verify_password(password, row["password"]):
        return {"error": "Invalid email or password"}
    user = dict(row)
    user.pop("password", None)
    return user


UPLOAD_DIR = Path(__file__).parent / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)
app.mount("/uploads", StaticFiles(directory=str(UPLOAD_DIR)), name="uploads")


@app.post("/api/upload")
async def upload_photo(request: Request, file: UploadFile = File(...)):
    ext = Path(file.filename or "photo.jpg").suffix
    filename = f"{uuid.uuid4().hex}{ext}"
    file_path = UPLOAD_DIR / filename
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    base_url = str(request.base_url).rstrip("/")
    return {"url": f"{base_url}/uploads/{filename}"}