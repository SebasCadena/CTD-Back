from sqlalchemy import Table
from config.config import metadata, engine

#Importar ya existentes
proveedor_model = Table("proveedores2", metadata, autoload_with=engine)