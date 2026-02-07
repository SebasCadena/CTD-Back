from sqlalchemy import Table
from config.config import metadata, engine

#Importar ya existentes
compra_caja_pp_model = Table("compras_caja_pp", metadata, autoload_with=engine)