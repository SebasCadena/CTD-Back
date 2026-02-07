from sqlalchemy import Table
from config.config import metadata, engine

#Importar ya existentes
ciudad_model = Table("ciudades", metadata, autoload_with=engine)