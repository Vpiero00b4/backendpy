from pydantic import BaseModel
from typing import List

class ItemVenta(BaseModel):
    libro_id: int
    cantidad: int

class VentaCreate(BaseModel):
    cliente_email: str
    items: List[ItemVenta]

class ItemVentaResponse(BaseModel):
    libro_id: int
    cantidad: int
    precio_unitario: float

class VentaResponse(BaseModel):
    id: int
    cliente_email: str
    total: float
    items: List[ItemVentaResponse]
