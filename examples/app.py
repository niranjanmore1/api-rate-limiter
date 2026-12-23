
"""
app.py

Example FastAPI application demonstrating all three
rate-limiting patterns using fastapi-420.

Configured for local development and Render deployment.
"""

from __future__ import annotations

import os
import uvicorn

from contextlib import asynccontextmanager

from fastapi import (
    Depends,
    FastAPI,
    Request,
)

from fastapi.responses import RedirectResponse

from fastapi_420 import (
    RateLimiter,
    RateLimiterSettings,
    ScopedRateLimiter,
    FingerprintSettings,
    StorageSettings,
    set_global_limiter,
    RateLimitDep,
)

from fastapi_420.types import Algorithm, FingerprintLevel


# ==========================================
# STORAGE CONFIGURATION
# ==========================================

storage_settings = StorageSettings(
    REDIS_URL=os.getenv("REDIS_URL"),
    MEMORY_MAX_KEYS=50_000,
)


# ==========================================
# FINGERPRINT CONFIGURATION
# ==========================================

fingerprint_settings = FingerprintSettings(
    LEVEL=FingerprintLevel.NORMAL,
    TRUST_X_FORWARDED_FOR=True,
)


# ==========================================
# RATE LIMITER CONFIGURATION
# ==========================================

settings = RateLimiterSettings(
    ALGORITHM=Algorithm.SLIDING_WINDOW,
    KEY_PREFIX="myapp",
    INCLUDE_HEADERS=True,
    FAIL_OPEN=True,
    LOG_VIOLATIONS=True,
    storage=storage_settings,
    fingerprint=fingerprint_settings,
)

limiter = RateLimiter(settings=settings)


# ==========================================
# APPLICATION LIFESPAN
# ==========================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    await limiter.init()
    set_global_limiter(limiter)

    try:
        yield
    finally:
        await limiter.close()


# ==========================================
# FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="Rate Limited API",
    description=(
        "Example API demonstrating fastapi_420 "
        "rate limiting"
    ),
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)


# ==========================================
# HOMEPAGE
# ==========================================

@app.get("/", include_in_schema=False)
async def home():
    return RedirectResponse(url="/docs")


# ==========================================
# AUTHENTICATION RATE LIMITER
# ==========================================

auth_limiter = ScopedRateLimiter(
    prefix="/auth",
    default_rules=[
        "5/minute",
        "20/hour",
    ],
    endpoint_rules={
        "POST:/auth/login": [
            "3/minute",
            "10/hour",
        ],
        "POST:/auth/register": [
            "2/minute",
            "5/hour",
        ],
        "POST:/auth/forgot-password": [
            "2/minute",
            "5/hour",
        ],
    },
)


# ==========================================
# PUBLIC RATE LIMITER
# ==========================================

public_limiter = ScopedRateLimiter(
    prefix="/public",
    default_rules=[
        "100/minute",
        "1000/hour",
    ],
)


# ==========================================
# USER RATE LIMITER
# ==========================================

user_limiter = ScopedRateLimiter(
    prefix="/api",
    default_rules=[
        "60/minute",
        "500/hour",
    ],
    endpoint_rules={
        "POST:/api/upload": ["10/minute"],
        "GET:/api/export": ["5/minute"],
    },
)


# ==========================================
# AUTHENTICATION ENDPOINTS
# ==========================================

@app.post(
    "/auth/login",
    dependencies=[Depends(auth_limiter)],
    tags=["Authentication"],
)
async def login(username: str, password: str):
    """
    Strict rate limit: 3/minute, 10/hour.

    Demonstration endpoint for brute-force protection.
    """
    return {
        "token": "fake_jwt_token",
        "user": username,
    }


@app.post(
    "/auth/register",
    dependencies=[Depends(auth_limiter)],
    tags=["Authentication"],
)
async def register(
    username: str,
    email: str,
    password: str,
):
    """
    Very strict: 2/minute, 5/hour.
    Demonstrates mass account creation protection.
    """
    return {
        "user_id": 123,
        "username": username,
    }


@app.post(
    "/auth/forgot-password",
    dependencies=[Depends(auth_limiter)],
    tags=["Authentication"],
)
async def forgot_password(email: str):
    """
    Very strict: 2/minute, 5/hour.
    Demonstrates email bombing protection.
    """
    return {
        "message": (
            "If that email exists, "
            "we sent a reset link"
        )
    }


# ==========================================
# PUBLIC ENDPOINTS
# ==========================================

@app.get(
    "/public/products",
    tags=["Public"],
)
@limiter.limit("100/minute")
async def list_products(request: Request):
    """
    Relaxed rate limit for public browsing.
    Uses decorator-style rate limiting.
    """
    return {
        "products": [
            {
                "id": 1,
                "name": "Widget",
            }
        ]
    }


@app.get(
    "/public/search",
    tags=["Public"],
)
@limiter.limit("50/minute")
async def search(request: Request, q: str):
    """
    Search endpoint with a limit of 50/minute.
    """
    return {
        "results": [],
        "query": q,
    }


# ==========================================
# USER ENDPOINTS
# ==========================================

@app.get(
    "/api/me",
    dependencies=[Depends(user_limiter)],
    tags=["User API"],
)
async def get_current_user():
    """
    Standard user endpoint: 60/minute.
    """
    return {
        "user_id": 123,
        "username": "johndoe",
    }


@app.get(
    "/api/dashboard",
    dependencies=[Depends(user_limiter)],
    tags=["User API"],
)
async def dashboard():
    """
    Standard dashboard endpoint: 60/minute.
    """
    return {
        "stats": {
            "visits": 1000,
            "conversions": 50,
        }
    }


@app.post(
    "/api/upload",
    dependencies=[Depends(user_limiter)],
    tags=["User API"],
)
async def upload_file():
    """
    Upload endpoint: 10/minute.
    """
    return {
        "file_id": "abc123",
        "status": "uploaded",
    }


@app.get(
    "/api/export",
    dependencies=[Depends(user_limiter)],
    tags=["User API"],
)
async def export_data():
    """
    Export endpoint: 5/minute.
    """
    return {
        "download_url": "/files/export_123.csv"
    }


@app.get(
    "/api/settings",
    dependencies=[Depends(RateLimitDep("30/minute"))],
    tags=["User API"],
)
async def get_settings():
    """
    Demonstrates direct RateLimitDep usage.
    """
    return {
        "theme": "dark",
        "notifications": True,
    }


# ==========================================
# ADMIN ENDPOINTS
# ==========================================

@app.get(
    "/admin/users",
    tags=["Admin"],
)
async def admin_list_users():
    """
    Demonstration endpoint without rate limiting.
    Production usage requires authentication.
    """
    return {
        "users": [
            {
                "id": 1,
                "username": "admin",
            }
        ]
    }


@app.get(
    "/admin/stats",
    tags=["Admin"],
)
async def admin_stats():
    """
    Demonstration admin statistics.
    """
    return {
        "total_users": 10000,
        "active_today": 500,
    }


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get(
    "/health",
    tags=["System"],
)
async def health():

    storage_healthy = False

    try:
        if limiter._storage:
            storage_healthy = (
                await limiter._storage.health_check()
            )
    except Exception:
        storage_healthy = False

    healthy = (
        limiter.is_initialized
        and storage_healthy
    )

    return {
        "status": "healthy" if healthy else "degraded",
        "limiter_initialized": limiter.is_initialized,
        "storage_healthy": storage_healthy,
    }


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    port = int(os.getenv("PORT", "8000"))

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=port,
    )
