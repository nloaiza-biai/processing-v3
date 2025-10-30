from fastapi import FastAPI
from fastapi.routing import APIRouter
from fastapi.middleware.cors import CORSMiddleware
from app.middleware import RequestIdMiddleware, TraceIdMiddleware

APP_TITLE = "FastAPI Quickstart"
APP_DESCRIPTION = "A quickstart for FastAPI"
APP_VERSION = "1.0.0"
APP_TERMS_OF_SERVICE = "https://example.com/terms/"
APP_CONTACT = {
    "name": "Celes Support",
    "url": "https://celes.app/support",
    "email": "user@celes.app",
}


def _create_app() -> FastAPI:
    """Create and configure the FastAPI application instance.

    Parameters:
        None

    Returns:
        A fully configured FastAPI application

    Examples:
        ```python
        app = _create_app()
        ```
    """
    app = FastAPI(
        title=APP_TITLE,
        description=APP_DESCRIPTION,
        version=APP_VERSION,
        terms_of_service=APP_TERMS_OF_SERVICE,
        contact=APP_CONTACT,
    )
    add_middleware(app)
    app.include_router(_build_v1_router())

    return app


def add_middleware(app):
    """Configure middleware for the FastAPI application.

    Parameters:
        app: The FastAPI application instance

    Returns:
        The application with middleware added

    Examples:
        ```python
        app = FastAPI()
        app = add_middleware(app)
        ```
    """
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.add_middleware(RequestIdMiddleware)
    app.add_middleware(TraceIdMiddleware)

    return app


def _build_v1_router():
    """Build the router for the v1 API endpoints.

    Parameters:
        None

    Returns:
        An APIRouter with all v1 API routes configured

    Examples:
        ```python
        app.include_router(_build_v1_router())
        ```
    """
    router = APIRouter(prefix="/v1")

    return router
