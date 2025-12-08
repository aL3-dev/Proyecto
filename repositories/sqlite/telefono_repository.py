"""
Repositorio para gestionar telefonos en SQLite
archivo: repositories/sqlite/telefono_repository.py
"""
import sqlite3
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sqlite.connection import get_sqlite_connection


class TelefonoRepositorySQLite(BaseRepository):
    """
    Repositorio para operaciones CRUD de telefonos en SQLite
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
        """Obtiene todos los telefonos"""
        query = "SELECT * FROM telefonos ORDER BY tipo, telefono"
        return self.execute_query(query)

    def get_by_id(self, telefono_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un telefono por su ID"""
        query = "SELECT * FROM telefonos WHERE id = ?"
        results = self.execute_query(query, (telefono_id,))
        return results[0] if results else None

    def get_by_cliente_id(self, cliente_id: int) -> List[Dict[str, Any]]:
        """Obtiene telefonos por ID de cliente"""
        query = "SELECT * FROM telefonos WHERE cliente_id = ? AND tipo = 'cliente'"
        return self.execute_query(query, (cliente_id,))

    def get_by_empleado_id(self, empleado_id: int) -> List[Dict[str, Any]]:
        """Obtiene telefonos por ID de empleado"""
        query = "SELECT * FROM telefonos WHERE empleado_id = ? AND tipo = 'empleado'"
        return self.execute_query(query, (empleado_id,))

    def create(self, telefono: str, cliente_id: int = None, empleado_id: int = None, tipo: str = 'cliente') -> int:
        """Crea un nuevo telefono"""
        command = "INSERT INTO telefonos (telefono, cliente_id, empleado_id, tipo) VALUES (?, ?, ?, ?)"
        return self.execute_command(command, (telefono, cliente_id, empleado_id, tipo))

    def update(self, telefono_id: int, nuevo_telefono: str) -> int:
        """Actualiza un telefono existente"""
        command = """
        UPDATE telefonos
        SET telefono = ?
        WHERE id = ?
        """
        return self.execute_command(command, (nuevo_telefono, telefono_id))

    def delete(self, telefono_id: int) -> int:
        """Elimina un telefono"""
        command = "DELETE FROM telefonos WHERE id = ?"
        return self.execute_command(command, (telefono_id,))
        
    def delete_by_cliente_id(self, cliente_id: int) -> int:
        """Elimina todos los telefonos de un cliente"""
        command = "DELETE FROM telefonos WHERE cliente_id = ? AND tipo = 'cliente'"
        return self.execute_command(command, (cliente_id,))
        
    def delete_by_empleado_id(self, empleado_id: int) -> int:
        """Elimina todos los telefonos de un empleado"""
        command = "DELETE FROM telefonos WHERE empleado_id = ? AND tipo = 'empleado'"
        return self.execute_command(command, (empleado_id,))