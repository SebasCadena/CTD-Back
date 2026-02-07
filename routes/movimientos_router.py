from fastapi import APIRouter, HTTPException
from config.config import conn
from models.movimientos_caja_pp_model import movimiento_caja_pp_model
from schemas.movimientos_caja_pp_schema import Movimientos_caja_pp_schema

movimientos_router = APIRouter()

@movimientos_router.get("/movimientos")
async def get_movimientos():
    """Obtener todos los movimientos."""
    result = conn.execute(movimiento_caja_pp_model.select()).fetchall()
    return [dict(row._mapping) for row in result]

# ------------------------------------------------------------------

@movimientos_router.post("/movimientos")
async def create_movimiento(movimiento: Movimientos_caja_pp_schema):
    """Crear un nuevo movimiento."""
    new_movimiento = {
        "detalle": movimiento.detalle,
        "identificador": movimiento.identificador,
        "categoria": movimiento.categoria,
        "valor": movimiento.valor
    }
    
    result = conn.execute(movimiento_caja_pp_model.insert().values(new_movimiento))
    conn.commit()
    
    # Obtener el ID del movimiento recién creado
    new_id = result.lastrowid
    
    return {
        "message": "Movimiento creado exitosamente",
        "id": new_id
    }

# ------------------------------------------------------------------

@movimientos_router.delete("/movimientos/{id}")
async def delete_movimiento(id: int):
    """Eliminar un movimiento por su ID."""
    result = conn.execute(movimiento_caja_pp_model.delete().where(movimiento_caja_pp_model.c.id == id))
    conn.commit()
    
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Movimiento no encontrado")
    
    return {"message": "Movimiento eliminado exitosamente"}
