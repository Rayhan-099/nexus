"""
Nexus-V  –  FastAPI Backend
Production-grade API for the automotive mobility Control Tower.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import queue, trust_engine, ev

app = FastAPI(
    title="Nexus-V API",
    description="Unified API for automotive mobility – car washes, mechanic repairs, and EV charging.",
    version="1.0.0",
)

# CORS – allow Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modular routers
app.include_router(queue.router, prefix="/api/queue", tags=["Queue"])
app.include_router(trust_engine.router, prefix="/api/repairs", tags=["Trust Engine"])
app.include_router(ev.router, prefix="/api/ev", tags=["EV Charging"])


@app.get("/", tags=["Health"])
async def health_check():
    return {"status": "operational", "service": "nexus-v-api", "version": "1.0.0"}
