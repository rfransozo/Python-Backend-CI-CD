"""Main API router that combines all endpoint routers."""

from fastapi import APIRouter

from app.api.endpoints import example


api_router = APIRouter()

# Include endpoint routers
api_router.include_router(
    example.router,
    prefix="/example",
    tags=["Example"],
)

