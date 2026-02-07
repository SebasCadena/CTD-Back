from sqlalchemy import Table
from config.config import metadata, engine

#Importar ya existentes
perfil_model = Table("perfiles", metadata, autoload_with=engine)