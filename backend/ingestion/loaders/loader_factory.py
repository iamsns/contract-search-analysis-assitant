from backend.models.enums import FileType
from backend.ingestion.loaders.base_loader import BaseLoader
from backend.ingestion.loaders.csv_loader import CsvLoader
from backend.ingestion.loaders.docx_loader import DocxLoader
from backend.ingestion.loaders.pdf_loader import PdfLoader
from backend.ingestion.loaders.txt_loader import TxtLoader


class LoaderFactory:

    def __init__(self):
        self._loaders = {
            FileType.PDF: PdfLoader(),
            FileType.DOCX: DocxLoader(),
            FileType.TXT: TxtLoader(),
            FileType.CSV: CsvLoader(),
        }

    def get_loader(self, file_type: FileType) -> BaseLoader:
        try:
            return self._loaders[file_type]
        except KeyError:
            raise ValueError(f"Unsupported file type: {file_type}")
