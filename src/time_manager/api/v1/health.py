from fastapi import APIRouter

from time_manager.core.config import settings

router = APIRouter(tags=["Health"])


@router.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "app": settings.app_name}