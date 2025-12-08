"""
Repositorio para gestionar clientes en SQLite
archivo: repositories/sqlite/cliente_repository.py
"""
import sqlite3
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sqlite.connection import get_sqlite_connection


class ClienteRepositorySQLite(BaseRepository):
    """
    Repositorio para operaciones CRUD de clientes en SQLite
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
        """Obtiene todos los clientes"""
        query = "SELECT * FROM clientes ORDER BY nombre"
        return self.execute_query(query)

    def get_by_id(self, cliente_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un cliente por su ID"""
        query = "SELECT * FROM clientes WHERE id = ?"
        results = self.execute_query(query, (cliente_id,))
        return results[0] if results else None

    def get_by_nombre(self, nombre: str) -> List[Dict[str, Any]]:
        """Obtiene clientes por nombre (busqueda parcial)"""
        query = "SELECT * FROM clientes WHERE nombre LIKE ? ORDER BY nombre"
        return self.execute_query(query, (f'%{nombre}%',))

    def create(self, nombre: str, direccion: str) -> int:
        """Crea un nuevo cliente"""
        command = "INSERT INTO clientes (nombre, direccion) VALUES (?, ?)"
        return self.execute_command(command, (nombre, direccion))

    def update(self, cliente_id: int, nombre: str, direccion: str) -> int:
        """Actualiza un cliente existente"""
        command = """
        UPDATE clientes
        SET nombre = ?, direccion = ?
        WHERE id = ?
        """
        return self.execute_command(command, (nombre, direccion, cliente_id))

    def delete(self, cliente_id: int) -> int:
        """Elimina un cliente"""
        command = "DELETE FROM clientes WHERE id = ?"
        return self.execute_command(command, (cliente_id,))