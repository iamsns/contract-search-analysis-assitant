from dataclasses import dataclass
from pathlib import Path
from uuid import UUID


@dataclass(slots=True)
class StoredDocument:
    document_id: UUID
    filename: str
    path: Path
    size: int