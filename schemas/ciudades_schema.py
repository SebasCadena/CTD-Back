from pydantic import BaseModel
from decimal import Decimal
from datetime import date

class Ciudad_schema(BaseModel):
    nombre: str