from sqlalchemy import Table
from config.config import metadata, engine

#Importar ya existentes
pertenece_model = Table("pertenece", metadata, autoload_with=engine)