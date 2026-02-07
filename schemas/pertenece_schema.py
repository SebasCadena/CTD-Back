from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class Pertenece_schema(BaseModel):
    id_cuenta: int
    id_perfil: int