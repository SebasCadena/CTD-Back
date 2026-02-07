from sqlalchemy import Table
from config.config import metadata, engine

#Importar ya existentes
identificador_movi_caja_pp_model = Table("identificador_movimientos_caja_pp", metadata, autoload_with=engine)