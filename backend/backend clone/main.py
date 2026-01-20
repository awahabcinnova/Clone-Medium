import logging
from app.api.v1 import api_router
from app.db.database import engine, Base, test_connection
from app.core.config import settings
from contextlib import asynccontextmanager
from fastapi.responses import JSONResponse
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application startup")
    Base.metadata.create_all(bind=engine)
    if test_connection():
        logger.info("Database connection verified")
    else:
        logger.error("Failed to establish database connection")

    try:
        yield
    finally:
        logger.info("Application shutdown")


app = FastAPI(
    title=settings.APP_NAME,
    description="A modern blog application API with user authentication, posts, comments, and follower system",
    version=settings.APP_VERSION,
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"],
    allow_headers=["*"],
    expose_headers=["*"],
)

app.include_router(api_router)


@app.get("/", tags=["root"])
async def read_root():
    return {
        "message": "Welcome to Blog API",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "openapi": "/openapi.json"
    }


@app.get("/health", tags=["health"])
async def health_check():
    return {"status": "healthy"}


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    logger.error(f"Unhandled exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        port=8000,
        reload=settings.DEBUG,
        log_level="info"
    )
