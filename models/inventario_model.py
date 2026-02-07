from sqlalchemy import Table
from config.config import metadata, engine

#Importar ya existentes
inventario_model = Table("inventario_caja_pp", metadata, autoload_with=engine)