from fastapi import APIRouter
from config.config import conn
from models.cuenta_model import cuenta_model
from schemas.cuentas_schema import Cuenta_schema

cuentas_router = APIRouter()

@cuentas_router.get("/cuentas")
async def get_cuentas():
    """Obtener todas las cuentas."""
    result = conn.execute(cuenta_model.select()).fetchall()
    return [dict(row._mapping) for row in result]

# ------------------------------------------------------------------

@cuentas_router.post("/cuentas")
async def create_cuenta(cuenta: Cuenta_schema):
    """Crear una nueva cuenta."""
    new_cuenta = {
        "fecha_pago": cuenta.fecha_pago,
        "correo": cuenta.correo,
        "clave": cuenta.clave,
        "id_plataforma": cuenta.id_plataforma,
        "valor": cuenta.valor,
        "proveedores_id": cuenta.proveedores_id
    }
    
    result = conn.execute(cuenta_model.insert().values(new_cuenta))
    conn.commit()
    
    # Obtener el ID de la cuenta recién creada
    new_id = result.lastrowid
    
    return {
        "message": "Cuenta creada exitosamente",
        "id": new_id
    }


