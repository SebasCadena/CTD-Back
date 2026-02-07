from fastapi import APIRouter, HTTPException
from config.config import conn
from models.ciudad_model import ciudad_model
from schemas.ciudades_schema import Ciudad_schema

ciudades_router = APIRouter()

@ciudades_router.get("/ciudades")
async def get_ciudades():
    """Obtener todas las ciudades."""
    result = conn.execute(ciudad_model.select()).fetchall()
    return [dict(row._mapping) for row in result]

# ------------------------------------------------------------------

@ciudades_router.post("/ciudades")
async def create_ciudad(ciudad: Ciudad_schema):
    """Crear una nueva ciudad."""
    new_ciudad = {
        "nombre": ciudad.nombre,
    }
    
    result = conn.execute(ciudad_model.insert().values(new_ciudad))
    conn.commit()
    
    # Obtener el ID de la ciudad recién creada
    new_id = result.lastrowid
    
    return {
        "message": "Ciudad creada exitosamente",
        "id": new_id
    }

# ------------------------------------------------------------------

@ciudades_router.delete("/ciudades/{id}")
async def delete_ciudad(id: int):
    """Eliminar una ciudad por su ID."""
    result = conn.execute(ciudad_model.delete().where(ciudad_model.c.id == id))
    conn.commit()
    
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Ciudad no encontrada")
    
    return {"message": "Ciudad eliminada exitosamente"}