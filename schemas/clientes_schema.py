from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class Cliente_schema(BaseModel):
    fecha: str
    valor: int
    pago_al_dia: str
    nombre: str
    telefono: str
    id_ciudad: int