from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class Inventario_schema(BaseModel):
    producto: str
    codigo: int
    inventario_anterior: int
    entrada: int
    salida: int
    #existencia: int
    costo: int
    
