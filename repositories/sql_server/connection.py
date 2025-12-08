"""
Conexion a base de datos SQL Server para el sistema de gestion de taller mecanico
archivo: repositories/sql_server/connection.py
"""
import pyodbc
from config import settings


def get_sqlserver_connection():
    """
    Devuelve una conexion a la base de datos SQL Server.
    NOTA: Requiere configuracion adecuada de cadena de conexion.
    """
    # Ejemplo de cadena de conexion para SQL Server
    # Esta es solo una plantilla - en produccion se debe usar configuracion segura
    connection_string = (
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={settings.SQL_SERVER_NAME};"
        f"DATABASE={settings.SQL_SERVER_DB_NAME};"
        f"UID={settings.SQL_SERVER_USER};"
        f"PWD={settings.SQL_SERVER_PASSWORD}"
    )
    
    # Para pruebas locales, se puede usar autenticacion de Windows:
    # connection_string = (
    #     f"DRIVER={{ODBC Driver 17 for SQL Server}};"
    #     f"SERVER={settings.SQL_SERVER_NAME};"
    #     f"DATABASE={settings.SQL_SERVER_DB_NAME};"
    #     f"Trusted_Connection=yes;"
    # )
    
    conn = pyodbc.connect(connection_string)
    return conn