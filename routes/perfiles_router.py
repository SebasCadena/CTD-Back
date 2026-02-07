from fastapi import APIRouter, HTTPException
from config.config import conn
from models.perfil_model import perfil_model
from schemas.perfiles_schema import Perfiles_schema

perfiles_router = APIRouter()

@perfiles_router.get("/perfiles")
async def get_perfiles():
    """Obtener todos los perfiles."""
    result = conn.execute(perfil_model.select()).fetchall()
    return [dict(row._mapping) for row in result]

# ------------------------------------------------------------------

@perfiles_router.post("/perfiles")
async def create_perfil(perfil: Perfiles_schema):
    """Crear un nuevo perfil."""
    new_perfil = {
        "nombre": perfil.nombre,
        "id_cliente": perfil.id_cliente,
        "pin": perfil.pin,
        "valor": perfil.valor,
        "paga_adelantado": perfil.paga_adelantado,
        "debe": perfil.debe,
        "continua": perfil.continua
    }
    
    result = conn.execute(perfil_model.insert().values(new_perfil))
    conn.commit()
    
    # Obtener el ID del perfil recién creado
    new_id = result.lastrowid
    
    return {
        "message": "Perfil creado exitosamente",
        "id": new_id
    }

# ------------------------------------------------------------------

@perfiles_router.delete("/perfiles/{id}")
async def delete_perfil(id: int):
    """Eliminar un perfil por su ID."""
    result = conn.execute(perfil_model.delete().where(perfil_model.c.id == id))
    conn.commit()
    
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Perfil no encontrado")
    
    return {"message": "Perfil eliminado exitosamente"}
