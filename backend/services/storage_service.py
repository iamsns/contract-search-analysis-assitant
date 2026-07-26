from pathlib import Path
from uuid import UUID, uuid4

import aiofiles
from fastapi import UploadFile

from backend.core.config import settings
from backend.storage.models import StoredDocument


class StorageService:

    def __init__(self):
        self.upload_dir = Path(settings.UPLOAD_DIRECTORY)
        self.upload_dir.mkdir(parents=True, exist_ok=True)

    async def save_document(
        self,
        file: UploadFile,
    ) -> StoredDocument:
        """
        Save uploaded document to local storage.

        Files are stored as:
            <document_id>.pdf
        """
        print(self.upload_dir)

        document_id = uuid4()

        extension = Path(file.filename).suffix.lower()

        filename = f"{document_id}{extension}"

        destination = self.upload_dir / filename

        size = 0

        async with aiofiles.open(destination, "wb") as out:

            while chunk := await file.read(1024 * 1024):
                size += len(chunk)
                await out.write(chunk)

        await file.seek(0)

        return StoredDocument(
            filename=filename,
            document_id=document_id,
            path=destination,
            size=size,
        )

    async def get_document(
        self,
        path: Path,
    ) -> bytes:
        """
        Read document contents.
        """

        async with aiofiles.open(path, "rb") as f:
            return await f.read()

    async def delete_document(
        self,
        path: Path,
    ) -> None:
        """
        Delete stored document.
        """

        if path.exists():
            path.unlink()

    async def exists(
        self,
        path: Path,
    ) -> bool:
        return path.exists()