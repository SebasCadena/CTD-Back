from sqlalchemy import Table
from config.config import metadata, engine

#Importar ya existentes
movimiento_caja_pp_model = Table("movimientos_caja_pp", metadata, autoload_with=engine)