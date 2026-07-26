from fastapi import APIRouter, Request

router = APIRouter(prefix="/chats", tags=["Chats"])
# router = APIRouter(prefix="/chats", tags=["Chats"], description=("Endpoints for managing chats"),)

@router.post('/{session_id}')
def query(request: Request):
    pass