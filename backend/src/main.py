from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
import logging
from contextlib import asynccontextmanager
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from .api.task_routes import router as task_router
from .api.auth_routes import router as auth_router
from .db import engine
from .models.user import User
from .models.task import Task
from sqlmodel import SQLModel
from .config import settings


# Set up rate limiter
limiter = Limiter(key_func=get_remote_address)

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle startup and shutdown events."""
    # Startup
    logger.info("Initializing database...")
    try:
        # Create database tables
        SQLModel.metadata.create_all(engine)
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Error initializing database: {e}")
        raise
    yield
    # Shutdown
    logger.info("Shutting down...")


# Create FastAPI application
app = FastAPI(
    title="Todo Web Application API",
    description="API for the Full-Stack Todo Web Application",
    version="1.0.0",
    lifespan=lifespan
)

# Attach rate limiter
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # Expose Authorization header to allow JWT token retrieval on frontend
    expose_headers=["Authorization"]
)

# Include API routes
app.include_router(task_router)
app.include_router(auth_router)

# Error handling
@app.exception_handler(500)
async def internal_exception_handler(request, exc):
    logger.error(f"Internal server error: {exc}")
    return HTTPException(status_code=500, detail="Internal server error")


@app.get("/")
@limiter.limit("10/minute")
def read_root(request: Request):
    """Root endpoint for health check."""
    return {"message": "Welcome to the Todo Web Application API"}


@app.get("/health")
@limiter.limit("20/minute")
def health_check(request: Request):
    """Health check endpoint."""
    return {"status": "healthy"}