from enum import Enum


class DocumentStatus(str, Enum):
    UPLOADED = "UPLOADED"
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class FileType(str, Enum):
    PDF = "PDF"
    DOCX = "DOCX"
    TXT = "TXT"
    CSV = "CSV"
    XLSX = "XLSX"
    PPTX = "PPTX"
    MARKDOWN = "MARKDOWN"