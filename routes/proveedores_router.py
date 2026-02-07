from fastapi import APIRouter, HTTPException
from config.config import conn
from models.proveedor2_model import proveedor_model
from schemas.proveedores_schema import Proveedores_schema

proveedores_router = APIRouter()

@proveedores_router.get("/proveedores")
async def get_proveedores():
    """Obtener todos los proveedores."""
    result = conn.execute(proveedor_model.select()).fetchall()
    return [dict(row._mapping) for row in result]

# ------------------------------------------------------------------

@proveedores_router.post("/proveedores")
async def create_proveedor(proveedor: Proveedores_schema):
    """Crear un nuevo proveedor."""
    new_proveedor = {
        "nombre": proveedor.nombre,
        "id_ciudad": proveedor.id_ciudad
    }
    
    result = conn.execute(proveedor_model.insert().values(new_proveedor))
    conn.commit()
    
    # Obtener el ID del proveedor recién creado
    new_id = result.lastrowid
    
    return {
        "message": "Proveedor creado exitosamente",
        "id": new_id
    }

# ------------------------------------------------------------------

@proveedores_router.delete("/proveedores/{id}")
async def delete_proveedor(id: int):
    """Eliminar un proveedor por su ID."""
    result = conn.execute(proveedor_model.delete().where(proveedor_model.c.id == id))
    conn.commit()
    
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Proveedor no encontrado")
    
    return {"message": "Proveedor eliminado exitosamente"}
