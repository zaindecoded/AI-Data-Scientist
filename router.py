from fastapi import APIRouter

from app.api.routes.health import router as health_router
from app.api.routes.datasets import router as datasets_router
from app.api.routes.analysis import router as analysis_router
from app.api.routes.models import router as models_router
from app.api.routes.reports import router as reports_router
from app.api.routes.chat import router as chat_router

api_router = APIRouter(prefix="/api")

api_router.include_router(health_router)
api_router.include_router(datasets_router, prefix="/datasets")
api_router.include_router(analysis_router, prefix="/analysis")
api_router.include_router(models_router, prefix="/models")
api_router.include_router(reports_router, prefix="/reports")
api_router.include_router(chat_router, prefix="/chat")
