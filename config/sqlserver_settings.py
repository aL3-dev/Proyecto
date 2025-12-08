"""
Archivo de configuracion para parametros de SQL Server
archivo: config/sqlserver_settings.py
"""

# Parametros de conexion para SQL Server
SQL_SERVER_NAME = "localhost"  # Cambiar por el nombre del servidor SQL Server
SQL_SERVER_DB_NAME = "taller_mecanico"  # Cambiar por el nombre de la base de datos
SQL_SERVER_USER = "sa"  # Cambiar por el usuario de SQL Server
SQL_SERVER_PASSWORD = ""  # Cambiar por la contraseña de SQL Server

# Otras configuraciones para SQL Server
SQL_SERVER_CONNECTION_TIMEOUT = 30
SQL_SERVER_COMMAND_TIMEOUT = 30