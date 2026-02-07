from fastapi import APIRouter, HTTPException
from config.config import conn
from models.venta_caja_pp_model import venta_caja_pp_model
from schemas.ventas_caja_pp_schema import Ventas_caja_pp_schema

ventas_router = APIRouter()

@ventas_router.get("/ventas")
async def get_ventas():
    """Obtener todas las ventas."""
    result = conn.execute(venta_caja_pp_model.select()).fetchall()
    return [dict(row._mapping) for row in result]

# ------------------------------------------------------------------

@ventas_router.post("/ventas")
async def create_venta(venta: Ventas_caja_pp_schema):
    """Crear una nueva venta."""
    new_venta = {
        "fecha": venta.fecha,
        "cantidad": venta.cantidad,
        "valor_venta": venta.valor_venta,
        "costo_unidad": venta.costo_unidad,
        "costo_total": venta.costo_total,
        "valor_ganancia": venta.valor_ganancia,
        "porcentaje_ganancia": venta.porcentaje_ganancia,
        "movimiento_asociado": venta.movimiento_asociado,
        "articulo_asociado": venta.articulo_asociado
    }
    
    result = conn.execute(venta_caja_pp_model.insert().values(new_venta))
    conn.commit()
    
    # Obtener el ID de la venta recién creada
    new_id = result.lastrowid
    
    return {
        "message": "Venta creada exitosamente",
        "id": new_id
    }

# ------------------------------------------------------------------

@ventas_router.delete("/ventas/{id}")
async def delete_venta(id: int):
    """Eliminar una venta por su ID."""
    result = conn.execute(venta_caja_pp_model.delete().where(venta_caja_pp_model.c.id == id))
    conn.commit()
    
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Venta no encontrada")
    
    return {"message": "Venta eliminada exitosamente"}
