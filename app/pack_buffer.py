from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import threading

app = FastAPI(title="Pack Buffer")

pack_queue = []
lock = threading.Lock()

class PackPayload(BaseModel):
    pack: str
    thread_id: str  # ✅ email thread ID, not a callback URL or email

@app.post("/add")
def add_pack(payload: PackPayload):
    pack_job = {
        "pack": payload.pack,
        "thread_id": payload.thread_id,
        "time": datetime.utcnow().isoformat()
    }

    with lock:
        pack_queue.append(pack_job)

    return {
        "message": f"Pack {payload.pack} stored",
        "stored_count": len(pack_queue)
    }

@app.get("/list")
def list_packs(limit: int = 100):
    with lock:
        return pack_queue[-limit:]

@app.get("/stats")
def stats():
    with lock:
        return {"count": len(pack_queue)}

