"""
Repositorio para gestionar repuestos en SQLite
archivo: repositories/sqlite/repuesto_repository.py
"""
import sqlite3
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sqlite.connection import get_sqlite_connection


class RepuestoRepositorySQLite(BaseRepository):
    """
    Repositorio para operaciones CRUD de repuestos en SQLite
    """

    def get_connection(self):
        return get_sqlite_connection()

    def execute_query(self, query: str, params: tuple = ()) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            rows = cursor.fetchall()
            # Convertir Row objects a diccionarios
            result = []
            for row in rows:
                result.append({key: row[key] for key in row.keys()})
            return result
        finally:
            conn.close()

    def execute_command(self, command: str, params: tuple = ()) -> int:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(command, params)
            conn.commit()
            # Devolver el ID del ultimo registro insertado
            return cursor.lastrowid if cursor.lastrowid else cursor.rowcount
        finally:
            conn.close()

    def execute_many(self, command: str, params_list: List[tuple]) -> int:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.executemany(command, params_list)
            conn.commit()
            return cursor.rowcount
        finally:
            conn.close()

    def get_all(self) -> List[Dict[str, Any]]:
        """Obtiene todos los repuestos"""
        query = "SELECT * FROM repuestos ORDER BY nombre"
        return self.execute_query(query)

    def get_by_id(self, repuesto_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un repuesto por su ID"""
        query = "SELECT * FROM repuestos WHERE id = ?"
        results = self.execute_query(query, (repuesto_id,))
        return results[0] if results else None

    def get_by_codigo(self, codigo: str) -> Optional[Dict[str, Any]]:
        """Obtiene un repuesto por su código"""
        query = "SELECT * FROM repuestos WHERE codigo = ?"
        results = self.execute_query(query, (codigo,))
        return results[0] if results else None

    def get_by_nombre(self, nombre: str) -> List[Dict[str, Any]]:
        """Obtiene repuestos por nombre (busqueda parcial)"""
        query = "SELECT * FROM repuestos WHERE nombre LIKE ? ORDER BY nombre"
        return self.execute_query(query, (f'%{nombre}%',))

    def create(self, codigo: str, nombre: str, precio: float, cantidad: int, proveedor: str) -> int:
        """Crea un nuevo repuesto"""
        command = "INSERT INTO repuestos (codigo, nombre, precio, cantidad, proveedor) VALUES (?, ?, ?, ?, ?)"
        return self.execute_command(command, (codigo, nombre, precio, cantidad, proveedor))

    def update(self, repuesto_id: int, codigo: str, nombre: str, precio: float, cantidad: int, proveedor: str) -> int:
        """Actualiza un repuesto existente"""
        command = """
        UPDATE repuestos
        SET codigo = ?, nombre = ?, precio = ?, cantidad = ?, proveedor = ?
        WHERE id = ?
        """
        return self.execute_command(command, (codigo, nombre, precio, cantidad, proveedor, repuesto_id))

    def delete(self, repuesto_id: int) -> int:
        """Elimina un repuesto"""
        command = "DELETE FROM repuestos WHERE id = ?"
        return self.execute_command(command, (repuesto_id,))