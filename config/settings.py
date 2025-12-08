# config/settings.py
import os
# Ruta de la base de datos SQLite
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "taller.db")

# Configuracion general
APP_NAME = "Sistema de Gestion de Taller Mecanico"
VERSION = "1.0"

# Tipo de base de datos por defecto
DEFAULT_DB_TYPE = "sqlite"  # Puede ser 'sqlite' o 'sqlserver'

# Importar configuraciones de SQL Server si es necesario
try:
    from .sqlserver_settings import *
except ImportError:
    # Si no existe el archivo de configuracion de SQL Server, usar valores por defecto
    SQL_SERVER_NAME = "localhost"
    SQL_SERVER_DB_NAME = "taller_mecanico"
    SQL_SERVER_USER = "sa"
    SQL_SERVER_PASSWORD = ""
    SQL_SERVER_CONNECTION_TIMEOUT = 30
    SQL_SERVER_COMMAND_TIMEOUT = 30
