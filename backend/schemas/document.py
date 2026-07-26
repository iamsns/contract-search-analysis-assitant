from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class DocumentResponse(BaseModel):
    id: UUID
    filename: str
    original_filename: str
    status: str
    created_at: datetime
 
    model_config = ConfigDict(from_attributes=True)


class DocumentStatusResponse(BaseModel):
    id: UUID
    status: str
