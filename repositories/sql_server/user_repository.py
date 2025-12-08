"""
Repositorio para gestionar usuarios en SQL Server
archivo: repositories/sql_server/user_repository.py
"""
import pyodbc
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sql_server.connection import get_sqlserver_connection


class UserRepositorySQLServer(BaseRepository):
    """
    Repositorio para operaciones CRUD de usuarios en SQL Server
    """
    
    def get_connection(self):
        return get_sqlserver_connection()

    def execute_query(self, query: str, params: tuple = ()) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            columns = [column[0] for column in cursor.description]
            rows = cursor.fetchall()
            # Convertir resultados a lista de diccionarios
            result = []
            for row in rows:
                result.append(dict(zip(columns, row)))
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
            cursor.execute("SELECT SCOPE_IDENTITY()")
            last_id = cursor.fetchone()[0]
            return int(last_id) if last_id else cursor.rowcount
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
        command = "INSERT INTO usuarios (nombre, email, rol, password_hash) VALUES (?, ?, ?, ?); SELECT SCOPE_IDENTITY();"
        # Para este caso especial, ejecutamos el comando directamente para obtener el ID
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(command, (nombre, email, rol, password_hash))
            conn.commit()
            last_id = cursor.fetchone()[0]
            return int(last_id)
        finally:
            conn.close()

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