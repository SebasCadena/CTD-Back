from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class Proveedores_schema(BaseModel):
    nombre: str
    id_ciudad: int