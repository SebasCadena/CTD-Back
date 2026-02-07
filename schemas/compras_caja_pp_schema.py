from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class Compra_caja_pp_schema(BaseModel):
    fecha: date
    cantidad: int
    codigo_articulo: int
    costo_unidad: int
    costo_total: int
    fletes: int
    costo_real_unidad: int
    movimiento_asociado: int
    articulo_asociado: int