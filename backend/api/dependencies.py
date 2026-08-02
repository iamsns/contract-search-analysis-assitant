from typing import Annotated

from fastapi import Depends

from backend.core.database import DBSession
from backend.repositories.document_repository import DocumentRepository
from backend.repositories.document_chunk_repository import DocumentChunkRepository
from backend.services.document_service import DocumentService
from backend.services.storage_service import StorageService
from backend.validators.file_validator import FileValidator
from backend.ingestion.loaders.loader_factory import LoaderFactory
from backend.ingestion.ingestion_service import IngestionService
from backend.ingestion.splitters.recursive_splitter import RecursiveSplitter
from backend.ingestion.embedding.embedding_service import EmbeddingService


_embedding_service: EmbeddingService | None = None

def get_embedding_service() -> EmbeddingService:
    global _embedding_service

    if _embedding_service is None:
        _embedding_service = EmbeddingService()

    return _embedding_service

def get_storage_service() -> StorageService:
    return StorageService()


def get_file_validator() -> FileValidator:
    return FileValidator()


def get_document_repository(
    db: DBSession,
) -> DocumentRepository:
    return DocumentRepository(db)


def get_recursive_splitter() -> RecursiveSplitter:
    return RecursiveSplitter()


RecursiveSplitterDep = Annotated[
    RecursiveSplitter,
    Depends(get_recursive_splitter),
]

EmbeddingServiceDep = Annotated[
    EmbeddingService,
    Depends(get_embedding_service),
]


def get_document_chunk_repository(db: DBSession) -> DocumentChunkRepository:
    return DocumentChunkRepository(db)


DocumentChunkRepositoryDep = Annotated[
    DocumentChunkRepository, Depends(get_document_chunk_repository)
]

DocumentRepositoryDep = Annotated[DocumentRepository, Depends(get_document_repository)]


def get_loader_factory() -> LoaderFactory:
    return LoaderFactory()


LoaderFactoryDep = Annotated[
    LoaderFactory,
    Depends(get_loader_factory),
]


def get_ingestion_service(
    loader_factory: LoaderFactoryDep,
    splitter: RecursiveSplitterDep,
    embedding_service: EmbeddingServiceDep,
    doc_chunk_repository: DocumentChunkRepositoryDep,
    document_repository: DocumentRepositoryDep,
    db: DBSession,
) -> IngestionService:
    return IngestionService(
        loader_factory=loader_factory,
        splitter=splitter,
        embedding_service=embedding_service,
        doc_chunk_repository=doc_chunk_repository,
        document_repository=document_repository,
        db=db,
    )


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
    ingestion: Annotated[
        IngestionService,
        Depends(get_ingestion_service),
    ],
) -> DocumentService:

    return DocumentService(
        db=db,
        repository=repository,
        storage_service=storage,
        file_validator=validator,
        ingestion_service=ingestion,
    )


DocumentServiceDep = Annotated[
    DocumentService,
    Depends(get_document_service),
]

IngestionServiceDep = Annotated[
    IngestionService,
    Depends(get_ingestion_service),
]
