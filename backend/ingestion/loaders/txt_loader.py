from pathlib import Path

from backend.ingestion.loaders.base_loader import BaseLoader


class TxtLoader(BaseLoader):

    async def load(self, file_path: Path) -> str:
        return file_path.read_text()