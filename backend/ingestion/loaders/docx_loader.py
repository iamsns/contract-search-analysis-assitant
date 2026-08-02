from pathlib import Path

from backend.ingestion.loaders.base_loader import BaseLoader


class DocxLoader(BaseLoader):

    async def load(self, file_path: Path) -> str:
        return "Extracted DOCX text"