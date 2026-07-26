from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.document import Document


class DocumentRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(
        self,
        document: Document,
    ) -> Document:
        """
        Persist a new document.
        """

        self.db.add(document)

        await self.db.flush()

        await self.db.refresh(document)

        return document