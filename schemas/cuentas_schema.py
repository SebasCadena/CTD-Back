from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class Cuenta_schema(BaseModel):
    fecha_pago: str
    correo: str
    clave: str
    id_plataforma: int
    valor: int
    proveedores_id: int
    