from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import init_db
from app.routes import auth, ai_generation
import logging

# --------------------------------------------------
# Logging Configuration
# --------------------------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# --------------------------------------------------
# FastAPI App Initialization
# --------------------------------------------------
app = FastAPI(
    title=settings.app_name,
    description="Adaptive Learning Platform with AI-driven question generation",
    version="1.0.0"
)

# --------------------------------------------------
# CORS Configuration (Angular + JWT SAFE)
# --------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",   # Angular frontend
    ],
    allow_credentials=False,      # IMPORTANT: JWT via headers, not cookies
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------
# API Routers
# --------------------------------------------------
app.include_router(auth.router)
app.include_router(ai_generation.router)

# --------------------------------------------------
# Startup Event
# --------------------------------------------------
@app.on_event("startup")
async def startup_event():
    logger.info("Initializing database...")
    await init_db()
    logger.info("Application started successfully")

# --------------------------------------------------
# Root Endpoint
# --------------------------------------------------
@app.get("/")
async def root():
    return {
        "message": "Adaptive Learning Platform API with AI",
        "docs": "/docs",
        "redoc": "/redoc"
    }

# --------------------------------------------------
# Health Check
# --------------------------------------------------
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# --------------------------------------------------
# Entry Point
# --------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
