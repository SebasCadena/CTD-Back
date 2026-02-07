from sqlalchemy import Table
from config.config import metadata, engine

#Importar ya existentes
plataforma_model = Table("plataformas2", metadata, autoload_with=engine)