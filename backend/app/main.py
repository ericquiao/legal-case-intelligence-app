from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.hearings import router as hearings_router
from app.api.matters import router as matters_router
from app.api.search import router as search_router
from app.api.uploads import router as uploads_router
from app.db.init_db import init_and_seed
from app.db.session import SessionLocal


@asynccontextmanager
async def lifespan(_: FastAPI):
    db = SessionLocal()
    try:
        init_and_seed(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="Legal Case Intelligence MVP",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200", "http://127.0.0.1:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
@app.get("/api/health")
def health_check() -> dict:
    return {"status": "ok"}


app.include_router(uploads_router)
app.include_router(matters_router)
app.include_router(hearings_router)
app.include_router(search_router)
