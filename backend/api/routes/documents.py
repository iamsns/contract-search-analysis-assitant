from typing import Any
from uuid import UUID

from fastapi import APIRouter, UploadFile, File, status, BackgroundTasks

from backend.schemas.document import DocumentResponse, DocumentStatusResponse
from backend.api.dependencies import DocumentServiceDep

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)


@router.post(
    "/",
    response_model=DocumentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Upload a document",
    description=(
        "Uploads a document, stores the file, creates document metadata, "
        "and starts background indexing for text extraction and embedding generation."
    ),
)
async def upload_document(
    file: UploadFile,
    background_tasks: BackgroundTasks,
    document_service: DocumentServiceDep,
):
    return await document_service.upload_document(file, background_tasks=background_tasks)


@router.get(
    "/{document_id}/status",
    response_model=DocumentStatusResponse,
    summary="Get document processing status",
    description=(
        "Returns the current processing state of a document "
        "such as uploaded, processing, ready, or failed."
    ),
)
async def get_document_status(
    document_id: str,
    document_service: DocumentServiceDep,
):
    return await document_service.get_status(document_id)


@router.delete(
    "/{document_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a document",
    description=(
        "Deletes the document metadata, stored file, and associated "
        "vector embeddings."
    ),
)
async def delete_document(
    document_id: str,
    document_service: DocumentServiceDep,
):
    await document_service.delete_document(document_id)
