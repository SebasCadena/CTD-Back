from fastapi import APIRouter, HTTPException
from config.config import conn
from models.compra_caja_pp_model import compra_caja_pp_model
from schemas.compras_caja_pp_schema import Compra_caja_pp_schema

compras_router = APIRouter()

@compras_router.get("/compras")
async def get_compras():
    """Obtener todas las compras."""
    result = conn.execute(compra_caja_pp_model.select()).fetchall()
    return [dict(row._mapping) for row in result]

# ------------------------------------------------------------------

@compras_router.post("/compras")
async def create_compra(compra: Compra_caja_pp_schema):
    """Crear una nueva compra."""
    new_compra = {
        "fecha": compra.fecha,
        "cantidad": compra.cantidad,
        "codigo_articulo": compra.codigo_articulo,
        "costo_unidad": compra.costo_unidad,
        "costo_total": compra.costo_total,
        "fletes": compra.fletes,
        "costo_real_unidad": compra.costo_real_unidad,
        "movimiento_asociado": compra.movimiento_asociado,
        "articulo_asociado": compra.articulo_asociado
    }
    
    result = conn.execute(compra_caja_pp_model.insert().values(new_compra))
    conn.commit()
    
    # Obtener el ID de la compra recién creada
    new_id = result.lastrowid
    
    return {
        "message": "Compra creada exitosamente",
        "id": new_id
    }