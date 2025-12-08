"""
Conexion a base de datos SQLite para el sistema de gestion de taller mecanico
archivo: repositories/sqlite/connection.py
"""
import sqlite3
import os
from config import settings


def get_sqlite_connection():
    """Devuelve una conexion a la base de datos SQLite."""
    conn = sqlite3.connect(settings.DB_PATH)
    conn.row_factory = sqlite3.Row  # Para obtener resultados como diccionarios
    return conn