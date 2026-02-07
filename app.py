from fastapi import FastAPI
from routes.ciudades_router import ciudades_router
from routes.clientes_router import clientes_router
from routes.compras_router import compras_router
from routes.cuentas_router import cuentas_router
from routes.identificadores_router import identificadores_router
from routes.inventario_router import inventario_router
from routes.movimientos_router import movimientos_router
from routes.perfiles_router import perfiles_router
from routes.pertenece_router import pertenece_router
from routes.plataformas_router import plataformas_router
from routes.proveedores_router import proveedores_router
from routes.ventas_router import ventas_router

app = FastAPI()
app.include_router(ciudades_router)
app.include_router(clientes_router)
app.include_router(compras_router)
app.include_router(cuentas_router)
app.include_router(identificadores_router)
app.include_router(movimientos_router)
app.include_router(perfiles_router)
app.include_router(pertenece_router)
app.include_router(plataformas_router)
app.include_router(proveedores_router)
app.include_router(ventas_router)
app.include_router(inventario_router)


@app.get("/")
async def read_root():
    return {"Hello": "Hola pa"}