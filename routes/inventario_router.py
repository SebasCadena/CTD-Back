from fastapi import APIRouter
from config.config import conn
from models.inventario_model import inventario_model
from schemas.inventario_schema import Inventario_schema

inventario_router = APIRouter()

@inventario_router.get("/inventario")
async def get_inventario():
    """Obtener todos los registros de inventario."""
    result = conn.execute(inventario_model.select()).fetchall()
    return [dict(row._mapping) for row in result]

# --------------------------------------------------------------------------

@inventario_router.post("/inventario")
async def create_inventario(item: Inventario_schema):
    """Crear un nuevo registro de inventario."""
    new_resultado = {
        "producto": item.producto,
        "codigo": item.codigo,
        "inventario_anterior": item.inventario_anterior,
        "entrada": item.entrada,
        "salida": item.salida,
        "existencia": item.inventario_anterior + item.entrada - item.salida,
        "costo": item.costo
    }
    
    result = conn.execute(inventario_model.insert().values(new_resultado))
    conn.commit()
    
    # Obtener el ID del resultado recién creado
    new_id = result.lastrowid
    
    return {
        "message": "Resultado de inventario creado exitosamente",
        "id": new_id
    }


    


