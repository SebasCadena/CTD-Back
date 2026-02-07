from fastapi import APIRouter, HTTPException
from config.config import conn
from models.cliente_model import cliente_model
from schemas.clientes_schema import Cliente_schema

clientes_router = APIRouter()

@clientes_router.get("/clientes")
async def get_clientes():
    """Obtener todos los clientes."""
    result = conn.execute(cliente_model.select()).fetchall()
    return [dict(row._mapping) for row in result]

# ------------------------------------------------------------------

@clientes_router.post("/clientes")
async def create_cliente(cliente: Cliente_schema):
    """Crear un nuevo cliente."""
    new_cliente = {
        "fecha": cliente.fecha,
        "valor": cliente.valor,
        "pago_al_dia": cliente.pago_al_dia,
        "nombre": cliente.nombre,
        "telefono": cliente.telefono,
        "id_ciudad": cliente.id_ciudad
    }
    
    result = conn.execute(cliente_model.insert().values(new_cliente))
    conn.commit()
    
    # Obtener el ID del cliente recién creado
    new_id = result.lastrowid
    
    return {
        "message": "Cliente creado exitosamente",
        "id": new_id
    }