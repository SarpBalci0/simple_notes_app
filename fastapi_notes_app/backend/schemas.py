from pydantic import BaseModel, Field
from datetime import datetime

class NoteCreate(BaseModel):
    content: str = Field(..., min_length=1, max_length=5000)

class NoteOut(BaseModel):
    id: int 
    content: str 
    created_at: datetime