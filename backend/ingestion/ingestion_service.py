from datetime import datetime

from sqlalchemy.ext.asyncio import AsyncSession

from backend.ingestion.loaders.loader_factory import LoaderFactory
from backend.models.document import Document
from backend.ingestion.splitters.recursive_splitter import RecursiveSplitter
from backend.ingestion.embedding.embedding_service import EmbeddingService
from backend.repositories.document_chunk_repository import DocumentChunkRepository
from backend.repositories.document_repository import DocumentRepository
from backend.models.enums import DocumentStatus


class IngestionService:

    def __init__(
        self,
        loader_factory: LoaderFactory,
        splitter: RecursiveSplitter,
        embedding_service: EmbeddingService,
        doc_chunk_repository: DocumentChunkRepository,
        document_repository: DocumentRepository,
        db: AsyncSession,
    ):
        self.loader_factory = loader_factory
        self.splitter = splitter
        self.embedding_service = embedding_service
        self.doc_chunk_repository = doc_chunk_repository
        self.document_repository = document_repository
        self.db = db

    async def ingest(self, document: Document):

        try:
            await self.document_repository.update(document=document, status=DocumentStatus.PROCESSING, updated_at=datetime.utcnow())
            
            await self.db.commit()

            loader = self.loader_factory.get_loader(document.file_type)

            buffer = []

            for page in loader.lazy_load(document.file_path):
                chunks = self.splitter.split([page])

                buffer.extend(chunks)

                if len(buffer) >= 100:

                    embeddings = await self.embedding_service.embed_documents(buffer)

                    await self.doc_chunk_repository.create_many(
                        document_id=document.id,
                        chunks=buffer,
                        embeddings=embeddings,
                    )

                    buffer.clear()

            if buffer:
                embeddings = await self.embedding_service.embed_documents(buffer)
                await self.doc_chunk_repository.create_many(
                    document_id=document.id,
                    chunks=buffer,
                    embeddings=embeddings,
                )
                
            await self.document_repository.update(document=document, status=DocumentStatus.COMPLETED, updated_at= datetime.utcnow())
            await self.db.commit()
            
            

        except Exception:
            await self.db.rollback()
            await self.document_repository.update(document=document, status=DocumentStatus.FAILED, updated_at=datetime.utcnow())
            await self.db.commit()
            raise
