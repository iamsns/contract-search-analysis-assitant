from fastapi import APIRouter, Request

router = APIRouter(tags=["Documents"], description=("Endpoints for managing documents"), )

@router.post('/chats/{session_id}/documents')
def upload_document(request: Request):
    pass