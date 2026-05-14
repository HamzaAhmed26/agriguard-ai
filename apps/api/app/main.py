from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.config import settings
from app.routers import health, scans, detect
from app.db.session import engine
from app.models.base import Base

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Database tables created/verified")
    yield
    print("🚫 Shutting down AgriGuard AI API")

app = FastAPI(
    title="AgriGuard AI API",
    description="AI-Powered Pest & Weed Detection + Traceability Platform",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/health", tags=["Health"])
app.include_router(scans.router, prefix="/scans", tags=["Scans"])
app.include_router(detect.router, prefix="/detect", tags=["Detection"])

@app.get("/")
async def root():
    return {"message": "AgriGuard AI Backend is running!", "version": "1.0.0", "docs": "/docs"}