import os
import time
import redis as redis_lib
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from mangum import Mangum

# ── Config from Vercel Environment Variables ──────────────────────────────────
EMAIL = os.getenv("EMAIL", "student@ds.study.iitm.ac.in")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")

# ── App ───────────────────────────────────────────────────────────────────────
app = FastAPI(title="TDS GA2 – Q4: Redis Stateful Caching")
START_TIME = time.time()


def get_redis() -> redis_lib.Redis:
    return redis_lib.from_url(
        REDIS_URL,
        decode_responses=True,
        socket_connect_timeout=5,
        socket_timeout=5,
    )


# ── Routes ────────────────────────────────────────────────────────────────────

@app.get("/")
async def root():
    return {"status": "ok", "question": "Q4 – Redis Caching", "email": EMAIL}


@app.post("/hit/{key}")
async def hit(key: str):
    """Atomically increment counter for the given key."""
    r = get_redis()
    count = r.incr(key)
    return {"key": key, "count": count}


@app.get("/count/{key}")
async def get_count(key: str):
    """Return the current counter value for the given key."""
    r = get_redis()
    val = r.get(key)
    return {"key": key, "count": int(val) if val else 0}


@app.get("/healthz")
async def healthz():
    """Health check – verifies Redis connectivity."""
    uptime = time.time() - START_TIME
    try:
        r = get_redis()
        r.ping()
        return {"status": "ok", "redis": "up", "uptime_s": round(uptime, 2)}
    except Exception as exc:
        return {"status": "error", "redis": "down", "uptime_s": round(uptime, 2), "detail": str(exc)}


@app.get("/work")
async def do_work(n: int = 1):
    return {"email": EMAIL, "done": n}


# ── Mangum handler (Vercel serverless entry-point) ────────────────────────────
handler = Mangum(app, lifespan="off")
