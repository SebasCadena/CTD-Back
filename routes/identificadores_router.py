from fastapi import APIRouter, HTTPException
from config.config import conn
from models.identificador_movi_caja_pp_model import identificador_movi_caja_pp_model
from schemas.identificador_mov_caja_pp_schema import Identificador_mov_caja_pp_schema

identificadores_router = APIRouter()

@identificadores_router.get("/identificadores")
async def get_identificadores():
    """Obtener todos los identificadores de movimientos."""
    result = conn.execute(identificador_movi_caja_pp_model.select()).fetchall()
    return [dict(row._mapping) for row in result]

# ------------------------------------------------------------------

@identificadores_router.post("/identificadores")
async def create_identificador(identificador: Identificador_mov_caja_pp_schema):
    """Crear un nuevo identificador de movimiento."""
    new_identificador = {
        "descripcion": identificador.descripcion,
        "total": identificador.total
    }
    
    result = conn.execute(identificador_movi_caja_pp_model.insert().values(new_identificador))
    conn.commit()
    
    # Obtener el ID del identificador recién creado
    new_id = result.lastrowid
    
    return {
        "message": "Identificador creado exitosamente",
        "id": new_id
    }

# ------------------------------------------------------------------

@identificadores_router.delete("/identificadores/{id}")
async def delete_identificador(id: int):
    """Eliminar un identificador por su ID."""
    result = conn.execute(identificador_movi_caja_pp_model.delete().where(identificador_movi_caja_pp_model.c.id == id))
    conn.commit()
    
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Identificador no encontrado")
    
    return {"message": "Identificador eliminado exitosamente"}
