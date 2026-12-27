from contextlib import asynccontextmanager
from fastapi import FastAPI
from time_manager.api.v1.analytics_router import router as analytics_router
from time_manager.api.v1.health_router import router as health_router
from time_manager.api.v1.logs_router import router as logs_router
from time_manager.api.v1.timetable_router import router as timetable_router
from time_manager.core.config import settings
from time_manager.infrastructure.db.session import init_db
from time_manager.api.v1.ai_router import router as ai_router


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    yield


app = FastAPI(title=settings.app_name, version="0.1.0", lifespan=lifespan)

app.include_router(health_router)
app.include_router(logs_router)
app.include_router(timetable_router)
app.include_router(analytics_router)
app.include_router(ai_router)