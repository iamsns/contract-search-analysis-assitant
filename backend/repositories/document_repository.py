from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.document import Document


class DocumentRepository:

    def __init__(self, db: AsyncSession):
        self._db = db
        
    async def get_by_id(
    self,
    document_id: UUID,
    ) -> Document | None:
        """
        Fetch a document by its ID.
        """

        stmt = (
            select(Document)
            .where(Document.id == document_id)
        )

        result = await self._db.execute(stmt)

        return result.scalar_one_or_none()
    
        
    async def get_all(self) -> list[Document]:
        """
        Fetch all documents.
        """

        stmt = (
            select(Document)
            .order_by(Document.created_at.desc())
        )

        result = await self._db.execute(stmt)

        return result.scalars().all()
    
    async def get_status(self, document_id: str) -> Document | None:
        """
        Fetch status of the document
        """
        
        stmt = (
            select(Document.id, Document.status)
            .where(Document.id == document_id)
        )
        
        result = await self._db.execute(stmt)
        
        return result.mappings().one_or_none()
        

    async def create(
        self,
        document: Document,
    ) -> Document:
        """
        Persist a new document.
        """

        self._db.add(document)

        await self._db.flush()

        await self._db.refresh(document)

        return document

    async def update(
        self,
        document: Document,
        **fields,
    ) -> Document:
        """
        Update only the provided fields.
        """

        for key, value in fields.items():
            setattr(document, key, value)

        await self._db.flush()
        await self._db.refresh(document)

        return document