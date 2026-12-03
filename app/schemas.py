from pydantic import BaseModel, Field
from typing import Optional

class ItemCreate(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100)
    descripcion: Optional[str] = None
    precio: float = Field(..., gt=0)

class ItemUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=2, max_length=100)
    descripcion: Optional[str] = None
    precio: Optional[float] = Field(None, gt=0)

class ItemResponse(ItemCreate):
    id: int