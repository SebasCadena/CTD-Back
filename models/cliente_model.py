from sqlalchemy import Table
from config.config import metadata, engine

#Importar ya existentes
cliente_model = Table("clientes", metadata, autoload_with=engine)