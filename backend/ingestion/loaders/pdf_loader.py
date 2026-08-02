from pathlib import Path

from langchain_community.document_loaders import PDFPlumberLoader

from backend.ingestion.loaders.base_loader import BaseLoader


class PdfLoader(BaseLoader):

    async def load(self, file_path: Path):
        loader = PDFPlumberLoader(str(file_path))

        documents = loader.load()

        return documents
    
    def lazy_load(self, file_path: Path):
        loader = PDFPlumberLoader(str(file_path))

        yield from loader.lazy_load()