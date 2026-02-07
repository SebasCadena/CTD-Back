from fastapi import APIRouter, HTTPException
from config.config import conn
from models.pertenece_model import pertenece_model
from schemas.pertenece_schema import Pertenece_schema

pertenece_router = APIRouter()

@pertenece_router.get("/pertenece")
async def get_pertenece():
    """Obtener todas las relaciones pertenece."""
    result = conn.execute(pertenece_model.select()).fetchall()
    return [dict(row._mapping) for row in result]

# ------------------------------------------------------------------

@pertenece_router.post("/pertenece")
async def create_pertenece(pertenece: Pertenece_schema):
    """Crear una nueva relación pertenece."""
    new_pertenece = {
        "id_cuenta": pertenece.id_cuenta,
        "id_perfil": pertenece.id_perfil
    }
    
    result = conn.execute(pertenece_model.insert().values(new_pertenece))
    conn.commit()
    
    # Obtener el ID de la relación recién creada
    new_id = result.lastrowid
    
    return {
        "message": "Relación pertenece creada exitosamente",
        "id": new_id
    }

# ------------------------------------------------------------------

@pertenece_router.delete("/pertenece/{id}")
async def delete_pertenece(id: int):
    """Eliminar una relación pertenece por su ID."""
    result = conn.execute(pertenece_model.delete().where(pertenece_model.c.id == id))
    conn.commit()
    
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Relación pertenece no encontrada")
    
    return {"message": "Relación pertenece eliminada exitosamente"}
