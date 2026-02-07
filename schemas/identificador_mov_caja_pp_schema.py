from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class Identificador_mov_caja_pp_schema(BaseModel):
    descripcion: str
    total: int