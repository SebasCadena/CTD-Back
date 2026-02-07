from sqlalchemy import Table
from config.config import metadata, engine

#Importar ya existentes
cuenta_model = Table("cuentas", metadata, autoload_with=engine)