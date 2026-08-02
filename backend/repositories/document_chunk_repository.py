from uuid import UUID

from langchain_core.documents import Document
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.document_chunk import DocumentChunk


class DocumentChunkRepository:

    def __init__(
        self,
        db: AsyncSession,
    ):
        self.db = db

    async def create_many(
        self,
        document_id: UUID,
        chunks: list[Document],
        embeddings: list[list[float]],
    ) -> None:
        """
        Persist document chunks and their embeddings.
        """

        entities: list[DocumentChunk] = []

        for index, (chunk, embedding) in enumerate(
            zip(chunks, embeddings)
        ):

            entities.append(
                DocumentChunk(
                    document_id=document_id,
                    chunk_index=index,
                    page_number=chunk.metadata.get("page", 0) + 1,
                    content=chunk.page_content,
                    embedding=embedding,
                    chunk_metadata=chunk.metadata,
                )
            )

        self.db.add_all(entities)
        await self.db.flush()