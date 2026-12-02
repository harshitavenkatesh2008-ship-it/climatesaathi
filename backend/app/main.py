from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.config import settings
from app.db.session import SessionLocal

app = FastAPI(
    title="ClimateSaathi API",
    openapi_url=None,
    docs_url=None,
    redoc_url=None,
)

origins = ["http://localhost:5173"]
if settings.frontend_url:
    origins.append(settings.frontend_url)

app.add_middleware(CORSMiddleware, allow_origins=origins)


@app.get("/health")
def health():
    try:
        with SessionLocal() as session:
            session.execute(text("SELECT 1"))
    except Exception:
        return {"status": "ok", "db": "error"}

    return {"status": "ok", "db": "ok"}
