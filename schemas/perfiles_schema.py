from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class Perfiles_schema(BaseModel):
    nombre: str
    id_cliente: int
    pin: int
    valor: int
    paga_adelantado: int
    debe: int
    continua: str