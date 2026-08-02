from pathlib import Path

from backend.ingestion.loaders.base_loader import BaseLoader


class CsvLoader(BaseLoader):

    async def load(self, file_path: Path) -> str:
        return "Extracted CSV text"