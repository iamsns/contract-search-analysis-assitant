from fastapi import APIRouter
from backend.api.routes.documents import router as document_router
from backend.api.routes.chats import router as chat_router

router = APIRouter(prefix='/api')

router.include_router(document_router)
router.include_router(chat_router)