from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.database.connection import Base, engine

# Import models before creating tables
from app.models.user import User
from app.models.product import Products

from app.routers import auth_router, product_router
from app.middleware.custom_middleware import request_middleware


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
     title=settings.APP_NAME,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)


# Register middleware
app.middleware("http")(request_middleware)


# Global exception handling
@app.exception_handler(Exception)
async def global_exception_handler(
    request: Request,
    exc: Exception
):
    print(f"Application error: {exc}")

    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error"
        }
    )


# Register routers
app.include_router(auth_router.router)
app.include_router(product_router.router)


@app.get("/")
async def home():
    return {
        "message": "Welcome to FastAPI Learning Project"
    }


@app.get("/health")
async def health():
    return {
        "status": "running"
    }