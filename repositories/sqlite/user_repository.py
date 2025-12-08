"""
Repositorio para gestionar usuarios en SQLite
archivo: repositories/sqlite/user_repository.py
"""
import sqlite3
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sqlite.connection import get_sqlite_connection


class UserRepositorySQLite(BaseRepository):
    """
    Repositorio para operaciones CRUD de usuarios en SQLite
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
        """Obtiene todos los usuarios"""
        query = "SELECT * FROM usuarios ORDER BY nombre"
        return self.execute_query(query)

    def get_by_id(self, user_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un usuario por su ID"""
        query = "SELECT * FROM usuarios WHERE id = ?"
        results = self.execute_query(query, (user_id,))
        return results[0] if results else None

    def get_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """Obtiene un usuario por su email"""
        query = "SELECT * FROM usuarios WHERE email = ?"
        results = self.execute_query(query, (email,))
        return results[0] if results else None

    def get_by_role(self, role: str) -> List[Dict[str, Any]]:
        """Obtiene usuarios por rol"""
        query = "SELECT * FROM usuarios WHERE rol = ?"
        return self.execute_query(query, (role,))

    def create(self, nombre: str, email: str, rol: str, password_hash: str) -> int:
        """Crea un nuevo usuario"""
        command = "INSERT INTO usuarios (nombre, email, rol, password_hash) VALUES (?, ?, ?, ?)"
        return self.execute_command(command, (nombre, email, rol, password_hash))

    def update(self, user_id: int, nombre: str, email: str, rol: str, password_hash: str) -> int:
        """Actualiza un usuario existente"""
        command = """
        UPDATE usuarios 
        SET nombre = ?, email = ?, rol = ?, password_hash = ? 
        WHERE id = ?
        """
        return self.execute_command(command, (nombre, email, rol, password_hash, user_id))

    def delete(self, user_id: int) -> int:
        """Elimina un usuario"""
        command = "DELETE FROM usuarios WHERE id = ?"
        return self.execute_command(command, (user_id,))
    
    def authenticate(self, email: str, password_hash: str) -> Optional[Dict[str, Any]]:
        """Autentica un usuario por email y contraseña"""
        query = "SELECT * FROM usuarios WHERE email = ? AND password_hash = ?"
        results = self.execute_query(query, (email, password_hash))
        return results[0] if results else None