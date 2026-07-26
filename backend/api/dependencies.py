from typing import Annotated

from fastapi import Depends

from backend.core.database import DBSession
from backend.repositories.document_repository import DocumentRepository
from backend.services.document_service import DocumentService
from backend.services.storage_service import StorageService
from backend.validators.file_validator import FileValidator


def get_storage_service() -> StorageService:
    return StorageService()


def get_file_validator() -> FileValidator:
    return FileValidator()


def get_document_repository(
    db: DBSession,
) -> DocumentRepository:
    return DocumentRepository(db)


def get_document_service(
    db: DBSession,
    repository: Annotated[
        DocumentRepository,
        Depends(get_document_repository),
    ],
    storage: Annotated[
        StorageService,
        Depends(get_storage_service),
    ],
    validator: Annotated[
        FileValidator,
        Depends(get_file_validator),
    ],
) -> DocumentService:

    return DocumentService(
        db=db,
        repository=repository,
        storage_service=storage,
        file_validator=validator,
    )


DocumentServiceDep = Annotated[
    DocumentService,
    Depends(get_document_service),
]