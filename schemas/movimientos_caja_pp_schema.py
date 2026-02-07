from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class Movimientos_caja_pp_schema(BaseModel):
    detalle: str
    identificador: int
    categoria: int
    valor: int