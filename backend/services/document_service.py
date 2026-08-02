from uuid import UUID

from fastapi import UploadFile, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession

from backend.core.config import settings
from backend.models.document import Document
from backend.schemas.document import DocumentResponse, DocumentStatusResponse
from backend.repositories.document_repository import DocumentRepository
from backend.ingestion.ingestion_service import IngestionService
from backend.services.storage_service import StorageService
from backend.validators.file_validator import FileValidator
from backend.models.enums import FileType

MIME_TO_FILE_TYPE = {
    "application/pdf": FileType.PDF,
    "text/plain": FileType.TXT,
    "text/markdown": FileType.MARKDOWN,
    "text/csv": FileType.CSV,
    "application/msword": FileType.DOCX,
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": FileType.DOCX,
    "application/vnd.ms-excel": FileType.XLSX,
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": FileType.XLSX,
}

class DocumentService:

    def __init__(
        self,
        db: AsyncSession,
        repository: DocumentRepository,
        storage_service: StorageService,
        file_validator: FileValidator,
        ingestion_service: IngestionService,
    ):
        self.db = db
        self.repository = repository
        self.storage_service = storage_service
        self.file_validator = file_validator
        self.ingestion_service = ingestion_service

    async def upload_document(
        self,
        file: UploadFile,
        background_tasks: BackgroundTasks
    ) -> DocumentResponse:

        saved_file = None

        try:
            # 1. Validate request
            await self.file_validator.validate_upload(
                file=file,
                max_size=settings.MAX_FILE_SIZE,
                allowed_extensions=settings.ALLOWED_EXTENSIONS,
                allowed_content_types=settings.ALLOWED_CONTENT_TYPES,
            )

            # 2. Save file
            saved_file = await self.storage_service.save_document(file)

            # # 3. Validate stored PDF
            # await self.pdf_validator.validate(saved_file.path)

            # 4. Create document entity
            document = Document(
                id=saved_file.document_id,
                filename= saved_file.filename,
                original_filename=file.filename,
                file_path=str(saved_file.path),
                file_type=MIME_TO_FILE_TYPE[file.content_type],
                file_size=saved_file.size,
                status="UPLOADED",
            )

            # 5. Persist
            await self.repository.create(document)

            # 6. Commit transaction
            await self.db.commit()

            # 7. Start indexing
            # await self.background_indexer.start(document.id)
            background_tasks.add_task(self.ingestion_service.ingest, document)
            # await self.ingestion_service.ingest(document)

            return DocumentResponse.model_validate(document)

        except Exception:

            await self.db.rollback()

            if saved_file is not None:
                await self.storage_service.delete_document(
                    saved_file.path
                )

            raise
        
    async def get_status(self, document_id: str) -> DocumentStatusResponse:
        try:
            result =  await self.repository.get_status(document_id)

            return DocumentStatusResponse.model_validate(result)
        except Exception:
            raise