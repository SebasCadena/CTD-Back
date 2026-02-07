from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class Plataformas_schema(BaseModel):
    nombre: str