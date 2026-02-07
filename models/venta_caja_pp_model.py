from sqlalchemy import Table
from config.config import metadata, engine

#Importar ya existentes
venta_caja_pp_model = Table("ventas_caja_pp", metadata, autoload_with=engine)