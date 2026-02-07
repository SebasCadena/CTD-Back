from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class Ventas_caja_pp_schema(BaseModel):
    fecha: date
    cantidad: int
    valor_venta: int
    costo_unidad: int
    costo_total: int
    valor_ganancia: int
    porcentaje_ganancia: Decimal
    movimiento_asociado: int
    articulo_asociado: int

