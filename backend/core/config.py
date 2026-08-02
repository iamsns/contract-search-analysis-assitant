from pathlib import Path
from pydantic_settings import BaseSettings

PROJECT_ROOT = Path(__file__).resolve().parents[2]

class Settings(BaseSettings):
    DATABASE_URL: str
    EMBEDDING_MODEL: str
    DEBUG: bool = False
    MAX_FILE_SIZE: int = 5 * 1024 * 1024
    SPLIT_CHUNK_SIZE: int = 500
    SPLIT_CHUNK_OVERLAP: int = 100
    
    UPLOAD_DIRECTORY: str = f"{PROJECT_ROOT}/backend/storage/documents"
    ALLOWED_EXTENSIONS: set[str] = {".pdf", ".txt", ".md", ".doc", ".docx", ".csv", ".xls", ".xlsx",}
    ALLOWED_CONTENT_TYPES: set[str] = {"application/pdf", "text/plain", "text/markdown", "text/csv", "application/msword", "application/vnd.openxmlformats-officedocument.wordprocessingml.document", "application/vnd.ms-excel", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"}

    class Config:
        env_file = "backend/.env"


settings = Settings()