from fastapi import APIRouter, HTTPException
from config.config import conn
from models.plataforma2_model import plataforma_model
from schemas.plataformas_schema import Plataformas_schema

plataformas_router = APIRouter()

@plataformas_router.get("/plataformas")
async def get_plataformas():
    """Obtener todas las plataformas."""
    result = conn.execute(plataforma_model.select()).fetchall()
    return [dict(row._mapping) for row in result]

# ------------------------------------------------------------------

@plataformas_router.post("/plataformas")
async def create_plataforma(plataforma: Plataformas_schema):
    """Crear una nueva plataforma."""
    new_plataforma = {
        "nombre": plataforma.nombre
    }
    
    result = conn.execute(plataforma_model.insert().values(new_plataforma))
    conn.commit()
    
    # Obtener el ID de la plataforma recién creada
    new_id = result.lastrowid
    
    return {
        "message": "Plataforma creada exitosamente",
        "id": new_id
    }

# ------------------------------------------------------------------

@plataformas_router.delete("/plataformas/{id}")
async def delete_plataforma(id: int):
    """Eliminar una plataforma por su ID."""
    result = conn.execute(plataforma_model.delete().where(plataforma_model.c.id == id))
    conn.commit()
    
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Plataforma no encontrada")
    
    return {"message": "Plataforma eliminada exitosamente"}
